# Research: sources/base-system/lvm2/test/shell/lvchange-raid-transient-failures.sh

Source group: `group-003866-9084fccda5c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/test/shell/duplicate-pvs-multipath.sh`
- **Purpose:** Validate duplicate-PV suppression for multipath component devices by WWID, ensuring only the multipath node is treated as the PV.
- **Important symbols/configuration:** `test_description`; forced config via `aux lvmconf` (`multipath_wwids_file=/dev/null`, `devices/dir`, `scan`, permissive filters); dynamic multipath name `MPB`/`MP`.
- **Dependencies:** `scsi_debug` kernel module, `multipath` tooling, `/sys/block/sd*/device/model`, LVM shell test helpers (`lib/inittest`, `aux`, `not`).
- **Integration role:** Exercises LVM device discovery behavior under multipath+SCSI simulation and asserts `pvs` output excludes underlying `/dev/sd*` components.
- **Risks and study notes:** Currently hard-`skip`ed (known cleanup/test fragility); comments indicate feature interaction regression (`multipath_component_detection` and WWID logic coupling), so this test is effectively a placeholder for future refactor.

### `sources/base-system/lvm2/test/shell/duplicate-vgid.sh`
- **Purpose:** Test behavior when two VGs share the same VG UUID (cloned metadata), then divergence via rename/UUID change.
- **Important symbols/configuration:** Captures `UUID1`; clones first MB with `dd`; `pvchange -u` on clone PV; later `vgchange -u` on second VG; checks via `vgs/lvs`.
- **Dependencies:** Two prepared devices (`aux prepare_devs 2`), core VG/LV commands, helper assertions (`not`, `check`, `grep`).
- **Integration role:** Verifies LVM can enumerate/access both same-UUID-name variants during staged manipulation and that UUID updates isolate identities correctly.
- **Risks and study notes:** Relies on raw metadata cloning semantics and device disable/enable ordering; sensitive to scan timing and metadata cache behavior.

### `sources/base-system/lvm2/test/shell/duplicate-vgnames.sh`
- **Purpose:** Exhaustively validate command behavior across many local/foreign VG name-collision scenarios (`a`..`h` plus `vgreduce` case).
- **Important symbols/configuration:** Heavy use of `vgchange --systemid` to mark foreign VGs; many captured `UUID*`/`PV*UUID`; matrix-driven expectations documented in comments.
- **Dependencies:** 7 devices, LVM foreign-VG support (`--foreign`), helpers `aux disable_dev/enable_dev/wipefs_a`, extensive `grep/not` assertions.
- **Integration role:** Regression matrix for CLI resolution rules (`vgs`, `vgchange`, `lvcreate`, `vgremove`) when name is ambiguous and when selector `-S vg_uuid=...` is required.
- **Risks and study notes:** Very stateful, long-running, and easy to break with behavioral tweaks in name resolution or systemid handling; comments are effectively the spec.

### `sources/base-system/lvm2/test/shell/duplicate-vgrename.sh`
- **Purpose:** Test `vgrename` semantics with duplicate VG names across local and foreign sets, including UUID-targeted renames.
- **Important symbols/configuration:** Scenario blocks (`a`..`g`), `UUID*` tracking, attempts by name vs UUID, expected failures via `not vgrename`.
- **Dependencies:** 4 devices, foreign VGs via `--systemid`, command visibility through `vgs --foreign`, helper device toggling.
- **Integration role:** Ensures rename resolution requires unambiguous target identity and confirms UUID-based rename paths when names collide.
- **Risks and study notes:** Ambiguity handling is policy-heavy; this script is a good oracle for expected user-facing rename errors in mixed local/foreign environments.

### `sources/base-system/lvm2/test/shell/error-usage.sh`
- **Purpose:** Validate LV type `error` creation/extension and coexistence with zero/linear/striped segments.
- **Important symbols/configuration:** `lvcreate --type error`; multiple `lvextend --type ...`; checks `lv_modules`, `segtype`, `seg_count`, `layout`, `role`, expected final size.
- **Dependencies:** Standard VG setup (`aux prepare_vg 1`), LVM segment-type support, `check lv_field`.
- **Integration role:** Ensures error target is represented correctly in metadata and can mix with other segment types during incremental extension.
- **Risks and study notes:** Comment notes ignored striping options (`-I/-i`) ambiguity; behavior around user messaging is intentionally unresolved (`FIXME`).

### `sources/base-system/lvm2/test/shell/exported.sh`
- **Purpose:** Define allowed vs forbidden operations on exported VGs/PVs, including tag/select edge cases and autoactivation interactions.
- **Important symbols/configuration:** `vgexport/vgimport`, extensive `not <cmd>` checks, tag operations, `pvscan --cache -aay`, exported-visibility checks through `lvm fullreport`, `lvs`, `pvs`, `vgs`.
- **Dependencies:** Multiple core LVM commands and scan tools; relies on helper assertions and controlled multi-device setup.
- **Integration role:** Policy-regression suite for “exported” state: read-like inspection mostly allowed, mutating or activating operations mostly blocked unless imported.
- **Risks and study notes:** Large surface area and many negative assertions; high chance of drift if export policy changes in any subcommand path.

