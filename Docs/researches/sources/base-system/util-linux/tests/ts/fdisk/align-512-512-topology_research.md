# Research: sources/base-system/util-linux/tests/ts/fdisk/align-512-512-topology

Source group: `group-009421-4c4e88f22f91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/fdisk/align-512-4K`
- **Purpose**: Verifies `fdisk` partition placement/alignment on a 50MiB SCSI debug disk with 512-byte logical sectors and 4K physical topology (`physblk_exp=3`), expecting alignment to optimal I/O boundaries.
- **Important symbols/config**: `TS_DESC="align 512/4K"`, `ts_scsi_debug_init dev_size_mb=50 sector_size=512 physblk_exp=3`, scripted `fdisk` session creates primary/extended/logical partitions, then reads `/sys/block/.../alignment_offset`.
- **Dependencies**: `functions.sh`, `TS_CMD_FDISK`, root privileges, `udevadm`, kernel `scsi_debug`, sysfs block topology files.
- **Integration role**: Regression test for topology-aware alignment logic in interactive `fdisk` MBR workflows.
- **Risks**: Relies on kernel/device behavior and udev timing; fragile if partition naming/sysfs format changes.
- **Study notes**: Key assertion is indirect (captured offsets in output for golden comparison), not explicit inline checks.

### `sources/base-system/util-linux/tests/ts/fdisk/align-512-4K-63`
- **Purpose**: Same base scenario as above but adds a non-zero `alignment_offset` style topology via `lowest_aligned=7`.
- **Important symbols/config**: `TS_DESC="align 512/4K +alignment_offset"`, `ts_scsi_debug_init ... lowest_aligned=7`.
- **Dependencies**: Same as `align-512-4K`.
- **Integration role**: Ensures `fdisk` handles topology offsets, not just optimal I/O size.
- **Risks**: High dependence on scsi_debug parameter semantics and sysfs representation.
- **Study notes**: Valuable pair with `align-512-4K`; compare output deltas to isolate offset handling.

