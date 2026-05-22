# Research: sources/arch-packaging/aurweb/aurweb/models/session.py

- Purpose: Manages one-to-one user session persistence and SID generation helper.
- Important symbols/config: `Session` on `schema.Sessions` keyed by `UsersID`; relationship `User` (`uselist=False`, cascade delete); constructor validates referenced user exists via DB query; `generate_unique_sid()` delegates to `db.make_random_value(..., 32)`.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.db`, `aurweb.schema`, `Base`, `User`.
- Integration role: Used by `User.login`/`logout` for durable session lifecycle.
- Risks: Constructor performs live DB existence query, which can increase overhead during bulk operations.
- Study notes: Validation covers both null and invalid foreign key values, not just nullity.