### `sources/base-system/lvm2/test/shell/fsadm-crypt-fsresize.sh`
- **Purpose:** Exercise filesystem resize paths on dm-crypt-backed LVs, including direct `--fs resize`, `fsadm --lvresize`, and `--cryptresize`.
- **Important symbols/configuration:** Crypt helpers (`crypt_format/open/open_detached/open_plain/close`), FS-specific test functions (`ext2/ext3/xfs/reiserfs`, active/inactive/plain/detached/small-shrink), `FORMAT_PARAMS` with LUKS1 fallback, `SKIP_DETACHED`.
- **Dependencies:** `cryptsetup`, `lsblk`, mkfs/fsck tools per filesystem, kernel fs modules, trap-based cleanup, LVM `--fs` support.
- **Integration role:** Broad compatibility suite for layered LV+crypt+filesystem resizing semantics and error handling on unsupported shrink/grow modes.
- **Risks and study notes:** Environment-fragile (tool availability, lsblk quirks, detached-header support); script duplicates significant logic found in `fsadm-crypt.sh` but with different `--fs` mode expectations.

### `sources/base-system/lvm2/test/shell/fsadm-crypt.sh`
- **Purpose:** Similar crypt+filesystem resize coverage as above, but focused on `resize_fsadm` mode behavior and legacy fsadm integration.
- **Important symbols/configuration:** Same crypt helper stack and filesystem test matrix; key difference is frequent use of `--fs resize_fsadm` paths.
- **Dependencies:** Same as `fsadm-crypt-fsresize.sh` (`cryptsetup`, mkfs/fsck/repair tools, lsblk, kernel support).
- **Integration role:** Regression for older/alternate resize backend selection and behavior consistency across encrypted devices.
- **Risks and study notes:** High duplication with sibling script; divergence risk if one is updated without the other.

### `sources/base-system/lvm2/test/shell/fsadm-renamed.sh`
- **Purpose:** Test fsadm/lvresize behavior when an LV is renamed while mounted and mount reporting still uses old device path.
- **Important symbols/configuration:** Mount dirs with spaces/dollar, `check_vg_mounted`, iteration over `mkfs.ext3/xfs/reiserfs`, expected failures via `fail lvresize -r` after rename.
- **Dependencies:** Filesystem mkfs tools, mount/umount behavior, `udev_wait`, race-prone systemd mount tracking.
- **Integration role:** Captures path-resolution edge cases where fs grow helpers cannot correlate renamed device to mountpoint.
- **Risks and study notes:** Explicitly documents systemd race/workarounds and historical mount-name behavior; failures may be environment-dependent rather than pure LVM logic.

### `sources/base-system/lvm2/test/shell/fsadm.sh`
- **Purpose:** Core fsadm regression suite for non-crypt filesystems: check/resize flows, negative cases, mounted/offline behavior.
- **Important symbols/configuration:** `check_missing` gating by tool availability, per-FS branches (`ext2/ext3/xfs/reiserfs`), debugfs corruption-repair path, `--lvresize`, `resize_fsadm`, `--fs ignore`.
- **Dependencies:** mkfs/fsck/xfs/reiserfs tools, optional `debugfs`, mount support, LVM resize commands.
- **Integration role:** Baseline validation of fsadm integration with LVM resizing APIs and expected failure modes.
- **Risks and study notes:** Mixes functional and corruption-repair scenarios; outcome can vary with tool versions and kernel fs behavior.

### `sources/base-system/lvm2/test/shell/hints.sh`
- **Purpose:** Validate `/run/lvm/hints` lifecycle: creation, invalidation, refresh triggers, and stability across operations.
- **Important symbols/configuration:** Paths `HINTS/NOHINTS/NEWHINTS/PREV`, `scan_lvs` toggles, `--nohints`, filter changes, `pvscan --cache`, hash-change detection, deliberate duplicate-PV via `dd`.
- **Dependencies:** Requires writable runtime dir and no active `lvmdbusd`; optional `strace`; many helper operations (`hide_dev`, `lvmdevices`, `pvck`, `vgrename`, etc.).
- **Integration role:** Deep regression coverage for LVM scan-optimization cache correctness and invalidation heuristics.
- **Risks and study notes:** Highly stateful and file-format-coupled; brittle if hint format or invalidation policy changes.

