# Research: sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/useradd.test

Source group: `group-006913-56f507ae1385`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config.txt`

### Purpose
Defines the scenario baseline for a shadow test case: adding a user to a group that is **already split** (group membership spread across multiple group-file entries due to member limits).

### Important symbols / configuration
- Comments document known credentials for test accounts (`root`, `myuser`), but no active testsuite password line is set.
- Scenario note: `user foo, in group users` indicates expected pre-test identity/group topology.
- This file appears descriptive/fixture-oriented rather than executable.

### Dependencies
- Consumed indirectly by test harness utilities sourced in the shell test (`config.sh` / `change_config` / fixture setup paths).
- Relies on surrounding test directory conventions for interpreting fixture text.

### Integration role
Acts as test metadata/seed description for `useradd.test`, helping establish preconditions before mutation and file comparisons.

### Risks
- Human-readable only; if harness parsing expectations change, comments/phrasing may drift from actual setup.
- Password hints in plaintext comments are acceptable in test fixtures but should never leak into production-like assets.

### Study notes
- Confirm how `change_config` ingests this file (if parsed vs informational only).
- Compare with sibling split-group tests to see exact “already split” encoding in actual `data/group` fixture.

---

## `sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/useradd.test`

### Purpose
End-to-end regression test verifying `useradd -G foo foo4` behaves correctly when target group `foo` is already split, and that core account databases remain in expected state.

### Important symbols / configuration
- `set -e`: fail-fast behavior on any command error.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config` / `change_config`: harness-managed system file backup/fixture activation.
- `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit unless explicitly cleared.
- Assertion mechanism: `../../common/compare_file.pl` compares expected fixtures (`data/passwd`, `data/group`, `data/shadow`, `data/gshadow`) with live `/etc/*` files.

### Dependencies
- Shell runtime (`/bin/sh`), shadow utilities (`useradd`).
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator utility: `../../common/compare_file.pl`.
- Fixture files under local `data/`.

### Integration role
Part of shadow’s split-group test suite validating user/group management correctness under non-trivial group-file layouts; protects against regressions in group member insertion logic and file update side effects.

### Risks
- Mutates real `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`; requires isolated test environment and root privileges.
- Trap only handles shell exit path; abrupt process termination outside shell control could leave altered state.
- Determinism depends on fixture isolation and no concurrent account-management operations.

### Study notes
- Inspect `data/group` to see exact expected split-group representation after adding `foo4`.
- Review `change_config` implementation to understand whether it swaps full files or edits in place.
- Cross-check adjacent split-group tests to map boundary conditions (already split vs split-on-add behavior).

