# Research: sources/base-system/acl/test/Makemodule.am

## Purpose
Automake fragment defining ACL test inventory, expected-failure tests, extra distributed test assets, and a preloadable lookup shim library used during tests.

## Important Symbols / Config
- `XFAIL_TESTS`: includes NFS-related tests expected to fail in some environments.
- `TESTS`: enumerates all runnable test scripts, including root-only tests.
- `EXTRA_DIST`: ships helper scripts/data (`run`, `runwrapper`, fixture files, etc.).
- `check_LTLIBRARIES = libtestlookup.la`
- `libtestlookup_la_SOURCES = test/test_passwd.c test/test_group.c`
- `libtestlookup_la_CFLAGS = -DBASEDIR="$(abs_srcdir)"`
- `AM_TESTS_ENVIRONMENT`: forces `LC_MESSAGES=C` and prepends top build dir to `PATH`.
- `TEST_LOG_COMPILER = $(srcdir)/test/runwrapper`

## Dependencies
- Automake/libtool test infrastructure.
- `runwrapper`/`run` for command-level test execution.
- `libtestlookup` runtime preloaded into test processes.

## Integration Role
Primary build-system entrypoint wiring ACL tests into `make check`, ensuring deterministic output locale and predictable account/group lookups.

## Risks
- Root tests may fail in constrained CI.
- Locale and path assumptions are strict; external wrappers can still leak environment differences.

## Study Notes
- `XFAIL_TESTS` indicates known environment-sensitive coverage areas (NFS ACL semantics).