### `sources/base-system/util-linux/tests/ts/fdisk/align-512-4K-md`
- **Purpose**: Tests alignment propagation through MD RAID0 (metadata 0.90) built from two aligned partitions.
- **Important symbols/config**: `TS_DESC="align 512/4K +MD"`, `ts_check_prog "mdadm"`, `TS_KNOWN_FAIL="yes"` (references rhbz#182625), creates md device `md8`, partitions md device, records alignment offsets from `/sys/block/md8/md8p{1,2}`.
- **Dependencies**: `mdadm`, root, udev, scsi_debug, `fdisk`, locking via `ts_lock "md"`.
- **Integration role**: Covers multi-layer block stack behavior (disk -> partitions -> md -> partitions).
- **Risks**: Known flaky/failing path due to mdadm/kernel compatibility; hardcoded md name can collide outside harness isolation.
- **Study notes**: Good example of test harness resource locking and known-failure annotation strategy.

### `sources/base-system/util-linux/tests/ts/fdisk/align-512-512`
- **Purpose**: Validates default 1MiB alignment behavior on plain 512/512 device **without topology hints**.
- **Important symbols/config**: Uses loop device via `ts_device_init 50`; scripted MBR partition creation; does `p` then `q` (no explicit write).
- **Dependencies**: `ts_check_losetup`, `fdisk`, functions harness.
- **Integration role**: Baseline/no-topology counterpart to topology-aware alignment tests.
- **Risks**: Since script exits via `q` after `p`, expectations depend on whether prior actions were persisted in this interaction path.
- **Study notes**: Contrast with scripts that explicitly `w`; useful when analyzing write/quit semantics in tests.

### `sources/base-system/util-linux/tests/ts/fdisk/align-512-512-topology`
- **Purpose**: Tests alignment on 512-sector device with topology exposed (but no 4K physblk override), targeting optimal-I/O alignment path.
- **Important symbols/config**: `TS_DESC="align 512/512 +topology"`, `ts_scsi_debug_init dev_size_mb=50 sector_size=512`, collects partition `alignment_offset`.
- **Dependencies**: root, scsi_debug, `fdisk`, udev, sysfs offsets.
- **Integration role**: Intermediate case between no-topology and explicit 4K topology tests.
- **Risks**: Environmental dependence on kernel defaults for topology fields.
- **Study notes**: Same partition script as other alignment tests; only topology init differs, making it good for A/B comparisons.

### `sources/base-system/util-linux/tests/ts/fdisk/bsd`
- **Purpose**: Exercises nested BSD disklabel creation/manipulation inside DOS partition type `a5` (FreeBSD).
- **Important symbols/config**: Extensive `FDISK_CMD_*` scripted macros; runtime-derived expected suffix uses `BYTE_ORDER`, `ARCH`, `BSD_LABELSECTOR`, `BSD_LABELOFFSET`, and optional `_alpha`.
- **Dependencies**: `fdisk`, `hexdump`, helper `sysinfo`, `uname`, `sed`, harness image tooling.
- **Integration role**: Cross-architecture regression coverage for BSD label offsets/endianness and nested-table commands (`b` submenu).
- **Risks**: Architecture-conditional expected files increase maintenance; brittle prompt/output filtering (`sed` strips banners).
- **Study notes**: Strong reference for how util-linux tests encode arch/endianness variability into `TS_EXPECTED`.

### `sources/base-system/util-linux/tests/ts/fdisk/gpt`
- **Purpose**: End-to-end GPT workflow test: create label, create/delete partitions, change types (number + UUID), recover from corrupted primary/backup headers.
- **Important symbols/config**: Subtests via `ts_init_subtest`; destructive corruption with `dd` at LBA1 and last LBA; helper `print_layout` logs `fdisk -l`.
- **Dependencies**: `fdisk`, `dd`, harness subtest framework.
- **Integration role**: Broad GPT behavior regression, including repair/write-back handling after metadata damage.
- **Risks**: `print_layout` calls `ts_fdisk_clean`, so side effects between subtests must match harness semantics; corruption offsets assume 10MiB image geometry.
- **Study notes**: Important for validating GPT self-healing paths without external tools.

### `sources/base-system/util-linux/tests/ts/fdisk/gpt-resize`
- **Purpose**: Verifies GPT alternate LBA/backup header adjustment after backing file grows and loop capacity is refreshed.
- **Important symbols/config**: Creates initial GPT via `sfdisk`, extends backing file with `dd oflag=append`, runs `losetup --set-capacity`, then `fdisk` creates new partition in added space.
- **Dependencies**: root, `fdisk`, `sfdisk`, `dd`, `losetup`, udev settle.
- **Integration role**: Resize-path regression connecting kernel loop capacity updates with GPT metadata relocation.
- **Risks**: Timing-sensitive around udev and loop re-read; depends on `losetup --output BACK-FILE` support.
- **Study notes**: Clear reproduction recipe for “disk grew under GPT” scenario.

### `sources/base-system/util-linux/tests/ts/fdisk/id`
- **Purpose**: Checks MBR disk identifier setting via expert menu (`x -> i`) and listing output.
- **Important symbols/config**: `FDISK_CMD_ID1`, `FDISK_CMD_ID2`; arch-specific expected extension for sparc.
- **Dependencies**: `fdisk`, `uname`, grep.
- **Integration role**: Focused regression on deterministic DOS disk ID handling/output.
- **Risks**: Output parsing tied to line containing `identifier`; platform-specific default label differences.
- **Study notes**: Minimal, targeted test; good entry point for MBR metadata behavior.

### `sources/base-system/util-linux/tests/ts/fdisk/mbr-dos-mode`
- **Purpose**: Exercises MBR operations under explicit DOS-compat cylinder mode (`--compatibility=dos --units=cylinders`), including primary/extended/logical lifecycle and reordering effects.
- **Important symbols/config**: Many scripted command macros; `FDISK_OPTIONS="--cylinders 1024 --compatibility=dos --units=cylinders"`; frequent `ts_image_md5sum` snapshots.
- **Dependencies**: `fdisk`, helper `md5`, harness image APIs.
- **Integration role**: Regression suite for legacy DOS-mode behavior and deterministic on-disk changes.
- **Risks**: Comment notes image enlargement due to out-of-range logical partitions; this can surprise external consumers if reused outside harness.
- **Study notes**: MD5 checkpoints are central: they detect silent binary-layout regressions beyond printed tables.

### `sources/base-system/util-linux/tests/ts/fdisk/mbr-logical-ebr-gap`
- **Purpose**: Validates reservation of an EBR gap when placing logical partitions in extended partition space.
- **Important symbols/config**: 1GiB image; scripted explicit sector starts/ends; inline assertion comment expects L2 shift from `788480` to `790528` (+2048 sectors).
- **Dependencies**: `fdisk`, harness image setup.
- **Integration role**: Guards a precise MBR/EBR allocation invariant.
- **Risks**: Single-scenario hardcoded geometry; fragile if default alignment policies change globally.
- **Study notes**: High-signal targeted regression; check output of `fdisk -x` for the exact start sector.

### `sources/base-system/util-linux/tests/ts/fdisk/mbr-nondos-mode`
- **Purpose**: Broad MBR workflow in non-DOS mode: primary/extended/logical create/delete, active flag, edge placement.
- **Important symbols/config**: Skips sparc; deterministic ID init sequence (`FDISK_CMD_INIT` before/after label) to stabilize hashes; multiple subtests with md5+layout.
- **Dependencies**: `fdisk`, helper `md5`, `uname`, harness subtests.
- **Integration role**: Complements DOS-mode test to detect behavior drift in default modern mode.
- **Risks**: Subtest `"extended-delete"` explicitly switches options (`-c=dos -u=cylinders`) inside non-dos suite, which can complicate interpretation.
- **Study notes**: Includes “first-sector-at-end” scenario, useful for checking allocation ordering when first partition is placed near disk end.

### `sources/base-system/util-linux/tests/ts/fdisk/mbr-sort`
- **Purpose**: Tests expert-mode partition sorting (`x -> f`) for out-of-order primary and logical partitions.
- **Important symbols/config**: Explicit sector ranges for unsorted creation; `FDISK_CMD_EXPERT_SORT="x\nf\nr\n"`.
- **Dependencies**: `fdisk`, harness image APIs.
- **Integration role**: Regression for canonicalization/reindexing behavior in MBR layouts.
- **Risks**: Relies on exact list-details output and stable expert command semantics.
- **Study notes**: Good reference for constructing intentionally disordered MBR tables.

### `sources/base-system/util-linux/tests/ts/fdisk/oddinput`
- **Purpose**: Negative/robustness tests for invalid inputs and error reporting normalization.
- **Important symbols/config**: Tests empty image listing, nonexistent path, too-small file; normalizes host-dependent strings via `sed` and `TS_HELPER_STRERROR` (`ENOENT`, `EINVAL` replacement).
- **Dependencies**: `fdisk`, helper `md5`, helper `strerror`, `sed`, file I/O.
- **Integration role**: Ensures stable, comparable diagnostics across environments.
- **Risks**: String-based postprocessing may miss new message formats/localization differences.
- **Study notes**: Demonstrates best practice for portable expected-output tests: scrub absolute paths and localized strerror text.

### `sources/base-system/util-linux/tests/ts/fdisk/resize`
- **Purpose**: Tests interactive partition resize command (`e`) on GPT partitions with max-growth and explicit size units.
- **Important symbols/config**: Helper `test_fdisk()` wraps `fdisk --noauto-pt`; sequence resizes to max, then fixed `4K`, then `8S`.
- **Dependencies**: `fdisk`, harness image utilities.
- **Integration role**: Coverage for newer resize UX and unit parsing in `fdisk`.
- **Risks**: Behavior can vary if resize command semantics or default alignment rounding changes.
- **Study notes**: Compact scenario set that covers both automatic-max and explicit-unit resizing.

### `sources/base-system/util-linux/tests/ts/fdisk/sunlabel`
- **Purpose**: Tests Sun disklabel workflows: label init, partition create/delete, sysid changes, readonly/mountable toggles.
- **Important symbols/config**: `FDISK_CMD_INIT="s\n"`, delete-all macro for partitions 1-8, `FDISK_OPTIONS="--heads 1 --sectors 63 --units=cylinders"`, md5 checkpoints.
- **Dependencies**: `fdisk`, helper `md5`, harness image utilities.
- **Integration role**: Non-MBR/GPT label regression coverage, especially Solaris/Sun-style metadata handling.
- **Risks**: Cylinder/head/sector assumptions are fixed; output and behavior may vary across builds/platform defaults.
- **Study notes**: Uses deterministic geometry/options to keep golden output stable for niche label type behavior.

