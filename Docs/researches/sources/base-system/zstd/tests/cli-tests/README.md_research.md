# Research: sources/base-system/zstd/tests/cli-tests/README.md

Source group: `group-009609-f8fae4d4ff75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/.gitignore`
- **Purpose**: Keep generated runtime artifacts out of git while preserving committed helper assets.
- **Key entries**:
  - `!bin/`, `!datagen`, `!zstdcat`: explicitly keep these tracked even if broader ignore rules exist.
  - `scratch/`: ignore per-test working/output dirs created by `run.py`.
  - `bin/symlinks`: ignore generated symlink farm created at runtime.
- **Integration role**: Supports the CLI test workflow where binaries/symlinks and scratch outputs are created dynamically.
- **Risks/notes**:
  - If helper wrappers in `bin/` are regenerated unexpectedly, ignore behavior may hide local drift.
  - `scratch/` can accumulate if tests are run with `--preserve`.

---

### `sources/base-system/zstd/tests/cli-tests/README.md`
- **Purpose**: Authoritative usage and test-authoring guide for zstd CLI tests (focused on `programs/` behavior, not library internals).
- **Important configuration/behavior**:
  - Runner: `run.py` defaults to in-tree `zstd`/`datagen`; supports overrides (`--zstd`, `--datagen`, `--zstdgrep`) and execution prefix (`--exec-prefix`) for tools like valgrind.
  - Isolation: each test runs in `scratch/<suite>/<test>/`; `--preserve` keeps artifacts (`exit`, `stdout`, `stderr`).
  - Expectations via sidecar files:
    - `*.exit`
    - `*.stdout|stderr.exact`
    - `*.stdout|stderr.glob` (supports `...` multiline wildcard)
    - `*.stdout|stderr.ignore`
  - Suite hooks: `setup_once`, `teardown_once`, `setup`, `teardown`.
- **Dependencies**: shell scripts, helper wrappers in `bin/`, shared libs in `common/`, built binaries (`zstd`, `datagen`, related tools).
- **Integration role**: Defines contract test writers and CI/local invocations rely on; maps directly to `run.py` semantics.
- **Risks/notes**:
  - Reader expectation depends on README/code alignment; mismatches can create false assumptions during test authoring.
  - Good study entrypoint before touching any suite-specific scripts.

---

### `sources/base-system/zstd/tests/cli-tests/run.py`
- **Purpose**: End-to-end CLI test runner: discover tests, prepare environment/scratch dirs, execute tests, validate outputs/exit, and report pass/fail.
- **Important symbols/configuration**:
  - Constants:
    - `ZSTD_SYMLINKS`: command aliases all symlinked to selected `zstd` binary.
    - `EXCLUDED_DIRS`, `EXCLUDED_BASENAMES`, `EXCLUDED_SUFFIXES`: discovery filters.
  - Core helpers:
    - `get_all_tests()`, `resolve_listed_tests()`, `run_tests()`
    - `setup_zstd_symlink_dir()`
    - Output matching: `glob_diff()`, `glob_line_matches()`, `pop_line()`, `diff()`
  - Classes:
    - `Options`: runtime config bundle.
    - `TestCase`: run/check one test (`launch/analyze/run`).
    - `TestSuite`: manages `setup*_teardown*` lifecycle and scratch directories.
  - CLI flags: `--preserve`, `--verbose`, `--timeout`, `--exec-prefix`, binary overrides, `--test-dir`, `--set-exact-output`, explicit test list.
  - Environment wiring:
    - Sets `ZSTD_SYMLINK_DIR`, `DATAGEN_BIN`, `ZSTDGREP_BIN`, `ZSTDLESS_BIN`, `CLI_TESTS`, `COMMON`, `PATH`, `LC_ALL=C`.
- **Dependencies**:
  - Python stdlib (`argparse`, `subprocess`, `tempfile`, etc.).
  - External `diff` command for exact mismatch diagnostics.
  - On-disk executable test files and optional setup/teardown scripts.
- **Integration role**:
  - Bridges test metadata/filesystem conventions from README to actual execution.
  - Central harness used by developers/CI to validate CLI behavior across many wrapper command names.
- **Risks and sharp edges**:
  - **Behavior mismatch with README**: if no `.exact/.glob/.ignore`, `_check_output()` marks output as “ignored” (pass), while README states default should be empty-output expectation.
  - `communicate(timeout=...)` timeout exceptions are not handled explicitly; a hung test may crash the run rather than produce structured failure.
  - `diff()` requires system `diff`; missing tool breaks mismatch reporting path.
  - Glob diff decoding assumes UTF-8 (`diff.decode('utf8')`), potentially fragile for non-UTF8 output.
  - Runs tests sequentially despite launch/analyze split being parallel-capable.
- **Study notes**:
  - If extending harness semantics, reconcile README contract vs `_check_output()` logic first.
  - Review `bin/` wrappers next; many runtime env variables are consumed there, not in `run.py`.
  - For CI robustness, consider explicit timeout failure handling and clearer non-UTF8-safe diagnostics.

