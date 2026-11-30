# Synthetic Pilot & Acceptance

**Status:** Proposed test plan; no tests or network have run. No real data, institution connection, node appointment, key issuance or production deployment authorized by this repository foundation.

## Pilot Sequence

1. NextRoadmap records source types, data classification, independent owners, threat model, safeguards, alternative no-chain baseline, costs and user benefit. NextArchitecture reviews the protocol and pins components; NextOpenSource verifies exact version, license and dependencies.
2. Test deterministic canonicalization, commitments and signatures using synthetic records and ephemeral test keys. Build a standalone evidence prototype only after authorized implementation scope. Compare local append-only signed log with a Fabric sandbox; no real accounts or traces.
3. If authorized, run a permissioned synthetic network under distinct test administrative domains; explicitly document endorsement and ordering assumptions. Compare latency, availability, operational overhead, recovery and independent verification.
4. NextSecurity tests independently; NextAudit verifies exact artifact and evidence revision; NextApproval records human decision; adoption/production requires a separate decision, review of retention and privacy, operational safeguards, rollback/recovery and authorized independent nodes.

## Required Cases

| Case | Expected outcome |
|---|---|
| Same revision and nonce | Repeatable commitment; valid proof accepted |
| Change one byte or metadata under signed envelope | Verification fails |
| Drop, reorder, truncate or fork history | Independent checkpoint reconciliation flags inconsistency; omission beyond evidence policy remains explicit |
| Replay same event or conflicting replay | Idempotent original receipt; conflict rejected |
| Failed commit, outage or retry | Pending/invalid distinct from valid; no duplicate or false success |
| Old revision corrected | Linked new revision and provenance preserved; prior evidence not rewritten |
| Unauthorized tenant, signing key or module | Rejected; no cross-tenant leakage |
| Key rotation/revocation | Verification checks time/policy; old historical proofs remain appropriately verifiable or explicitly uncertain |
| Sensitive content, low-entropy hash guessing, vote linkability | Rejected by classification contract; no raw personal information or voter linkage |
| Single administrator compromise, replica outage and restore | Explicit limitations; verify separately managed checkpoints, quorum assumptions, restoration and reconciliation |
| Lawful off-chain deletion | Data removed according to approved policy; retained minimal evidence does not recover private content; unverifiable status disclosed |

Measure false acceptance of tampered fixtures (target zero in defined suite, not a proof of universal security), false rejection, missing event detection, manual verification time, latency and resource cost. Predeclare baseline, sample, target and acceptance before the pilot; independently document errors, limitations and affected people. No deployment based solely on passing synthetic tests.
