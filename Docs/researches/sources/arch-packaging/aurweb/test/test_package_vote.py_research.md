# Research: sources/arch-packaging/aurweb/test/test_package_vote.py

## Purpose
Tests PackageVote row creation with timestamp and required user/pkgbase references.

## Important Symbols/Config
- `PackageVote model`
- `aurweb.time.now timestamp usage`
- `null constraint checks`

## Dependencies
- Test functions: 4
- Fixtures: setup, user, pkgbase
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.time, aurweb.models.account_type.USER_ID, aurweb.models.package_base.PackageBase, aurweb.models.package_vote.PackageVote, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 63 lines; confidence anchor is the named tests in this module.

## Risks
- Does not cover duplicate voting prevention logic at route/service layer.

## Study Notes
- Basic persistence guarantees for vote records.
- Primary tests: test_package_vote_creation, test_package_vote_null_user_raises, test_package_vote_null_pkgbase_raises, test_package_vote_null_votets_raises
