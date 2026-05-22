# Research: sources/arch-packaging/aurweb/aurweb/models/dependency_type.py

- Purpose: Encodes dependency type taxonomy and ORM record model.
- Important symbols/config: String constants (`depends`, `makedepends`, `checkdepends`, `optdepends`), fixed IDs 1..4, `DependencyType` model on `schema.DependencyTypes`.
- Dependencies: `aurweb.schema`, `Base`.
- Integration role: Referenced by `PackageDependency.DepTypeID` relation to distinguish dependency semantics.
- Risks: Constant-ID mapping assumes immutable seed data ordering.
- Study notes: Constructor only sets `Name`; validation is expected from DB or higher layers.
