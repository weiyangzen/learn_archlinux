# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/026-extent-tree-to-bgt/test.sh

Source group: `group-001119-c9ecb6f60668`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/026-extent-tree-to-bgt/test.sh`

### Purpose
Validates **round-trip metadata format conversion** on a Btrfs test device:
1. Create filesystem **without** block-group-tree (`-O ^block-group-tree`).
2. Mount/write small data (`dd` 1 MiB) to ensure non-empty state.
3. Convert to block-group-tree (`btrfstune --convert-to-block-group-tree`), inspect, and run `btrfs check`.
4. Convert back (`--convert-from-block-group-tree`), inspect again, and run `btrfs check`.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and env.
- `setup_root_helper`, `prepare_test_dev`: root/sudo setup + disposable test block device prep.
- `run_check_*` wrappers: enforce command success and consistent test error handling.
- `run_check_mkfs_test_dev -O ^block-group-tree`: explicit feature toggle baseline.
- Paths/tool vars:
  - `$TOP/btrfs`, `$TOP/btrfstune` (built binaries under test)
  - `$TEST_DEV` (device), `$TEST_MNT` (mountpoint), `$SUDO_HELPER` (privilege wrapper)

### Dependencies
- Test framework from `common` (functions + env vars above).
- Btrfs userland binaries with:
  - `inspect-internal dump-tree`
  - `inspect-internal dump-super`
  - `check`
  - `btrfstune` conversion flags.
- Root-capable environment with mount/umount and block device access.
- `dd` from coreutils.

### Integration role
- Located in `mkfs-tests`, but functionally covers **post-mkfs metadata evolution** and compatibility.
- Serves as a regression gate for conversion logic between legacy extent-tree representation and block-group-tree representation.
- Uses low-level dumps before/after conversion to aid failure triage in CI logs.

### Risks / fragility
- No explicit assertions on dump content; correctness is inferred from command success + `btrfs check`.
- `btrfs check` may miss subtle semantic regressions that do not violate current checker rules.
- Small workload (`dd` 1 MiB) gives limited metadata diversity; edge cases may remain untested.
- Relies on helper setup correctness; failures in harness/device prep can mask conversion behavior.

### Study notes
- The test emphasizes **operational integrity** (convertibility + consistency check) over structural diff validation.
- `_log` markers (`AFTER CONVERSION`, `BACK CONVERSION`) delimit phases for easier log parsing.
- Good follow-up research target: neighboring mkfs tests for stronger invariant checks or richer post-conversion workload patterns.

