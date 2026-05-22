# Research: sources/arch-packaging/aurweb/test/test_packages_routes.py

## Purpose
Primary integration suite for package detail/search/list routes and POST actions (vote, notify, adopt/disown, delete, comments).

## Important Symbols/Config
- `Large TestClient coverage for /packages routes`
- `rich fixture graph across Package* models`
- `search/sort/filter/action query parameters`

## Dependencies
- Test functions: 48
- Fixtures: setup, clear_fakeredis_cache, client, user, maintainer, pm_user, user_who_hates_grey_comments, package, pkgbase, target, pkgreq, comment, deleted_comment, packages
- Key imports: re, http.HTTPStatus, typing.Generator, unittest.mock, pytest, fastapi.testclient.TestClient, aurweb.asgi, aurweb.cache, aurweb.config, aurweb.db, aurweb.time, aurweb.filters.datetime_display

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 1904 lines; confidence anchor is the named tests in this module.

## Risks
- Very broad and template-coupled assertions can produce noisy failures after UI or wording changes.
- Action matrix is large; missing permutations may still hide edge regressions.
- Redis/cache interactions rely on fixture hygiene.

## Study Notes
- Covers authentication role differences, paging/sorting options, and account comment visibility endpoints.
- Primary tests: test_package_not_found, test_package, test_package_split_description, test_paged_depends_required, test_package_comments, test_package_requests_display, test_package_authenticated, test_package_authenticated_maintainer ...
