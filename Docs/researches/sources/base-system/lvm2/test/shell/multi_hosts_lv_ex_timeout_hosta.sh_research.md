# Research: sources/base-system/lvm2/test/shell/multi_hosts_lv_ex_timeout_hosta.sh

Source group: `group-003868-dc3861e84804`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-big.sh`
- **Purpose:** Validates thin-pool creation boundaries for `--poolmetadatasize`, chunk-size rounding behavior, auto metadata sizing, and percent reporting edge values.
- **Important symbols/config:** `LVM_TEST_THIN_REPAIR_CMD=/bin/false`; `aux have_thin`; large `prepare_pvs 10 16500`; `thin_disabled_features = [ "block_size" ]`; checks on `pool*_tmeta`, `data_percent`.
- **Dependencies/integration:** Relies on test harness helpers (`aux`, `check`, `invalid`, `not`) and real `dd/lv*` behavior to regression-test lvcreate/lvconvert/lvs semantics.
- **Risks/study notes:** Includes known FIXME constraints (metadata multisegment/large PV requirement); percent checks (`0.01`, `99.99`) are precision-sensitive and can catch formatting regressions.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-cache.sh`
- **Purpose:** Exercises caching applied to a thin-pool data LV and verifies filesystem integrity through cache attach/detach cycles.
- **Important symbols/config:** `aux have_thin`, `aux have_cache`; `lvcreate -H` on `pool` and `pool_tdata`; `mkfs.ext4` + `fsck -n`; `lvconvert --uncache`.
- **Dependencies/integration:** Tests integration between thin target, cache target, and ext4 tooling.
- **Risks/study notes:** Ensures no corruption while caching internal thin components; useful for stacked-target lifecycle validation.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-external-size.sh`
- **Purpose:** Validates thin snapshots with external origins whose size is not aligned to chunk size; checks data correctness after extend/reduce.
- **Important symbols/config:** Requires `have_thin 1 13 0`; small PE size (`vgcreate -s 8K`); chunk sizes `192K` and `64M`; pattern writes + `cmp`; `data_percent` assertions.
- **Dependencies/integration:** Uses `dd`, direct I/O reads, and thin snapshot mechanics with external origin mode.
- **Risks/study notes:** High-value boundary test for unaligned tails and metadata accounting after resize operations.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-external-stack.sh`
- **Purpose:** Creates multi-layer stacks of external-origin thin volumes across multiple thin pools and validates readability.
- **Important symbols/config:** Sequential creation of `pool1..pool4`, deactivation + read-only conversion of each origin, repeated `lvcreate --type thin ... $vg/$lvN`.
- **Dependencies/integration:** Requires thin + filesystem tools (`mkfs.ext4`, `fsck`); checks activation transitions (`vgchange -an`).
- **Risks/study notes:** Stacked external origins are complex target chains; catches activation/reference bugs and snapshot-interface consistency issues.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-external.sh`
- **Purpose:** Broad negative/positive matrix for creating thin snapshots using external origins (legacy and newer behavior paths).
- **Important symbols/config:** Disables `external_origin_extend`; extensive `not/invalid/fail` cases for permissions, activation state, options compatibility; creates regular and thin snapshots.
- **Dependencies/integration:** Thin target, ext2 tooling, command parser/validator paths in `lvcreate`.
- **Risks/study notes:** Documents expected refusals (active/read-write origin, invalid option combos) and ambiguous syntax behavior.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-limits.sh`
- **Purpose:** Tests thin-pool allocation near extent-count/device-size limits on ~16T setups.
- **Important symbols/config:** `aux can_use_16T`; `vgcreate -s 4M`; loop with `SIZE` calculations and metadata reserve (`--poolmetadatasize 5G`) including pmspare fit checks.
- **Dependencies/integration:** Exercises allocation planner and lv_count/vg_free reporting under large-capacity arithmetic.
- **Risks/study notes:** Sensitive to integer/extent boundary math; FIXME notes limited usefulness on smaller environments.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-power2.sh`
- **Purpose:** Verifies non-power-of-2 thin chunk support and discard-mode constraints.
- **Important symbols/config:** `have_thin 1 4 0`; creates `-c 192`; expects default `discards=passdown`, disallow `--discard ignore`, allow `nopassdown`.
- **Dependencies/integration:** Thin target capability gating with lvchange policy behavior.
- **Risks/study notes:** Protects parser/runtime behavior around chunk alignment and discard semantics.

### `sources/base-system/lvm2/test/shell/lvcreate-thin-snap.sh`
- **Purpose:** Covers thin snapshot creation syntaxes and old snapshot incompatibilities, plus nested thin snapshots.
- **Important symbols/config:** `lvcreate -K -s`, `--type thin`, `--snapshot`, `--thin`; explicit invalid old-snapshot-without-size checks; recursive snaps `sn1..sn4`.
- **Dependencies/integration:** ext4/fsck validation, thin target, command option normalization.
- **Risks/study notes:** Captures known parser-vs-implementation mismatch (`--thin --snapshot` disallowed internally).

### `sources/base-system/lvm2/test/shell/lvcreate-thin-vdo.sh`
- **Purpose:** Tests creating thin pools whose data LV uses VDO backend.
- **Important symbols/config:** `--pooldatavdo y`; validates `segtype thin-pool` and `_tdata segtype vdo`; tests invalid `--type thin-pool` with `-V`; dedupe-off path.
- **Dependencies/integration:** Requires thin + VDO capability; checks stacked segment typing.
- **Risks/study notes:** Ensures thin/VDO stacking guardrails and option semantics remain coherent.

### `sources/base-system/lvm2/test/shell/lvcreate-thin.sh`
- **Purpose:** Comprehensive thin/thin-pool creation syntax and behavior test suite (positive + negative + edge cases).
- **Important symbols/config:** Massive matrix of `-T`, `--type thin`, `--thinpool`, default naming, snapshots, metadata policies, minor/readahead/autoactivation/zero_metadata checks.
- **Dependencies/integration:** Ext4/fsck/md5sum/dd/sysfs; heavily exercises parser, allocator, metadata handling, activation rules.
- **Risks/study notes:** Core regression corpus for lvcreate thin path; many FIXME comments indicate known ambiguity or kernel-dependent behavior.

### `sources/base-system/lvm2/test/shell/lvcreate-usage.sh`
- **Purpose:** Generic `lvcreate` diagnostics and validation for bad arguments, type handling, stripes/mirror/snapshot/readahead/major-minor.
- **Important symbols/config:** Checks exact error strings (`Size is too big`, `Multiple sign`, etc.); stripe/mirror/chunksize bounds; max LV enforcement; old snapshot forms.
- **Dependencies/integration:** Uses many core tools (`lvcreate`, `lvconvert`, `vgchange`, `dmsetup`, `blockdev`) to validate CLI and metadata effects.
- **Risks/study notes:** Strong coverage of user-facing diagnostics; brittle where exact message wording changes.

### `sources/base-system/lvm2/test/shell/lvcreate-vdo-cache.sh`
- **Purpose:** Exercises caching of VDO pool data LV and direct VDO LV.
- **Important symbols/config:** Requires VDO `6.2.1` + cache; `MKE2FS_CONFIG` override; cache attach/detach with fsck checks.
- **Dependencies/integration:** Combines VDO, cache, ext4 layers.
- **Risks/study notes:** Marked as temporarily disabled candidate in comment; version coupling is important.

### `sources/base-system/lvm2/test/shell/lvcreate-vdo.sh`
- **Purpose:** Validates base VDO LV creation, formatting behavior, settings parsing, and unsupported resize paths.
- **Important symbols/config:** `--type vdo` and `--vdo`; checks vpool/vdata sizes, `data_percent`, `--vdosettings` parsing, minimum I/O size constraints.
- **Dependencies/integration:** Uses `mkfs.ext4`, `fsck`, `dmsetup`, VDO tools behavior through LVM integration.
- **Risks/study notes:** Sensitive to VDO userspace output formats and target feature support.

### `sources/base-system/lvm2/test/shell/lvdisplay-raid.sh`
- **Purpose:** Ensures `lvdisplay` status text reflects RAID partial/full availability under device failures.
- **Important symbols/config:** Creates raid0/1/5/6/10; repeatedly `aux disable_dev` and greps `LV Status` variants.
- **Dependencies/integration:** RAID target plus `lvdisplay` health reporting.
- **Risks/study notes:** Tests user-visible status semantics; partial-mode wording regressions are caught here.

### `sources/base-system/lvm2/test/shell/lvextend-caches-on-thindata.sh`
- **Purpose:** Verifies extending thin-pool data LV while cached/writecached preserves mounted filesystem data.
- **Important symbols/config:** `do_test(tp,lvt)` runs write/extend/restart/splitcache cycles with `xfs`; tests cachevol/cachepool and cache modes.
- **Dependencies/integration:** Thin + cache/writecache + xfs + mount/umount lifecycle.
- **Risks/study notes:** High integration-risk path; catches data loss and activation ordering issues with stacked targets.

### `sources/base-system/lvm2/test/shell/lvextend-caches.sh`
- **Purpose:** Similar to above but for regular (non-thin-data) cached/writecached LVs.
- **Important symbols/config:** Kernel skip for known-bad versions; repeated `do_test` across writecache/cache(writeback/writethrough/cachepool).
- **Dependencies/integration:** Cache/writecache target behavior under online/offline extension.
- **Risks/study notes:** Data-integrity regression test for cache detach and remount persistence.

### `sources/base-system/lvm2/test/shell/lvextend-percent-extents.sh`
- **Purpose:** Tests extent-percentage argument handling and allocation overlap math in `lvextend/lvreduce`.
- **Important symbols/config:** Validates mutual exclusivity of `-l`/`-L`; `%PVS` behavior; manual PE range patterns; segment count checks.
- **Dependencies/integration:** Allocation engine and segment metadata reporting.
- **Risks/study notes:** Good reference for tricky PE-range overlap expectations and extent rounding semantics.

### `sources/base-system/lvm2/test/shell/lvextend-raid.sh`
- **Purpose:** Tests RAID1 extend behavior around MD bitmap-page boundaries and sync progress reporting.
- **Important symbols/config:** Calculates region/page sizes from `getconf PAGESIZE`; manipulates device latency (`aux delayzero_dev`) to observe in-progress sync.
- **Dependencies/integration:** RAID target synchronization + LVM progress fields.
- **Risks/study notes:** Timing-sensitive; progress assertions depend on kernel capability (`have_raid 1 15 0`).

### `sources/base-system/lvm2/test/shell/lvextend-snapshot-dmeventd.sh`
- **Purpose:** Verifies snapshot autoextension by `dmeventd` when usage crosses threshold.
- **Important symbols/config:** helper funcs `percent_`, `wait_for_change_`; `lvchange --monitor y`; writes to snapshot COW area and expects percent drop after autoextend.
- **Dependencies/integration:** dmeventd policy loop and snapshot monitoring.
- **Risks/study notes:** Time-based polling can be flaky on slow/fast systems (script includes skip guards).

### `sources/base-system/lvm2/test/shell/lvextend-snapshot-policy.sh`
- **Purpose:** Tests `lvextend --use-policies` snapshot autoextend behavior without dmeventd daemon.
- **Important symbols/config:** `extend()` injects threshold via `--config`; `percent()` checks snap usage before/after writes.
- **Dependencies/integration:** Policy-driven extension path in `lvextend`.
- **Risks/study notes:** Minimal but useful distinction between daemon-driven and command-driven policy handling.

### `sources/base-system/lvm2/test/shell/lvextend-thin-adddel.sh`
- **Purpose:** Tests queued thin metadata messages (delete device id) when metadata device errors occur, and later processing on pool extend.
- **Important symbols/config:** force-remove `_tmeta`, failed `lvremove`, `vgcfgbackup` grep `message1`, reactivation/extend flow, `thin_dump` check for removed `dev_id`.
- **Dependencies/integration:** thin metadata transaction queueing, dm error handling, thin tools (`thin_restore`, `thin_dump`).
- **Risks/study notes:** Corner-case recovery test; validates eventual consistency after temporary metadata failure.

### `sources/base-system/lvm2/test/shell/lvextend-thin-cache.sh`
- **Purpose:** Ensures extending cached thin pool updates pool/data/corig/meta sizes coherently.
- **Important symbols/config:** `lvcreate -H` on pool, `lvextend` by extents then absolute size, checks `pool`, `pool_tdata`, `pool_tdata_corig`, `pool_tmeta`.
- **Dependencies/integration:** Thin+cache resize propagation.
- **Risks/study notes:** Prevents stale internal LV sizing after stacked extensions.

### `sources/base-system/lvm2/test/shell/lvextend-thin-data-dmeventd.sh`
- **Purpose:** Validates dmeventd autoextension for thin **data** LV at configured threshold.
- **Important symbols/config:** sets `thin_pool_autoextend_percent/threshold`; fills exactly 75%, then one-byte write to trigger chunk allocation and expected percent change.
- **Dependencies/integration:** Thin watermark signaling + dmeventd reaction timing.
- **Risks/study notes:** Precision-sensitive (exact occupancy assumptions) and timing-dependent.

### `sources/base-system/lvm2/test/shell/lvextend-thin-full.sh`
- **Purpose:** Exercises policy-based resize and restrictions when thin pool metadata/data are full or above threshold.
- **Important symbols/config:** fake metadata via `prepare_thin_metadata`; swap-in restored metadata; checks `--use-policies` failures/success, `pool_tmeta` growth.
- **Dependencies/integration:** thin_restore metadata injection + policy engine.
- **Risks/study notes:** Targets corner cases around over-threshold pool behavior and command gating.

### `sources/base-system/lvm2/test/shell/lvextend-thin-metadata-dmeventd.sh`
- **Purpose:** Large suite for thin **metadata** autoextend and metadata health checks (transaction mismatch, free-space gates).
- **Important symbols/config:** `fake_metadata_` generator, metadata swap via `lvconvert --poolmetadata`, `meta_percent_`, wait loops, policy override checks.
- **Dependencies/integration:** thin metadata format assumptions, thin_check/restore tooling, dmeventd polling.
- **Risks/study notes:** Very format-sensitive to thin metadata schema; includes many kernel/version conditionals and thresholds.

### `sources/base-system/lvm2/test/shell/lvextend-thin-raid.sh`
- **Purpose:** Tests thin-pool resize where data/metadata are RAID-backed and mixed segtypes.
- **Important symbols/config:** raid1/raid10 pool/meta creation, `lvconvert --thinpool`, `lvextend --poolmetadatasize +1 --size +1`.
- **Dependencies/integration:** Thin+RAID interaction including metadata resize behavior.
- **Risks/study notes:** Covers historical bug paths (linked BZs) where mixed segtypes broke resize.

### `sources/base-system/lvm2/test/shell/lvextend-thin.sh`
- **Purpose:** Core thin-pool extend tests for pool/data/metadata semantics and invalid operations.
- **Important symbols/config:** poolmetadata-only restrictions, resizing `_tmeta`, combined size+metadata extend, pmspare size sync.
- **Dependencies/integration:** Thin pool conversion and lvextend/lvresize option validation.
- **Risks/study notes:** Small script but important invariant checks for thin metadata operations.

### `sources/base-system/lvm2/test/shell/lvextend-vdo-dmeventd.sh`
- **Purpose:** Validates dmeventd autoextension of VDO pool volume past threshold.
- **Important symbols/config:** config `vdo_pool_autoextend_percent=20`, threshold 70; fill workload; expects vpool 4G -> 4.8G.
- **Dependencies/integration:** VDO data-percent reporting + dmeventd policy execution.
- **Risks/study notes:** Timing and workload dependence; confirms logical LV size unchanged while pool grows.

### `sources/base-system/lvm2/test/shell/lvextend-vdo.sh`
- **Purpose:** Tests manual and policy-based VDO resize, including minimum slab growth corner case and unsupported snapshot-origin growth.
- **Important symbols/config:** `vdo_slab_size_mb=128`; `lvextend --use-policies`; check `<4.13g` growth; snapshot-origin resize expected failure.
- **Dependencies/integration:** VDO pool and virtual volume resizing paths.
- **Risks/study notes:** Good reference for slab-size minimum growth behavior.

### `sources/base-system/lvm2/test/shell/lvm-conf-error.sh`
- **Purpose:** Simulates read I/O error on `lvm.conf` file block to verify clean config-load failure messaging.
- **Important symbols/config:** mounts LV fs, stores `lvm.conf`, finds block via `filefrag`, injects device error at sector, runs `LVM_SYSTEM_DIR=mnt lvs`.
- **Dependencies/integration:** filefrag + dm error injection + config parser error path.
- **Risks/study notes:** Filesystem block mapping assumptions can vary; confirms user-facing error robustness.

### `sources/base-system/lvm2/test/shell/lvm-init.sh`
- **Purpose:** Minimal initialization negative test.
- **Important symbols/config:** Runs `pvs --config 'global { units = "<" }'` expecting failure.
- **Dependencies/integration:** Early config parsing path.
- **Risks/study notes:** Very narrow sanity check for invalid unit parsing.

### `sources/base-system/lvm2/test/shell/lvm-on-md.sh`
- **Purpose:** Extensive test that LVM correctly excludes md component devices and only treats md array device as PV.
- **Important symbols/config:** Tweaks md detection/hints/udev options; tests started/stopped md arrays, `pvscan --cache -aay`, online files in `/run/lvm`.
- **Dependencies/integration:** mdadm, pvscan event activation, hints cache, md-component detection.
- **Risks/study notes:** Complex environment/state transitions; key integration test for avoiding false duplicate PV/misactivation on md legs.

### `sources/base-system/lvm2/test/shell/lvmcache-exercise.sh`
- **Purpose:** Reproduces cache/scanning edge cases with missing/reappearing devices and duplicate VG names.
- **Important symbols/config:** Creates same-named VGs on different PVs; mirror repair after device loss; uuid-based vgremove.
- **Dependencies/integration:** PV cache handling, mirror repair path, VG disambiguation by UUID.
- **Risks/study notes:** Useful for stale cache and name-collision robustness.

### `sources/base-system/lvm2/test/shell/lvmlockd-hello-world.sh`
- **Purpose:** Basic shared-VG smoke test under lvmlockd.
- **Important symbols/config:** gated by `LVM_TEST_LVMLOCKD`; `vgcreate $SHARED`; `vgs -o+locktype,lockargs`.
- **Dependencies/integration:** lvmlockd/sanlock or DLM environment.
- **Risks/study notes:** Minimal starter test for locking stack availability.

### `sources/base-system/lvm2/test/shell/lvmlockd-lv-types.sh`
- **Purpose:** Verifies `lockargs` behavior across LV types in shared VGs.
- **Important symbols/config:** lockargs expectations vary by lock type (sanlock/dlm/idm); covers thin, cache, snapshots, mirror/raid, pvscan shared-PV autoactivation behavior.
- **Dependencies/integration:** lvmlockd + multiple LV constructors/converters.
- **Risks/study notes:** High-value matrix for lock metadata correctness on complex LV stacks.

### `sources/base-system/lvm2/test/shell/lvmlockd_failure.sh`
- **Purpose:** Tests recovery after abrupt lvmlockd daemon death.
- **Important symbols/config:** kills `lvmlockd`, restarts service, runs lock-start and LV operations.
- **Dependencies/integration:** systemd-managed lvmlockd and lock reacquisition paths.
- **Risks/study notes:** Comment flags unsafe process killing; environment-sensitive.

### `sources/base-system/lvm2/test/shell/lvremove-thindata-caches.sh`
- **Purpose:** Ensures `lvremove` of thin pools with cached/writecached data volumes works cleanly.
- **Important symbols/config:** writecache/cache (cachevol/cachepool) attached to thinpool data; create fs on thin LV; remove pool each variant.
- **Dependencies/integration:** Thin + cache/writecache teardown semantics.
- **Risks/study notes:** Catches cleanup ordering/resource-leak bugs in stacked target removal.

### `sources/base-system/lvm2/test/shell/lvrename-cache-thin.sh`
- **Purpose:** Tests renaming stacked cache+thin constructs, including internal cache pool LV rename.
- **Important symbols/config:** build `cpool -> cache-pool`, cache `tpool`, convert to thin-pool, rename `tpool` and `cpool_cpool`.
- **Dependencies/integration:** Name propagation in stacked metadata.
- **Risks/study notes:** Verifies internal LV naming consistency after renames.

### `sources/base-system/lvm2/test/shell/lvrename-vdo.sh`
- **Purpose:** Validates online/offline renaming of VDO pools, including cache and RAID-backed cases.
- **Important symbols/config:** behavior gated by VDO version (`>=6.2.3`) and disabled feature `online_rename`; expected “Cannot rename” online failure when disabled.
- **Dependencies/integration:** VDO target capability flags + rename handling in stacked volumes.
- **Risks/study notes:** Strong feature-gating test; catches mismatched driver/userland capability negotiation.

### `sources/base-system/lvm2/test/shell/lvresize-btrfs.sh`
- **Purpose:** Comprehensive Btrfs-aware resize tests for single- and multi-device filesystems via `--fs resize` and `--fsmode manage`.
- **Important symbols/config:** stale btrfs registration detection in `/sys/fs/btrfs`; helper funcs to map `devid` and verify per-device size; scrub/fsck checks.
- **Dependencies/integration:** `mkfs.btrfs`, `btrfs`, `btrfsck`, blkid fsinfo, mounted/unmounted workflows.
- **Risks/study notes:** Sophisticated and environment-sensitive; especially useful for multi-device Btrfs device-size correctness through LVM operations.

### `sources/base-system/lvm2/test/shell/lvresize-fs-crypt.sh`
- **Purpose:** Tests `lvresize --fs` interactions through dm-crypt layers (LUKS1 and plain crypt), with ext4/xfs behaviors.
- **Important symbols/config:** `cryptsetup luksFormat/luksOpen/create`; checks growth/shrink outcomes, “not enough space left for crypt data”, plain-crypt no-fs-detection failure.
- **Dependencies/integration:** LVM fs-resize helpers + dm-crypt metadata/header constraints.
- **Risks/study notes:** Critical integration test for layered resize safety and helper invocation rules.

### `sources/base-system/lvm2/test/shell/lvresize-fs.sh`
- **Purpose:** Large matrix for ext4 and no-fs behavior across `lvextend/lvreduce/lvresize` with `--fs` modes and mount states.
- **Important symbols/config:** `workaround_` for blkid/kernel quirk; compares `df` before/after; tests `checksize/ignore/resize/resize_fsadm`, rename/multi-mount edge cases, swap handling.
- **Dependencies/integration:** fs helpers (`resize2fs`, fsck), blkid fsinfo, mount-state orchestration.
- **Risks/study notes:** Foundational fs-resize behavior spec; many corner cases and user-facing semantics covered.

### `sources/base-system/lvm2/test/shell/lvresize-full.sh`
- **Purpose:** Ensures `-r/--resizefs` behavior when LV physical size change is zero (full/limit cases) still handles fs resize logic correctly.
- **Important symbols/config:** tests `lvextend/lvreduce/lvresize` with `%FREE` no-op sizes; explicit fs block-count manipulation to prove fs-only resize activity.
- **Dependencies/integration:** fsck/mkfs/resize2fs helper path.
- **Risks/study notes:** Guards against false no-op decisions skipping needed filesystem adjustments.

### `sources/base-system/lvm2/test/shell/lvresize-mirror.sh`
- **Purpose:** Tests extend/reduce behavior for legacy mirror segtype and allocation placement properties.
- **Important symbols/config:** loops active/inactive; checks contiguous/cling placement helpers after extends/reduces.
- **Dependencies/integration:** mirror allocator behavior and metadata layout reporting.
- **Risks/study notes:** Legacy mirror path still relevant for regressions in non-raid mirror code.

### `sources/base-system/lvm2/test/shell/lvresize-raid.sh`
- **Purpose:** Extends/reduces RAID LVs across multiple RAID levels, including kernel capability-gated shrink behavior.
- **Important symbols/config:** dynamic `levels` set (`0/0_meta/4/5/6/10` based on support), segment-size assertions.
- **Dependencies/integration:** RAID target resize support and LVM raid abstraction.
- **Risks/study notes:** Handles variability by kernel version; includes contiguous extend regression check (bug 1005434).

### `sources/base-system/lvm2/test/shell/lvresize-raid10.sh`
- **Purpose:** Focused RAID10 resize test (grow and conditional shrink).
- **Important symbols/config:** conditional shrink (`have_raid 1 9 0`), active/inactive loops.
- **Dependencies/integration:** RAID10 resize support gating.
- **Risks/study notes:** Minimal but ensures raid10-specific path isn’t skipped by broader RAID suite.

### `sources/base-system/lvm2/test/shell/lvresize-rounding.sh`
- **Purpose:** Verifies extent rounding rules with stripes and percentage sizes during create/extend/reduce.
- **Important symbols/config:** multiple VG extent sizes (`32K`, `4M`), striped LVs (`-i3`), `%FREE/%VG/%LV` operations and expected free-counts.
- **Dependencies/integration:** Allocation rounding logic and stripe alignment.
- **Risks/study notes:** Good reference for how non-divisible extent requests are rounded in practice.

### `sources/base-system/lvm2/test/shell/lvresize-thin-external-origin.sh`
- **Purpose:** Tests resizing thin LV with external origin when `external_origin_extend` feature is disabled.
- **Important symbols/config:** converts linear LV to thin with `--originname`; grow disallowed beyond ext-origin, shrink allowed, re-grow up to origin size allowed.
- **Dependencies/integration:** Thin external-origin feature gating.
- **Risks/study notes:** Captures pre-feature behavior guarantees and inactive-state resize limitations.

### `sources/base-system/lvm2/test/shell/lvresize-thin-metadata.sh`
- **Purpose:** Tests explicit thin metadata LV growth by multiple increments.
- **Important symbols/config:** `lvresize --poolmetadatasize +...` from 2M to 4M to 260M to 3.25G; active/inactive loops.
- **Dependencies/integration:** Thin metadata resize mechanism and persistence across deactivate/activate.
- **Risks/study notes:** Straightforward size progression regression test.

### `sources/base-system/lvm2/test/shell/lvresize-thin-vdo.sh`
- **Purpose:** Validates resizing thin pool whose data LV is VDO-backed.
- **Important symbols/config:** `lvcreate --type thin ... --pooldatavdo y`; `lvresize -L+1G $vg/pool`; checks pool and `_tdata` sizes.
- **Dependencies/integration:** Thin+VDO stacked resize propagation.
- **Risks/study notes:** Small but important cross-feature resize path check.

### `sources/base-system/lvm2/test/shell/lvresize-usage.sh`
- **Purpose:** Usage/validation tests for lvresize/lvextend/lvreduce argument rules and edge diagnostics.
- **Important symbols/config:** rejects zero-size deltas, invalid VG/LV names, stripe-size reduction messages, mirror-specific constraints.
- **Dependencies/integration:** CLI parser and semantic validator behavior.
- **Risks/study notes:** Message-grep assertions are sensitive to wording changes.

### `sources/base-system/lvm2/test/shell/lvresize-vdo.sh`
- **Purpose:** Tests VDO volume resize via `lvresize`, including inactive restrictions and too-large-size failure.
- **Important symbols/config:** checks resizing data LV and virtual LV, `Volume too large` error, inactive resize rejections.
- **Dependencies/integration:** VDO target + LVM active-state enforcement.
- **Risks/study notes:** Ensures consistent failure behavior across vdo components (`vpool`, `vdata`, virtual LV).

### `sources/base-system/lvm2/test/shell/lvresize-xfs.sh`
- **Purpose:** Comprehensive XFS resize behavior matrix (mostly growth-only semantics) with `--fs` modes and mount states.
- **Important symbols/config:** checks `xfs_growfs` requirements, quota mount-option preservation, failure cases for shrink attempts.
- **Dependencies/integration:** XFS tooling + LVM fs helper mode logic.
- **Risks/study notes:** Strong coverage of xfs-specific constraints and mount transition behavior.

### `sources/base-system/lvm2/test/shell/lvs-cache.sh`
- **Purpose:** Exercises cache/cache-pool creation and reporting/filtering of cache policy/settings in `lvs`.
- **Important symbols/config:** manual dm table mismatch injection to force warning/attr `X`; tests `cache_policy` and `cache_settings` query filters.
- **Dependencies/integration:** Cache target metadata reporting through `lvs`.
- **Risks/study notes:** Useful for both correctness and reporting/selection UX of cache fields.

### `sources/base-system/lvm2/test/shell/lvs-raid-health-status.sh`
- **Purpose:** Tests new RAID `lv_health_status` semantics (`refresh needed`, `repair needed`) and corresponding attr bits.
- **Important symbols/config:** RAID1 transient vs permanent failure scenarios; validates top LV and sub-LV (`_rimage_*`) health fields/messages.
- **Dependencies/integration:** RAID fault handling + lvs/lvchange reporting.
- **Risks/study notes:** New 2026 test; likely guards recently introduced health-status UX behavior.

### `sources/base-system/lvm2/test/shell/mda-rollback.sh`
- **Purpose:** Validates metadata recovery when a PV’s MDA is overwritten with stale metadata from orphan state.
- **Important symbols/config:** captures/restores `badmda`; uses `vgck` to trigger repair; checks `pv_field vg_name`.
- **Dependencies/integration:** MDA reconciliation across PV copies.
- **Risks/study notes:** Demonstrates self-healing when other PVs have authoritative metadata.

### `sources/base-system/lvm2/test/shell/mdata-strings.sh`
- **Purpose:** Tests escaping/handling of unusual characters in PV device names within metadata.
- **Important symbols/config:** disables DM name mangling (`DM_DEFAULT_NAME_MANGLING_MODE=none`); renames dm dev to include quotes/backslashes; validates parsing.
- **Dependencies/integration:** dmsetup naming + LVM metadata text parser.
- **Risks/study notes:** Protects against parse/escape regressions with hostile path strings.

### `sources/base-system/lvm2/test/shell/metadata-bad-mdaheader.sh`
- **Purpose:** Corrupts `mda_header.version` and verifies detection plus repair via `vgck --updatemetadata`.
- **Important symbols/config:** binary edit workflow using `dd` + `xxd` + `sed`; expects `Bad metadata header`.
- **Dependencies/integration:** MDA checksum/version validation and repair logic.
- **Risks/study notes:** Highlights limitation for single-PV VG repair (not enough good metadata copies).

### `sources/base-system/lvm2/test/shell/metadata-bad-text.sh`
- **Purpose:** Broad test suite for corrupted metadata text/checksum handling, recovery, and pvscan activation behavior.
- **Important symbols/config:** corrupts metadata on 1/2/3 mdas, mixed old+bad cases, uses `vgck --updatemetadata`, checks `/run/lvm/pvs_online` behavior.
- **Dependencies/integration:** metadata parser/checksum, repair mechanisms, event activation online-file logic.
- **Risks/study notes:** Extensive resilience test; validates operation with partial-good metadata and repair convergence.

### `sources/base-system/lvm2/test/shell/metadata-balance.sh`
- **Purpose:** Tests metadata copy balancing rules (`vgmetadatacopies`, per-PV ignore bits) across create/change/extend/reduce/split/merge.
- **Important symbols/config:** helper funcs `pvignore_`, `pvunignore_`; values `unmanaged/all/0/N`; verifies `vg_mda_*` and `pv_mda_used_count`.
- **Dependencies/integration:** Metadata placement policy engine with VG topology operations.
- **Risks/study notes:** Canonical reference for metadata-copy semantics and side effects of `pvchange --metadataignore`.

### `sources/base-system/lvm2/test/shell/metadata-full.sh`
- **Purpose:** Stress-tests full VG metadata space behavior and recoverability after freeing metadata.
- **Important symbols/config:** large VG (`64` devs), synthetic huge `vgcfgrestore` metadata with many LVs/tags, loops until metadata exhaustion.
- **Dependencies/integration:** Metadata writer limits, tag operations, lvcreate/lvremove under near-full metadata.
- **Risks/study notes:** Heavy resource/time test; can be brittle/performance-sensitive but critical for metadata exhaustion handling.

### `sources/base-system/lvm2/test/shell/metadata-old.sh`
- **Purpose:** Tests handling and repair of stale (old seqno) metadata copies, including reused PV conflicts and safety restrictions.
- **Important symbols/config:** device disable/reenable to create seqno divergence; `vgck --updatemetadata`; tests operations blocked until invalid references removed with `--devices`.
- **Dependencies/integration:** Seqno arbitration, vg_read/write repair paths, safe command gating with stale metadata.
- **Risks/study notes:** Important safety-oriented suite preventing clobber of reused PVs from reattached stale metadata.

### `sources/base-system/lvm2/test/shell/metadata-zero-space.sh`
- **Purpose:** Verifies zero-padding between metadata copies in MDA areas.
- **Important symbols/config:** pre-fills device with random data; `pvcreate --pvmetadatacopies 2`; inspects raw metadata with `xxd` and counts zero lines.
- **Dependencies/integration:** Low-level MDA layout and zeroing guarantees.
- **Risks/study notes:** Heuristic check (`>20` zero lines) tolerates natural layout variability.

### `sources/base-system/lvm2/test/shell/metadata.sh`
- **Purpose:** General metadata behavior checks, including metadata descriptions and no-metadata-copy PV scan behavior.
- **Important symbols/config:** mixed `pvcreate --metadatacopies 0`; checks `pvck --dump metadata` description; UUID changes and activation cycles.
- **Dependencies/integration:** Core metadata write path and PV-list caching.
- **Risks/study notes:** Includes regression for excessive rescans with metadata-less PVs.

### `sources/base-system/lvm2/test/shell/mirror-names.sh`
- **Purpose:** Validates naming conventions for mirror internal LVs/logs through create/rename/convert flows.
- **Important symbols/config:** helper funcs inspect `mirror_log` and `convert_lv`; expects `_mimage_*`, `_mlog`, `_mimagetmp_*` forms.
- **Dependencies/integration:** Mirror metadata naming lifecycle and transitional states.
- **Risks/study notes:** Good guard against internal naming regressions impacting command behavior/scripts.

### `sources/base-system/lvm2/test/shell/mirror-vgreduce-removemissing.sh`
- **Purpose:** Exhaustive scenarios for `vgreduce --removemissing --force` with mirrored LVs under varied image/log failures and conversion states.
- **Important symbols/config:** many helper checks (`lv_is_on_`, `mimages_are_on_`, etc.); permutations of failed PV subsets across 2/3/4-way mirrors.
- **Dependencies/integration:** Missing-PV resolution logic + mirror topology degradation handling.
- **Risks/study notes:** Complex but essential safety/regression matrix for data survivability and correct LV transformation.

### `sources/base-system/lvm2/test/shell/missing-pv-unused.sh`
- **Purpose:** Tests behavior when missing PV is **unused** by LVs and how `MISSING` metadata flag is set/cleared.
- **Important symbols/config:** disable unused PV, perform allowed metadata write (`lvremove`) to set `MISSING`, then clear by reappearance + metadata update.
- **Dependencies/integration:** Missing-PV flagging logic and command restrictions.
- **Risks/study notes:** Clarifies subtle distinction between missing-but-unused vs missing-and-used handling.

### `sources/base-system/lvm2/test/shell/missing-pv.sh`
- **Purpose:** Full lifecycle of missing PV used by mirrored LVs: partial activation, repair, reappearance, MISSING flag persistence/clearance.
- **Important symbols/config:** uses `lvconvert --repair`, `vgck --updatemetadata`, checks `vg_partial`, `vg_missing_pv_count`, and metadata flag presence.
- **Dependencies/integration:** Missing PV state machine across activation and metadata update paths.
- **Risks/study notes:** Critical correctness test for safe recovery workflow and command gating.

### `sources/base-system/lvm2/test/shell/mlock-no-locking.sh`
- **Purpose:** Verifies snapshot activation path with and without memory locking based on `reserved_memory/reserved_stack` configs.
- **Important symbols/config:** greps verbose logs for `Locking memory` vs `Skipping memory locking`.
- **Dependencies/integration:** Activation memory-lock code path visibility in logs.
- **Risks/study notes:** Newer behavior-oriented test (2025); log-message dependent.

### `sources/base-system/lvm2/test/shell/multi_hosts_lv_ex_timeout_hosta.sh`
- **Purpose:** Multi-host lvmlockd timeout test (exclusive locks): host A creates/activates shared LVs then removes backing drives to force lock loss.
- **Important symbols/config:** uses real block devices from `LVM_TEST_BACKING_DEVICE`; optional IDM cleanup via `sg_raw`; checks `lvmlockd_dump` for `kill_vg`; rescans SCSI hosts.
- **Dependencies/integration:** lvmlockd with shared storage, SCSI hot-remove/rescan, optional IDM locking.
- **Risks/study notes:** Highly destructive/environment-specific; must run in controlled multi-host lab only.

### `sources/base-system/lvm2/test/shell/multi_hosts_lv_ex_timeout_hostb.sh`
- **Purpose:** Paired host-B side: verifies lock acquisition denied before timeout, allowed after lease expiry.
- **Important symbols/config:** `vgchange --lock-start`; `not lvchange -a ey` before sleep 70; then activate/deactivate and remove VGs.
- **Dependencies/integration:** Lease timeout behavior in lvmlockd lock manager.
- **Risks/study notes:** Timing-sensitive; depends on synchronized host-A actions.

### `sources/base-system/lvm2/test/shell/multi_hosts_lv_hosta.sh`
- **Purpose:** Multi-host shared-LV setup on host A with many LVs per VG for concurrent lock tests.
- **Important symbols/config:** creates multiple `TESTVG*` and `foo1..foo20`; optional IDM context cleanup.
- **Dependencies/integration:** Shared VG/LV creation scale under lvmlockd.
- **Risks/study notes:** Stress-like setup; assumes safe disposable shared devices.

### `sources/base-system/lvm2/test/shell/multi_hosts_lv_hostb.sh`
- **Purpose:** Paired host-B execution for shared LV lock mode transitions (`sy` shared, `ey` exclusive).
- **Important symbols/config:** loops through `TESTVG*/foo*` for activation/deactivation, then removes VGs.
- **Dependencies/integration:** lvmlockd lock arbitration across hosts.
- **Risks/study notes:** Requires host-A pre-setup and strict orchestration.

### `sources/base-system/lvm2/test/shell/multi_hosts_lv_sh_timeout_hosta.sh`
- **Purpose:** Multi-host timeout test for **shared** LV locks: host A holds shared activations then device removal causes lock expiration path.
- **Important symbols/config:** similar to exclusive variant but uses `lvchange -a sy`; checks `kill_vg` and rescans hosts.
- **Dependencies/integration:** Shared-lock lease expiry and lockspace cleanup.
- **Risks/study notes:** Same destructive/lab-only constraints as other multi-host timeout tests.

### `sources/base-system/lvm2/test/shell/multi_hosts_lv_sh_timeout_hostb.sh`
- **Purpose:** Host-B counterpart for shared-lock timeout scenario.
- **Important symbols/config:** acquires shared lock, waits for expiry window, then acquires exclusive and removes VGs.
- **Dependencies/integration:** Lock lease timeout and lock transition semantics.
- **Risks/study notes:** Depends on timing with host-A forced device deletion.

### `sources/base-system/lvm2/test/shell/multi_hosts_vg_hosta.sh`
- **Purpose:** Simple multi-host shared-VG creation on host A.
- **Important symbols/config:** one VG per backing device (`TESTVG1..`), deactivates each.
- **Dependencies/integration:** Shared VG creation/visibility path with lvmlockd.
- **Risks/study notes:** Baseline setup script for host-B visibility/removal tests.

### `sources/base-system/lvm2/test/shell/multi_hosts_vg_hostb.sh`
- **Purpose:** Host-B counterpart validating VG visibility and removal in shared lock environment.
- **Important symbols/config:** `vgchange --lock-start`; checks `lv_count 0`; activates VGs and removes them.
- **Dependencies/integration:** Cross-host VG lockspace and metadata coordination.
- **Risks/study notes:** Requires host-A-created VGs and matching device mapping.

### `sources/base-system/lvm2/test/shell/multipath-config.sh`
- **Purpose:** Intended test for multipath blacklist/exception interactions with LVM PV detection.
- **Important symbols/config:** currently hard-`skip`; manipulates system multipath config (`/etc/multipath/*`), scsi_debug devices, and LVM device filters.
- **Dependencies/integration:** multipathd, scsi_debug, udev, LVM device scanning/hints.
- **Risks/study notes:** Explicitly marked unsafe/fragile due to destructive host config changes and weak cleanup; useful as design reference more than default CI test.

