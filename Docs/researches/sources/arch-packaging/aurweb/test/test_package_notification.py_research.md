# Research: sources/arch-packaging/aurweb/test/test_package_notification.py

## Purpose
Checks PackageNotification model creation and required user/pkgbase foreign keys.

## Important Symbols/Config
- `PackageNotification model`
- `IntegrityError null fk checks`

## Dependencies
- Test functions: 3
- Fixtures: setup, user, pkgbase
- Key imports: typing.Generator, pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.package_base.PackageBase, aurweb.models.package_notification.PackageNotification, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 55 lines; confidence anchor is the named tests in this module.

## Risks
- No behavioral tests for notification dispatch; only persistence constraints.

## Study Notes
- Complements higher-level notification script tests in test_notify.py.
- Primary tests: test_package_notification_creation, test_package_notification_null_user_raises, test_package_notification_null_pkgbase_raises
