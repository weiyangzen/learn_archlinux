# Research: sources/base-system/util-linux/tests/expected/mount/umount-alltargets-all-targets-recursive

Source group: `group-009359-937e294c502f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/expected/mount/devname`
- **Purpose:** Golden stdout for `ts/mount/devname` (mount/umount by raw device path).
- **Symbols/config:** Uses `TS_CMD_MOUNT`, `TS_CMD_UMOUNT`, loop dev via `ts_device_init`, checks `/proc/mounts`.
- **Dependencies:** root, loop support, `mkfs.ext2`.
- **Integration role:** Confirms basic devname resolution path in mount(8) and umount(8).
- **Risks/study notes:** Only asserts final `Success`; most behavior validation is inside script checks (`ts_die`), not fixture detail.

## `sources/base-system/util-linux/tests/expected/mount/dm-verity`
- **Purpose:** Golden stdout for `ts/mount/dm-verity`; expected empty output.
- **Symbols/config:** `veritysetup`, `mksquashfs`, `verity.hashdevice`, `verity.roothash`, `verity.roothashfile`.
- **Dependencies:** root, dm-verity kernel/userspace support, cryptsetup feature enabled.
- **Integration role:** Verifies mount option plumbing for dm-verity paths without extra stdout noise.
- **Risks/study notes:** Empty fixture means any unexpected text breaks test; feature/environment skips are common.

## `sources/base-system/util-linux/tests/expected/mount/fallback-mount_setattr`
- **Purpose:** Subtest fixture for `ts/mount/fallback` → `mount_setattr` fallback path.
- **Symbols/config:** ENOSYS injection (`TS_CMD_ENOSYS -s mount_setattr`), `findmnt -o PROPAGATION`.
- **Dependencies:** root, new mount API fallback helper.
- **Integration role:** Ensures remount/propagation still works when `mount_setattr(2)` is unavailable.
- **Risks/study notes:** Output `private` is propagation-state sensitive; kernel/container differences can surface.

## `sources/base-system/util-linux/tests/expected/mount/fslists`
- **Purpose:** Top-level fixture for filesystem type-list tests.
- **Symbols/config:** `--types`, internal parsing logic in mount/libmount.
- **Dependencies:** root, loop device, ext2 mkfs.
- **Integration role:** Aggregates success for subtests (`one-type`, `more-types`, pattern handling).
- **Risks/study notes:** Coarse success marker; specific regressions are better localized in subtest fixtures.

## `sources/base-system/util-linux/tests/expected/mount/fslists-more-types`
- **Purpose:** Subtest fixture for `--types foo,bar,ext2`.
- **Symbols/config:** Comma-separated FS list.
- **Dependencies:** Same as `fslists`.
- **Integration role:** Confirms permissive list with valid trailing type still mounts.
- **Risks/study notes:** Doesn’t prove rejected types are ignored correctly beyond mount success.

## `sources/base-system/util-linux/tests/expected/mount/fslists-more-types-fstab`
- **Purpose:** Subtest fixture for multi-type list read via `--fstab`.
- **Symbols/config:** `ts_fstab_add` with `foo,bar,ext2`.
- **Dependencies:** fstab helper plumbing.
- **Integration role:** Covers type-list parsing through fstab, not CLI only.
- **Risks/study notes:** Success-only output; no explicit assertion of chosen type.

## `sources/base-system/util-linux/tests/expected/mount/fslists-one-type`
- **Purpose:** Subtest fixture for `--types ext2`.
- **Symbols/config:** Single-type filter.
- **Dependencies:** ext2 image.
- **Integration role:** Baseline for type-filter behavior.
- **Risks/study notes:** Minimal signal; failures rely on script-side `ts_die`.

## `sources/base-system/util-linux/tests/expected/mount/fslists-type-pattern`
- **Purpose:** Subtest fixture for `--internal-only --types nofoo,bar`.
- **Symbols/config:** `no<type>` pattern semantics in internal parser.
- **Dependencies:** internal-only path availability.
- **Integration role:** Guards pattern grammar accepted by libmount internals.
- **Risks/study notes:** Positive mount outcome only; pattern precedence details not surfaced.

## `sources/base-system/util-linux/tests/expected/mount/fslists-type-pattern-neg`
- **Purpose:** Subtest fixture for negative pattern case (expect no mount).
- **Symbols/config:** duplicated/mixed list `nofoo,bar,ext2,ext2,ext4`.
- **Dependencies:** script checks `ts_is_mounted` false.
- **Integration role:** Ensures type filter can intentionally reject matching FS.
- **Risks/study notes:** Fixture says `Success`; true assertion is “not mounted” in script logic.

