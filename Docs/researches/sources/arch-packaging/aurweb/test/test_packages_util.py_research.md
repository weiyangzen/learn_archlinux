# Research: sources/arch-packaging/aurweb/test/test_packages_util.py

## Purpose
Unit tests for aurweb.packages.util helpers: package links, update queries, vote/notify filters, source URI parsing, required deps, provides markup.

## Important Symbols/Config
- `package_link/offical package handling via OFFICIAL_BASE`
- `query_voted/query_notified`
- `strip_vcs_prefix/source_uri/pkg_required/provides_markup`

## Dependencies
- Test functions: 12
- Fixtures: setup, maintainer, package, client
- Key imports: typing.Generator, pytest, fastapi.testclient.TestClient, aurweb.asgi, aurweb.config, aurweb.db, aurweb.time, aurweb.aur_redis.kill_redis, aurweb.models.account_type.USER_ID, aurweb.models.dependency_type.DEPENDS_ID, aurweb.models.official_provider.OFFICIAL_BASE, aurweb.models.official_provider.OfficialProvider

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 216 lines; confidence anchor is the named tests in this module.

## Risks
- String-format output assertions may break on minor presentation changes.
- Query helper assumptions depend on model fixture shape and timestamps.

## Study Notes
- Bridges model data to frontend-facing helper output used by package pages.
- Primary tests: test_package_link, test_official_package_link, test_updated_packages, test_query_voted, test_query_notified, test_strip_vcs_prefix, test_source_uri_file, test_source_uri_named_uri ...
