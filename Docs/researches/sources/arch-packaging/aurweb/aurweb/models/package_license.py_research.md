# Research: sources/arch-packaging/aurweb/aurweb/models/package_license.py

- Purpose: Join table model connecting packages to licenses.
- Important symbols/config: Composite PK (`PackageID`, `LicenseID`); relationships to `Package` and `License` with cascade; constructor validates both FKs.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `License`, `Package`.
- Integration role: Materializes package license metadata used in display/filtering.
- Risks: Relationship-level cascade on both sides is convenient but can hide accidental bulk deletions if parent deletions are mis-scoped.
- Study notes: Straightforward many-to-many association model.
