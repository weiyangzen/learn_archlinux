# Research: sources/arch-packaging/aurweb/aurweb/models/package_dependency.py

- Purpose: Join model for package dependency declarations.
- Important symbols/config: Composite PK (`PackageID`, `DepTypeID`, `DepName`); relationship to `Package`; relationship to `DependencyType` with `lazy="joined"`; constructor enforces package, dep type, and `DepName`.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `DependencyType`, `Package`.
- Integration role: Persists parsed dependency lines for package metadata and dependency resolution queries.
- Risks: `DepName` carries version operators inline in many ecosystems; if parsing/normalization is external, query semantics can drift.
- Study notes: Joined loading on dependency type is an optimization for frequent type lookups.
