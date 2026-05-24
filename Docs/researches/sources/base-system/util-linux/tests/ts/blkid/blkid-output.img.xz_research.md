# Research: sources/base-system/util-linux/tests/ts/blkid/blkid-output.img.xz

Source group: `group-009395-5248c6c7671c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/blkid/blkid-output.img.xz`
- **Purpose:** Compressed binary fixture used by the `output` test to validate blkid output formatting modes.
- **Important symbols/configuration:** XZ-compressed `.img` test artifact; consumed via `xz -dc`.
- **Dependencies:** `xz`, `blkid` test harness.
- **Integration role:** Deterministic input image for `--probe` and cache-path output comparisons.
- **Risks:** Binary fixture is opaque in-source; corruption or accidental regeneration can silently invalidate expected outputs.
- **Study notes:** Treat as golden input; inspect via decompression/hexdump only when output tests fail unexpectedly.

### `sources/base-system/util-linux/tests/ts/blkid/cache`
- **Purpose:** Validates blkid cache population and garbage collection behavior.
- **Important symbols/configuration:** `BLKID_FILE`, `TS_LODEV`, `ts_device_init/deinit`, `--garbage-collect`, fixed swap UUIDs.
- **Dependencies:** root, `blkid`, `mkswap`, loop devices, shared `functions.sh`.
- **Integration role:** Exercises libblkid cache lifecycle (write, read, stale entry removal).
- **Risks:** Relies on cache internals and loop-device timing; host differences can make GC checks flaky.
- **Study notes:** Note explicit workaround for empty `bic_devs` path before GC, referencing `save.c::blkid_flush_cache()` behavior.

### `sources/base-system/util-linux/tests/ts/blkid/dm-err`
- **Purpose:** Checks blkid behavior on a device-mapper target that always returns I/O errors.
- **Important symbols/configuration:** `dmsetup create ... error`, `--probe --output udev`, captures return code.
- **Dependencies:** root, `dmsetup`, `udevadm`, `blkid`.
- **Integration role:** Negative-path robustness test for probing unreadable mapper devices.
- **Risks:** Container environments may fail to create block node (`TRAVIS`/LXD special-case skip).
- **Study notes:** Good reference for expected non-crash behavior under device read failures.

### `sources/base-system/util-linux/tests/ts/blkid/low-probe`
- **Purpose:** Runs low-level superblock probing across many compressed filesystem images.
- **Important symbols/configuration:** `images-fs/*.img.xz`, multi-session naming convention (`-multi-...`), `--hint session_offset=`.
- **Dependencies:** `blkid`, `xz`, `awk`, `sed`, harness subtests.
- **Integration role:** Broad regression coverage for signature detection and session-offset probing.
- **Risks:** Filename parsing is convention-based; unusual names/spaces can break `for img in $(find ...)`.
- **Study notes:** Multi-session offsets are interpreted in 2048-sector units and converted to byte-sector offsets via arithmetic.

### `sources/base-system/util-linux/tests/ts/blkid/lowprobe-pt`
- **Purpose:** Validates partition-table probing helper over compressed partition images.
- **Important symbols/configuration:** `TS_HELPER_PARTITIONS`, `images-pt/*.img.xz`, per-image subtests.
- **Dependencies:** `xz`, helper test binary/script from harness, filesystem image fixtures.
- **Integration role:** Complements `low-probe` by focusing on partition metadata, not FS signatures.
- **Risks:** Silent no-op if image directory is empty/missing (find stderr redirected).
- **Study notes:** Output is helper-defined, so failures may originate in helper behavior rather than blkid CLI directly.

### `sources/base-system/util-linux/tests/ts/blkid/md-raid0-whole`
- **Purpose:** Tests blkid probing of members from an MD RAID0 array created from whole loop disks.
- **Important symbols/configuration:** `mdadm --metadata=0.90 --level=0`, partitioning MD device via `fdisk`, `TS_KNOWN_FAIL=yes`.
- **Dependencies:** root, `mdadm`, loop setup, `fdisk`, `blkid`, `udevadm`.
- **Integration role:** Covers RAID metadata detection interactions with partitioned MD arrays.
- **Risks:** Marked known-fail (mdadm 4.1 note); kernel/mdadm behavior drift may change outcomes.
- **Study notes:** Script probes “first” and “second” member using `$DEVICE1` both times (possible copy/paste gap in member coverage).

### `sources/base-system/util-linux/tests/ts/blkid/md-raid1-part`
- **Purpose:** Tests blkid detection for RAID1 built from partitions on one scsi_debug disk.
- **Important symbols/configuration:** `ts_scsi_debug_init`, deterministic disk ID rewrite in `fdisk` expert mode, UUID/maj:min normalization.
- **Dependencies:** root, `mdadm`, `fdisk`, `blkid`, `udevadm`, scsi_debug support.
- **Integration role:** Validates metadata visibility across whole disk and member partitions with RAID1 metadata 0.90.
- **Risks:** Known-fail marker; depends on kernel modules and udev timing.
- **Study notes:** Post-processing replaces unstable fields (`ID_FS_UUID*`, `ID_PART_ENTRY_DISK`) to keep expected outputs stable.

