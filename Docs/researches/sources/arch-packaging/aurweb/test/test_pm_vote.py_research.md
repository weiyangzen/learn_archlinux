# Research: sources/arch-packaging/aurweb/test/test_pm_vote.py

## Purpose
Unit tests for PM vote model wiring between `Vote`, `VoteInfo`, and `User`.

## Important symbols/config
- Fixtures: `user` (PM account type), `voteinfo`.
- Tests: vote creation relationship checks and null-constraint checks.
- Exceptions: `IntegrityError` expected for missing required foreign keys.

## Dependencies
- `aurweb.db` create/query lifecycle.
- Models: `Vote`, `VoteInfo`, `User`, `PACKAGE_MAINTAINER_ID`.

## Integration role
Protects schema-level integrity and ORM relationship expectations for governance vote records.

## Risks and gaps
- Focuses on creation constraints only; does not test update/delete cascades.
- Time window semantics are not explored here (covered elsewhere in voteinfo tests).

## Study notes
- Use with `test_voteinfo.py` for full voting-domain coverage context.
