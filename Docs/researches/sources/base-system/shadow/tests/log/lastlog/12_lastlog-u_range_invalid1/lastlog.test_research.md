# Research: sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/lastlog.test

Source group: `group-006553-cca727e8797d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/config.txt`

**Purpose**
- Declares test precondition data: user `foo` must exist with UID `1000`.

**Important symbols / configuration**
- `user foo exists, UID 1000`: fixture requirement consumed by the test harness.

**Dependencies**
- Depends on surrounding shadow test framework interpreting this config format.

**Integration role**
- Ensures `lastlog -u foo-bar` is evaluated in an environment where `foo` is a valid user, so the failure is about invalid range syntax (`foo-bar`), not missing user state.

**Risks**
- If user provisioning from this config is skipped or differs, test meaning can drift (failure cause may become ambiguous).

**Study notes**
- This file is purely declarative pre-test state; no runtime logic.


## `sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/lastlog.test`

**Purpose**
- Verifies `lastlog` reports usage/error and exits with status `1` for invalid `-u` range input (`foo-bar`).

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command errors.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on exit.
- Core assertion path:
  - `lastlog -u foo-bar 2>tmp/lastlog.err`
  - Captures non-zero exit in `status` and checks `test "$status" = "1"`.
  - Compares stderr with golden file: `diff -au data/lastlog.err tmp/lastlog.err`.

**Dependencies**
- External tools/binaries: `lastlog`, `diff`, shell utilities.
- Test data path: `data/lastlog.err`.
- Writable `/var/log/lastlog` and `tmp/` directory.
- Behavior from shared harness scripts in `tests/common`.

**Integration role**
- Negative test in shadow’s `lastlog` suite ensuring invalid user-range parsing returns correct code and exact usage output.
- Protects CLI contract (error semantics + message text).

**Risks**
- Explicitly truncates `/var/log/lastlog` and notes it “will not be restored”; this can leak side effects outside isolated test environments.
- Exact stderr diff is brittle across message wording/locale changes.
- Requires fixture user `foo`; missing fixture can confound diagnosis.
- The `&& exit 1 || { status=$?; }` pattern is subtle but intentional under `set -e`.

**Study notes**
- The test is focused and deterministic if run in controlled CI/container.
- Cleanup is robust for config via trap, but not for `/var/log/lastlog` content by design.

