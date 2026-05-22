# Research: sources/arch-packaging/aurweb/aurweb/models/package_notification.py

- Purpose: Tracks user subscription/notification links to package bases.
- Important symbols/config: Composite PK (`UserID`, `PackageBaseID`); relationships `User` and `PackageBase` with cascade; constructor validates both foreign keys.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `PackageBase`, `User`.
- Integration role: Backing store for watch/notify behavior used by `User.notified` and event dispatch.
- Risks: Per-user/per-package subscription load can become high-volume; query patterns should stay index-friendly.
- Study notes: Uses `UserID` (not `UsersID`) naming, unlike some older tables.
