# Research: sources/base-system/e2fsprogs/tests/test_script.in

Source group: `group-001579-7e0a736f3336`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/e2fsprogs/tests/Makefile.in](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/Makefile.in)
- Purpose: Build-time orchestration for the e2fsprogs test suite; generates runnable wrapper scripts and drives `check`/`fullcheck` flows.
- Important symbols/configuration: `TESTS` auto-discovers `[a-z]_*` test dirs/files, `SKIP_SLOW_TESTS=--skip-slow-tests`, `test_one`/`test_script` are generated from `.in` templates with substituted configure variables (`@EGREP@`, `@SIZEOF_TIME_T@`, `@DD@`, etc.).
- Dependencies: Requires generated `Makefile` vars from `@MCONFIG@`, test helpers (`test_one.in`, `test_script.in`, `test_post`), `mke2fs.conf.in`, and `scripts/gen-test-data`.
- Integration role: Entry point for CI/local regression (`check`, `check-failed`, `fullcheck`), and includes developer workflow targets (`testnew`, `testend`) for creating new corruption testcases.
- Risks/study notes: Test discovery via globbing can pick unintended paths; wrapper generation is shell-echo based (quoting-sensitive); `testnew/testend` mutates local tree and uses heavyweight image ops.

## [sources/base-system/e2fsprogs/tests/README](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/README)
- Purpose: Documents regression-test intent and expected `e2fsck` behavior across corrupted filesystem images.
- Important symbols/configuration: Defines exit code semantics (`0/1/2/4/8/16`) and expected two-pass pattern (typically first run fixes -> `1`, second clean -> `0`).
- Dependencies: Conceptually tied to `test_script`/`test_one` execution and per-test image fixtures (`*.img`).
- Integration role: Human reference for interpreting failures and understanding why specific fixtures exist.
- Risks/study notes: Appears legacy-oriented (mentions “original e2fsck” behavior); some listed fixtures may no longer match current directory contents, so treat as guidance not strict source of truth.

## [sources/base-system/e2fsprogs/tests/filter.sed](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/filter.sed)
- Purpose: Normalizes tool output to make comparisons deterministic across versions, hosts, and runtime metadata.
- Important symbols/configuration: Deletes volatile lines (versions, UUIDs, timestamps, checksums, SELinux attrs), strips CR (`\015`), rewrites path/device-specific strings to stable placeholders (`test.img`, `test_node`, fixed dates).
- Dependencies: Used by `run_e2fsck` and `run_mke2fs` via `sed -f $cmd_dir/filter.sed`.
- Integration role: Core stability layer enabling `cmp`/`diff` against static expected logs.
- Risks/study notes: Over-filtering can hide real regressions if meaningful diagnostics match deleted/replaced patterns; regex maintenance is critical when tool output formats evolve.

## [sources/base-system/e2fsprogs/tests/mke2fs.conf.in](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/mke2fs.conf.in)
- Purpose: Provides deterministic `mke2fs` defaults for tests.
- Important symbols/configuration: Forces stable defaults like `lazy_itable_init = false`, `no_discard = true`, `default_mntopts = ^acl`, and defines fs profiles (`ext3`, `ext4`, `small`, `floppy`, `largefile`, `hurd`, etc.).
- Dependencies: Copied to `mke2fs.conf` by `Makefile`; activated via `MKE2FS_CONFIG=./mke2fs.conf` in `test_config`.
- Integration role: Reduces host/environment variability in filesystem creation during tests.
- Risks/study notes: Profile assumptions may diverge from modern defaults; changes here can cause broad expected-output churn across many tests.

## [sources/base-system/e2fsprogs/tests/run_e2fsck](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/run_e2fsck)
- Purpose: Shared shell harness to run fsck-style test flows, capture outputs, normalize logs, and verify against expectations.
- Important symbols/configuration: `IMAGE`, `FSCK_OPT`, `SECOND_FSCK_OPT`, `OUT1/OUT2`, `EXP1/EXP2`, `ONE_PASS_ONLY`, `PASS_ZERO`, `PREP_CMD`, `AFTER_CMD`, `SKIP_*` toggles.
- Dependencies: Needs `FSCK`, `TMPFILE`, `test_dir`, `test_name`, `cmd_dir` prepared by caller (`test_one` scripts), and `filter.sed` for normalization.
- Integration role: Central compare-and-mark logic (`.ok`/`.failed`) used directly/indirectly by default scripts and wrappers.
- Risks/study notes: Heavy reliance on `eval` for hook commands (`PREP_CMD`, `AFTER_CMD`) raises quoting/safety fragility; temp expected-file handling and cleanup depend on environment flags being set correctly.

