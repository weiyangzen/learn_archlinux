# Research: sources/arch-packaging/aurweb/aurweb/models/vote.py

- Purpose: Stores individual user ballots for governance votes.
- Important symbols/config: `Vote` on `schema.Votes` with composite PK (`VoteID`, `UserID`); relationships to `VoteInfo` and `User`; constructor validates both foreign keys.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `User`, `VoteInfo`.
- Integration role: Child records for a vote event (`VoteInfo`) and participant tracking.
- Risks: No explicit validation for vote value/content here; depends on schema/app logic elsewhere.
- Study notes: Structure parallels other associative models but targets governance features, not package metadata.
