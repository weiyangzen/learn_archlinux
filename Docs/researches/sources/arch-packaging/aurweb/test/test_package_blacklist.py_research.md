# Research: sources/arch-packaging/aurweb/test/test_package_blacklist.py

## Purpose
Tests PackageBlacklist model insertion and required PackageName behavior.

## Important Symbols/Config
- `PackageBlacklist model`
- `IntegrityError null name path`

## Dependencies
- Test functions: 2
- Fixtures: setup
- Key imports: pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.package_blacklist.PackageBlacklist

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 23 lines; confidence anchor is the named tests in this module.

## Risks
- No coverage for match semantics (exact vs pattern) used by runtime blacklist logic.

## Study Notes
- Minimal database contract guard.
- Primary tests: test_package_blacklist_creation, test_package_blacklist_null_name_raises_exception