## `sources/base-system/util-linux/tests/expected/mount/fstab-all`
- **Purpose:** Top-level setup log fixture for `mount --all` matrix tests.
- **Symbols/config:** partitioning via `fdisk`, mixed fstab entries/options.
- **Dependencies:** root, scsi_debug, `mkfs.ext2/ext4`, udev settle.
- **Integration role:** Validates broad `--all` handling (type/option filters, relative fstab path, target prefix).
- **Risks/study notes:** Fixture captures only setup logs, not per-subtest outcomes.

## `sources/base-system/util-linux/tests/expected/mount/fstab-bind`
- **Purpose:** Fixture for bind mount entry loaded from custom fstab.
- **Symbols/config:** fstab type `none`, options `bind,noauto`.
- **Dependencies:** root, `findmnt`.
- **Integration role:** Ensures fstab bind entries resolve and mount/umount cleanly.
- **Risks/study notes:** Success-only; mount option normalization not visible.

## `sources/base-system/util-linux/tests/expected/mount/fstab-broken`
- **Purpose:** Top-level fixture for malformed/incomplete fstab tolerance test.
- **Symbols/config:** intentionally short line (`tmpd <mnt> tmpfs`) and `--all`.
- **Dependencies:** root, `findmnt`, docker skip guard.
- **Integration role:** Verifies mount still functions with relaxed fstab entry format.
- **Risks/study notes:** Actual mount correctness is mainly in subtest fixtures (`...-mount*`).

## `sources/base-system/util-linux/tests/expected/mount/fstab-broken-mount`
- **Purpose:** Subtest fixture for direct target mount with broken-style fstab line.
- **Symbols/config:** subtest `mount`.
- **Dependencies:** same as `fstab-broken`.
- **Integration role:** Confirms target mount path still succeeds.
- **Risks/study notes:** `OK` is emitted only if `findmnt` sees mounted target.

## `sources/base-system/util-linux/tests/expected/mount/fstab-broken-mount-all`
- **Purpose:** Subtest fixture for `mount --all` with broken-style entry.
- **Symbols/config:** subtest `mount-all`.
- **Dependencies:** same as above.
- **Integration role:** Confirms `-a` path tolerates this entry shape.
- **Risks/study notes:** Same single-bit signal (`OK`) as previous subtest.

## `sources/base-system/util-linux/tests/expected/mount/fstab-btrfs-auto`
- **Purpose:** Subtest fixture for btrfs scenario with fstab fs type `auto`.
- **Symbols/config:** btrfs subvol/subvolid, bind-to-subvol-root behavior.
- **Dependencies:** root, `mkfs.btrfs`, `btrfs` tool/kernel support.
- **Integration role:** Ensures auto-detection path still respects btrfs subvolume options.
- **Risks/study notes:** Does not expose which subvol was chosen; success-only.

## `sources/base-system/util-linux/tests/expected/mount/fstab-btrfs-btrfs`
- **Purpose:** Subtest fixture for explicit `btrfs` fstab type.
- **Symbols/config:** default vs non-default subvol mounts.
- **Dependencies:** same btrfs stack.
- **Integration role:** Covers explicit btrfs parser and repeat `mount --all` idempotence.
- **Risks/study notes:** Hidden complexity in script; fixture only confirms no unexpected stdout.

## `sources/base-system/util-linux/tests/expected/mount/fstab-devname`
- **Purpose:** Top-level fixture for devname-driven fstab test; expected silent.
- **Symbols/config:** subtests `mountpoint` and `device-name`.
- **Dependencies:** root, loop/ext2.
- **Integration role:** Confirms both lookup forms work without extra output.
- **Risks/study notes:** Empty fixture means any debug output regression fails diff.

## `sources/base-system/util-linux/tests/expected/mount/fstab-devname2label`
- **Purpose:** Fixture for mounting by device while fstab source is `LABEL=...`.
- **Symbols/config:** `mkfs.ext2 -L`, `ts_udevadm_settle ... LABEL`.
- **Dependencies:** blkid/udev label visibility.
- **Integration role:** Validates reverse resolution (devname -> label fstab entry).
- **Risks/study notes:** label propagation timing is a common flake point.

