# Research: sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/usermod.test

Source group: `group-007090-912491f09eb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config.txt`

- **Purpose**: Defines the initial group-membership state for user `foo` used by this test scenario.
- **Important symbols/configuration**:
  - `foo` has mixed membership/admin relationships across groups (`users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`).
  - Several lines explicitly encode split state between `/etc/group` vs `/etc/gshadow` (“only in ...”), which is important for consistency checks.
- **Dependencies**:
  - Consumed by test setup helpers (via `change_config` from shared test framework).
  - Relies on shadow test harness conventions for generating `/etc/group` and `/etc/gshadow`.
- **Integration role**:
  - Provides fixture complexity unrelated to subid removal itself, helping verify that `usermod -V/-W` operations do not regress group/admin metadata.
- **Risks / edge cases**:
  - Divergent `/etc/group` and `/etc/gshadow` entries can hide bugs if parsers normalize unexpectedly.
  - If fixture loading changes, this file’s “only in …” assumptions may silently stop being exercised.
- **Study notes**:
  - This fixture is a guard against collateral damage: test primarily targets subuid/subgid range editing while preserving account/group files.

### `sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/usermod.test`

- **Purpose**: End-to-end regression test that `usermod` can remove **partial middle segments** from existing subuid/subgid allocations.
- **Important symbols/configuration**:
  - `set -e`: fail fast.
  - Harness includes:
    - `. ../../common/config.sh`
    - `. ../../common/log.sh`
  - Lifecycle:
    - `save_config` -> `change_config` -> run command -> file comparisons -> `restore_config`.
    - `trap '...FAILURE...restore_config' 0` ensures cleanup on failure.
  - Core operation:
    - `usermod -V 100001-105999 -W 105000-109998 -V 205000-207000 foo`
    - Uses `-V`/`-W` multiple times to remove specific subuid/subgid intervals.
  - Verification:
    - `compare_file.pl` against expected fixtures for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Dependencies**:
  - `usermod` binary with `-V/-W` support.
  - Shared test utilities (`config.sh`, `log.sh`, `compare_file.pl`).
  - Expected-output fixtures under `config/` and `data/`.
- **Integration role**:
  - Part of shadow’s `tests/subids` suite; validates correctness of range subtraction logic and non-interference with other account databases.
- **Risks / edge cases**:
  - Assumes deterministic file formatting/order; benign formatting differences could fail test.
  - Multi-range removal in one invocation can mask which range handling failed unless expected files are diffed manually.
  - Trap on `EXIT` (`0`) is robust, but accidental early `trap '' 0` changes could leak modified system files in test environment.
- **Study notes**:
  - Key behavior under test is **partial interior removal**, not full-range deletion.
  - The broad file checks show intent: subid edits must be isolated and not mutate unrelated identity/group records.

