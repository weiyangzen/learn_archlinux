# Research: sources/arch-packaging/aurweb/aurweb/models/package_group.py

- Purpose: Associates packages with named groups.
- Important symbols/config: Composite PK (`PackageID`, `GroupID`); relationships to `Package` and `Group` with delete cascades; constructor validates both keys.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `Group`, `Package`.
- Integration role: Enables group-based package categorization and browsing.
- Risks: Duplicate association prevention depends on composite PK enforcement in DB.
- Study notes: Error messages mention "Primary key ... cannot be null" to reflect composite key semantics.