### `sources/base-system/util-linux/tests/ts/blkid/md-raid1-whole`
- **Purpose:** Similar to RAID0 test, but RAID1 over whole loop disks with partitions created on MD device.
- **Important symbols/configuration:** `mdadm --level=1 --metadata=0.90`, `ts_fdisk_clean`, normalization of min I/O size and UUID lines.
- **Dependencies:** root, `mdadm`, loop setup, `fdisk`, `blkid`, `udevadm`.
- **Integration role:** Ensures blkid behavior stays consistent across mirrored array member probing.
- **Risks:** Known-fail status; kernel-version-dependent topology fields require output scrubbing.
- **Study notes:** Also probes `$DEVICE1` twice for first/second member labels, so second-member-specific behavior is not actually exercised.

### `sources/base-system/util-linux/tests/ts/blkid/offset`
- **Purpose:** Verifies probing a filesystem inside a raw device via explicit `--offset` and `--size`.
- **Important symbols/configuration:** GPT via `sfdisk`, ext2 on partition 2, offsets from `/sys/block/.../start,size`, `partx --delete`.
- **Dependencies:** root, `sfdisk`, `partx`, `mkfs.ext2`, `blkid`, scsi_debug, sysfs.
- **Integration role:** Tests non-partition-table probing path where caller supplies exact region bounds.
- **Risks:** Heavily dependent on sysfs layout and exact device naming (`${DEVNAME}2`).
- **Study notes:** Flow proves blkid can still identify FS after kernel partition entries are removed, using manual geometry.

### `sources/base-system/util-linux/tests/ts/blkid/options`
- **Purpose:** Exercises multiple blkid CLI option paths (`--label`, `--list-filesystems`, `--list-one`, matching options).
- **Important symbols/configuration:** Loop swap image with fixed label/UUID; subtests emit `"ok"` on pass conditions.
- **Dependencies:** root, `blkid`, `mkswap`, loop setup, `grep`, `wc`.
- **Integration role:** CLI surface regression test for selection/matching/listing features.
- **Risks:** Assertions are minimal (mostly existence/line-count checks), so semantic regressions can slip through.
- **Study notes:** Useful quick matrix of option behavior but not deep content validation.

### `sources/base-system/util-linux/tests/ts/blkid/output`
- **Purpose:** Validates formatting consistency across blkid output modes in probe and cached paths.
- **Important symbols/configuration:** Local `_blkid()` wrapper, private `--cache-file`, formats: `value udev export full device json`.
- **Dependencies:** `blkid`, `xz`, fixture image `blkid-output.img.xz`.
- **Integration role:** Core output-contract test for multiple presentation formats and cache interaction.
- **Risks:** Shared fixture can mask format-specific edge cases if input is too simple.
- **Study notes:** Path stripping (`sed`) avoids environment-specific output path drift.

### `sources/base-system/util-linux/tests/ts/blkid/pt-details`
- **Purpose:** Tests showing vs hiding partition detail fields with `--no-part-details`.
- **Important symbols/configuration:** GPT with explicit partition names/UUIDs; subtests `hide` and `show`; aggressive output sanitization via `sed`.
- **Dependencies:** root, `sfdisk`, `blkid`, `udevadm`, scsi_debug.
- **Integration role:** Confirms part-detail toggling in probe output.
- **Risks:** `sed -i` runs on whole `$TS_OUTPUT`, so later normalization may also alter earlier subtest lines.
- **Study notes:** Sanitization replaces paths and quoted strings to stabilize diffs but reduces forensic detail.

### `sources/base-system/util-linux/tests/ts/blkid/topology`
- **Purpose:** Verifies `blkid --info --output udev` topology fields on disk and partition.
- **Important symbols/configuration:** DOS label creation on loop device; normalizes volatile `ID_FS_DISKSEQ`.
- **Dependencies:** root, loop setup, `sfdisk`, `blkid`.
- **Integration role:** Ensures topology/info reporting remains stable enough for udev-style consumers.
- **Risks:** Depends on loop partition naming (`$TS_LODEV` + `p1`) and kernel loop-partscan behavior.
- **Study notes:** Sorting output plus diskseq masking is key to cross-kernel reproducibility.

### `sources/base-system/util-linux/tests/ts/blkid/usages`
- **Purpose:** Tests `--usages` filtering (`filesystem`, `other`, `crypto`, `raid` and negations).
- **Important symbols/configuration:** Decompresses four fixture images (ext4/swap/luks2/mdraid); per-usage subtests.
- **Dependencies:** `blkid`, `xz`, fixture set in `images-fs`.
- **Integration role:** Validates category-based probe filtering logic and negative filters (`nofilesystem`, etc.).
- **Risks:** Output checks are mostly observational; no strict pass/fail assertions for some negative cases.
- **Study notes:** Path scrubbing for positive cases improves portability; negative-case expectations should be reviewed in expected-output baselines.

