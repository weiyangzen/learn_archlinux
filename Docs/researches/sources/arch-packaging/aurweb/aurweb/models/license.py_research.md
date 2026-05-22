# Research: sources/arch-packaging/aurweb/aurweb/models/license.py

- Purpose: Represents software license records.
- Important symbols/config: `License` on `schema.Licenses` (PK `ID`); constructor rejects empty `Name`.
- Dependencies: `IntegrityError`, `aurweb.schema`, `Base`.
- Integration role: Attached to packages through `PackageLicense` join model.
- Risks: Model-level check uses truthiness; whitespace-only names can pass unless DB constraints block them.
- Study notes: Simple reference data model used across package metadata.
