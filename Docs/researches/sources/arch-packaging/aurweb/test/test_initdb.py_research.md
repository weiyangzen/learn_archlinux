# Research: sources/arch-packaging/aurweb/test/test_initdb.py

## Purpose
Smoke-tests initdb.run by ensuring bootstrap account types exist in a clean test database.

## Important Symbols/Config
- `aurweb.initdb.run`
- `AccountType query checks`

## Dependencies
- Test functions: 1
- Fixtures: setup
- Key imports: pytest, aurweb.config, aurweb.db, aurweb.initdb, aurweb.models.account_type.AccountType

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 29 lines; confidence anchor is the named tests in this module.

## Risks
- Single-path smoke coverage; does not assert idempotency details or migration ordering.

## Study Notes
- Minimal but high-value regression check for DB bootstrap script.
- Primary tests: test_run
