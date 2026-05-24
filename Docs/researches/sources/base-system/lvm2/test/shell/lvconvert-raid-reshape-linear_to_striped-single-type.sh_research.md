# Research: sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-linear_to_striped-single-type.sh

Source group: `group-003867-6b065dd9116e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-cache-snapshot.sh`
- **Purpose:** Validate snapshot operations when an origin LV is cached.
- **Key symbols/config:** `aux have_cache`, `lvconvert -s`, `--splitcache`, `--cache`, `--splitsnapshot`, cache mode toggles (`writeback`/`writethrough`).
- **Dependencies:** `lib/inittest`, cache target support, dm status checks (`grep_dmsetup`).
- **Integration role:** Regression coverage for cache+snapshot stacking rules and allowed/forbidden conversion paths.
- **Risks/study notes:** Exercises in-use origin behavior; relies on attr/segtype assertions and specific error paths.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-cache-thin.sh`
- **Purpose:** Test cache layered with thin pools/thin LVs, including split/uncache and snapshot constraints.
- **Key symbols/config:** `aux have_cache`, `aux have_thin`, `lvconvert --cache/--uncache/--splitcache`, thin-pool conversion, `mkdev_md5sum`.
- **Dependencies:** thin + cache kernel/userspace support; `dmsetup`/`lvs`; version-gated behavior.
- **Integration role:** Ensures data integrity and CLI semantics for cache/thin stacking, including historical bug case (external origin snapshot activation).
- **Risks/study notes:** Multi-step stateful flows are timing-sensitive; includes known unsupported cases (snapshot of cached thin LV).

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-cache-vdo.sh`
- **Purpose:** Validate cache usage around VDO pools/LVs and splitcache restrictions.
- **Key symbols/config:** `aux have_vdo`, helper `percent_()`, cache on `vpool`, VDO conversion, resize checks.
- **Dependencies:** VDO + cache support, md5 integrity helpers, dm/lvs reporting.
- **Integration role:** Covers stacked cache+VDO transitions, resizing effects, and split limitations when child LV is cached.
- **Risks/study notes:** Depends on `data_percent` semantics; includes negative test `not lvconvert --splitcache $vg/vpool` after child caching.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-cache.sh`
- **Purpose:** Broad cache/cache-pool conversion validation, including metadata swap, modes/policies, invalid CLI combos.
- **Key symbols/config:** `invalid/fail/not` checks, `--type cache-pool`, `--poolmetadata`, `--swapmetadata`, `--splitcache`, cache policy/settings fields.
- **Dependencies:** cache support, dm table inspection, helper assertions on LV fields/attr.
- **Integration role:** Core functional and negative-path suite for `lvconvert` cache semantics.
- **Risks/study notes:** Many legacy/FIXME comments indicate behavior drift risk and mixed return-code expectations.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-m-raid1-degraded.sh`
- **Purpose:** Ensure `-m` conversion behavior on degraded RAID1 and repair workflow.
- **Key symbols/config:** `raid_fault_policy=warn`, `vgreduce --removemissing`, `check raid_leg_status`, `lvconvert --repair`.
- **Dependencies:** RAID support (`have_raid 1.3.0`), device disable helpers.
- **Integration role:** Regression for degraded-LV conversion no-op semantics and repair correctness.
- **Risks/study notes:** Relies on specific stdout text (“is 2 already”) and leg status transitions.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror-basic-0.sh`
- **Purpose:** Variant runner for mirror conversion matrix with start mirror count `0`.
- **Key symbols/config:** `SKIP_WITH_LVMPOLLD=1`, sources `lvconvert-mirror-basic.sh`, calls `test_many 0`.
- **Dependencies:** Shared test harness script.
- **Integration role:** Splits large matrix into separate files/jobs.
- **Risks/study notes:** Thin wrapper; correctness depends entirely on included base script.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror-basic-1.sh`
- **Purpose:** Variant runner with start mirror count `1`.
- **Key symbols/config:** includes `lvconvert-mirror-basic.sh`, executes `test_many 1`.
- **Dependencies:** shared mirror-base script.
- **Integration role:** Matrix partition.
- **Risks/study notes:** Wrapper-only.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror-basic-2.sh`
- **Purpose:** Variant runner with start mirror count `2`.
- **Key symbols/config:** `SKIP_WITH_LVMPOLLD=1`, `test_many 2`.
- **Dependencies:** shared mirror-base script.
- **Integration role:** Matrix partition.
- **Risks/study notes:** Wrapper-only.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror-basic-3.sh`
- **Purpose:** Variant runner with start mirror count `3`.
- **Key symbols/config:** `SKIP_WITH_LVMPOLLD=1`, `test_many 3`.
- **Dependencies:** shared mirror-base script.
- **Integration role:** Matrix partition.
- **Risks/study notes:** Wrapper-only.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror-basic.sh`
- **Purpose:** Exhaustive mirror up/down conversion matrix across mirror counts, log types, and active/inactive states.
- **Key symbols/config:** `test_lvconvert`, `test_many`, `log_name_to_count`, log types `core/disk/mirrored`, allocation fallback `--alloc anywhere`.
- **Dependencies:** `lib/inittest`, mirror-log support config, prepared VG/devices.
- **Integration role:** Foundational mirror conversion combinatoric test logic reused by wrapper scripts.
- **Risks/study notes:** Heavy matrix and resource assumptions; multiple FIXMEs around allocation/device specificity.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror-split.sh`
- **Purpose:** Validate `--splitmirrors` for mirror segtype, including failure when components are open.
- **Key symbols/config:** split from 3-way mirror; open internal `mimage/mlog`; disable retry deactivation to force fast failure.
- **Dependencies:** mirror support, DM mapper paths for internal sub-LVs.
- **Integration role:** Regression for mirror split behavior under busy devices.
- **Risks/study notes:** Timing/sleep-sensitive; leaves FIXME about residual devices.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror-updown.sh`
- **Purpose:** Test adding and removing mirror legs during conversion.
- **Key symbols/config:** `lvconvert -m+1 -b`, then `-m-1`; zero-backed devices to avoid heavy storage use.
- **Dependencies:** mirror support, prepared PVs/VG.
- **Integration role:** Targeted test for concurrent up/down leg operations.
- **Risks/study notes:** Intentionally exercises race-prone conversion states.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-mirror.sh`
- **Purpose:** Large mirror conversion suite: linear<->mirror, log conversion, active/inactive flows, conversion while syncing, and edge-case regressions.
- **Key symbols/config:** `mirror_segtype_default`, `--mirrorlog`, `--splitmirrors`, `LVM_TEST_TAG`, sync waits, multiple bug references.
- **Dependencies:** mirror support, dmsetup/lvs introspection, throttle/delay helpers.
- **Integration role:** Primary behavioral regression coverage for legacy mirror target semantics.
- **Risks/study notes:** Extensive timing dependencies and many FIXMEs indicate brittle areas and historical behavior contracts.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-allocation.sh`
- **Purpose:** Validate RAID conversion allocation constraints and non-overlap rules.
- **Key symbols/config:** negative conversions reusing PVs, `--repair` after device failure, comments about `--alloc anywhere` not honored.
- **Dependencies:** RAID support, explicit device placement and failure simulation.
- **Integration role:** Guards allocation safety semantics during RAID convert/repair.
- **Risks/study notes:** Documents known limitation: RAID conversion policy handling gaps.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-regionsize.sh`
- **Purpose:** Verify RAID `regionsize` updates and invalid sizes across raid1/raid6/raid10.
- **Key symbols/config:** `_test_regionsize`, `_not_test_regionsize`, repeated fsck after conversions.
- **Dependencies:** ext4/fsck tools, raid version gates (`1.9.0`, `1.12.0`, `1.14.0`).
- **Integration role:** Ensures CLI validation and metadata field reporting for region size tuning.
- **Risks/study notes:** Some FIXME around expected failures; dependent on kernel reshape support.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-linear_to_raid6-single-type.sh`
- **Purpose:** Multi-step takeover/reshape from linear toward raid6 through intermediate layouts.
- **Key symbols/config:** repeated `lvconvert --type raid6 ...`, checks of `segtype`, `stripes`, `data_stripes`, `reshape_len_le`.
- **Dependencies:** raid reshape support (`1.14.0`), ext4/fsck.
- **Integration role:** Verifies deterministic stepwise state machine for complex takeover.
- **Risks/study notes:** Comments still reference older names (“raid5_ls step”), so reading expected transitions carefully is important.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-linear_to_striped-single-type.sh`
- **Purpose:** Multi-step conversion from linear to striped via raid transitional forms.
- **Key symbols/config:** `lvconvert --type striped` repeated, expected segtype progression `raid1 -> raid5_n -> striped`.
- **Dependencies:** raid reshape support, ext4/fsck.
- **Integration role:** Tests “single requested type” API performing internal takeover choreography.
- **Risks/study notes:** Duplicate check line for `data_stripes`; potential maintenance confusion.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-linear_to_striped.sh`
- **Purpose:** Single-step style linear->striped path with explicit intermediate checks.
- **Key symbols/config:** `--ty raid5_n`, `--stripes`, `reshape_len_le`, region/stripe sizes.
- **Dependencies:** raid reshape support, ext4/fsck.
- **Integration role:** Baseline reshape conversion path coverage.
- **Risks/study notes:** Uses abbreviated `--ty`; CLI shorthand stability matters.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-load.sh`
- **Purpose:** Validate reshape under concurrent filesystem IO and delayed device.
- **Key symbols/config:** mount/copy/sync background load, `aux delay_dev`, stripe-size reshape, post-fsck.
- **Dependencies:** ext4/mount, raid reshape support, kernel blacklist for known crashing version.
- **Integration role:** Stress/regression test for online reshape robustness.
- **Risks/study notes:** Timing and process-kill behavior may be flaky across environments.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-size.sh`
- **Purpose:** Deep validation of LV size consistency during stripe add/remove reshape workflows.
- **Key symbols/config:** large helper set (`_get_size`, `_check_size_timeout`, `_add_stripes`, `_remove_stripes`), `--noudevsync` hack, optional `resize2fs`.
- **Dependencies:** kernel `>=6.9`, high RAM, ext4/fsck (optionally resize2fs), many PVs.
- **Integration role:** Advanced guardrail for asynchronous kernel size updates during restriping.
- **Risks/study notes:** Complex and timing-heavy; contains explicit hacks/FIXMEs and optional skipped checks (`SKIP_FSCK`, `SKIP_RESIZE`).

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-striped_to_linear-single-type.sh`
- **Purpose:** Multi-step conversion from striped to linear through raid intermediates.
- **Key symbols/config:** `--type linear` repeated to trigger staged transitions and freed-leg cleanup.
- **Dependencies:** raid reshape support, ext4/fsck.
- **Integration role:** Verifies reverse takeover pipeline and shrink semantics.
- **Risks/study notes:** Relies on `--force` for shrinking conversion; subtle for capacity handling.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-striped_to_linear.sh`
- **Purpose:** Single-step style striped->linear workflow with intermediate raid5/raid1 states.
- **Key symbols/config:** `--ty raid5`, reshape with `--stripes 1`, later conversion to `raid1` then `linear`.
- **Dependencies:** raid reshape support, ext4/fsck.
- **Integration role:** Coverage of down-takeover path and reshape-space removal.
- **Risks/study notes:** Several FIXMEs and odd intermediate checks reflect evolving CLI/state behavior.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-stripes-load-fail.sh`
- **Purpose:** Reshape under IO plus induced device failures.
- **Key symbols/config:** load generation with `cp`/`sync`, `aux delay_dev`, `aux disable_dev`, reshape to more stripes.
- **Dependencies:** raid `1.13.2+`, ext4/mount, kernel skip list.
- **Integration role:** Fault-injection resilience test during live restriping.
- **Risks/study notes:** Highly race/timing dependent; abrupt failures can vary by kernel/device-mapper behavior.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-stripes-load-reload.sh`
- **Purpose:** Validate data integrity when reloading DM table during ongoing reshape.
- **Key symbols/config:** random data file + md5, repeated `dmsetup load/suspend/resume`, conditional kernel skip.
- **Dependencies:** md5sum, ext4, raid reshape support.
- **Integration role:** Regression for corruption risks during DM table reload operations mid-reshape.
- **Risks/study notes:** Explicit FIXME about data volume/load realism; kernel-version-sensitive branch.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape-stripes-load.sh`
- **Purpose:** Basic reshape-under-load scenario (no table reload).
- **Key symbols/config:** concurrent copy load, delayed PV, reshape to 15 stripes, post-fsck.
- **Dependencies:** raid `1.13.2+`, ext4/mount, kernel blacklist.
- **Integration role:** General IO-stress coverage for stripe-count reshape.
- **Risks/study notes:** Contains minor path typo style (`$DM_DEV_DIR//$vg/$lv1`) but likely harmless; timing-sensitive.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-reshape.sh`
- **Purpose:** Comprehensive reshape/takeover matrix across raid5/raid6/striped/raid10 layouts and stripe counts.
- **Key symbols/config:** helper wrappers (`_lvcreate`, `_lvconvert`, `_reshape_layout`), `LVM_SKIP_LARGE_TESTS`, many takeover transitions.
- **Dependencies:** raid reshape support, ext4/fsck, high RAM and many PVs for large mode.
- **Integration role:** Central long-form regression for raid reshape topology transitions.
- **Risks/study notes:** Very broad and brittle; includes invalid command strings/tests and multiple TODO/FIXME placeholders.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-restripe-linear.sh`
- **Purpose:** Restripe-oriented conversion from linear through raid forms back to striped.
- **Key symbols/config:** negative checks without `--type`, then explicit `--type striped`, `resize2fs` after growth.
- **Dependencies:** raid reshape support, ext4/fsck/resize2fs.
- **Integration role:** Focused validation of restriping CLI expectations.
- **Risks/study notes:** Semantics depend on implicit staged takeover behavior.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-status-validation.sh`
- **Purpose:** Validate `dmsetup status` fields during RAID sync/recover transitions.
- **Key symbols/config:** loops parsing status tokens (`a[5]`, `a[6]`, `a[7]`), expected state strings (`Aa`, `AA`, `recover`, `idle`, `resync`).
- **Dependencies:** raid `>=1.13.0`, delayed device helpers, dmsetup.
- **Integration role:** Guards low-level status reporting contract used by tools/monitoring.
- **Risks/study notes:** Parsing positional dmsetup output is fragile against format changes.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-takeover-alloc-failure.sh`
- **Purpose:** Ensure failed takeover allocations do not leak partial RAID sub-LVs.
- **Key symbols/config:** `check_sub_lvs`, `check_no_sub_lvs`, conversions from striped to raid4/5/6/raid0_meta.
- **Dependencies:** raid `1.9.1+`.
- **Integration role:** Cleanup/integrity regression for failed conversion paths.
- **Risks/study notes:** Good canary for orphan sub-LV regressions.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-takeover-linear_to_raid4.sh`
- **Purpose:** Stepwise linear->raid4 conversion verification.
- **Key symbols/config:** repeated `lvconvert --ty raid4 --stripes 3`, `detect_error_leak_` (no lingering error targets).
- **Dependencies:** raid reshape support, ext4/fsck.
- **Integration role:** Targeted takeover path with explicit leak detection.
- **Risks/study notes:** Depends on precise intermediate segtypes (`raid1` then `raid4`).

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-takeover-raid4_to_linear.sh`
- **Purpose:** Reverse stepwise raid4->linear conversion with stripe removal phases.
- **Key symbols/config:** forced reshape for shrink, follow-up conversion to remove freed stripes, leak detection.
- **Dependencies:** raid reshape support, ext4/fsck.
- **Integration role:** Complements linear_to_raid4 by validating inverse pipeline.
- **Risks/study notes:** Multiple sequential operations required; fragile if kernel reshape completion semantics shift.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-takeover-thin.sh`
- **Purpose:** Check thin-pool data/meta LVs can convert raid1/raid10 and back.
- **Key symbols/config:** loop on `pool_tdata`/`pool_tmeta`, table grep for `raid1`/`linear`, lock-holder variation (thin pool vs thin LV).
- **Dependencies:** thin + raid support.
- **Integration role:** Ensures thin internals tolerate RAID takeover in active lock contexts.
- **Risks/study notes:** Typo in comment (“thin-poll”) only cosmetic; relies on dm table string matching.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid-takeover.sh`
- **Purpose:** Very broad RAID takeover conversion matrix across mirror/raid/striped families.
- **Key symbols/config:** `_lvcreate/_lvconvert/_not_lvconvert`, `correct_raid4_layout` gating, `detect_error_leak_`.
- **Dependencies:** raid `>=1.12.0`, ext4/fsck, many conversion capabilities.
- **Integration role:** Master coverage for conversion compatibility and staged transitions.
- **Risks/study notes:** Contains many FIXMEs and partially disabled expectations; maintenance-heavy.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid.sh`
- **Purpose:** Core RAID convert/split/merge/replace behavior suite, especially RAID1 transitions.
- **Key symbols/config:** loops over mirror counts and snapshot-under-origin mode, `--splitmirrors --trackchanges`, replacement matrix.
- **Dependencies:** raid support, ext4/fsck, dmsetup.
- **Integration role:** Foundational functional regression coverage for `lvconvert` RAID semantics.
- **Risks/study notes:** Large matrix + snapshot interactions can produce residual artifacts (several FIXME reminders).

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid0-striped.sh`
- **Purpose:** Verify raid0 can convert to striped.
- **Key symbols/config:** `lvconvert --type striped`, segtype assertion.
- **Dependencies:** raid `>=1.7.0`.
- **Integration role:** Minimal conversion sanity check.
- **Risks/study notes:** Narrow scope; quick sentinel test.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid0_to_raid10.sh`
- **Purpose:** Test raid0 to raid10 conversion path (rhbz1514500).
- **Key symbols/config:** create raid0, extend, then `lvconvert --ty raid10 -R512K`.
- **Dependencies:** raid `>=1.12.0`, enough PVs.
- **Integration role:** Regression for specific historical bug path.
- **Risks/study notes:** No deep post-checks beyond successful conversion.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid1-split-trackchanges.sh`
- **Purpose:** Verify conversion restrictions when RAID1 split with `--trackchanges` is active.
- **Key symbols/config:** many `not lvconvert --ty ...` forbidden conversions.
- **Dependencies:** raid support.
- **Integration role:** Guards lock-down semantics for tracked split state.
- **Risks/study notes:** Pure negative test; useful for policy regressions.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid10.sh`
- **Purpose:** Validate RAID10 device replacement constraints.
- **Key symbols/config:** `get_image_pvs`, replace single/adjacent/non-adjacent devices, wait for sync.
- **Dependencies:** raid `>=1.3.1`, 9 PVs.
- **Integration role:** Confirms replacement safety rules per stripe mirror copies.
- **Risks/study notes:** Assumes stable image ordering from helper parsing.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid456.sh`
- **Purpose:** Validate replace limits for RAID4/5/6 (`<= parity count`).
- **Key symbols/config:** dynamic level list, replacement loop with boundary checks.
- **Dependencies:** `raid456_replace_works`, raid support.
- **Integration role:** Safety-rule coverage for multi-device replacement.
- **Risks/study notes:** String-built replace options and loop math are easy to break if device indexing changes.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-raid5_to_raid10.sh`
- **Purpose:** Multi-step conversion from raid5 to raid10 via transitional segtypes.
- **Key symbols/config:** expected chain `raid5 -> raid5_n -> raid0_meta -> raid10`.
- **Dependencies:** raid `1.13.2+`, ext4/fsck.
- **Integration role:** Specific takeover path coverage for mixed RAID families.
- **Risks/study notes:** Uses field `region_size` name; ensure consistency with `regionsize` reporting in other tests.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-cache.sh`
- **Purpose:** Test repair and forced uncache behavior for failed cache pools in writethrough/writeback modes.
- **Key symbols/config:** `--uncache` prompt semantics, `--repair`, metadata spare behavior, health status checks, forced drop with `--force --yes`.
- **Dependencies:** cache `>=1.7.0`, ext4/fsck, dmsetup status.
- **Integration role:** Recovery-path validation for cache metadata/data failures.
- **Risks/study notes:** Behavior differs on older kernels; includes workaround sections and timing caveats.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-dmeventd.sh`
- **Purpose:** Validate dmeventd-driven mirror repair after device loss.
- **Key symbols/config:** `prepare_dmeventd`, monitored mirror, disable/enable devices, `vgck --updatemetadata`.
- **Dependencies:** mirror recovery support, mkfs.ext2.
- **Integration role:** Integration between monitoring daemon and repair logic.
- **Risks/study notes:** Uses fixed sleep instead of explicit polling.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-mirror.sh`
- **Purpose:** Repair mirror leg/log failures during active IO, verify FS integrity.
- **Key symbols/config:** delayed device failure loop over image/log devices, `--repair`, mount+dd workload.
- **Dependencies:** mkfs.ext3/fsck, mirror support, delay/disable helpers.
- **Integration role:** Live-workload mirror repair regression.
- **Risks/study notes:** Has conditional skip if sync progressed too far; timing dependent.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-policy.sh`
- **Purpose:** Verify `--repair --use-policies` behavior for mirror image/log fault policies.
- **Key symbols/config:** `cleanup_`, `repair_`, policies `remove/replace`, fallback to corelog.
- **Dependencies:** mirror support, lvmconf policy injection, device failure simulation.
- **Integration role:** Policy engine correctness for automated repair choices.
- **Risks/study notes:** Heavily depends on deterministic spare availability.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-raid-dmeventd.sh`
- **Purpose:** Smoke test dmeventd auto-repair flow for RAID1 after failures.
- **Key symbols/config:** `raid_fault_policy=allocate`, monitored 4-way raid1, disable/enable devices.
- **Dependencies:** raid support, dmeventd, mkfs.ext3.
- **Integration role:** End-to-end monitoring/repair orchestration check.
- **Risks/study notes:** Mostly observational (prints tables/status); limited assertions.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-raid.sh`
- **Purpose:** Extensive RAID repair scenarios across raid1/5/6/10 with transient and persistent failures.
- **Key symbols/config:** `delay` helper, varying `RAID_SIZE`, `--repair`, `vgreduce --removemissing`, reintroduce PV metadata.
- **Dependencies:** raid support + replacement capability, multiple devices.
- **Integration role:** Main repair-path stress suite for RAID LVs.
- **Risks/study notes:** Many timing assumptions and `should not` expectations due race with fast sync.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-raid5.sh`
- **Purpose:** Validate raid5 repair behavior under multiple failed legs, including activation constraints.
- **Key symbols/config:** transient errors with `aux error_dev`, repeated `--repair`, expected activation failures.
- **Dependencies:** raid `>=1.8.0`.
- **Integration role:** Focused regression, including mention of historical kernel crash in older raid5 target.
- **Risks/study notes:** Explicit kernel bug note; semantics rely on exact fault tolerance boundaries.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-replace.sh`
- **Purpose:** Test mirror repair with replacement under different log modes and partial/full spare availability.
- **Key symbols/config:** capture warnings from `--repair`, mirrored log cases, inactive-log failure fallback behavior.
- **Dependencies:** mirror support (including mirrored log where available), device disable helpers.
- **Integration role:** Complements policy tests with explicit replace outcome checks.
- **Risks/study notes:** Uses grep on warning text; output-format changes could break assertions.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-snapshot.sh`
- **Purpose:** Ensure mirror repair works when snapshot exists on mirror LV.
- **Key symbols/config:** create mirror + snapshot, fail devices, `lvconvert --repair`, metadata cleanup.
- **Dependencies:** mirror/snapshot support.
- **Integration role:** Cross-feature repair compatibility regression.
- **Risks/study notes:** Interactive `echo n |` pattern may hide prompt behavior differences.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-thin-raid.sh`
- **Purpose:** Repair thin-pool metadata LV when thin pool is backed by raid1 data/meta LVs.
- **Key symbols/config:** requires thin toolchain versions; repair while inactive; checks resulting meta layouts and pmspare placement.
- **Dependencies:** thin + raid + thin_check/dump/repair tools.
- **Integration role:** Hybrid thin-on-raid metadata repair coverage.
- **Risks/study notes:** Tool-version gating means coverage may skip in minimal environments.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-thin.sh`
- **Purpose:** Manual and automated thin-pool metadata repair flow validation.
- **Key symbols/config:** metadata swap (`--poolmetadata`), damage injection (`dd`), external thin_repair tools, `lvconvert --repair`.
- **Dependencies:** thin support + thin_check/dump/repair tools + ext2/fsck.
- **Integration role:** Core thin metadata repair regression, including preserving pool settings after swap-back.
- **Risks/study notes:** Damage offset is heuristic; may be version-sensitive.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-transient-dmeventd.sh`
- **Purpose:** Check transient mirror failure recovery via dmeventd without lingering unknown devices.
- **Key symbols/config:** monitor mirror, temporary device disable, post-recovery grep checks.
- **Dependencies:** dmeventd, mirror recovery support.
- **Integration role:** Daemon-managed transient repair verification.
- **Risks/study notes:** Sleep-based stabilization window; potential flakiness.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair-transient.sh`
- **Purpose:** Non-dmeventd transient mirror repair behavior check.
- **Key symbols/config:** inject errors, run `lvconvert --repair`, clean metadata with `vgreduce`.
- **Dependencies:** mirror recovery support.
- **Integration role:** Manual-path counterpart to dmeventd transient test.
- **Risks/study notes:** Uses background mkfs and short sleeps; nondeterministic timing possible.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-repair.sh`
- **Purpose:** Legacy comprehensive mirror repair tests for multiple-device and log failures.
- **Key symbols/config:** helper `recreate_vg_`, `_check_mlog`, varied failure patterns and fallback expectations.
- **Dependencies:** mirror support with mirrored logs enabled.
- **Integration role:** Broad regression for historical mirror repair behavior.
- **Risks/study notes:** Old-style workflows; heavy reuse of destructive VG recreation paths.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-snapshot-cache.sh`
- **Purpose:** Validate snapshot conversion rules with cache objects (origin, cpool, internal cdata/cmeta).
- **Key symbols/config:** many negative conversions with grep on error text; successful snapshot of cached origin.
- **Dependencies:** cache support.
- **Integration role:** Rule enforcement for snapshot/caching compatibility and visibility constraints.
- **Risks/study notes:** Strong dependence on exact error wording (`not supported`, `lv_is_visible`, `not accept`).

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-snapshot-mirror.sh`
- **Purpose:** Validate snapshot conversion constraints for mirror and internal mirror sub-LVs.
- **Key symbols/config:** reject mirror as COW, reject subLVs, allow mirror as origin.
- **Dependencies:** mirror support.
- **Integration role:** Snapshot compatibility guard for mirror stack internals.
- **Risks/study notes:** Error-string matching makes it sensitive to message changes.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-snapshot-raid.sh`
- **Purpose:** Validate snapshot conversion constraints for RAID and internal rimage/rmeta LVs.
- **Key symbols/config:** reject raid as COW, reject internal sub-LVs as COW/origin, allow raid origin snapshot.
- **Dependencies:** raid support.
- **Integration role:** Snapshot compatibility rules for RAID internals.
- **Risks/study notes:** Same error-text fragility pattern.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-snapshot-thin.sh`
- **Purpose:** Validate snapshot conversion constraints with thin pools/thin internals.
- **Key symbols/config:** reject pool/tdata/tmeta/pmspare cases; allow thin origin + linear COW snapshot conversion.
- **Dependencies:** thin support.
- **Integration role:** Compatibility envelope for old snapshot semantics around thin structures.
- **Risks/study notes:** Uses hidden LV discovery (`_pmspare`), so naming/report config changes can affect behavior.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-snapshot.sh`
- **Purpose:** Generic snapshot conversion rule tests (valid/invalid origin/COW relationships, minimum size).
- **Key symbols/config:** mix of virtual snapshot, real snapshot, striped origin case.
- **Dependencies:** snapshot support, small VG extent size.
- **Integration role:** Baseline conversion semantics for classic snapshots.
- **Risks/study notes:** Includes old-target compatibility caveat for tiny chunk sizes.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-striped-raid0.sh`
- **Purpose:** Verify striped converts to `raid0_meta`.
- **Key symbols/config:** simple `lvconvert --type raid0_meta`.
- **Dependencies:** raid `>=1.7.0`.
- **Integration role:** Minimal conversion symmetry check.
- **Risks/study notes:** Narrow smoke coverage.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-thin-external-cache.sh`
- **Purpose:** Convert cached thick LV to thin using external origin, including cache mode restrictions.
- **Key symbols/config:** must switch `writeback`->`writethrough` before conversion; split/recache external origin; filesystem/mount continuity checks.
- **Dependencies:** thin `>=1.5.0`, cache `>=1.7.0`, fsck/mkfs.
- **Integration role:** Cross-feature conversion path for thin external origins with cache stacking.
- **Risks/study notes:** In-use mount checks and cache split/reapply are stateful and can be fragile.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-thin-external-stack.sh`
- **Purpose:** Validate chained thin external-origin stacks within one or multiple thin pools, plus prohibited conversions.
- **Key symbols/config:** repeated `lvconvert --originname`, active/inactive expectations for external origins, dm table checks.
- **Dependencies:** thin `>=1.5.0`, ext4/fsck.
- **Integration role:** Advanced coverage of external-origin chaining semantics and lifecycle behavior.
- **Risks/study notes:** Explicit note that self-cycling is not prevented; potential topology-risk area.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-thin-external.sh`
- **Purpose:** Core test for converting thick LVs to thin with external origins and chaining.
- **Key symbols/config:** snapshot-origin constraints, pool chunk alignment checks, read-only external origin semantics, chain conversions (`extorg*`).
- **Dependencies:** thin `>=1.5.0`, ext2/fsck, 2-PV setup with snapshot-backed fake large device.
- **Integration role:** Foundational regression for external-origin feature behavior and constraints.
- **Risks/study notes:** Complex scenario with many transitions; includes legacy compatibility toggles and FIXME comments.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-thin-from-thick.sh`
- **Purpose:** Convert various thick LV types (`error`, `zero`, `linear`, `raid`, `cache`, `writecache`, `vdo`) to thin.
- **Key symbols/config:** helper `_convert_to_thin`, metadata placement assertions, activation-skip preservation.
- **Dependencies:** thin support; optional raid/cache/writecache/vdo features; ext4/fsck.
- **Integration role:** Broad compatibility check for “thin-from-thick” conversions.
- **Risks/study notes:** Feature-conditional branches reduce uniform coverage across environments.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-thin-raid.sh`
- **Purpose:** Test thin-pool conversion from RAID LVs and subsequent split/merge mirror operations on tdata/tmeta.
- **Key symbols/config:** convert raid data+meta to thinpool, splitmirrors with/without trackchanges, merge back, add legs.
- **Dependencies:** thin + raid support.
- **Integration role:** Validates thin internal LV RAID behavior post-conversion.
- **Risks/study notes:** Uses temporary `INVALID=not` workaround for return-code inconsistency.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-thin-vdo.sh`
- **Purpose:** Convert LV to thin-pool with VDO data LV backend (`--pooldatavdo`).
- **Key symbols/config:** negative cases for in-use LV and existing FS prompt, dedupe/compression flag assertions on `_tdata`.
- **Dependencies:** thin + vdo, ext4.
- **Integration role:** Regression for thin-pool-on-VDO conversion path and option propagation.
- **Risks/study notes:** Prompt/force semantics are central; checks for no stray LVs on failed convert.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-thin.sh`
- **Purpose:** Large thin-pool conversion/validation suite (metadata sizing, chunksize rules, swapping metadata, prohibitions).
- **Key symbols/config:** extensive `invalid/fail/not` checks, `--poolmetadata`, `--poolmetadatasize`, chunk-size bounds, warning greps.
- **Dependencies:** thin support, synthetic large PV stack, optional raid/cache features.
- **Integration role:** Core validation matrix for thin conversion CLI and metadata policy.
- **Risks/study notes:** Heavy on warning text and boundary heuristics; includes architecture-dependent branches.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-twostep.sh`
- **Purpose:** Ensure certain mirror/log transformations require two-step conversions.
- **Key symbols/config:** expect “two steps” error when combining `-m` change with `--mirrorlog` change.
- **Dependencies:** mirror support.
- **Integration role:** CLI validation around staged conversion requirements.
- **Risks/study notes:** Message-string assertion.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-vdo-raid.sh`
- **Purpose:** Exercise VDO pool data LV conversion to RAID and back; check rename constraints.
- **Key symbols/config:** convert `vpool_vdata` and whole `vpool` to raid1, nosync raid LV to vdopool, fsck after rename flow.
- **Dependencies:** vdo + raid + ext4.
- **Integration role:** Coverage of vdo/raid interoperability at both component and top-level LV APIs.
- **Risks/study notes:** Uses zero-backed extents to reduce IO cost; rename semantics are important.

