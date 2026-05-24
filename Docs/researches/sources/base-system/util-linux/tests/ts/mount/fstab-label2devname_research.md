# Research: sources/base-system/util-linux/tests/ts/mount/fstab-label2devname

Source group: `group-009478-03e8c6500b48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/mount/complex`
- **Purpose**: Exercises complex mount state transitions using new fd-based mount API semantics: bind/private setup, move, VFS-vs-FS ro/rw split, remount, shared bind.
- **Important symbols/config**: `TS_CMD_MOUNT`, `TS_CMD_FINDMNT`, `ts_init_subtest`, `VFS-OPTIONS`, `FS-OPTIONS`, `PROPAGATION`; requires mount `--version` containing `fd-based`.
- **Dependencies**: root, loop device, `mkfs.ext2`, `findmnt`, `udevadm`; util-linux test harness `functions.sh`.
- **Integration role**: High-value regression test for libmount behavior across mount API operations and option layering.
- **Risks**: Kernel/version differences in VFS/FS option reporting; propagation behavior can be namespace-sensitive; logs via `ts_log` may allow partial failures without hard stop.
- **Study notes**: Good reference for expected ordering effects (`--move --options ro` then `remount,ro`), and for checking split between kernel mount flags and filesystem superblock flags.

### `sources/base-system/util-linux/tests/ts/mount/devname`
- **Purpose**: Verifies mount/umount by direct device path and mtab visibility.
- **Important symbols/config**: `DEVICE=$TS_LODEV`, `MTAB_FILE=/proc/mounts`, regex grep checks around device token.
- **Dependencies**: root, losetup, `mkfs.ext2`, mount/umount binaries.
- **Integration role**: Baseline device-name path resolution test in non-fstab flow.
- **Risks**: `/proc/mounts` parsing assumptions; whitespace/escaping edge cases not deeply covered.
- **Study notes**: Distinguishes harness fatal checks (`ts_die`) from soft output logging around grep mismatch.

### `sources/base-system/util-linux/tests/ts/mount/dm-verity`
- **Purpose**: Tests mounting dm-verity-protected image via `verity.roothash` and `verity.roothashfile`.
- **Important symbols/config**: `veritysetup format/create`, `HASH_DEVICE`, `ROOT_HASH_FILE`, mount options `verity.hashdevice=`, `verity.roothash=`, `verity.roothashfile=`.
- **Dependencies**: root, `mksquashfs`, `veritysetup`, `dmsetup`, build config `HAVE_CRYPTSETUP`.
- **Integration role**: Validates util-linux mount option plumbing for integrity-protected devices.
- **Risks**: Environment fragility (dm, cryptsetup support); parsing `Root hash:` output can break if format changes.
- **Study notes**: Demonstrates end-to-end verity lifecycle in test scope: image -> hash metadata -> mapped device -> mount.

### `sources/base-system/util-linux/tests/ts/mount/fallback`
- **Purpose**: Confirms mount fallback behavior when specific new syscalls (`open_tree`, `fsopen`, `mount_setattr`) are forced to `ENOSYS`.
- **Important symbols/config**: `TS_CMD_ENOSYS`, `ts_check_enosys_syscalls`, subtests for bind, fs-type fallback, subdir mount, remount and propagation change fallback.
- **Dependencies**: root, loop device, `mkfs.ext2`, `findmnt`, syscall-fault helper from harness.
- **Integration role**: Guards compatibility path from new mount API to legacy syscalls.
- **Risks**: Depends on accurate syscall interception; may miss subtle semantic divergences if command succeeds via alternate path.
- **Study notes**: Useful for understanding util-linux “try-new-API then fallback” decision points.

### `sources/base-system/util-linux/tests/ts/mount/fslists`
- **Purpose**: Verifies `--types` parsing for single/multiple/negative/patterned filesystem lists and fstab-sourced type lists.
- **Important symbols/config**: `--types ext2`, `foo,bar,ext2`, `--internal-only`, negative list in `type-pattern-neg`.
- **Dependencies**: root, losetup, `mkfs.ext2`.
- **Integration role**: Parser/selection regression coverage for filesystem candidate lists.
- **Risks**: Uses synthetic types (`foo`, `bar`) and internal mode; behavior may differ from real helper dispatch paths.
- **Study notes**: `type-pattern-neg` intentionally expects failure (`device unexpectedly mounted` if incorrect).

