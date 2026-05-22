# Research: sources/arch-packaging/aurweb/test/test_package_request.py

## Purpose
Tests PackageRequest lifecycle fields, null constraints, status display text, and mailing-list message id/url derivation.

## Important Symbols/Config
- `PackageRequest status constants (PENDING/ACCEPTED/REJECTED/CLOSED)`
- `ml_message_id and ml_message_url properties`
- `config-aware URL generation`

## Dependencies
- Test functions: 11
- Fixtures: setup, user, pkgbase
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.config, aurweb.db, aurweb.time, aurweb.models.account_type.USER_ID, aurweb.models.package_base.PackageBase, aurweb.models.package_request.ACCEPTED, aurweb.models.package_request.ACCEPTED_ID, aurweb.models.package_request.CLOSED, aurweb.models.package_request.CLOSED_ID

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 233 lines; confidence anchor is the named tests in this module.

## Risks
- Message URL/id logic depends on config defaults; environment mismatch can alter expected output.
- Workflow transitions beyond closed path are only lightly covered.

## Study Notes
- Includes explicit status display mapping assertions and closure comment rules.
- Primary tests: test_package_request_creation, test_package_request_closed, test_package_request_null_request_type_raises, test_package_request_null_user_raises, test_package_request_null_package_base_raises, test_package_request_null_package_base_name_raises, test_package_request_null_comments_raises, test_package_request_null_closure_comment_raises ...
