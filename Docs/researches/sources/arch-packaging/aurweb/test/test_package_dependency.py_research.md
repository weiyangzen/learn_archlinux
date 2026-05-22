# Research: sources/arch-packaging/aurweb/test/test_package_dependency.py

## Purpose
Validates PackageDependency rows including dependency type and optional official provider linkage.

## Important Symbols/Config
- `PackageDependency with DEPENDS_ID`
- `OfficialProvider integration`
- `null constraint checks`

## Dependencies
- Test functions: 4
- Fixtures: setup, user, package
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.account_type.USER_ID, aurweb.models.dependency_type.DEPENDS_ID, aurweb.models.official_provider.OfficialProvider, aurweb.models.package.Package, aurweb.models.package_base.PackageBase, aurweb.models.package_dependency.PackageDependency, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 113 lines; confidence anchor is the named tests in this module.

## Risks
- Complex relation parsing/normalization is covered elsewhere, not in this model test.

## Study Notes
- Confirms ORM relationship fields persist and round-trip.
- Primary tests: test_package_dependencies, test_package_dependencies_null_package_raises, test_package_dependencies_null_dependency_type_raises, test_package_dependencies_null_depname_raises