### `sources/base-system/lvm2/test/shell/idm_fabric_failure.sh`
- **Purpose:** Simulate IDM fabric failure/recovery and verify lock behavior without forced `kill_vg`.
- **Important symbols/configuration:** `--with-idm-failure`; derives underlying drive names/hosts; deletes SCSI devices via sysfs, rescans hosts, checks `grep_lvmlockd_dump`.
- **Dependencies:** IDM test environment, lvmlockd integration, sysfs SCSI delete/scan support, direct-drive filter expansion, duplicate PV allowance.
- **Integration role:** Ensures shared VG operations can recover after transient transport loss and remain operable post-rescan.
- **Risks and study notes:** Environment-specific (real sysfs behavior, timing via sleeps); lock-state expectations may vary with backend implementation details.

### `sources/base-system/lvm2/test/shell/idm_fabric_failure_half_brain.sh`
- **Purpose:** Emulate partial path loss (“half-brain”) with WWN-correlated multipath-like devices and verify VG recovery.
- **Important symbols/configuration:** Collects all block devices sharing WWN; deletes them; expects `lvcreate` failure then later recovery via host rescans and `vgchange --lock-start`.
- **Dependencies:** IDM lock-type environment, `udevadm`, sysfs host scan/delete, lvmlockd dump checks.
- **Integration role:** Tests clustered lock/VG behavior when all paths to one underlying drive disappear then return.
- **Risks and study notes:** Strong timing assumptions (`sleep 70`) and hardware naming dependence; fragile on atypical udev metadata.

### `sources/base-system/lvm2/test/shell/idm_fabric_failure_timeout.sh`
- **Purpose:** Validate timeout path where fabric loss causes `kill_vg` lock state, then manual drop and recovery.
- **Important symbols/configuration:** Similar WWN path collection; expects failed `lvcreate`; asserts `grep_lvmlockd_dump "kill_vg"` after timeout; uses `lvmlockctl --drop`.
- **Dependencies:** Same IDM/lvmlockd/sysfs prerequisites as sibling tests.
- **Integration role:** Confirms forced lock teardown workflow and subsequent lock restart on recovered devices.
- **Risks and study notes:** Behavior depends on lock timeout configuration and backend timing; may be flaky under slow rescans.

### `sources/base-system/lvm2/test/shell/idm_ilm_failure.sh`
- **Purpose:** Inject ILM/IDM I/O failure percentages and verify lock/lv activation behavior across partial/full failures.
- **Important symbols/configuration:** `idm_inject_failure` at 40/0/100%, staged waits, activate/deactivate cycles, final `kill_vg` check and lock drop.
- **Dependencies:** IDM failure injection tooling, lvmlockd + lock-type-idm path, 3 distinct underlying drives.
- **Integration role:** Stress-tests lock/liveness under probabilistic transport failure and recovery.
- **Risks and study notes:** Requires deterministic failure-injection semantics; long sleeps and probabilistic effects can cause nondeterminism.

### `sources/base-system/lvm2/test/shell/inconsistent-metadata.sh`
- **Purpose:** Test handling/repair of inconsistent VG metadata copies across PVs and auto-repair after interrupted `vgextend`.
- **Important symbols/configuration:** `makeold` helper (backup/restore subsets), checks for “Ignoring metadata”, `compare_fields` between VG/PV metadata counts.
- **Dependencies:** Device backup/restore helpers, mirror LV creation, raw metadata manipulation through staged restore.
- **Integration role:** Validates metadata quorum/selection logic and corrective metadata writes.
- **Risks and study notes:** Depends on predictable metadata placement/versioning; backup/restore helpers are central and failure-sensitive.

### `sources/base-system/lvm2/test/shell/integrity-blocksize-2.sh`
- **Purpose:** Verify raid-integrity behavior with devices having 512 logical and 4K physical sectors, across active/inactive/mounted conversion paths.
- **Important symbols/configuration:** `aux have_integrity`, kernel gating, repeated create→write→convert→recalc→verify cycles; comments on `ribs 512` choice when active.
- **Dependencies:** Integrity-capable kernel+dm, ext4, mount tools, wait helpers.
- **Integration role:** Confirms data preservation and conversion policy around block-size constraints during integrity enablement.
- **Risks and study notes:** Relies on kernel block-size behavior that may change; comments indicate nuanced active-LV constraints.

### `sources/base-system/lvm2/test/shell/integrity-blocksize-3.sh`
- **Purpose:** Extend block-size integrity testing to scsi_debug devices in three sector configurations (512/512, 4096/4096, 512/4096).
- **Important symbols/configuration:** `aux prepare_scsi_debug_dev ... sector_size/physblk_exp`, sysfs checks, repeated conversion scenarios for each device profile.
- **Dependencies:** `scsi_debug`, integrity support, ext4, mount/umount, recalc helpers.
- **Integration role:** Cross-profile regression for integrity add operations and post-conversion data consistency.
- **Risks and study notes:** Very long and repetitive; vulnerable to scsi_debug cleanup/timing failures and environment-specific kernel behavior.

