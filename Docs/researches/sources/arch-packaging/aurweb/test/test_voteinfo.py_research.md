# Research: sources/arch-packaging/aurweb/test/test_voteinfo.py

## Purpose
Model tests for vote proposal metadata (`VoteInfo`) including default counters, running-state logic, total vote calculation, and integrity constraints.

## Important symbols/config
- Creation checks for agenda/user/submitted/end/quorum/submitter wiring.
- Methods tested: `is_running()`, `total_votes()`.
- Null constraint tests for multiple required fields, with explicit rollback calls after expected failures.
- Default behavior: omitted quorum resolves to `0`.

## Dependencies
- DB helpers: `create`, `rollback`, transaction context.
- Models: `VoteInfo`, `User` with PM account type.

## Integration role
Defines governance proposal data invariants and helper semantics used by voting workflows.

## Risks and gaps
- Only simple running-time boundary checks (past/future) covered.
- No direct interaction with `Vote` rows here (covered in `test_pm_vote.py`).

## Study notes
- Combine with reminder/vote tests for full PM voting domain behavior.
