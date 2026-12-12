"""Extra checks on the exact product's ephemeral synthetic lab after upstream acceptance."""
import hashlib
import importlib.util
import json
from pathlib import Path
from urllib.error import HTTPError

SPEC = importlib.util.spec_from_file_location("upstream_smoke", Path.cwd() / "smoke.py")
smoke = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(smoke)


def denied(node, path):
    try:
        smoke.http(node, path, auth=False)
    except HTTPError as error:
        assert error.code == 401, error.code
    else:
        raise AssertionError("unauthenticated fixture read accepted")


wire = (Path.cwd() / ".runtime/client/record-0.json").read_bytes()
submission_id = hashlib.sha256(wire).hexdigest()
entry = smoke.http(1, "/api/v1/submissions/" + submission_id)
assert entry["status"] == "COMMITTED"
receipt_id = str(entry["receipt"]["transaction_id"])
denied(1, "/api/v1/submissions/" + submission_id)
for node in range(4):
    denied(node, "/api/v1/receipts/" + receipt_id)
assert smoke.receipt_agrees(range(4), entry)

history = smoke.http(0, "/api/v1/network", auth=False)
assert history["mode"] == "LOCAL_SYNTHETIC_PILOT"
assert history["independent_institutions"] is False and history["proof_verified"] is False
assert history["required_votes"] == 3
assert json.loads((Path.cwd() / ".runtime/validation.json").read_text())["passed"]
print("Protected synthetic read boundaries verified; committed receipt remains append-only after exact replay and quorum recovery. No tenant JWT or independent proof claimed.")