## `sources/base-system/util-linux/tests/expected/mount/fstab-devname2uuid`
- **Purpose:** Fixture for mounting by device while fstab source is `UUID=...`.
- **Symbols/config:** `ts_uuid_by_devname`, `ts_udevadm_settle ... UUID`.
- **Dependencies:** UUID visibility in udev/blkid.
- **Integration role:** Validates reverse resolution (devname -> UUID fstab entry).
- **Risks/study notes:** same timing sensitivity as label case.

## `sources/base-system/util-linux/tests/expected/mount/fstab-label`
- **Purpose:** Top-level fixture for label-based fstab mounts; expected silent.
- **Symbols/config:** subtests `no-option`, `--label`, `LABEL=...`.
- **Dependencies:** labeled ext2 loop image.
- **Integration role:** Confirms all label entry/CLI forms interoperate with fstab.
- **Risks/study notes:** Silence-based assertion only; form-by-form success is script-enforced.

## `sources/base-system/util-linux/tests/expected/mount/fstab-label2devname`
- **Purpose:** Top-level silent fixture for label CLI resolving to devname fstab entry.
- **Symbols/config:** `--label` and `LABEL=` against fstab source `$DEVICE`.
- **Dependencies:** label discovery.
- **Integration role:** Covers label->device reverse mapping path in libmount.
- **Risks/study notes:** No explicit success text; failures come from script checks/diff.

## `sources/base-system/util-linux/tests/expected/mount/fstab-label2uuid`
- **Purpose:** Top-level silent fixture for label CLI resolving to UUID fstab entry.
- **Symbols/config:** fstab source `UUID=...`, mount request by label.
- **Dependencies:** both LABEL and UUID visible.
- **Integration role:** Cross-identifier lookup coverage.
- **Risks/study notes:** multi-identifier race/settle issues possible.

## `sources/base-system/util-linux/tests/expected/mount/fstab-loop`
- **Purpose:** Fixture for loop option handling in fstab `--all`.
- **Symbols/config:** image file as source, `loop` option, two targets.
- **Dependencies:** loop device setup and `mkfs.ext2 -F`.
- **Integration role:** Ensures repeated all-mount with same image behaves correctly.
- **Risks/study notes:** Can hide loop allocation subtleties; output only final success.

## `sources/base-system/util-linux/tests/expected/mount/fstab-none`
- **Purpose:** Fixture for `none` source tmpfs fstab entry.
- **Symbols/config:** source `"none"`, type `tmpfs`, option checks via `findmnt`.
- **Dependencies:** tmpfs support, non-docker context.
- **Integration role:** Validates pseudo-source handling and source/target matching.
- **Risks/study notes:** legacy mtab cleanup branch indicates old-system compatibility quirks.

## `sources/base-system/util-linux/tests/expected/mount/fstab-symlink`
- **Purpose:** Fixture for fstab source as symlink to block device.
- **Symbols/config:** temporary symlink `$LINKNAME`, options `defaults,user`.
- **Dependencies:** root, ext2 loop.
- **Integration role:** Tests canonicalization/lookup through symlinked source path.
- **Risks/study notes:** non-root variant intentionally disabled; only root path covered.

## `sources/base-system/util-linux/tests/expected/mount/fstab-uuid`
- **Purpose:** Top-level silent fixture for UUID-based fstab mount forms.
- **Symbols/config:** subtests `no-option`, `--uuid`, `UUID=...`.
- **Dependencies:** UUID generation/discovery.
- **Integration role:** Core UUID path across direct target and explicit selectors.
- **Risks/study notes:** strict silence can catch accidental stdout regressions.

## `sources/base-system/util-linux/tests/expected/mount/fstab-uuid2devname`
- **Purpose:** Top-level silent fixture for UUID CLI resolving to devname fstab source.
- **Symbols/config:** fstab source `$DEVICE`; subtests `--uuid` and `UUID=...`.
- **Dependencies:** UUID lookup.
- **Integration role:** Reverse mapping UUID->device.
- **Risks/study notes:** relies on correct blkid cache/udev settle behavior.

## `sources/base-system/util-linux/tests/expected/mount/fstab-uuid2label`
- **Purpose:** Top-level silent fixture for UUID CLI resolving to `LABEL=` fstab source.
- **Symbols/config:** label + uuid cross-identifier resolution.
- **Dependencies:** both metadata fields present.
- **Integration role:** Adds matrix coverage for identifier interchangeability.
- **Risks/study notes:** no textual confirmation besides clean diff.

