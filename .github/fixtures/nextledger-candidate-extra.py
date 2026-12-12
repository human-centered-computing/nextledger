"""Extra checks on the exact product's ephemeral synthetic lab after upstream acceptance."""
import hashlib
import importlib.util
import ipaddress
import subprocess
import urllib.request
import json
from pathlib import Path
from urllib.error import HTTPError

SPEC = importlib.util.spec_from_file_location("upstream_smoke", Path.cwd() / "smoke.py")
smoke = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(smoke)

# A Linux host can reach containers on an internal Docker bridge directly.
# Never allow published ports, external URLs, HTTP proxies or redirects.
compose = json.loads(Path("compose.verified.json").read_text())
network = compose["networks"]["default"]["name"]
assert compose["networks"]["default"]["internal"] is True
assert all(not s.get("ports") for s in compose["services"].values())


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


def node_host(node):
    if node not in (0, 1, 2, 3):
        raise ValueError("outside synthetic test fixture")
    container = subprocess.check_output(
        smoke.COMPOSE + ["ps", "-q", f"node{node}"], text=True
    ).strip()
    if not container:
        raise RuntimeError("fixture container isn't running")
    nodes = json.loads(subprocess.check_output(
        ["docker", "inspect", "-f", "{{json .NetworkSettings.Networks}}", container],
        text=True,
    ))
    if set(nodes) != {network}:
        raise RuntimeError("unexpected fixture network")
    ip = ipaddress.IPv4Address(nodes[network]["IPAddress"])
    private = [ipaddress.IPv4Network(x) for x in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")]
    if not any(ip in block for block in private):
        raise RuntimeError("unexpected fixture bridge address")
    return str(ip)


def http(node, path, body=None, auth=True):
    headers = {}
    if auth:
        headers["Authorization"] = "Bearer " + (
            Path.cwd() / f".runtime/nodes/node{node}/config/api.token").read_text().strip()
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(f"http://{node_host(node)}:8080" + path, data=body, headers=headers)
    with opener.open(req, timeout=6) as response:
        return json.load(response)


def rpc(node, method, params=None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode()
    req = urllib.request.Request(f"http://{node_host(node)}:26657", data=body,
                                 headers={"Content-Type": "application/json"})
    with opener.open(req, timeout=6) as response:
        value = json.load(response)
    if value.get("error"):
        raise RuntimeError("synthetic RPC unavailable")
    return value["result"]


smoke.http, smoke.rpc = http, rpc
try:
    report = smoke.test()
    (Path.cwd() / ".runtime/validation.json").write_text(json.dumps(report) + "\n")
finally:
    smoke.toggle("start", range(4))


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
