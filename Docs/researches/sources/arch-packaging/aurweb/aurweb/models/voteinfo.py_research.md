# Research: sources/arch-packaging/aurweb/aurweb/models/voteinfo.py

- Purpose: Represents governance vote metadata, quorum, and aggregate counts.
- Important symbols/config: `VoteInfo` on `schema.VoteInfo`; relationship `Submitter`; constructor defaults `Quorum/Yes/No/Abstain` to `0`, validates agenda/user/submitted/end/submitter; custom `__setattr__` stringifies `Quorum`; custom `__getattribute__` casts `Quorum` to float; helpers `is_running()` and `total_votes()`.
- Dependencies: `typing`, `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `aurweb.time`, `Base`, `User`.
- Integration role: Parent entity for `Vote` records and vote lifecycle/status display.
- Risks: Type coercion hooks can hide underlying storage type and complicate debugging; validation references both `User` and `Submitter` semantics that must match schema expectations.
- Study notes: Quorum stored as string but exposed as float, matching historical schema quirks.