## `sources/base-system/util-linux/tests/expected/mount/label`
- **Purpose:** Top-level silent fixture for direct label mounting (non-fstab).
- **Symbols/config:** subtests `--label` and `LABEL=...`.
- **Dependencies:** labeled ext2 loop image.
- **Integration role:** Baseline label resolver path outside fstab.
- **Risks/study notes:** script performs actual mount assertions; fixture just enforces silence.

## `sources/base-system/util-linux/tests/expected/mount/move`
- **Purpose:** Fixture for `mount --move` workflow and mountpoint/findmnt consistency checks.
- **Symbols/config:** private bind parent (`--make-rprivate`), move from A to B.
- **Dependencies:** root, `mountpoint`, `findmnt`; skipped in docker.
- **Integration role:** Validates move semantics and utility return-code parity.
- **Risks/study notes:** script has typo-like `DIR_PRIVATE2` in loop source; could mask intended coverage.

## `sources/base-system/util-linux/tests/expected/mount/regfile`
- **Purpose:** Fixture for mounting regular image file and unmount behavior.
- **Symbols/config:** image from `ts_image_init`, checks loop backing file sysfs path.
- **Dependencies:** root, loop, ext2.
- **Integration role:** Ensures regular-file source path maps to loop-backed mount correctly.
- **Risks/study notes:** has kernel-age conditional skip branch.

## `sources/base-system/util-linux/tests/expected/mount/remount`
- **Purpose:** Fixture for remounting rw mount to ro.
- **Symbols/config:** `mount -o remount,ro`, verify with `findmnt --options ro`.
- **Dependencies:** root, loop/ext2, findmnt.
- **Integration role:** Covers remount option application and mountinfo visibility.
- **Risks/study notes:** only ro transition tested, not ro->rw rollback.

## `sources/base-system/util-linux/tests/expected/mount/rlimit`
- **Purpose:** Appears to be top-level fixture for mount+RLIMIT behavior (success marker).
- **Symbols/config:** Not discoverable in current checkout (`ts/mount/rlimit*` scripts absent).
- **Dependencies:** Unknown from available sources.
- **Integration role:** Likely guards behavior under constrained FD/resource limits.
- **Risks/study notes:** This fixture is orphaned relative to present test scripts; verify branch/version mismatch.

## `sources/base-system/util-linux/tests/expected/mount/rlimit-mount`
- **Purpose:** Subtest-like fixture asserting mtab unchanged by mount under rlimit scenario.
- **Symbols/config:** message `OK: mtab unmodified by mount`.
- **Dependencies:** Unknown in this checkout (no matching test script found).
- **Integration role:** Suggests regression guard for mtab write side effects.
- **Risks/study notes:** Treat as historical/externally-generated unless corresponding script appears.

## `sources/base-system/util-linux/tests/expected/mount/rlimit-umount`
- **Purpose:** Subtest-like fixture asserting mtab unchanged by umount under rlimit scenario.
- **Symbols/config:** message `OK: mtab unmodified by umount`.
- **Dependencies:** Unknown locally.
- **Integration role:** Companion guard to previous file for umount path.
- **Risks/study notes:** Same orphan status; map to source before modifying/deleting.

## `sources/base-system/util-linux/tests/expected/mount/set_ugid_mode`
- **Purpose:** Fixture for `X-mount.owner/group/mode` option behavior.
- **Symbols/config:** tests numeric and named owner/group plus mode bits on regular and bind mounts.
- **Dependencies:** root, `id`, `stat`, ext2 loop.
- **Integration role:** Validates mount-time metadata projection on mountpoints.
- **Risks/study notes:** `stat` string formatting can vary by platform locale/implementation.

## `sources/base-system/util-linux/tests/expected/mount/shared-subtree`
- **Purpose:** Top-level success fixture for shared-subtree propagation tests.
- **Symbols/config:** `--make-shared/private/unbindable`, bind and block-device variants.
- **Dependencies:** root, findmnt, loop/ext2.
- **Integration role:** Captures propagation-mode operations compatibility.
- **Risks/study notes:** Detailed propagation assertions live in subtest fixtures below.

## `sources/base-system/util-linux/tests/expected/mount/shared-subtree-bind-shared`
- **Purpose:** Subtest fixture for bind mount with shared propagation.
- **Symbols/config:** `mount --make-shared --bind`.
- **Dependencies:** kernel propagation support.
- **Integration role:** Confirms reported propagation is `shared`.
- **Risks/study notes:** Containers/namespaces may alter propagation defaults.