### `sources/base-system/lvm2/test/shell/integrity-blocksize-4.sh`
- **Purpose:** Test integrity block-size modes plus read-repair behavior on 512 LBS / 4K PBS scsi_debug devices with ext4/xfs.
- **Important symbols/configuration:** `_test_fs_with_read_repair` corruption helper; explicit tests for auto/512/4096 integrity block size; mismatch counters via `lvs`.
- **Dependencies:** `mkfs.ext4`, `mkfs.xfs`, integrity support, `aux corrupt_dev`, scsi_debug.
- **Integration role:** Validates mismatch detection/read-repair pipeline and documents known 4096-block-size failure paths.
- **Risks and study notes:** Contains many `FIXME` sections with intentionally disabled mount/mkfs checks for 4096 mode due kernel alignment issues; serves partly as bug tracker.

### `sources/base-system/lvm2/test/shell/integrity-blocksize.sh`
- **Purpose:** Comprehensive integrity block-size policy test using loop devices with configurable sector sizes.
- **Important symbols/configuration:** 4 loop devices (`LOOP1..4`), VGs for 512 and 4K media, many `lvcreate/lvconvert` combinations with/without FS and explicit `--raidintegrityblocksize`.
- **Dependencies:** Loop driver with `--sector-size`, integrity support, ext4 + blkid reporting `BLOCK_SIZE`, pvck metadata inspection.
- **Integration role:** Canonical matrix for allowed/forbidden integrity block-size selections and resulting metadata/table behavior.
- **Risks and study notes:** Large combinatorial script; subtle mismatch between dm table/logical sector and filesystem block-size semantics is explicitly documented.

### `sources/base-system/lvm2/test/shell/integrity-caching.sh`
- **Purpose:** Validate interaction between raid-integrity and caching layers (cache-pool/cache/writecache) across many operations.
- **Important symbols/configuration:** `do_test(create_type,convert_type,convert_option,suffix)` orchestrates broad scenarios: read-repair, integrity add/remove, extend, image add/remove, disallowed ops, bitmap mode.
- **Dependencies:** Integrity + cache features, ext4/resize2fs, 9 devices, corruption helpers, recalc/sync wait helpers.
- **Integration role:** Major stacked-LV regression suite ensuring integrity semantics survive with top-level caching transforms and maintenance operations.
- **Risks and study notes:** Extremely stateful and slow; high flake potential due synchronization timing and layered device complexity.

### `sources/base-system/lvm2/test/shell/integrity-dmeventd.sh`
- **Purpose:** Test dmeventd automatic repair of raid+integrity LVs after simulated device failures.
- **Important symbols/configuration:** `activation/raid_fault_policy=allocate`; `_wait_for_repair` polls `lvs -o+devices`; scenarios for raid1/raid6/raid10 with one/two device failures.
- **Dependencies:** `dmeventd` test harness, integrity support, ext4, spare devices for replacement, disable/enable dev helpers.
- **Integration role:** Confirms monitoring path can invoke `lvconvert --repair` and maintain data integrity transparently.
- **Risks and study notes:** Timeout-based waiting and async daemon behavior can be flaky; assumes replacement PV availability and deterministic event handling.

### `sources/base-system/lvm2/test/shell/integrity-imeta-segs.sh`
- **Purpose:** Reproduce/validate integrity metadata LV (`imeta`) allocation when fragmented free space forces multi-segment layouts.
- **Important symbols/configuration:** Two-phase fragmentation strategy with temp/permanent LVs; checks `seg_count` on `rimage` and then adds integrity; verifies data through convert/extend/replace cycles.
- **Dependencies:** Integrity support, ext4, 2 devices with 2M extents, many allocation operations.
- **Integration role:** Targets allocator edge cases for integrity metadata placement under fragmentation.
- **Risks and study notes:** Heuristic fragmentation may not always force expected segment patterns on different allocators; some checks assert specific segment counts.

### `sources/base-system/lvm2/test/shell/integrity-large.sh`
- **Purpose:** Stress integrity metadata growth behavior on large raid1 LVs and capacity constraints for imeta co-location.
- **Important symbols/configuration:** Starts at 300M then extends to 512M+; checks imeta sizes (`12m`, then `20m`), tests failure/success boundaries with additional PVs and delayed devices.
- **Dependencies:** Integrity support, xfs, 4 sizable test devices, delay targets.
- **Integration role:** Validates imeta sizing/allocation rules during LV growth and re-add of integrity.
- **Risks and study notes:** Space-threshold sensitive; includes intentional failure cases where image extents fit but imeta placement constraints reject operation.

