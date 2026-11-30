# NextLedger four-validator synthetic lab

[Roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md) · [NextLedger-Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)

Stock CometBFT v0.40.0 from the exact shared Core commit, built locally. Four neutral validators, one vote each, separate persistent directories, one genesis and private Docker network. Host RPC is loopback only. The upstream **persistent_kvstore** is a disposable demonstration application; it permits sample validator-update transactions and is not authorization-safe or an evidence API. Never expose RPC externally or submit real data. A single machine simulates four nodes, not four independent institutions.

Prerequisites: Linux host, Docker Engine/Compose v2, Python 3, outbound build access. Use a new directory with no .runtime state. From this directory:
```sh
bash lab.sh init
bash lab.sh up
bash lab.sh test
bash lab.sh status
bash lab.sh stop
```
Init generates all ephemeral test keys locally and checks genesis/equal weights. It refuses to replace existing state. No credentials or generated state are committed. Stop preserves data. Do not duplicate an active validator's keys or discard signing state. To repeat a clean experiment, use a separate clone and archive the prior lab safely; no automatic deletion provided.

| Test slot | Local RPC | Possible institution (not confirmed) |
|---|---|---|
| node0 | 127.0.0.1:27657 | Harran University |
| node1 | 127.0.0.1:27658 | Hacettepe University |
| node2 | 127.0.0.1:27659 | Şanlıurfa Metropolitan Municipality |
| node3 | 127.0.0.1:27660 | Almanya Üniversitesi (provisional) |

Smoke checks: identical committed block/app hash, sample transaction indexed at all nodes, every single outage (three of four keep committing), every pair outage (two of four cannot finalize), recovery and convergence. The checks intentionally do not claim NextLedger durable pending API, authorization, independent proof verification or production readiness. Proposer rotation, signed vote inspection, true network partitions and application-level fault tests are separate acceptance work. No automatic threshold reduction. Upstream mempool may lose submissions on crash; the custom durable outbox remains P3.

**Pilot status:** configuration and smoke harness prepared, execution/CI results must be recorded before claiming the network works. Real institutions need separate consent and private NextConfig settings. No live endpoints or keys are included.
