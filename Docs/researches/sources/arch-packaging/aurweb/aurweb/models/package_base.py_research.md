# Research: sources/arch-packaging/aurweb/aurweb/models/package_base.py

- Purpose: Defines package base metadata and popularity helpers.
- Important symbols/config: `PackageBase` on `schema.PackageBases`; user relationships (`Flagger`, `Submitter`, `Maintainer`, `Packager`); default timestamps `SubmittedTS`/`ModifiedTS` via `time.utcnow`; default empty `FlaggerComment`; float-casting hook for `Popularity`; functions `popularity_decay` and `popularity` (`0.98 ** days`).
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `aurweb.time`, `Base`, `User`.
- Integration role: Anchor aggregate for packages and many related tables (comments, votes, notifications, requests, keywords).
- Risks: Overridden `__getattribute__` can obscure raw types and affects every attribute access path; decay logic assumes `PopularityUpdated` always set.
- Study notes: Popularity is derived dynamically rather than persisted at query time.