### `sources/base-system/lvm2/test/shell/integrity-misc.sh`
- **Purpose:** Cover assorted raid+integrity operations: rename, replace, repair, degraded activation behavior, and `vgreduce --removemissing`.
- **Important symbols/configuration:** Multiple scenario blocks; uses `lvconvert --replace/--repair`, activationmode checks, and confirms error-target substitution after missing-leg reduction.
- **Dependencies:** Integrity support, ext4, device disable/enable helpers, recalc/sync helpers.
- **Integration role:** Catches operational corner cases not covered by main integrity suites.
- **Risks and study notes:** Many transitions between active/inactive/degraded states; sensitive to timing and failure-detection semantics.

### `sources/base-system/lvm2/test/shell/integrity-syncaction.sh`
- **Purpose:** Test `lvchange --syncaction check/repair` with raid+integrity, including integrity mismatch vs pure RAID mismatch cases.
- **Important symbols/configuration:** `_test1/_test2` corruption patterns; mismatch checks on `integritymismatches` and `raid_mismatch_count`; suspended-raid direct write to one `rimage` for mismatch-only path.
- **Dependencies:** Integrity + raid support, ext4, `dmsetup suspend/resume`, corruption helper.
- **Integration role:** Verifies scrub/check/repair behavior and counters, ensuring repair resolves both integrity-detected and raid-level discrepancies.
- **Risks and study notes:** Low-level writes to sub-LVs are intrusive; assumes predictable mismatch accounting and sync completion timing.

### `sources/base-system/lvm2/test/shell/integrity.sh`
- **Purpose:** Broad baseline suite for raid+integrity across raid levels and lifecycle operations (add/remove integrity, extend, add/remove images, disallowed ops).
- **Important symbols/configuration:** Shared helpers for data write/verify and corruption/read-repair; tests both journal and bitmap modes; includes sub-LV restriction checks (thin/cache/writecache interactions).
- **Dependencies:** Integrity, raid, ext4, resize2fs, 5 devices, helper wait/corrupt functions.
- **Integration role:** Core umbrella regression for integrity feature semantics in LVM.
- **Risks and study notes:** Very large and heavy; potential flakiness from async recalc/sync and stacked feature behavior.

### `sources/base-system/lvm2/test/shell/large-physical-sector-size.sh`
- **Purpose:** Ensure LVM can operate with very large physical sector size (logical 4K, physical 2MB via `physblk_exp=9`).
- **Important symbols/configuration:** `prepare_scsi_debug_dev ... sector_size=4096 physblk_exp=9`; loops creating many small LVs.
- **Dependencies:** `scsi_debug`, kernel tolerance for large block geometry, PV preparation on such device.
- **Integration role:** Stress/regression for sector-size edge handling in metadata/LV creation loops.
- **Risks and study notes:** Script explicitly skips known unstable kernel versions due occasional OOM-killer; environment memory fragmentation can affect outcomes.

### `sources/base-system/lvm2/test/shell/listings.sh`
- **Purpose:** Validate listing/display command families (`lvs/pvs/vgs/*display/*scan`) including odd states (orphans, snapshots, mirrors, exported VGs).
- **Important symbols/configuration:** Custom PV UUID, mixed `metadatacopies`, many option/invalid-option checks, exported VG attr checks (`ax-`), activation-state checks for `vgdisplay -A`.
- **Dependencies:** 5 devices, broad LVM CLI coverage, helper `invalid/not/check`.
- **Integration role:** CLI behavior regression suite for formatting, visibility, and option validation.
- **Risks and study notes:** Large command-surface test; user-facing output changes can break assertions even when core behavior is intact.

### `sources/base-system/lvm2/test/shell/lock-blocking.sh`
- **Purpose:** Test blocking vs non-blocking global lock behavior during `vgremove`.
- **Important symbols/configuration:** Overrides `global/locking_dir`; uses `flock` on `P_global`; compares `wait_for_locks=1` (waits) vs `0` (fails fast).
- **Dependencies:** File-locking via `flock`, known lockdir path, 2-PV VG.
- **Integration role:** Verifies lock acquisition policy plumbing from config to command behavior.
- **Risks and study notes:** Timing/pid management sensitive; includes manual kill of child sleep process to avoid hanging tests.

### `sources/base-system/lvm2/test/shell/lock-parallel.sh`
- **Purpose:** Reproduce lock-drop race by running `lvresize -r` (with delayed I/O/fsck) in parallel with `lvremove`.
- **Important symbols/configuration:** Delays PV with `aux delay_dev`; background `lvresize` and waits for `fsck` process; then removes another LV.
- **Dependencies:** `mkfs.ext3`, `fsck`, `dm-delay` support (`HAVE_DM_DELAY`), parallel shell execution.
- **Integration role:** Ensures lock handling remains correct under concurrent VG operations.
- **Risks and study notes:** Race-sensitive by design; outcome depends on timing and ability to induce slow resize path.