## `sources/base-system/util-linux/tests/expected/mount/shared-subtree-make-private`
- **Purpose:** Subtest fixture for `mount --make-private`.
- **Symbols/config:** propagation output from `findmnt -o PROPAGATION`.
- **Dependencies:** same.
- **Integration role:** Verifies private conversion.
- **Risks/study notes:** Single-word assertion; no cross-check with peer mounts.

## `sources/base-system/util-linux/tests/expected/mount/shared-subtree-make-shared`
- **Purpose:** Subtest fixture for `mount --make-shared`.
- **Symbols/config:** propagation output.
- **Dependencies:** same.
- **Integration role:** Verifies shared conversion.
- **Risks/study notes:** idempotence/state transitions not explicitly shown in fixture.

## `sources/base-system/util-linux/tests/expected/mount/shared-subtree-make-unbindable`
- **Purpose:** Subtest fixture for `mount --make-unbindable`.
- **Symbols/config:** combined propagation flags.
- **Dependencies:** kernel support for unbindable.
- **Integration role:** Confirms expected `private,unbindable` state.
- **Risks/study notes:** ordering/format of propagation string is diff-sensitive.

## `sources/base-system/util-linux/tests/expected/mount/shared-subtree-mount-private`
- **Purpose:** Subtest fixture for mounting device with `--make-private --make-unbindable`.
- **Symbols/config:** direct device mount + propagation flags.
- **Dependencies:** loop/ext2.
- **Integration role:** Ensures propagation flags apply in initial mount path.
- **Risks/study notes:** relies on specific propagation representation text.

## `sources/base-system/util-linux/tests/expected/mount/shared-subtree-mount-private-ro`
- **Purpose:** Subtest fixture for `-o ro,private` mount.
- **Symbols/config:** dual output lines: propagation and VFS options.
- **Dependencies:** findmnt option reporting.
- **Integration role:** Confirms propagation and RO VFS flag coexist.
- **Risks/study notes:** option list (`ro,relatime`) may vary with kernel/default mount opts.

## `sources/base-system/util-linux/tests/expected/mount/special-basic`
- **Purpose:** Subtest fixture for calling helper `/sbin/mount.mytest`.
- **Symbols/config:** mount dispatch to `mount.<type>` helper.
- **Dependencies:** root; writable `/sbin` in test env.
- **Integration role:** Validates external helper invocation and normalized option set (`rw`).
- **Risks/study notes:** hardcoded `/sbin` path can be environment-fragile.

## `sources/base-system/util-linux/tests/expected/mount/special-missing-options`
- **Purpose:** Subtest fixture for helper not forwarding all options to kernel mount.
- **Symbols/config:** UTAB inspection (`LIBMOUNT_UTAB`) showing merged `x-foo/x-bar` options.
- **Dependencies:** tmpfs support, helper script rewrite, udev settle.
- **Integration role:** Tests libmount’s userspace option retention for helper-based mounts.
- **Risks/study notes:** relies on sed-normalized mountpoint path and dynamic UTAB formatting.

## `sources/base-system/util-linux/tests/expected/mount/special-multi-types`
- **Purpose:** Subtest fixture for multi-type request (`mytest,invalid`) dispatch.
- **Symbols/config:** helper selection prefers valid `mytest`.
- **Dependencies:** same helper path.
- **Integration role:** Confirms type-list fallback to first usable helper.
- **Risks/study notes:** does not assert behavior for all-invalid list.

## `sources/base-system/util-linux/tests/expected/mount/special-options`
- **Purpose:** Subtest fixture for helper option normalization.
- **Symbols/config:** input `foo,defaults` results in helper seeing `rw,foo`.
- **Dependencies:** libmount option canonicalization.
- **Integration role:** Guards default-option expansion behavior with helpers.
- **Risks/study notes:** canonical option ordering could change across versions.

## `sources/base-system/util-linux/tests/expected/mount/special-user`
- **Purpose:** Subtest fixture for `user` option expansion.
- **Symbols/config:** helper sees `user,noexec,nosuid,nodev,...`.
- **Dependencies:** mount security defaults for user mounts.
- **Integration role:** Ensures user option implies expected safety flags.
- **Risks/study notes:** policy defaults may differ on patched downstream builds.

