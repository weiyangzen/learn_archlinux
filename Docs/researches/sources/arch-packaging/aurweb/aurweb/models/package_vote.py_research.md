# Research: sources/arch-packaging/aurweb/aurweb/models/package_vote.py

- Purpose: Join model recording user votes on package bases.
- Important symbols/config: Composite PK (`UsersID`, `PackageBaseID`); relationships to `User` and `PackageBase` with cascade; constructor validates both FKs and requires `VoteTS`.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `PackageBase`, `User`.
- Integration role: Supplies vote membership data used in popularity/ranking and `User.voted_for` checks.
- Risks: `if not self.VoteTS` treats zero-like values as invalid; acceptable if timestamps are always positive UNIX values.
- Study notes: Per-base voting data complements older governance vote tables (`Vote`/`VoteInfo`).