### `sources/base-system/lvm2/test/shell/losetup-partscan.sh`
- **Purpose:** Validate LVM behavior on loop devices with and without kernel partition scanning (`losetup -P`).
- **Important symbols/configuration:** Creates partition via `sfdisk`; expects `${LOOP}p1` existence only with `-P`; `pvcreate/vgcreate` must fail on partitioned loop, succeed otherwise.
- **Dependencies:** `sfdisk`, loop setup helper (`aux prepare_loop`), udev settling.
- **Integration role:** Guards against unsafe PV initialization on whole-disk devices already partitioned by partscan.
- **Risks and study notes:** Relies on kernel loop partition naming and udev timing; platform differences can affect `p1` path behavior.

### `sources/base-system/lvm2/test/shell/lv-ancestry.sh`
- **Purpose:** Validate LV history ancestry/descendant tracking for thin snapshot chains with deletions and no-history removals.
- **Important symbols/configuration:** `metadata/record_lvs_history=1`; `check lvh_field ... full_ancestors/full_descendants`; uses `-lvX` historical entries.
- **Dependencies:** Thin provisioning support, history metadata support, multiple snapshot operations.
- **Integration role:** Regression for lineage graph maintenance and history semantics after complex removal sequences.
- **Risks and study notes:** Assertions encode exact ordering/content of ancestry strings; any formatting/order change may require updates.

### `sources/base-system/lvm2/test/shell/lvchange-cache-mode.sh`
- **Purpose:** Test runtime cache mode transitions (`writeback`, `writethrough`, `passthrough`) on cached LV and cache pool.
- **Important symbols/configuration:** Builds cachepool+caching LV with custom settings; loops direct IO to generate cache stats; mode checks via `lv_field`.
- **Dependencies:** Cache target support, `/proc/sys/vm/drop_caches`, direct I/O working path.
- **Integration role:** Verifies safe mode switching API behavior for both top-level cached LV and pool object.
- **Risks and study notes:** Commented-out low-level dmsetup experiments show historical complexity; runtime stats/counters may vary by kernel target behavior.

### `sources/base-system/lvm2/test/shell/lvchange-cache-old.sh`
- **Purpose:** Ensure activation/metadata parsing remains compatible with older cache metadata missing newer fields.
- **Important symbols/configuration:** Takes `vgcfgbackup`, strips `policy =` or `cache_mode =`, restores modified metadata, reactivates.
- **Dependencies:** Cache support, `vgcfgbackup/vgcfgrestore`, ability to edit backup text.
- **Integration role:** Backward-compatibility regression for metadata evolution.
- **Risks and study notes:** Text-based backup edits are format-dependent; sensitive to metadata syntax changes.

### `sources/base-system/lvm2/test/shell/lvchange-cache-syncaction-raid.sh`
- **Purpose:** Verify `--syncaction check` works on RAID origin LV beneath cache.
- **Important symbols/configuration:** Creates raid1 origin + cache-pool, converts to cached LV, runs `lvchange --syncaction check` on `${lv1}_corig`.
- **Dependencies:** Cache + raid support with specific version gating.
- **Integration role:** Regression for stacked cached-raid scrubbing path (historical RFE/bug context).
- **Risks and study notes:** Minimal assertions (no deep result check); mostly ensures command path does not break.

### `sources/base-system/lvm2/test/shell/lvchange-cache.sh`
- **Purpose:** Validate cache policy/settings mutations and restrictions via `lvchange`.
- **Important symbols/configuration:** Disables `policy_smq`; tests `--cachepolicy`, `--cachesettings`, refresh/reactivate persistence, default-reset semantics, invalid operations on non-cache LV.
- **Dependencies:** Cache support (with additional branches for newer kernels/targets), parsing of `kernel_cache_settings`.
- **Integration role:** CLI/metadata regression for cache tuning knobs and persistence behavior.
- **Risks and study notes:** Behavior differs across mq vs smq emulation; script includes compatibility branches and may need target-version-specific maintenance.

### `sources/base-system/lvm2/test/shell/lvchange-mirror.sh`
- **Purpose:** Test `lvchange --resync` on classic mirror LVs (active and inactive).
- **Important symbols/configuration:** Creates 2-way mirror with explicit log placement; runs `--resync`; validates mirror state via `check mirror`.
- **Dependencies:** dmeventd test setup, mirror target support, 3-device VG.
- **Integration role:** Ensures resync trigger path works for legacy mirror type.
- **Risks and study notes:** Legacy mirror path may receive less coverage than RAID equivalents; cluster-related caveat noted in comments.

### `sources/base-system/lvm2/test/shell/lvchange-partial-raid10.sh`
- **Purpose:** Confirm `lvchange --partial` can activate raid10 when failures are in different mirror sets.
- **Important symbols/configuration:** Creates raid10, disables two devices in different mirror legs, activates with `--partial`.
- **Dependencies:** RAID support (`>=1.3.2`), 4-device VG.
- **Integration role:** Regression for degraded-activation policy correctness in RAID10 topology.
- **Risks and study notes:** Narrow scenario; does not test same-mirror-set failure in this script.

