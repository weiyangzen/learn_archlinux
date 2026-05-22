# Research: sources/arch-packaging/aurweb/aurweb/models/package_relation.py

- Purpose: Persists package relations like conflicts/provides/replaces.
- Important symbols/config: Composite PK (`PackageID`, `RelTypeID`, `RelName`); relationships to `Package` and `RelationType`; constructor validates both FKs plus `RelName`.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `Package`, `RelationType`.
- Integration role: Key metadata table for solver-like behavior and package compatibility information.
- Risks: Relation semantics depend on consistent `RelName` formatting; model does not parse/version-split relation strings.
- Study notes: Mirrors structure of dependency model with relation-type taxonomy.