## `sources/base-system/util-linux/tests/expected/mount/special-username`
- **Purpose:** Subtest fixture for `user=name` option path.
- **Symbols/config:** helper gets `rw,user=name,abc`.
- **Dependencies:** helper dispatch.
- **Integration role:** Distinguishes named user option handling from bare `user`.
- **Risks/study notes:** no implied safety flags here; semantic differences are intentional.

## `sources/base-system/util-linux/tests/expected/mount/umount-alltargets`
- **Purpose:** Top-level setup+success fixture for `umount --all-targets` test suite.
- **Symbols/config:** partition/filesystem creation logs plus final `Success`.
- **Dependencies:** root, scsi_debug, fdisk, ext2 mkfs.
- **Integration role:** Provides baseline context for three all-targets subtests.
- **Risks/study notes:** subtest specifics are in separate fixtures.

## `sources/base-system/util-linux/tests/expected/mount/umount-alltargets-all-targets-dev`
- **Purpose:** Subtest fixture for unmounting all targets by device name.
- **Symbols/config:** helper `multi_mount` logs three mounts of same device.
- **Dependencies:** same test setup.
- **Integration role:** Ensures one command removes all mountpoints of source device.
- **Risks/study notes:** fixture only covers preparation logs; unmount result inferred by subtest pass.

## `sources/base-system/util-linux/tests/expected/mount/umount-alltargets-all-targets-mnt`
- **Purpose:** Subtest fixture for unmounting all targets by mountpoint argument.
- **Symbols/config:** same `multi_mount` preparation.
- **Dependencies:** same.
- **Integration role:** Confirms argument can be mountpoint yet fan out to all targets.
- **Risks/study notes:** same limited observability as previous.

## `sources/base-system/util-linux/tests/expected/mount/umount-alltargets-all-targets-recursive`
- **Purpose:** Subtest fixture for combined `--recursive --all-targets`.
- **Symbols/config:** same top-level device mounted multiple times, with nested submounts in script.
- **Dependencies:** recursive unmount support.
- **Integration role:** Validates deep tree teardown from top-level source.
- **Risks/study notes:** expected file does not include nested-mount logs, only preparation lines.

## `sources/base-system/util-linux/tests/expected/mount/umount-recursive`
- **Purpose:** Fixture for recursive unmount scenario across mixed direct/bind nested mounts.
- **Symbols/config:** ordered test steps A..F, then `--recursive`, `--graceful`.
- **Dependencies:** root, scsi_debug/fdisk/ext2, recursive/graceful support.
- **Integration role:** Regression guard for complex unmount graph cleanup.
- **Risks/study notes:** strong procedural trace helps debugging order-dependent failures.

## `sources/base-system/util-linux/tests/expected/mount/uuid`
- **Purpose:** Top-level silent fixture for direct UUID mounts.
- **Symbols/config:** subtests `--uuid` and `UUID=...`.
- **Dependencies:** UUID discovery + udev settle.
- **Integration role:** Baseline UUID resolver coverage outside fstab.
- **Risks/study notes:** no explicit success token; relies on absence of unexpected output.

## `sources/base-system/util-linux/tests/expected/mount/xnocanon-file-over-symlink`
- **Purpose:** Subtest fixture for `X-mount.nocanonicalize` bind: file mounted over symlink path.
- **Symbols/config:** option `X-mount.nocanonicalize`, `stat -c %F`.
- **Dependencies:** root, fsopen-capable environment (script checks).
- **Integration role:** Verifies mount target path is not canonicalized away from symlink.
- **Risks/study notes:** expects resulting node type `regular file`.

## `sources/base-system/util-linux/tests/expected/mount/xnocanon-symlink-over-file`
- **Purpose:** Subtest fixture for bind of symlink source over regular-file path.
- **Symbols/config:** same nocanonicalize option and data readback.
- **Dependencies:** same.
- **Integration role:** Confirms file path can become symlink mount object when canonicalization is disabled.
- **Risks/study notes:** expects node type `symbolic link`.

## `sources/base-system/util-linux/tests/expected/mount/xnocanon-symlink-over-symlink`
- **Purpose:** Subtest fixture for symlink source over symlink target with nocanonicalize.
- **Symbols/config:** same primitive checks (cat + `stat` type).
- **Dependencies:** same.
- **Integration role:** Completes nocanonicalize matrix for symlink/symlink case.
- **Risks/study notes:** verifies both payload (`A-data`) and resulting object type (`symbolic link`).

