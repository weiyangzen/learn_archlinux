# Research: sources/base-system/shadow/tests/failures/useradd/07_useradd_rename_group_failure/useradd.test

Source group: `group-005486-d69294763b2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/07_useradd_rename_group_failure/config.txt`

**Purpose**
- Defines initial group database fixture for the test case: a single group `foo` with `GID 1000`.

**Important symbols / configuration**
- `group foo, GID 1000`: baseline state used by harness-generated `/etc/group` and related files before running `useradd`.

**Dependencies**
- Consumed indirectly by shared test setup (`change_config` from common test helpers), which materializes config fixtures into system files for the test sandbox/chroot context.

**Integration role**
- Supports a negative-path `useradd` test where creating user `foo` requires touching group state; this fixture ensures a deterministic precondition.

**Risks / edge considerations**
- If parser expectations for this fixture format change, the test may fail for setup reasons rather than target behavior.
- Reusing `foo` as both existing group and attempted username can be subtle; behavior depends on `useradd` defaults and test harness assumptions.

**Study notes**
- This file is intentionally minimal; most behavior is exercised by fault injection in `useradd.test`, not by rich fixture data.


### FILE: `sources/base-system/shadow/tests/failures/useradd/07_useradd_rename_group_failure/useradd.test`

**Purpose**
- Verifies that `useradd` correctly fails when writing `/etc/group` fails (simulated rename failure), returns expected exit status, emits expected error text, and leaves account files consistent.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failures.
- `save_config` / `restore_config` / `change_config`: shared harness lifecycle for controlled file-state setup/teardown.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: fail-safe cleanup and failure logging on early exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/group`
  - `useradd foo 2>tmp/useradd.err`
- Expected status check: `test "$status" = "10"` (contract for this failure mode).
- Golden-output assertions:
  - `diff -au data/useradd.err tmp/useradd.err`
  - file integrity checks via `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Shared injected library: `../../../common/rename_failure.so`.
- Shared comparator: `../../../common/compare_file.pl`.
- Fixture/expected files: `data/useradd.err`, `data/passwd`, `data/shadow`, `config/etc/group`, `config/etc/gshadow`.

**Integration role**
- Part of `shadow` failure-regression suite for `useradd`.
- Ensures transactional/rollback expectations when group-file update path fails, guarding against partial account creation or inconsistent auth databases.

**Risks / edge considerations**
- Exit code `10` is hardcoded; if upstream changes status mapping, test becomes brittle despite correct high-level behavior.
- Error message diff is exact; localization/text tweaks can cause false negatives.
- `LD_PRELOAD` behavior can vary across environments/security policies, making this test sensitive to runtime loader constraints.

**Study notes**
- Test validates both UX contract (status + error message) and state safety (no unintended file mutations).
- The explicit final `trap '' 0` avoids running failure trap after successful completion, showing careful harness control flow.