### `sources/base-system/util-linux/tests/ts/mount/fstab-all`
- **Purpose**: Exercises `mount --all` with custom fstab: full mount, type filter, negative type filter, option filter, option override, relative fstab path, target prefix.
- **Important symbols/config**: `ts_scsi_debug_init`, generated partitions/fs, `--all --fstab`, `--types`, `--test-opts`, `--target-prefix`, `X-mount.mkdir`.
- **Dependencies**: root, `fdisk`, `mkfs.ext2/ext4`, scsi_debug kernel support.
- **Integration role**: Broad integration test for fstab iteration and global filtering/overrides.
- **Risks**: Heavy kernel/module dependence; partial assertions (many `ts_log` instead of hard fail).
- **Study notes**: Good map of `mount -a` option interactions and prefix-remapping semantics.

### `sources/base-system/util-linux/tests/ts/mount/fstab-bind`
- **Purpose**: Validates bind mount entry from fstab (`fs=none`, opts include `bind`).
- **Important symbols/config**: `ts_fstab_add $MY_SOURCE $TS_MOUNTPOINT "none" "bind,default,noauto"`.
- **Dependencies**: root, non-docker environment, `findmnt`.
- **Integration role**: Confirms fstab parser and bind handling without explicit CLI `--bind`.
- **Risks**: Option string includes `default` (not `defaults`), relying on parser tolerance.
- **Study notes**: Minimal focused test on source/target resolution via fstab target argument.

### `sources/base-system/util-linux/tests/ts/mount/fstab-broken`
- **Purpose**: Ensures mount behavior with malformed fstab-like entry (`tmpd` typo), both single mount and `--all`.
- **Important symbols/config**: manual `ts_fstab_open` + raw line append, mountpoint checks via `findmnt --kernel`.
- **Dependencies**: root, non-docker.
- **Integration role**: Robustness test against imperfect fstab data and legacy mtab cleanup path.
- **Risks**: Ambiguous expected outcome (“OK” if mounted) can hide whether typo was ignored or tolerated unexpectedly.
- **Study notes**: Includes compatibility cleanup for old mtab systems via `/bin/umount --fake`.

### `sources/base-system/util-linux/tests/ts/mount/fstab-btrfs`
- **Purpose**: Tests btrfs subvolume mounting via fstab using both `btrfs` and `auto` fs types, plus bind mounts from subvol roots/subdirs.
- **Important symbols/config**: `subvol=`, `subvolid=`, computed `DEFAULT_SUBVOLID`/`NON_DEFAULT_SUBVOLID`, double `mount --all` idempotency check.
- **Dependencies**: root, losetup, `mkfs.btrfs`, `btrfs` tool with `inspect-internal rootid`.
- **Integration role**: Complex fstab resolution coverage for btrfs-specific semantics.
- **Risks**: Sensitive to btrfs CLI output and kernel support; script complexity increases brittleness.
- **Study notes**: Strong example of preparing realistic nested subvol topology before mount assertions.

### `sources/base-system/util-linux/tests/ts/mount/fstab-devname`
- **Purpose**: Tests fstab lookup by mountpoint and by device-name argument.
- **Important symbols/config**: `ts_fstab_add $DEVICE`, subtests `mountpoint` and `device-name`.
- **Dependencies**: root, losetup, `mkfs.ext2`.
- **Integration role**: Basic fstab path matching matrix for device identifiers.
- **Risks**: Minimal post-conditions beyond mounted presence.
- **Study notes**: Complements non-fstab `devname` by ensuring resolver parity.

### `sources/base-system/util-linux/tests/ts/mount/fstab-devname2label`
- **Purpose**: Ensures fstab `LABEL=...` entry can be targeted by passing raw device argument.
- **Important symbols/config**: `LABEL=testMountD2L`, `mkfs.ext2 -L`, `ts_fstab_add "LABEL=$LABEL"`, `ts_udevadm_settle`.
- **Dependencies**: root, losetup, ext2 tools, udev availability.
- **Integration role**: Cross-identifier resolution (device arg matches label-based fstab entry).
- **Risks**: Udev timing/races if symlinks not settled.
- **Study notes**: Good for tracing libblkid + fstab matching behavior.

