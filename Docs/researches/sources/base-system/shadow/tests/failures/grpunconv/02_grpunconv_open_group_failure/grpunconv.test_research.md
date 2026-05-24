# Research: sources/base-system/shadow/tests/failures/grpunconv/02_grpunconv_open_group_failure/grpunconv.test

Source group: `group-005362-7564525c10c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/grpunconv/02_grpunconv_open_group_failure/config.txt`

**Purpose**
- Defines minimal group database fixture content for this failure test case.

**Important symbols/configuration**
- `group foo, GID 1000`
- Acts as test input state for `/etc/group` when test harness applies `change_config`.

**Dependencies**
- Consumed indirectly by shared test harness functions from `../../../common/config.sh` (not shown here).
- Compared later via `compare_file.pl` in the companion test script.

**Integration role**
- Provides deterministic baseline so the `grpunconv` failure path can be tested without unrelated data variation.

**Risks**
- If harness parsing/format expectations differ, malformed fixture lines could cause false negatives unrelated to open-failure behavior.
- Very minimal fixture may not cover edge behavior beyond single-group layout.

**Study notes**
- Verify how `change_config` maps this file into `config/etc/group` and runtime `/etc/group`.
- Check whether fixture format is canonical for this test framework.

---

### FILE: `sources/base-system/shadow/tests/failures/grpunconv/02_grpunconv_open_group_failure/grpunconv.test`

**Purpose**
- Validates that `grpunconv` correctly reports failure and exits with status `1` when it cannot open `/etc/group` for read/write.

**Important symbols/configuration**
- `set -e`: abort on unhandled errors.
- `log_start`, `log_status`: test lifecycle logging (`../../../common/log.sh`).
- `save_config` / `restore_config` / `change_config`: environment setup/teardown (`../../../common/config.sh`).
- `trap '... restore_config' 0`: guarantees rollback on exit unless explicitly cleared.
- Failure injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/group`
- Expected exit code: `test "$status" = "1"`.
- Output assertion: `diff -au data/grpunconv.err tmp/grpunconv.err`.
- State integrity checks: `compare_file.pl` against `passwd`, `group`, `shadow`, `gshadow`.

**Dependencies**
- Shell runtime (`/bin/sh`), `grpunconv` binary, `diff`, `cat`, `test`, `rm`.
- Shared test utilities/scripts in `../../../common/`.
- Expected stderr golden file: `data/grpunconv.err` (referenced, not included here).
- Temporary output path: `tmp/grpunconv.err`.

**Integration role**
- Part of `shadow` failure-suite coverage for `grpunconv`.
- Confirms both behavior (`status==1` + error text) and non-destructive side effects (critical account files unchanged).

**Risks**
- Hardcoded expectation `status=1` may break if upstream exit semantics change.
- Exact stderr diff can be brittle across localization/version text changes.
- Relies on `LD_PRELOAD` interposition; environment/toolchain differences may weaken fault injection reliability.
- Cleanup depends on trap flow; script does clear trap only on successful end.

**Study notes**
- Inspect `open_RDWR_failure.so` to confirm exact syscall/open mode interception.
- Review `data/grpunconv.err` to understand strictness of expected diagnostics.
- Check whether test runner guarantees `tmp/` exists before writing `tmp/grpunconv.err`.

