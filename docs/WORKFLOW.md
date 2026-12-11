# NextLedger · Signed submission to ledger receipt

[English](WORKFLOW.md) · [Türkçe](WORKFLOW.tr.md) · [Module page](../README.md)

**Single-host synthetic pilot · not independently verified.** This documentation change is not evidence of a new runtime test or deployment.

![Workflow and stop condition](../assets/workflow.en.svg)

## Algorithm

1. **Prepare an eligible source commitment.** The authorized source owns the original record and signs its canonical submission. Source bytes, nonces and private keys remain off-chain; the ledger does not sign for the source.
2. **Store the submission durably.** A scoped node API accepts it and writes it to the queue before `PENDING`. An exact retry finds the same submission; a conflicting payload must not replace it.
3. **Reconcile the committed state.** Only observed committed ABCI state advances the record to `COMMITTED`. Consensus unavailable stays `PENDING`; rejected data does not become a receipt.
4. **Show receipt and status boundaries.** The shared `/nextledger/` portal is read-only. Evidence submission and receipt lookup remain on scoped node endpoints.
5. **Separate integrity from independent proof.** The pilot reports `proof_verified: false`. Cross-node equality or a receipt is not verified inclusion, source truth, authorship or human benefit. Four containers on one host are not independent institutions.

## Stop condition

**Consensus or independent proof absent.** Do not claim verification.

## Proposed acceptance checks

- An exact synthetic retry reuses the same submission.
- A pending record remains pending while consensus is unavailable.
- Portal reads do not grant write access or independently verified proof.

## Sources and scope

- Reviewed `main` commit: `803bd47be30972b0686ed64740bcf7d64cb41116`.
- [Local pilot analysis](LOCAL-PILOT-ANALYSIS.md)
- [CometBFT roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)
