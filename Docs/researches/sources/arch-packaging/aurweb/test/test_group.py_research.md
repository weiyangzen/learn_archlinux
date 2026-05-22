# Research: sources/arch-packaging/aurweb/test/test_group.py

## Purpose
Checks ORM constraints for Group model creation and non-null name enforcement.

## Important Symbols/Config
- `Group model`
- `db.create in transaction`
- `IntegrityError on missing Name`

## Dependencies
- Test functions: 2
- Fixtures: setup
- Key imports: pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.group.Group

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 23 lines; confidence anchor is the named tests in this module.

## Risks
- Only nullability is checked; no uniqueness/collation behavior coverage.

## Study Notes
- Uses autouse db_test fixture to isolate DB state.
- Primary tests: test_group_creation, test_group_null_name_raises_exception
