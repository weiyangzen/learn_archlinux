# Research: sources/arch-packaging/aurweb/test/test_notify.py

## Purpose
Comprehensive regression suite for notification email generation across package lifecycle events and request workflows.

## Important Symbols/Config
- `aurweb.scripts.notify main paths`
- `Email helper parsing`
- `FakeSMTP/FakeSMTP_SSL with config.get/getint patching`

## Dependencies
- Test functions: 23
- Fixtures: setup, user, user1, user2, pkgbases, pkgreq, packages
- Key imports: logging.ERROR, typing.Generator, unittest.mock, pytest, aurweb.config, aurweb.db, aurweb.models, aurweb.time, aurweb.models.Package, aurweb.models.PackageBase, aurweb.models.PackageRequest, aurweb.models.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 763 lines; confidence anchor is the named tests in this module.

## Risks
- Large integration-style fixture graph increases maintenance cost.
- Template subject/body assertions can be brittle to copy edits.
- SMTP transport branches require careful config parity.

## Study Notes
- Includes out-of-date/reset/update/adopt/disown/merge/request/vote reminder and failure fallback behaviors.
- Primary tests: test_out_of_date, test_reset, test_welcome, test_comment, test_update, test_adopt, test_disown, test_comaintainer_addition ...
