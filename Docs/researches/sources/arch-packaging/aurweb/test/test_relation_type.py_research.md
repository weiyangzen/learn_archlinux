# Research: sources/arch-packaging/aurweb/test/test_relation_type.py

## Purpose
Model-level tests for package relation types and seeded default records.

## Important symbols/config
- Tests custom creation (`Name="test-relation"`) and preseeded rows (`conflicts`, `provides`, `replaces`).
- Uses `RelationType` model and DB fixture only.

## Dependencies
- `aurweb.db` and `RelationType` ORM model.

## Integration role
Protects database seeds and lookup assumptions used by dependency/relation logic.

## Risks and gaps
- Does not validate IDs/constants, only name-based existence.
- Minimal coverage of model methods.

## Study notes
- If migration/seed logic changes, update this test and any constants consumers together.
