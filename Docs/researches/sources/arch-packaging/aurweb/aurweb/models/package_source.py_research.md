# Research: sources/arch-packaging/aurweb/aurweb/models/package_source.py

- Purpose: Stores source entries associated with packages.
- Important symbols/config: Composite PK (`PackageID`, `Source`); relationship to `Package`; constructor enforces package FK and defaults empty `Source` to `"/dev/null"`.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `Package`.
- Integration role: Persistence for source URL/file lines shown in package metadata.
- Risks: Silent fallback to `"/dev/null"` can mask bad input and pollute data if upstream validation misses empty sources.
- Study notes: Unlike many models, missing `Source` is auto-filled instead of hard-rejected.