### `sources/base-system/util-linux/tests/ts/mount/fstab-devname2uuid`
- **Purpose**: Same pattern as above, but with `UUID=` fstab entry and device CLI arg.
- **Important symbols/config**: `UUID=$(ts_uuid_by_devname ...)`, `ts_fstab_add "UUID=$UUID"`.
- **Dependencies**: root, losetup, ext2.
- **Integration role**: UUID-based resolver compatibility from device invocation path.
- **Risks**: UUID retrieval/format assumptions.
- **Study notes**: Pair with label variant to compare identifier normalization behavior.

### `sources/base-system/util-linux/tests/ts/mount/fstab-label`
- **Purpose**: Verifies label-based mounting from fstab across three invocation styles: mountpoint, `--label`, and `LABEL=`.
- **Important symbols/config**: subtests `no-option`, `L-option`, `LABEL-option`.
- **Dependencies**: root, losetup, ext2 label support.
- **Integration role**: CLI alias coverage for label-based source selection in fstab mode.
- **Risks**: Uses soft logging for mount detection failures.
- **Study notes**: Useful to validate equivalence between short/long/assignment label forms.

### `sources/base-system/util-linux/tests/ts/mount/fstab-label2devname`
- **Purpose**: Confirms device-based fstab entry can be selected by label CLI options.
- **Important symbols/config**: fstab line stores `$DEVICE`, then calls `--label` and `LABEL=...`.
- **Dependencies**: root, losetup, ext2 label.
- **Integration role**: Reverse mapping test (label request resolving into devname fstab row).
- **Risks**: Mountpoint pre-creation dependency noted in comments.
- **Study notes**: Highlights that selector token and fstab source token need not match format.

### `sources/base-system/util-linux/tests/ts/mount/fstab-label2uuid`
- **Purpose**: Validates label CLI selectors against UUID-based fstab source entries.
- **Important symbols/config**: `UUID` in fstab, subtests with `--label` and `LABEL=`.
- **Dependencies**: root, losetup, ext2, udev settle on label/uuid.
- **Integration role**: Cross-key resolution between blkid dimensions.
- **Risks**: More moving parts (both label and uuid discovery).
- **Study notes**: Good regression for “user-facing label input + canonical UUID record”.

### `sources/base-system/util-linux/tests/ts/mount/fstab-loop`
- **Purpose**: Tests loop-backed image mounts through fstab with multiple targets from same image.
- **Important symbols/config**: `IMG=$(ts_image_init)`, fstab lines with option `loop`, repeated `mount --all`.
- **Dependencies**: root, losetup, ext2 tools.
- **Integration role**: Ensures loop auto-association works with fstab multi-entry scenarios.
- **Risks**: Loop allocation/cleanup races on busy systems.
- **Study notes**: Adds second entry after first mount, then re-runs `--all` to exercise incremental behavior.

### `sources/base-system/util-linux/tests/ts/mount/fstab-none`
- **Purpose**: Verifies fstab entries with source `none` (tmpfs-style) mount and lookup.
- **Important symbols/config**: `ts_fstab_add "none" ... "tmpfs" ...`, `findmnt --source "none"`.
- **Dependencies**: root, non-docker, tmpfs support.
- **Integration role**: Special-source handling regression for pseudo filesystems.
- **Risks**: Legacy mtab cleanup path included; behavior differs across old/new systems.
- **Study notes**: Checks both target and source matching in findmnt.

### `sources/base-system/util-linux/tests/ts/mount/fstab-symlink`
- **Purpose**: Tests fstab source as symlink to block device and mounting/unmounting via symlink token.
- **Important symbols/config**: `LINKNAME` symlink, fstab source `auto`, commented-out non-root suid variant.
- **Dependencies**: root, losetup, ext2.
- **Integration role**: Device canonicalization/path indirection handling.
- **Risks**: SUID/user-path test disabled, so non-root behavior not covered.
- **Study notes**: Distinguishes practical CI-safe root-only path from historically intended suid checks.

### `sources/base-system/util-linux/tests/ts/mount/fstab-uuid`
- **Purpose**: UUID-based fstab mount across no option, `--uuid`, and `UUID=` argument forms.
- **Important symbols/config**: `ts_uuid_by_devname`, subtests `no-option/U-option/UUID-option`.
- **Dependencies**: root, losetup, ext2, udev settle.
- **Integration role**: Core UUID selector compatibility test in fstab mode.
- **Risks**: Soft failure logging may reduce strictness.
- **Study notes**: Mirrors fstab-label structure for symmetry.

