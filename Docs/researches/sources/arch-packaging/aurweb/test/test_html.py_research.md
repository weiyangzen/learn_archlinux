# Research: sources/arch-packaging/aurweb/test/test_html.py

## Purpose
Covers shared HTML helpers and global pages: navbar variants, flash blocks, archive signature endpoint, metrics gate, RTL mode, and error pages.

## Important Symbols/Config
- `get_errors/get_successes helpers`
- `archive signature hashing path`
- `config patching for metrics and RTL`

## Dependencies
- Test functions: 13
- Fixtures: setup, client, user, package_maintainer, pkgbase
- Key imports: hashlib, os, tempfile, http.HTTPStatus, typing.Generator, unittest.mock, fastapi, pytest, fastapi.HTTPException, fastapi.testclient.TestClient, aurweb.asgi, aurweb.config

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 240 lines; confidence anchor is the named tests in this module.

## Risks
- Response content assertions are tightly coupled to templates.
- Config patching must stay aligned with current key names.

## Study Notes
- Also validates custom 404 and 503 behavior including package-base-aware 404 path.
- Primary tests: test_archdev_navbar, test_archdev_navbar_authenticated, test_archdev_navbar_authenticated_pm, test_get_errors, test_get_successes, test_archive_sig, test_archive_sig_404, test_metrics ...