### `sources/base-system/lvm2/test/shell/lvchange-partial.sh`
- **Purpose:** Validate which `lvchange` metadata options remain allowed/disallowed when LV is partial/degraded.
- **Important symbols/configuration:** Chooses `raid1` or fallback `mirror`; after disabling a device, allows flags like `-C`, `-p`, `-r`, tags, persistent major/minor; rejects `--resync`, `--alloc`, `--discards`, `--zero`.
- **Dependencies:** VG with 4 devices, raid/mirror support, helper `not`.
- **Integration role:** Encodes policy boundary for safe metadata mutations under partial availability.
- **Risks and study notes:** Policy-sensitive; if command semantics evolve this script is likely to fail first.

### `sources/base-system/lvm2/test/shell/lvchange-raid-transient-failures.sh`
- **Purpose:** Test RAID recovery from transient device I/O errors without permanent leg loss.
- **Important symbols/configuration:** `_check_raid` helper injects `--error` device disable, runs mkfs/fsck, checks leg status transitions (`fail` pattern -> recovered pattern), uses `lvchange --refresh`.
- **Dependencies:** RAID support (`>=1.10.1`), ext4/fsck, 6 devices.
- **Integration role:** Verifies transient fault handling path (refresh + resync) for raid1/raid6/raid10.
- **Risks and study notes:** Depends on deterministic status-character mapping and fault injection semantics.

### `sources/base-system/lvm2/test/shell/lvchange-raid.sh`
- **Purpose:** Main RAID `lvchange` behavior suite: writemostly toggles, syncaction check/repair, refresh after failures, recovery rate, and stacked use (snapshot/thinpool roles).
- **Important symbols/configuration:** Core helpers `run_writemostly_check`, `run_syncaction_check`, `run_refresh_check`, `run_recovery_rate_check`, `run_checks`, `run_types`; version gating for mismatch count correctness.
- **Dependencies:** RAID support, optional thin support, device failure injection (`aux disable_dev`), direct disk overwrites for mismatch generation.
- **Integration role:** Foundational regression script reused by RAID-specific wrappers (`lvchange-raid10.sh`, `lvchange-raid456.sh`).
- **Risks and study notes:** Complex and intrusive (raw writes to PV); many assumptions about health-bit semantics and sync timing.

### `sources/base-system/lvm2/test/shell/lvchange-raid1-writemostly.sh`
- **Purpose:** Ensure writemostly flag changes are blocked during raid1 resynchronization and allowed after sync.
- **Important symbols/configuration:** Delays all devices to prolong sync; creates 4-way raid1; expects `not lvchange --writemostly` while syncing; later waits and succeeds.
- **Dependencies:** RAID support, ext4 presence check, delay target availability.
- **Integration role:** Targets a specific policy race around writemostly modification during active resync.
- **Risks and study notes:** Timing-dependent; uses valgrind guard branch to reduce false failures.

### `sources/base-system/lvm2/test/shell/lvchange-raid10.sh`
- **Purpose:** RAID10-specific wrapper invoking shared `lvchange-raid.sh` suite.
- **Important symbols/configuration:** Sets `TEST_RAID=raid10`; calls `run_types raid10 -m 1 -i 2 ...`.
- **Dependencies:** Requires shared script and RAID version `>=1.5.2`.
- **Integration role:** Reuses generic checks with RAID10 topology parameters.
- **Risks and study notes:** Coverage inherits assumptions/limitations from base `lvchange-raid.sh`.

### `sources/base-system/lvm2/test/shell/lvchange-raid456.sh`
- **Purpose:** RAID4/5/6-specific wrapper invoking shared RAID checks.
- **Important symbols/configuration:** `TEST_RAID=raid456`; optional `raid4`; runs `run_types` with stripe counts for raid4/5/6.
- **Dependencies:** Shared base script, `aux raid456_replace_works`, RAID version `>=1.5.2`.
- **Integration role:** Topology-specific entrypoint for shared lvchange RAID behavior suite.
- **Risks and study notes:** Test breadth depends on helper capability detection (`have_raid4`, replace-works probe).

### `sources/base-system/lvm2/test/shell/lvchange-rebuild-raid.sh`
- **Purpose:** Validate `lvchange --rebuild` selection rules for raid10, wide raid1, and raid6.
- **Important symbols/configuration:** `_sync` helper; status-character assertions; rejects rebuilding whole mirror groups or too many parity members; version guard for status display differences.
- **Dependencies:** RAID support (`>=1.3.2`, optional 1.9 behavior), 8 devices, delay injection for observable states.
- **Integration role:** Encodes policy for safe rebuild subsets across RAID topologies.
- **Risks and study notes:** Status-string exactness and mapping to devices are brittle; behavior may vary with kernel/target updates.