### `sources/base-system/util-linux/tests/ts/mount/fstab-uuid2devname`
- **Purpose**: Ensures UUID CLI selectors match fstab entries stored as raw device paths.
- **Important symbols/config**: fstab source `$DEVICE`, subtests `--uuid` and `UUID=`.
- **Dependencies**: root, losetup, ext2.
- **Integration role**: Reverse-resolution matrix coverage for UUID inputs.
- **Risks**: Depends on blkid metadata consistency.
- **Study notes**: Paired inverse of `fstab-devname2uuid`.

### `sources/base-system/util-linux/tests/ts/mount/fstab-uuid2label`
- **Purpose**: Ensures UUID CLI selectors match label-based fstab entries.
- **Important symbols/config**: label on FS, `UUID` extracted, fstab source `LABEL=...`, UUID invocations.
- **Dependencies**: root, losetup, ext2, udev settle.
- **Integration role**: Cross-identifier resolver completeness.
- **Risks**: Multiple identity channels increase chance of environment drift.
- **Study notes**: One line has tight redirection spacing (`2>>"$TS_ERRLOG"`), harmless but stylistically inconsistent.

### `sources/base-system/util-linux/tests/ts/mount/label`
- **Purpose**: Non-fstab label mount test via `--label` and `LABEL=` forms.
- **Important symbols/config**: `LABEL=testMountLabel`, two subtests.
- **Dependencies**: root, losetup, ext2 with label.
- **Integration role**: Direct CLI label path baseline.
- **Risks**: Only mount success and `/proc/mounts` presence checked.
- **Study notes**: Complement to fstab-label; isolates parser from fstab resolver.

### `sources/base-system/util-linux/tests/ts/mount/move`
- **Purpose**: Validates `--move` behavior on bind mounts and consistency between `mountpoint` and `findmnt` return semantics.
- **Important symbols/config**: helper `mount_and_check`, private bind root (`--make-rprivate`), loop over paths comparing tools.
- **Dependencies**: root, non-docker, `mountpoint`, `findmnt`.
- **Integration role**: Move operation regression plus cross-tool behavior sanity.
- **Risks**: Contains probable typo `DIR_PRIVATE2` in `find` loop; may unintentionally test non-existent path handling.
- **Study notes**: Explicitly remaps mountpoint exit code `32 -> 1` for compatibility with findmnt semantics.

### `sources/base-system/util-linux/tests/ts/mount/regfile`
- **Purpose**: Tests mounting regular file image directly and unmounting by image path.
- **Important symbols/config**: `IMAGE=$(ts_image_init)`, detect loop backing file via `/sys/block/.../loop/backing_file`.
- **Dependencies**: root, losetup, ext2.
- **Integration role**: Coverage for implicit loop setup from regular file source.
- **Risks**: `awk '/regfile/' /proc/mounts` source extraction depends on test naming/path content.
- **Study notes**: Skips on old kernels lacking expected loop sysfs support.

### `sources/base-system/util-linux/tests/ts/mount/remount`
- **Purpose**: Verifies remount from rw to ro and checks resulting kernel options.
- **Important symbols/config**: `mount --options remount,ro`, validation via `findmnt --kernel --options ro`.
- **Dependencies**: root, losetup, ext2.
- **Integration role**: Core remount semantics sanity test.
- **Risks**: Uses `/proc/mounts` exact-prefix grep; path escaping edge cases unhandled.
- **Study notes**: Clean minimal example of remount verification path in harness style.

### `sources/base-system/util-linux/tests/ts/mount/set_ugid_mode`
- **Purpose**: Tests `X-mount.owner/group/mode` metadata adjustments for both regular mounts and bind mounts.
- **Important symbols/config**: helper `do_one(expected, what, where, opts...)`, `stat --format="%A %u %g"` assertions, user/group lookup via `id`.
- **Dependencies**: root, losetup, ext2, `id`, `stat`.
- **Integration role**: Regression coverage for newer x-mount permission/ownership controls.
- **Risks**: Assumes uid 1/gid 2 names exist; mode-string expectations may vary with platform ACL/umask edge behavior.
- **Study notes**: Valuable for understanding how x-mount options affect mountpoint inode vs mounted content.

### `sources/base-system/util-linux/tests/ts/mount/shared-subtree`
- **Purpose**: Covers shared-subtree propagation flags (`shared/private/unbindable`) on bind and block-device mounts.
- **Important symbols/config**: `--make-shared`, `--make-private`, `--make-unbindable`, `findmnt -o PROPAGATION`, `mount-private-ro`.
- **Dependencies**: root, losetup, ext2, findmnt.
- **Integration role**: Propagation control regression for both existing mount trees and fresh device mounts.
- **Risks**: Propagation semantics can be namespace-sensitive; weak assertions (mostly output capture) in some subtests.
- **Study notes**: Demonstrates combined flags (`--make-private --make-unbindable`) and inline option form (`-o ro,private`).

