# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/032-zoned-reset/test.sh

Source group: `group-001125-4740a7cd4b3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/032-zoned-reset/test.sh`

**Purpose**
- Validates `mkfs.btrfs` behavior on zoned block devices, specifically zone-reset handling and detection of active zones outside the requested filesystem size range.
- Confirms that mkfs can clear/reset a previously written last zone when formatting full device, and correctly rejects formatting a reduced range when an out-of-range zone is still active.

**Important symbols / configuration**
- `check_global_prereq blkzone`: requires `blkzone` userspace tool.
- `setup_nullbdevs 1 128 4`: creates one null block zoned device, 128 MiB total, 4 MiB zones (32 zones).
- `TEST_DEV="${nullb_devs[1]}"`: target device from harness-created array.
- `last_zone_sector=$(( 4 * 31 * 1024 * 1024 / 512 ))`: sector offset of zone index 31 (last zone).
- mkfs invocation uses `-m single -d single` for broad kernel compatibility.
- Reduced-size mkfs uses `-b $(( 4 * 31 ))M` to exclude final 4 MiB zone.

**Dependencies**
- Test harness from `"$TEST_TOP/common"`: provides helpers (`run_check`, `run_mayfail`, `_fail`, setup/cleanup helpers, privilege wrapper).
- External tools: `dd`, `blkzone`, `grep`, and `mkfs.btrfs` binary at `"$TOP/mkfs.btrfs"`.
- Requires root-capable helper via `setup_root_helper` and zoned null_blk support.

**Integration role**
- Part of `mkfs-tests` regression coverage for zoned-device correctness.
- Exercises both success and intentional-failure paths:
  1. Full-device mkfs should leave last zone empty.
  2. Reduced-range mkfs should fail if excluded zone is active.
  3. Reduced-range mkfs may proceed when excluded zone is “finished” (non-empty check retained).

**Risks / edge cases**
- Relies on textual `blkzone report` marker `'(em)'`; output format changes could break test parsing.
- Comment typos (“lat zone”) indicate minor maintainability noise.
- Behavior may vary across kernel versions/zoned semantics; test already mitigates partially by using `single` profiles.
- Uses random writes (`/dev/urandom`) though content randomness is irrelevant; only zone state matters.

**Study notes**
- The test distinguishes zone state transitions through partial vs full writes to final zone and then mkfs outcomes.
- Key logic pattern: write zone state → run mkfs with/without excluded range → assert zone emptiness/non-emptiness via `blkzone report`.
- Good reference for understanding mkfs preflight checks against active zones outside target FS boundaries.