### `sources/base-system/lvm2/test/shell/lvchange-syncaction-raid.sh`
- **Purpose:** Older targeted test for raid `--syncaction check` mismatch detection, including activation race notes.
- **Important symbols/configuration:** Corrupts one `rimage` region via raw `dd` to PV offset computed from `pe_start + rmeta`; runs check before/after deactivate/reactivate.
- **Dependencies:** RAID version gating, 3 devices, direct I/O overwrite capability.
- **Integration role:** Historical regression for syncaction mismatch count reporting.
- **Risks and study notes:** Contains explicit FIXME/race comments (“Device or resource busy”); timing-sensitive and partly redundant with broader RAID tests.

### `sources/base-system/lvm2/test/shell/lvchange-thin.sh`
- **Purpose:** Validate `lvchange` behavior for thin pools/thin LVs: activation, mutable flags, pool settings (discard/zero/errorwhenfull), and disallowed options.
- **Important symbols/configuration:** Thin repair cmd override env; discard capability detection via sysfs; tag-based activation list tests; thin pool + LV option matrix.
- **Dependencies:** Thin target support, 3 PVs across 2 VGs, sysfs discard fields, LVM activation volume list config.
- **Integration role:** Policy regression for thin-specific command semantics and activation filtering.
- **Risks and study notes:** Branches on kernel discard support; some commented FIXMEs indicate incomplete coverage for pool permission semantics.

### `sources/base-system/lvm2/test/shell/lvchange-vdo.sh`
- **Purpose:** Validate `lvchange` operations for VDO pools/LVs: compression/dedup toggles, vdo settings changes, activation behavior, and generic allowed/disallowed flags.
- **Important symbols/configuration:** `aux have_vdo`; waits for online status in `dmsetup status`; enforces `--vdosettings` only when inactive; tag-based activation tests.
- **Dependencies:** VDO target/tooling (`>=6.2.0`), large VG space (6400), dmsetup status parsing.
- **Integration role:** VDO counterpart to thin/cache lvchange policy tests.
- **Risks and study notes:** Status strings can vary (`online/opening/closed`), so regex checks may need adaptation for backend changes.

### `sources/base-system/lvm2/test/shell/lvconvert-cache-abort.sh`
- **Purpose:** Ensure cache flush during `lvconvert --splitcache` can be interrupted/aborted.
- **Important symbols/configuration:** Creates dirty writeback cache, delays metadata device, runs verbose `lvconvert` tagged process, sends `SIGINT`, checks log for “Flushing ... aborted”, verifies table restored to writeback.
- **Dependencies:** Cache support, dm-delay, process control, kernel behavior differences (5.6+ note).
- **Integration role:** Regression for abort-safety in cache detach path.
- **Risks and study notes:** Highly timing/kernel dependent; script explicitly tolerates older kernel behavior by skipping failure enforcement.

### `sources/base-system/lvm2/test/shell/lvconvert-cache-chunks.sh`
- **Purpose:** Test cache-pool chunk count limits and chunk-size validation on very large pools.
- **Important symbols/configuration:** 1T cache pool, checks auto-selected chunk size, rejects too-small chunks for cached origin, tests max chunk limit override via config.
- **Dependencies:** Cache support (stronger paths require newer versions), huge synthetic VG space.
- **Integration role:** Guards allocator/policy logic around cache metadata scalability.
- **Risks and study notes:** Capacity-heavy, version-gated behavior; error strings (“too small chunk size”) are assertion-coupled.

### `sources/base-system/lvm2/test/shell/lvconvert-cache-raid.sh`
- **Purpose:** Exercise stacked cache with RAID origins/pools and conversions (including splitmirrors and repair paths).
- **Important symbols/configuration:** Multiple scenarios: raid origin + linear/raid cache pool, redundancy warning checks, reserved-name restrictions, up/down RAID conversion of cache data/meta LVs.
- **Dependencies:** Cache + raid support, sync wait helpers, `dmsetup table` checks.
- **Integration role:** Regression for complex stacked topology naming, safety warnings, and permissible conversions.
- **Risks and study notes:** Naming conventions (`_corig`, `_cpool_cdata/_cmeta`) are central and brittle if metadata naming changes.

### `sources/base-system/lvm2/test/shell/lvconvert-cache-smq.sh`
- **Purpose:** Validate cache creation/conversion using SMQ policy specifically.
- **Important symbols/configuration:** Creates cache pool, cached origin with `--cachepolicy smq`, checks field, splits cache.
- **Dependencies:** Cache support with SMQ (`>=1.8.0`), basic VG setup.
- **Integration role:** Focused policy-specific sanity check complementing broader cache tests.
- **Risks and study notes:** Minimal coverage; mainly protects against policy-selection regressions rather than runtime behavior depth.

