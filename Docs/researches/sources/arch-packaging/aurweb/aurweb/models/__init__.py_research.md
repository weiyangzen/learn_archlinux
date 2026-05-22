# Research: sources/arch-packaging/aurweb/aurweb/models/__init__.py

- Purpose: Aggregates and re-exports all SQLAlchemy ORM model classes in `aurweb.models` for centralized import side effects and convenience.
- Important symbols/config: Module-level import list for every model (`AcceptedTerm`, `User`, `PackageBase`, `VoteInfo`, etc.); `# noqa: F401` suppresses unused import linting.
- Dependencies: All sibling model modules.
- Integration role: Ensures model metadata is fully loaded when `aurweb.models` is imported, which is important for relationship resolution and migrations/runtime ORM usage.
- Risks: Import-order coupling and circular import sensitivity; adding/removing model files requires synchronized updates here.
- Study notes: This file is a registry-style barrel module, not domain logic.
