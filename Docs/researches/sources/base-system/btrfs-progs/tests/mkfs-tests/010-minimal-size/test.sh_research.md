# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/010-minimal-size/test.sh

Source group: `group-001103-177a0e50bd50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/010-minimal-size/test.sh`

### Purpose
Validates that `mkfs.btrfs`’s reported **minimum device size** is actually usable.  
For each option combination, it:
1. Intentionally formats a too-small device (`1M`) to force failure.
2. Parses the failure output for the reported minimal size.
3. Recreates the test device at that size and verifies mkfs + mount + umount succeed.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and env.
- `check_prereq mkfs.btrfs`, `check_prereq btrfs`: skips/fails early if binaries missing.
- `setup_root_helper`: configures privilege escalation for filesystem ops.
- `do_test()`:
  - `prepare_test_dev 1M`: create tiny test block image/device.
  - `run_mustfail_stdout ... "$TOP/mkfs.btrfs" -f "$@" "$TEST_DEV"`: expects mkfs failure and captures stdout.
  - `good_size=$(... grep -oP "(?<=is )\d+")`: extracts numeric minimal size from message.
  - Re-runs on `prepare_test_dev "$good_size"` then:
    - `run_check_mkfs_test_dev`
    - `run_check_mount_test_dev`
    - `run_check_umount_test_dev`
- Matrix coverage:
  - Nodesize `-n`: `4k, 8k, 16k, 32k, 64k`
  - Metadata profile `-m`: `single, dup`
  - Data profile `-d`: `single, dup`
  - Total cases: 5 × 2 × 2 = 20

### Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, mount/umount support.
- Test framework functions from `common` (device prep, logging, run wrappers, checks).
- Output format contract of `mkfs.btrfs` error text (must include pattern matching `is <number>`).

### Integration role
Acts as a regression guard in mkfs test suite for sizing logic across profile/nodesize combinations.  
Catches discrepancies where mkfs advertises a minimum size that later fails actual format/mount lifecycle.

### Risks / fragility
- **Parsing fragility**: `grep -oP "(?<=is )\d+"` is tightly coupled to English wording and PCRE availability.
- **Unit ambiguity**: extracted value is digits only; assumes `prepare_test_dev` interprets raw number consistently with mkfs output units.
- **stdout/stderr dependence**: relies on where mkfs emits the minimum-size message.
- **Environment sensitivity**: requires root-like operations and loop/device setup to behave consistently.

### Study notes
- If this test starts failing after message changes, inspect mkfs minimum-size diagnostics first.
- Consider hardening extraction (e.g., structured output or more explicit unit parsing) if portability issues appear.
- Good candidate for tracking behavior changes when defaults or profile constraints evolve in `mkfs.btrfs`.

