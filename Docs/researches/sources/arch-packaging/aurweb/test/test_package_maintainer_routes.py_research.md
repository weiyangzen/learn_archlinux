# Research: sources/arch-packaging/aurweb/test/test_package_maintainer_routes.py

## Purpose
Extensive route-level tests for package maintainer pages: index, stats, proposal details, voting, and add-vote workflow/validation.

## Important Symbols/Config
- `Routes under /package-maintainer and related POST actions`
- `VoteInfo/Vote models and decision handling`
- `DATETIME_REGEX/PARTICIPATION_REGEX content checks`
- `constants: DATETIME_REGEX, PARTICIPATION_REGEX`

## Dependencies
- Test functions: 27
- Fixtures: setup, client, pm_user, pm_user2, user, proposal
- Key imports: re, http.HTTPStatus, io.StringIO, typing.Tuple, lxml.etree, pytest, fastapi.testclient.TestClient, aurweb.config, aurweb.db, aurweb.filters, aurweb.time, aurweb.models.account_type.DEVELOPER_ID

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 992 lines; confidence anchor is the named tests in this module.

## Risks
- Large HTML and redirect assertion surface is brittle to UI or copy changes.
- Authorization and proposal state logic can regress subtly without broader matrix tests.

## Study Notes
- Covers guest/unauthorized/authorized permutations and multiple invalid submission branches.
- Primary tests: test_pm_index_guest, test_pm_index_unauthorized, test_pm_empty_index, test_pm_index, test_pm_stats, test_pm_index_table_paging, test_pm_index_sorting, test_pm_index_last_votes ...
