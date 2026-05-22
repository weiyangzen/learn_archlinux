# Research: sources/arch-packaging/aurweb/aurweb/models/package_comaintainer.py

- Purpose: Join model assigning co-maintainers to package bases with priority ordering.
- Important symbols/config: Composite PK (`UsersID`, `PackageBaseID`); relationships `User` and `PackageBase` with cascading backrefs; constructor validates `UsersID`, `PackageBaseID`, `Priority`.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `PackageBase`, `User`.
- Integration role: Drives collaborator lists and maintainer-related operations (e.g., comment notification targets).
- Risks: `if not self.Priority` rejects `0`; acceptable only if schema guarantees priorities start at 1.
- Study notes: Includes delete cascades on both sides, so association rows are automatically removed with parent deletions.