### `sources/base-system/util-linux/tests/ts/mount/special`
- **Purpose**: Tests dispatch to external helper `mount.<type>` and option forwarding/merging behavior.
- **Important symbols/config**: creates `/sbin/mount.mytest`; subtests for basic/options/multi-types/user; “missing-options” subtest wraps tmpfs helper and inspects `LIBMOUNT_UTAB`.
- **Dependencies**: root, writable `/sbin`, tmpfs support for final subtest.
- **Integration role**: Validates helper invocation contract between `mount` and type-specific helper binaries.
- **Risks**: Touches global `/sbin`; potential side effects if interrupted before cleanup.
- **Study notes**: `missing-options` specifically probes preservation of `x-*` options across helper boundary.

### `sources/base-system/util-linux/tests/ts/mount/subdir`
- **Purpose**: Tests `X-mount.subdir=` option by mounting filesystem subdirectory as mount root.
- **Important symbols/config**: precheck around `fsopen-ok` and root propagation, setup subdir `submnt/file`, mount with `-o X-mount.subdir=submnt`.
- **Dependencies**: root, losetup, ext2, findmnt/sysinfo helper.
- **Integration role**: Regression for subdir mount feature under new mount API constraints.
- **Risks**: Session/namespace propagation prerequisites can skip on older kernels.
- **Study notes**: Two-phase design (init content, then subdir mount) cleanly isolates option effect.

### `sources/base-system/util-linux/tests/ts/mount/umount-alltargets`
- **Purpose**: Verifies `umount --all-targets` by mountpoint and by device, including recursive case with nested mounts.
- **Important symbols/config**: `multi_mount()` helper mounts same device to three targets; subtests `all-targets-mnt/dev/recursive`.
- **Dependencies**: root, `fdisk`, ext2 mkfs, scsi_debug.
- **Integration role**: Exercises unmount fan-out semantics in multi-target scenarios.
- **Risks**: Heavily environment-dependent; lacks explicit post-unmount assertions beyond command status/logging.
- **Study notes**: Recursive case models realistic mount tree with unrelated nested devices.

### `sources/base-system/util-linux/tests/ts/mount/umount-recursive`
- **Purpose**: Tests `umount --recursive` over mixed tree (nested mounts, bind mounts, self-bind), plus `--graceful` behavior on already-unmounted/nonexistent targets.
- **Important symbols/config**: partitioned scsi_debug device, mount topology A-F, final recursive umount and graceful checks.
- **Dependencies**: root, `fdisk`, ext2, support for `--recursive`.
- **Integration role**: Strong stress test for libmount unmount graph traversal.
- **Risks**: Complex tree can fail variably across kernels/namespaces; self-bind and shared propagation add edge behavior.
- **Study notes**: Good canonical scenario for validating idempotent teardown behavior.

### `sources/base-system/util-linux/tests/ts/mount/uuid`
- **Purpose**: Non-fstab UUID mount via `--uuid` and `UUID=` forms.
- **Important symbols/config**: `UUID=$(ts_uuid_by_devname ...)`, udev settle on UUID, two subtests.
- **Dependencies**: root, losetup, ext2.
- **Integration role**: Baseline direct UUID selector parsing/resolution.
- **Risks**: Limited validation depth (presence only).
- **Study notes**: Direct counterpart to `label` test for UUID path.

### `sources/base-system/util-linux/tests/ts/mount/xnocanon`
- **Purpose**: Tests `X-mount.nocanonicalize` with bind mounts involving files and symlinks as source/target.
- **Important symbols/config**: requires `fsopen-ok=1`; subtests `file-over-symlink`, `symlink-over-file`, `symlink-over-symlink`; captures `cat` and `stat -c %F`.
- **Dependencies**: root, new mount fs API support, findmnt/umount.
- **Integration role**: Regression for path canonicalization bypass semantics in mount API.
- **Risks**: Behavior strongly kernel- and API-version-sensitive; file/symlink bind semantics are niche and fragile.
- **Study notes**: Excellent targeted test for understanding how canonicalization affects VFS object replacement at mountpoints.

