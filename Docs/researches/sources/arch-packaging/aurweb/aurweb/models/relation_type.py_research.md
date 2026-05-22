# Research: sources/arch-packaging/aurweb/aurweb/models/relation_type.py

- Purpose: Declares relation type constants and ORM record model.
- Important symbols/config: Names (`conflicts`, `provides`, `replaces`) and IDs 1..3; `RelationType` model on `schema.RelationTypes`.
- Dependencies: `aurweb.schema`, `Base`.
- Integration role: Referenced by `PackageRelation.RelTypeID` to encode relation semantics.
- Risks: Hard-coded IDs require strict alignment with DB seed contents.
- Study notes: Minimal constructor only sets `Name`.
