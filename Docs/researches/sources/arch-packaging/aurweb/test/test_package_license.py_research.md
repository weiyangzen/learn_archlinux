# Research: sources/arch-packaging/aurweb/test/test_package_license.py

## Purpose
Tests PackageLicense join model integrity between Package and License entities.

## Important Symbols/Config
- `PackageLicense model`
- `IntegrityError null package/license paths`

## Dependencies
- Test functions: 3
- Fixtures: setup, user, license, package
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.account_type.USER_ID, aurweb.models.license.License, aurweb.models.package.Package, aurweb.models.package_base.PackageBase, aurweb.models.package_license.PackageLicense, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 64 lines; confidence anchor is the named tests in this module.

## Risks
- No tests for duplicate license entries per package.

## Study Notes
- Confirms many-to-many linkage persistence.
- Primary tests: test_package_license, test_package_license_null_package_raises, test_package_license_null_license_raises
