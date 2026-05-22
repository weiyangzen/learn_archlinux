# Research: sources/arch-packaging/aurweb/aurweb/models/package.py

- Purpose: Defines individual package rows belonging to a package base.
- Important symbols/config: `Package` on `schema.Packages`; relationship `PackageBase` with backref `packages` (`lazy="dynamic"`, cascade delete); `is_official = False`; constructor enforces `PackageBaseID` and `Name`.
- Dependencies: `IntegrityError`, SQLAlchemy `relationship/backref`, `aurweb.schema`, `Base`, `PackageBase`.
- Integration role: Central package entity connected to dependencies, relations, groups, sources, licenses.
- Risks: Truthiness-based validation for FK can mis-handle sentinel values if IDs are ever non-positive; relationship loading strategy may cause extra queries.
- Study notes: Distinguishes AUR packages from official providers via `is_official` contract.
