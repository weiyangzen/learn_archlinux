# Research: sources/security/gnupg/tests/ChangeLog-2011

Source group: `group-026487-756691773724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tests/ChangeLog-2011`

- **Purpose**: Historical maintenance log for `tests/` up to 2011; explicitly states manual ChangeLog maintenance stopped on **2011-12-01** and moved to git commit logs.
- **Important symbols/configuration**: Mentions key test assets and build knobs over time (`Makefile.am`, `TESTS_ENVIRONMENT`, `SUBDIRS`, `RUN_GPG_TESTS`, `pkits`, `openpgp`, `asschk.c` command/macro updates).
- **Dependencies**: Tracks coupling between `asschk.c`, test shell scripts (`inittests`, `runtest`), and automake config (`Makefile.am`).
- **Integration role**: Useful for archaeology when understanding why `asschk` behavior and test directory layout changed; especially transitions around VPATH, env handling, and test gating.
- **Risks**: Easy to treat as current truth even though it is frozen history; post-2011 behavior must be validated in git history, not this file.
- **Study notes**: Highlights prior bug classes still relevant for review: freed-pointer safety (`set_type_var`), protocol line parsing strictness, portability/macros (`__func__`, C89 compatibility), and environment isolation in tests.

## `sources/security/gnupg/tests/Makefile.am`

- **Purpose**: Top-level automake definition for GnuPG test tree orchestration.
- **Important symbols/configuration**:
  - `SUBDIRS = gpgscm openpgp cms migrations gpgme pkits $(tpm2dtests) .`
  - Conditional `tpm2dtests` via `if TEST_LIBTSS`.
  - `EXTRA_DIST` includes `run-tests.scm`, `gpgconf.ctl.in`, fake pinentry scripts, and `ChangeLog-2011`.
  - `noinst_PROGRAMS = asschk` on non-Windows (`!HAVE_W32_SYSTEM`).
- **Dependencies**: Automake/autoconf conditionals, `asschk.c` build input, subdir test suites, and distributed helper scripts.
- **Integration role**: Defines which test subsystems are built/run and what support files ship in tarballs; acts as test-suite entry wiring.
- **Risks**: Platform-conditional `asschk` build means script expectations may diverge across Windows vs non-Windows CI; `SUBDIRS` ordering can affect test setup assumptions.
- **Study notes**: Audit `TEST_LIBTSS`/`HAVE_W32_SYSTEM` definitions in configure logic to confirm when TPM and `asschk` coverage is active.

## `sources/security/gnupg/tests/asschk.c`

- **Purpose**: Standalone Assuan protocol test interpreter that intentionally avoids libassuan to expose raw protocol/IO issues.
- **Important symbols/configuration**:
  - Core state: `server_send_fd`, `server_recv_fd`, `recv_line`, `recv_type`, `variable_list`.
  - Variable types: `VARTYPE_SIMPLE`, `VARTYPE_FD`, `VARTYPE_COUNTER`.
  - Parser/executor: `interpreter`, `expand_line`, `eval_boolean`, command table (`let`, `send`, `expect-ok`, `expect-err`, `count-status`, `pipeserver`, `cmpfiles`, `getenv`, etc.).
  - Assuan IO: `read_assuan` (strict line classification), `write_assuan`, `start_server`.
  - CLI flags: `--verbose`, `--no-echo`, `-Dname[=value]`.
- **Dependencies**: POSIX process and fd primitives (`pipe`, `fork`, `dup2`, `execl`, `read`, `write`, `open`), stdio/stdlib/string/errno, Assuan line-format expectations.
- **Integration role**: Utility program used by test scripts to drive server-mode daemons and assert protocol/data/status behavior deterministically.
- **Risks**:
  - `read_assuan` uses static pending buffer not keyed by fd (commented FIXME), fragile if multi-fd use expands.
  - Manual parsing/memory handling is deliberate but error-prone; historical freed-pointer fix in `set_type_var` confirms this risk area.
  - Hard exits (`die`) make failures loud but can reduce graceful cleanup.
  - Buffer-size assumptions (`MAX_LINELEN`, local fixed buffers) require protocol conformance.
- **Study notes**: Good target for focused review on lifecycle of fd-type variables, assignment parsing edge cases, and script macro expansion semantics (`$` delimiters include `/` stop).

## `sources/security/gnupg/tests/gpgconf.ctl.in`

- **Purpose**: Template control file copied into test binaries to redirect `gpgconf` runtime install roots during test runs.
- **Important symbols/configuration**:
  - `.enable = $GNUPG_IN_TEST_SUITE` gates whether file is honored.
  - `sysconfdir = $GNUPG_BUILD_ROOT/etc`
  - `rootdir = $GNUPG_BUILD_ROOT/`
- **Dependencies**: `gpgconf` control-file parser behavior, environment variables (`GNUPG_IN_TEST_SUITE`, `GNUPG_BUILD_ROOT`), absolute-path normalization rules described in comments.
- **Integration role**: Prevents tests from using host install paths, improving isolation/reproducibility.
- **Risks**: Mis-set env vars can silently disable or misdirect path overrides; comments note unknown keys are ignored without errors, so typos may be quiet.
- **Study notes**: Verify test harness always exports `GNUPG_IN_TEST_SUITE` and absolute `GNUPG_BUILD_ROOT` before invoking gpg tooling.

## `sources/security/gnupg/tests/run-tests.scm`

- **Purpose**: gpgscm entry script that loads and runs aggregated test suites with per-test log naming.
- **Important symbols/configuration**:
  - `load-tests-with-log` sets `test:::set! 'log-file-name` to `<basename>.log`.
  - Test groups loaded: `common`, `g10`, `g13`, `agent`, `tests/openpgp`, `tests/cms`, `tests/migrations`, `tests/gpgme`.
  - Optional `--prefix` filter via `(flag "--prefix" *args*)` and `string-prefix?` on `t::name`.
- **Dependencies**: `gpgscm` runtime primitives (`info`, `load-tests`, `run-tests`, `path-join`, `basename`, `filter`, record access syntax).
- **Integration role**: Central orchestration layer for repository-wide test execution and selective runs.
- **Risks**: Prefix filtering relies on path-prefix string matching; naming/path convention changes can unintentionally exclude tests.
- **Study notes**: For debugging test discoverability, inspect `t::name` values and generated log-file paths first; this script is the canonical aggregation point for major test families.

