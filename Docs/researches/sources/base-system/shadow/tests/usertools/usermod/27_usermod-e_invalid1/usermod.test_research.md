# Research: sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/usermod.test

Source group: `group-008118-ff1e19f3337d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config.txt`

- **Purpose**: Declares the fixture preconditions for this test case: two existing users (`foo`, `foo2`) with stable UIDs.
- **Important symbols/configuration**:
  - `user foo exists, UID 1000`
  - `user foo2 exists, UID 1001`
- **Dependencies**: Consumed by the shared test harness setup (`save_config` / `change_config`) to materialize expected `/etc/*` state before running `usermod`.
- **Integration role**: Baseline identity database state used to verify that an invalid `usermod -e` input does not mutate account/group files.
- **Risks**:
  - Implicit reliance on parser behavior in harness tooling; format drift could silently break fixture loading.
  - UID assumptions may conflict if harness isolation is incomplete.
- **Study notes**: This file is purely declarative; meaningful behavior is in harness scripts and `usermod.test`.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/usermod.test`

- **Purpose**: Negative test ensuring `usermod -e -2 foo` is rejected as invalid expiry input, returns exit code `3`, prints expected usage/error text, and leaves account databases unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `log_start`, `log_status`: standardized test lifecycle logging.
  - `save_config` / `change_config` / `restore_config`: fixture snapshot/apply/rollback.
  - `trap '... restore_config' 0`: guarantees cleanup and failure log on early exit.
  - `status` capture from failed `usermod` invocation.
  - Expected status assertion: `test "$status" = "3"`.
  - Output golden check: `diff -au data/usermod.err tmp/usermod.err`.
  - State invariants: `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - System/tooling: `usermod`, `diff`, shell utilities.
  - Golden artifact: `data/usermod.err`.
- **Integration role**: Part of Shadow’s usermod regression suite validating argument validation semantics and non-destructive failure behavior.
- **Risks**:
  - Fragile against wording/format changes in `usermod` diagnostics (`diff` exact match).
  - Hard-coded exit code `3` ties test to current error-code contract; upstream changes may cause false failures.
  - `set -e` plus compound command flow can be brittle if command behavior changes.
- **Study notes**:
  - `-e -2` is intentionally invalid (distinct from disable/no-expiry conventions), so test asserts parser-level rejection.
  - The test is strong on side-effect safety: it verifies all major account DB files remain byte-equivalent after failure.