## FILE: `sources/base-system/lvm2/test/shell/lvconvert-vdo.sh`
- **Purpose:** Validate conversion to VDO pool and forbidden conversions from unsupported source types.
- **Key symbols/config:** gating with `have_vdo`; warning prompt checks; `--vdosettings` propagation; shorthand `--vdopool`.
- **Dependencies:** vdo support; optional thin/cache for negative matrix.
- **Integration role:** Main conversion coverage for VDO pool feature.
- **Risks/study notes:** Heavily error-message based for “not permitted” paths.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-cache-fail.sh`
- **Purpose:** Failure-path test for creating cache with insufficient resources.
- **Key symbols/config:** `fail lvcreate -H ...` then inspect VG/LV state.
- **Dependencies:** cache support.
- **Integration role:** Ensures creation failure leaves consistent metadata/device state.
- **Risks/study notes:** Minimal assertions; mostly diagnostic output.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-cache-no-tools.sh`
- **Purpose:** Validate activation/deactivation behavior when `cache_check` tool is missing/old/invalid.
- **Key symbols/config:** fake tool generator, format v2 vs forced v1 (`allocation/cache_metadata_format=1`), `check_change_failed_`.
- **Dependencies:** cache support, lvmconf override for cache_check executable.
- **Integration role:** Robustness for environments lacking proper cache tooling.
- **Risks/study notes:** Strongly tied to expected version-parsing behavior and warning text.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-cache-raid.sh`
- **Purpose:** Ensure creating cache atop RAID1 origin works and internal naming is correct.
- **Key symbols/config:** `lvcreate --cache` on raid1 LV, checks renamed `_corig_rimage_0`.
- **Dependencies:** cache + raid support.
- **Integration role:** Interop sanity for cache with RAID origins.
- **Risks/study notes:** Small focused regression (historical bugs referenced).

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-cache-snapshot.sh`
- **Purpose:** Create snapshot of cached LV and test merge/activation/uncache behavior.
- **Key symbols/config:** snapshot creation on cached origin, merge, fsck checks before/after uncache.
- **Dependencies:** cache `>=1.5.0`, ext2/fsck.
- **Integration role:** Snapshot lifecycle compatibility with cached origins.
- **Risks/study notes:** Intentionally expects post-merge FS inconsistency before uncache.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-cache.sh`
- **Purpose:** Comprehensive `lvcreate` cache/cache-pool CLI semantics, argument validation, permissions, settings propagation.
- **Key symbols/config:** huge invalid/fail matrix, explicit/implicit pool naming, `cachemode/policy/settings/chunksize`, permission bit checks.
- **Dependencies:** cache support, dmsetup/lvs checks.
- **Integration role:** Primary CLI behavior test suite for cache creation workflows.
- **Risks/study notes:** Large surface area; many message/field expectations and some allocator-related FIXMEs.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-external-dmeventd.sh`
- **Purpose:** Ensure converted external origin (from monitored raid LV) remains monitored by dmeventd.
- **Key symbols/config:** thin external conversion of RAID LV; `seg_monitor` checks before/after activation cycle.
- **Dependencies:** thin + raid + dmeventd.
- **Integration role:** Monitoring continuity regression for external origin conversion.
- **Risks/study notes:** Focused but important for operational monitoring guarantees.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-large-raid.sh`
- **Purpose:** Create/extend very large RAID LVs (hundreds of TiB to PiB) and convert large linear->raid1.
- **Key symbols/config:** `can_use_16T`, giant PV setup, segtype loops, `--nosync` rules, leg status checks.
- **Dependencies:** raid resizable support, large-device-capable environment.
- **Integration role:** Stress/scale regression for size handling and metadata arithmetic.
- **Risks/study notes:** Environment-heavy; mostly skipped on typical CI unless huge virtual devices are available.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-large-raid10.sh`
- **Purpose:** Large RAID10 creation and extension using fake huge snapshot-backed PVs.
- **Key symbols/config:** create virtual 520T snapshots as PVs, build `vg1`, extend raid10 up to 1PiB.
- **Dependencies:** raid resizable + large-device capability.
- **Integration role:** Scale-path validation specifically for raid10 geometry.
- **Risks/study notes:** Uses synthetic setup and `--nosync`; real-world performance/behavior not fully represented.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-large.sh`
- **Purpose:** Large LV sizing/resizing diagnostics with snapshot-backed pseudo-1024T PV.
- **Key symbols/config:** create giant virtual snapshot, pvcreate on DM LV, `%VG` resize checks.
- **Dependencies:** large-device capability.
- **Integration role:** Generic large-size arithmetic and percent-based resize validation.
- **Risks/study notes:** Contains FIXME on expected snapshot size display.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-mirror.sh`
- **Purpose:** Mirror creation variants (corelog/disklog, nosync, redundancy checks).
- **Key symbols/config:** `mirror_logs_require_separate_pvs`, `check mirror_images_redundant`, log placement checks.
- **Dependencies:** mirror support.
- **Integration role:** Baseline `lvcreate` mirror semantics and constraints.
- **Risks/study notes:** Includes explicit failure expectation for insufficient PVs with disklog.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-missing.sh`
- **Purpose:** Ensure lvcreate fails when a VG PV is missing/offline.
- **Key symbols/config:** disable one dev then `not lvcreate`.
- **Dependencies:** basic VG/PV helpers.
- **Integration role:** Simple missing-device guard.
- **Risks/study notes:** Minimal coverage by design.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-operation.sh`
- **Purpose:** Misc lvcreate diagnostics: snapshots on metadata-copies=0 PV, mirrored-log allocation behavior.
- **Key symbols/config:** `cleanup_lvs` checks DM table cleanup, `--alloc anywhere` mirror cases.
- **Dependencies:** mirrored log support, 2-PV setup.
- **Integration role:** Operational correctness and cleanup behavior checks.
- **Risks/study notes:** Mixed scenarios in one file; useful as regression bucket.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-pvtags.sh`
- **Purpose:** Test PV tag-based allocation for striped and mirror creations.
- **Key symbols/config:** `pvchange --addtag fast`, using `@fast` as allocation selector, expected failures with insufficient PVs.
- **Dependencies:** tag-capable allocation logic.
- **Integration role:** Allocation selector semantics regression.
- **Risks/study notes:** Uses direct mapper path in one negative case, could vary by environment naming.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-raid-nosync.sh`
- **Purpose:** Validate `--nosync` support/rejection across RAID levels and leg status reporting.
- **Key symbols/config:** `_check_raid_in_loop`, delayed first leg, expected health strings per type, raid6 nosync rejection.
- **Dependencies:** raid `>=1.7.0`, optional raid4.
- **Integration role:** Feature-contract test for initialization semantics per RAID type.
- **Risks/study notes:** Workarounds around transient status reporting indicate possible race sensitivity.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-raid-volume_list.sh`
- **Purpose:** Ensure failed RAID creation due to `activation/volume_list` leaves no residual sub-LVs.
- **Key symbols/config:** volume_list excludes VG, negative `lvcreate`, checks `_rmeta/_rimage` absence.
- **Dependencies:** raid support.
- **Integration role:** Cleanup correctness for activation-policy-induced create failure.
- **Risks/study notes:** Good guard for orphaned internal LV regressions.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-raid.sh`
- **Purpose:** Main RAID lvcreate suite: level variants, recovery-rate fields, `100%FREE` sizing math, implicit stripe logic.
- **Key symbols/config:** loops over raid5/6 variants, `raid_stripe_all_devices` compatibility mode, device-count assertions via helper.
- **Dependencies:** raid support (optional raid4), 6 PV setup.
- **Integration role:** Core creation semantics and allocation arithmetic regression for RAID LVs.
- **Risks/study notes:** Many numeric size expectations are tightly coupled to extent geometry.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-raid1-inconsistent-metadata.sh`
- **Purpose:** Regression for inconsistent metadata after transient device failures and repair (`RHEL-116884`).
- **Key symbols/config:** failure/recovery flow, `vgck --updatemetadata`, creation failure before fix, success after fix.
- **Dependencies:** raid support.
- **Integration role:** Protects against corrupted/empty LV segment creation under stale PV metadata.
- **Risks/study notes:** Relies on exact warning text and metadata inconsistency manifestation timing.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-raid1-read-error.sh`
- **Purpose:** Reproduce/read-path check for kernel raid1 read-error bug when first leg sectors fail.
- **Key symbols/config:** `aux error_dev` on sector range, direct `dd` read from RAID1 LV.
- **Dependencies:** raid support.
- **Integration role:** Targeted kernel interaction regression probe.
- **Risks/study notes:** Very environment/kernel specific; shell is `/bin/sh` (not bash) unlike most files.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-raid10.sh`
- **Purpose:** RAID10 creation semantics, recovery-rate fields, `100%FREE`, implicit stripe count, compatibility mode.
- **Key symbols/config:** `lv_devices` helper, checks for mirror-count constraints and device counts.
- **Dependencies:** raid support.
- **Integration role:** Core `lvcreate` RAID10 behavior coverage.
- **Risks/study notes:** Allocation expectations depend on extent geometry and config toggle `raid_stripe_all_devices`.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-repair.sh`
- **Purpose:** Test VG/LV behavior after missing-device removal and metadata inconsistency scenarios.
- **Key symbols/config:** repeated disable/enable pairs, `vgreduce --removemissing`, “tricky dd” metadata restore tricks.
- **Dependencies:** basic VG/PV/LV ops.
- **Integration role:** Legacy resilience checks for recovery from metadata/device inconsistencies.
- **Risks/study notes:** Intentionally “dirty” manipulations and known weird states (active LV without metadata awareness).

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-signature-wiping.sh`
- **Purpose:** Validate signature wiping behavior (`swap`) under combinations of `-Z`/`-W` and config.
- **Key symbols/config:** helpers `_is_swap`, `_was_wiping`, config `wipe_signatures_when_zeroing_new_lvs`.
- **Dependencies:** blkid/mkswap, error device injection.
- **Integration role:** Ensures predictable signature-wipe policy during LV creation.
- **Risks/study notes:** Tool-specific blkid behavior may skip test; relies on log-message matching.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-small-snap.sh`
- **Purpose:** Verify minimum snapshot size/chunk constraints and clean failure messaging.
- **Key symbols/config:** tiny extent VG (`4k`), snapshots with varying chunk sizes, grep for “smaller”.
- **Dependencies:** snapshot support.
- **Integration role:** Boundary validation for small snapshot metadata sizing.
- **Risks/study notes:** Checks that failure does not suspend origin unexpectedly.

## FILE: `sources/base-system/lvm2/test/shell/lvcreate-striped-mirror.sh`
- **Purpose:** Test striped mirror creation geometry and rounding behavior.
- **Key symbols/config:** various `-i`/`-l`/`-m` combos, check no rounding vs expected rounding warnings.
- **Dependencies:** mirror support, sufficient PV count.
- **Integration role:** Geometry/alignment diagnostics for striped mirror layouts.
- **Risks/study notes:** Explicit grep on rounding message format makes it output-sensitive.

