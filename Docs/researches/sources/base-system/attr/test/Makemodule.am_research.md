# Research: sources/base-system/attr/test/Makemodule.am

## Purpose
Defines Automake test wiring for the `attr` project’s filesystem-independent test suite in `test/`.

## Important Symbols / Config
- `TESTS` includes:
  - `test/attr.test`
  - `test/root/getfattr.test`
- `EXTRA_DIST` ships `test/README`, `test/run`, `test/sort-getfattr-output`, and `$(TESTS)`.
- `AM_TESTS_ENVIRONMENT` sets:
  - `PATH="$(abs_top_builddir):$PATH"`
  - `LC_MESSAGES=C` for locale-stable matching.
- `TEST_LOG_COMPILER = $(srcdir)/test/run` uses custom Perl harness for test execution.

## Dependencies
- Automake test framework variables (`TESTS`, `TEST_LOG_COMPILER`, `AM_TESTS_ENVIRONMENT`).
- Built binaries expected in `$(abs_top_builddir)`.
- Perl test harness at `test/run`.

## Integration Role
Bridges declarative `.test` scripts into `make test` execution and ensures deterministic output via C locale.

## Risks
- Output-matching tests are fragile if command diagnostics change despite locale control.
- PATH ordering may accidentally pick wrong binaries if similarly named tools exist earlier.

## Study Notes
The file explicitly comments that translations can break tests; forcing `LC_MESSAGES=C` is a key stability guard.
