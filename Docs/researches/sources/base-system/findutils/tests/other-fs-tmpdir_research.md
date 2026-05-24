# Research: sources/base-system/findutils/tests/other-fs-tmpdir

Source group: `group-002093-74e0c160a12f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/findutils/tests/.gitignore`
- **Purpose**: Keeps generated test artifacts out of version control.
- **Important entries**: Ignores Automake test logs (`/*/*.log`, `/*/*.trs`, `/test-suite.log`), generated helper script (`/init.sh`), and `xargs` test build byproducts (`.dirstamp`, object/binary for `test-sigusr`).
- **Dependencies/Integration**: Matches outputs from `tests/local.mk` test harness and `check_PROGRAMS` build products.
- **Risks**: Broad globs like `/*/*.log` may hide unexpected logs from newly added test dirs.
- **Study notes**: Cross-check ignore patterns whenever new compiled tests are added outside current subdirs.

### `sources/base-system/findutils/tests/GNUmakefile`
- **Purpose**: Compatibility shim for legacy `make -C tests check` usage after moving to non-recursive test execution.
- **Important symbols/config**:
  - `all` target fails intentionally with guidance.
  - `tests = TESTS=$(addprefix tests/,$(TESTS))` rewrites user-provided `TESTS`.
  - `check` re-invokes parent make with `SUBDIRS=.`.
- **Dependencies/Integration**: Delegates all real work to top-level rules; relies on parent `Makefile` accepting `TESTS` and `SUBDIRS`.
- **Risks**: Path prefixing assumptions can break if callers already pass `tests/...` paths.
- **Study notes**: This file is transitional glue, not the canonical place to add new test logic.

### `sources/base-system/findutils/tests/envvar-check`
- **Purpose**: Enforces deterministic test environment by rejecting influential env vars.
- **Important symbols/config**:
  - `as_unset` compatibility probe for shells with/without working `unset`.
  - `vars` list includes locale, terminal, quoting, temp, and behavior-affecting variables.
  - Sets `envvar_check_fail=1` and exits nonzero if any forbidden var remains set.
- **Dependencies/Integration**: Sourced by `TESTS_ENVIRONMENT` in `local.mk` before tests run.
- **Risks**: Strict failure can surprise local developers with customized shells; list may drift as new sensitive vars emerge.
- **Study notes**: Any flaky test with locale/output differences should first be checked against this guard list.

### `sources/base-system/findutils/tests/lang-default`
- **Purpose**: Forces stable locale behavior for messages, sorting, and formatting.
- **Important symbols/config**:
  - `LC_ALL=C` exported.
  - Unsets `LANGUAGE`, `NLSPATH`, and other `LANG/LC_*` vars.
- **Dependencies/Integration**: First setup step in `TESTS_ENVIRONMENT` from `local.mk`.
- **Risks**: Masks locale-specific bugs unless separate locale-targeted tests exist.
- **Study notes**: Baseline reproducibility script; locale-specific coverage should opt out intentionally, not accidentally.

### `sources/base-system/findutils/tests/local.mk`
- **Purpose**: Core test harness configuration for findutils (test lists, environment, root-only flows, binary test builds).
- **Important symbols/config**:
  - `all_tests`, `TESTS`, `root_tests` indirection preserves full inventory even when overriding `TESTS`.
  - `TEST_EXTENSIONS = .sh .c`, `SH_LOG_COMPILER = $(SHELL)`, `TEST_SUITE_LOG = tests/test-suite.log`.
  - `TESTS_ENVIRONMENT` sources `lang-default` and `envvar-check`, normalizes `TMPDIR`, exports many build/runtime vars, and prepends built tool dirs to `PATH`.
  - `check_PROGRAMS` / `binary_tests` currently includes `tests/xargs/test-sigusr`.
  - `check-root` runs `all_root_tests` via top-level make.
  - `VERBOSE = yes` to expose logs on failure.
- **Dependencies/Integration**:
  - Depends on Automake test harness conventions.
  - Integrates with gnulib (`AM_CPPFLAGS`, `LDADD`), top-level build vars, and shell helpers in `tests/init.sh`.
  - Central registry of shell tests (`sh_tests`) and root-only test subset.
- **Risks**:
  - Long shared `TESTS_ENVIRONMENT` is high-coupling; small edits can affect every test.
  - PATH rewriting may hide host-tool differences.
  - Root tests require explicit handling; accidental inclusion in normal suite can cause failures.
- **Study notes**:
  - First file to inspect for “why did this test run/not run?”
  - Test ordering comments encode performance rationale worth preserving during additions.

### `sources/base-system/findutils/tests/other-fs-tmpdir`
- **Purpose**: Finds/creates a writable temp dir on a different filesystem than current working dir.
- **Important symbols/config**:
  - `CANDIDATE_TMP_DIRS` fallback list: `$TMPDIR /tmp /dev/shm /var/tmp /usr/tmp $HOME`.
  - Uses `stat -c %d` device IDs to compare mount/partition.
  - Sets `other_partition_tmpdir` via `mkdir "$d/tmp$$"`.
  - Calls `skip_` with actionable message if no suitable dir.
- **Dependencies/Integration**:
  - Intended to be sourced by tests needing cross-filesystem behavior checks.
  - Relies on helper `skip_` (from test framework, typically `init.sh`).
- **Risks**:
  - `stat -c`/`-L` portability assumptions.
  - `tmp$$` naming can collide in rare concurrent cases.
  - Leaves cleanup responsibility to caller.
- **Study notes**: Pair with explicit `cleanup_` in consumer tests to avoid temp-dir leaks.

### `sources/base-system/findutils/tests/sample-test`
- **Purpose**: Template/skeleton for writing new tests; not a real functional test yet.
- **Important symbols/config**:
  - Sources `tests/init.sh`, uses harness helpers (`fu_path_prepend_`, `print_ver_`, `compare`, `Exit`).
  - Shows placeholders for privilege gating (`skip_if_root_`, `require_root_`) and optional other-fs setup.
  - Demonstrates expected-output pattern (`exp` vs `out`) and fail flag handling.
- **Dependencies/Integration**: Depends heavily on shared test framework APIs from `init.sh`.
- **Risks**:
  - Placeholder `FIXME` commands make it unusable if accidentally enabled.
  - Easy to copy without replacing all template markers.
- **Study notes**: Good map of canonical test structure; treat as instructional artifact, not executable coverage.