## [sources/base-system/e2fsprogs/tests/run_mke2fs](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/run_mke2fs)
- Purpose: Specialized harness for mke2fs tests that reuses `run_e2fsck`’s logging/verification machinery.
- Important symbols/configuration: Sets `SKIP_GUNZIP=true`, `ONE_PASS_ONLY=true`; builds filesystem via `MKE2FS`, inspects features via `DEBUGFS`, appends structural dump via `DUMPE2FS`; exports skip-progress/check-message env vars.
- Dependencies: Requires executable `DEBUGFS_EXE`; depends on tools/vars from `test_config` and on `. $cmd_dir/run_e2fsck`.
- Integration role: Adapts generic fsck compare pipeline to creation-time behavior testing.
- Risks/study notes: If `debugfs` missing, test is marked skipped (not failed), which can hide coverage gaps; command strings embedded in `PREP_CMD`/`AFTER_CMD` are sensitive to shell quoting.

## [sources/base-system/e2fsprogs/tests/test_config](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/test_config)
- Purpose: Canonical test environment setup for binaries, locale, library paths, and deterministic behavior flags.
- Important symbols/configuration: Tool path vars (`FSCK`, `MKE2FS`, `DEBUGFS`, etc.), `LC_ALL=C`, `TZ=GMT0`, `E2FSCK_CONFIG=/dev/null`, `MKE2FS_CONFIG=./mke2fs.conf`, progress suppression, and forced library lookup paths.
- Dependencies: Sourced by `test_one`; consumed transitively by all per-test scripts.
- Integration role: Ensures tests run against just-built binaries with stable locale/time/config semantics.
- Risks/study notes: `CHATTR="$USE_VALGRIND../misc/chattr"` appears to miss a space after `USE_VALGRIND` (possible invocation bug); `LD_LIBRARY_PATH`/`DYLD_LIBRARY_PATH` overrides can mask system/library mismatch issues.

## [sources/base-system/e2fsprogs/tests/test_one.in](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/test_one.in)
- Purpose: Per-test runner script template for executing one test directory.
- Important symbols/configuration: Supports `--valgrind`, `--valgrind-leakcheck`, `--skip-slow-tests`; resolves `TEST_CONFIG`; creates `TMPFILE`; loads `test_dir/script` or fallback `defaults/${test_base}_script`; tracks runtime and marks unexpectedly slow tests.
- Dependencies: Requires generated `test_one` wrapper vars (`SRCDIR`, `DD`, etc.), `test_config`, per-test dirs/files (`name`, `script`, `is_slow_test`), and helper scripts like `run_e2fsck`.
- Integration role: Main execution unit invoked by `make` targets and `test_script`.
- Risks/study notes: Uses `ls`/word-splitting patterns that are brittle with unusual filenames; trap/cleanup behavior varies with `SKIP_UNLINK`; missing default script only prints warning, potentially causing silent under-testing.

## [sources/base-system/e2fsprogs/tests/test_post](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/test_post)
- Purpose: Post-run summary and exit status aggregation.
- Important symbols/configuration: Counts `*.ok` and `*.failed`, prints failed test basenames, exits non-zero when any failures exist.
- Dependencies: Relies on marker files produced by `run_e2fsck`/other test scripts.
- Integration role: Final gate for `make check` and `test_script` to signal pass/fail to CI/users.
- Risks/study notes: Filename parsing is simple and assumes standard marker naming; summary is concise but omits detailed diagnostics (stored in `.failed` files).

## [sources/base-system/e2fsprogs/tests/test_script.in](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/test_script.in)
- Purpose: Batch runner template for all tests, subsets, or rerunning only failed ones.
- Important symbols/configuration: Options `--valgrind`, `--valgrind-leakcheck`, `--failed`; argument expansion supports single-letter prefixes (`A` -> `A_*`) and explicit names.
- Dependencies: Calls `./test_one` for each selected test dir; ends with `$SRCDIR/test_post`.
- Integration role: User-friendly top-level script for iterative local triage and selective reruns.
- Risks/study notes: Uses `ls -d $SRCDIR/[a-zA-Z]_*` and `find` outputs with shell word-splitting; ordering depends on shell expansion, which can affect reproducibility of run sequence.

