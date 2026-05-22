# Research: sources/arch-packaging/aurweb/test/test_package_keyword.py

## Purpose
Validates PackageKeyword persistence and mandatory PackageBase binding.

## Important Symbols/Config
- `PackageKeyword model`
- `IntegrityError when PackageBase is missing`

## Dependencies
- Test functions: 2
- Fixtures: setup, user, pkgbase
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.account_type.USER_ID, aurweb.models.package_base.PackageBase, aurweb.models.package_keyword.PackageKeyword, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 49 lines; confidence anchor is the named tests in this module.

## Risks
- Does not test keyword normalization or search tokenization effects.

## Study Notes
- Small targeted ORM constraint coverage.
- Primary tests: test_package_keyword, test_package_keyword_null_pkgbase_raises_exception
