# Research: sources/arch-packaging/aurweb/test/test_package_comaintainer.py

## Purpose
Validates PackageComaintainer association model, including required user/pkgbase/priority fields.

## Important Symbols/Config
- `PackageComaintainer(UserID, PackageBaseID, Priority)`
- `IntegrityError on null foreign keys/priority`

## Dependencies
- Test functions: 4
- Fixtures: setup, user, pkgbase
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.account_type.USER_ID, aurweb.models.package_base.PackageBase, aurweb.models.package_comaintainer.PackageComaintainer, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 63 lines; confidence anchor is the named tests in this module.

## Risks
- Ordering behavior for multiple comaintainers is not deeply tested.

## Study Notes
- Ensures association row can be created from baseline fixtures.
- Primary tests: test_package_comaintainer_creation, test_package_comaintainer_null_user_raises, test_package_comaintainer_null_pkgbase_raises, test_package_comaintainer_null_priority_raises
