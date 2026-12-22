"""End-to-end synthetic admission of a non-voting full peer, using real CometBFT.

Uses a fresh Docker project, fresh synthetic identities, and no published ports.
Never joins the user's existing chain or sends records to GitHub.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VOTERS = ("node0", "node1", "node2", "node3")


def wait(label, predicate, timeout=100):
    until = time.monotonic() + timeout
    last_error = None
    while time.monotonic() < until:
        try:
            result = predicate()
            if result:
                print("PASS:", label, flush=True)
                return result
        except (subprocess.CalledProcessError, ValueError, KeyError) as exc:
            last_error = type(exc).__name__
        time.sleep(1)
    raise AssertionError(f"{label} did not pass ({last_error})")


def configure_observer(runtime):
    source = runtime / "nodes/node0/config"
    raw = (source / "genesis.json").read_bytes()
    genesis = json.loads(raw)
    assert re.fullmatch(r"nextledger-local-[a-f0-9]{12}", genesis["chain_id"])
    assert len(genesis["validators"]) == 4
    assert len({v["address"] for v in genesis["validators"]}) == 4
    assert {int(v["power"]) for v in genesis["validators"]} == {1}
    observer = runtime / "observer/config"
    # Only public genesis and peer addresses cross the bootstrap boundary.
    # The locally generated observer identity is not in the validator set.
    (observer / "genesis.json").write_bytes(raw)
    assert hashlib.sha256((observer / "genesis.json").read_bytes()).digest() == hashlib.sha256(raw).digest()
    peers = set()
    for candidate in VOTERS:
        text = (runtime / f"nodes/{candidate}/config/config.toml").read_text()
        match = re.search(r'^persistent_peers\s*=\s*"([^"]*)"', text, re.M)
        assert match
        peers.update(match[1].split(","))
    assert len(peers) == 4
    assert all(re.fullmatch(r"[a-f0-9]{40}@node[0-3]:26656", peer) for peer in peers)
    cfg = observer / "config.toml"
    text, replaced = re.subn(r'^persistent_peers\s*=.*$', 'persistent_peers = "' + ",".join(sorted(peers)) + '"',
                            cfg.read_text(), flags=re.M)
    assert replaced == 1
    cfg.write_text(text.replace("addr_book_strict = true", "addr_book_strict = false"))
    assert not (observer / "api.token").exists()
    return genesis


def main():
    if not __debug__:
        raise SystemExit("Run without Python optimization so the isolation checks stay enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="build the current checkout rather than reuse the synthetic image")
    parser.add_argument("--image", default="hcc/nextledger:observer-test")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="nextledger-observer-") as directory:
        runtime = Path(directory)
        sandbox = {**os.environ, "LOCAL_UID": str(os.getuid()), "LOCAL_GID": str(os.getgid()),
                   "LEDGER_LAB_RUNTIME": directory, "LEDGER_LAB_IMAGE": args.image}
        cmd = ["docker", "compose", "--project-directory", str(HERE), "-p", runtime.name.lower().replace("_", "-"),
               "-f", str(HERE / "compose.yaml"), "-f", str(HERE / "compose.observer-test.yaml")]

        def compose(*opts, capture=False, input_text=None):
            return subprocess.run(cmd + list(opts), env=sandbox, check=True,
                                  capture_output=capture, text=True, input=input_text).stdout

        def rpc(node, path):
            result = compose("exec", "-T", node, "curl", "-fsS", f"http://127.0.0.1:26657/{path}", capture=True)
            return json.loads(result)["result"]

        def api(path, body=None):
            args = ("--data-binary", "@-") if body is not None else ()
            raw = compose("exec", "-T", "node0", "bash", "-ec",
                          'exec curl -fsS -H "Authorization: Bearer $(cat /node/config/api.token)" '
                          '-H "Content-Type: application/json" "$@"', "nextledger-test",
                          "http://127.0.0.1:8080" + path, *args, capture=True, input_text=body)
            return json.loads(raw)

        def submit_fixture(name):
            raw = (runtime / f"client/{name}.json").read_text()
            item = api("/api/v1/submissions", raw)
            def finalized():
                result = api("/api/v1/submissions/" + item["id"])
                if result["status"] == "REJECTED":
                    raise AssertionError("synthetic ledger fixture rejected")
                return result["receipt"] if result["status"] == "COMMITTED" else False
            return raw, wait(f"synthetic {name} is finalized by the existing network", finalized)

        def height(node):
            return int(rpc(node, "status")["sync_info"]["latest_block_height"])

        def common_at(target):
            if min(height(n) for n in (VOTERS[0], "observer")) < target:
                return False
            left, right = [rpc(n, f"block?height={target}") for n in (VOTERS[0], "observer")]
            return (left["block_id"]["hash"] == right["block_id"]["hash"] and
                    left["block"]["header"]["app_hash"] == right["block"]["header"]["app_hash"])

        try:
            model = json.loads(compose("config", "--format", "json", capture=True))["services"]
            assert not any(service.get("ports") for service in model.values())
            print("PASS: the synthetic profile publishes no host ports", flush=True)
            if args.build:
                compose("build", "init")
            compose("run", "--rm", "--no-deps", "init")
            compose("up", "-d", "--no-build", *VOTERS)
            wait("four original nodes reach height 5 before the observer joins",
                            lambda: min(height(n) for n in VOTERS) >= 5)
            compose("run", "--rm", "--no-deps", "--entrypoint", "nextledger-lab", "init", "fixtures", "/lab")
            submit_fixture("register")
            raw, receipt = submit_fixture("record-0")
            evidence_height = int(receipt["height"])
            home = runtime / "observer"
            home.mkdir(mode=0o700)
            compose("run", "--rm", "--no-deps", "--entrypoint", "cometbft", "observer", "init", "--home", "/node")
            genesis = configure_observer(runtime)
            compose("up", "-d", "--no-build", "observer")
            wait("late observer synchronizes the same finalized block and application state", lambda: common_at(5))
            wait("late observer holds the exact synthetic transaction and the resulting shared app state",
                 lambda: common_at(evidence_height + 1) and
                 base64.b64encode(raw.encode()).decode() in rpc("observer", f"block?height={evidence_height}")["block"]["data"]["txs"])
            st = rpc("observer", "status")
            assert st["node_info"]["network"] == genesis["chain_id"]
            assert int(st["validator_info"]["voting_power"]) == 0
            assert st["validator_info"]["address"] not in {v["address"] for v in genesis["validators"]}
            print("PASS: observer identity has zero votes and is outside the consensus membership", flush=True)
            compose("stop", "observer")
            before = height("node0")
            wait("validators continue with the observer offline", lambda: height("node0") >= before + 3)
            compose("start", "observer")
            wait("the same observer identity resumes and synchronizes after restart", lambda: common_at(before + 3))
            assert rpc("observer", "status")["node_info"]["id"] == st["node_info"]["id"]
            compose("stop", "node3")
            before = height("node0")
            wait("three validators continue and observer matches the finalized block", lambda: common_at(before + 2))
            compose("stop", "node2")
            time.sleep(4)  # allow any already-committed last block to reach peers
            h = height("node0")
            time.sleep(7)
            assert height("node0") == h and height("node1") <= h and height("observer") <= h
            print("PASS: two validators plus the observer cannot finalize a new block", flush=True)
            compose("start", "node2", "node3")
            wait("restored quorum finalizes new blocks and the observer follows", lambda: common_at(h + 2))
        except BaseException:
            compose("ps", "-a")
            raise
        finally:
            compose("down", "--timeout", "10")


if __name__ == "__main__":
    main()
