# Research: sources/arch-packaging/aurweb/test/test_package_source.py

## Purpose
Validates PackageSource model persistence and required Package foreign key.

## Important Symbols/Config
- `PackageSource model`
- `IntegrityError null package path`

## Dependencies
- Test functions: 2
- Fixtures: setup, user, package
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.account_type.USER_ID, aurweb.models.package.Package, aurweb.models.package_base.PackageBase, aurweb.models.package_source.PackageSource, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 53 lines; confidence anchor is the named tests in this module.

## Risks
- No coverage for source URI parsing/rendering (covered in util tests).

## Study Notes
- Model-level contract check for per-package source entries.
- Primary tests: test_package_source, test_package_source_null_package_raises
