# Research: sources/arch-packaging/aurweb/aurweb/models/package_keyword.py

- Purpose: Stores freeform keywords attached to package bases.
- Important symbols/config: Composite PK (`PackageBaseID`, `Keyword`); relationship to `PackageBase` with cascade; constructor enforces package base reference.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `PackageBase`.
- Integration role: Supports package discovery/search via keyword metadata.
- Risks: No in-model validation of keyword normalization/casing/length.
- Study notes: PK including keyword naturally de-duplicates repeated tags per package base.
