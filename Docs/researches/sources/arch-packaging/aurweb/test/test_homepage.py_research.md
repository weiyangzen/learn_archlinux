# Research: sources/arch-packaging/aurweb/test/test_homepage.py

## Purpose
Validates homepage rendering, stats, update listings, SSH fingerprint section, and authenticated dashboard widgets.

## Important Symbols/Config
- `TestClient(app)`
- `redis_connection fixture setup`
- `Package/PackageBase/PackageRequest test data`

## Dependencies
- Test functions: 9
- Fixtures: setup, user, user2, redis, package, packages
- Key imports: re, http.HTTPStatus, typing.Generator, unittest.mock.patch, pytest, fastapi.testclient.TestClient, aurweb.db, aurweb.time, aurweb.asgi.app, aurweb.aur_redis.redis_connection, aurweb.models.account_type.USER_ID, aurweb.models.package.Package

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 333 lines; confidence anchor is the named tests in this module.

## Risks
- HTML/text assertions can be brittle against template wording or layout changes.
- Dashboard tests depend on time/order assumptions.

## Study Notes
- Includes guest vs authenticated behavior and flagged/request dashboard slices.
- Primary tests: test_homepage, test_homepage_ssh_fingerprints, test_homepage_no_ssh_fingerprints, test_homepage_stats, test_homepage_updates, test_homepage_dashboard, test_homepage_dashboard_requests, test_homepage_dashboard_flagged_packages ...
