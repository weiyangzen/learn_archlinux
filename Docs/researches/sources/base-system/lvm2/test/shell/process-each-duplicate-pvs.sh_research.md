# Research: sources/base-system/lvm2/test/shell/process-each-duplicate-pvs.sh

Source group: `group-003869-7853038caaf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/test/shell/name-mangling.sh`
- **Purpose:** Validates `dmsetup` name mangling behavior across `none`, `auto`, and `hex` modes for create/remove/info/mangle flows.
- **Important symbols/config:** `CHARACTER_WHITELIST`; error markers (`FAIL_MIXED`, `FAIL_MULTI`, `FAIL_BLACK`); helpers `create_dm_dev`, `check_create_and_remove`, `check_dm_field`, `check_mangle_cmd`; explicit `--manglename` and `--verifyudev`.
- **Dependencies/integration:** Uses device-mapper CLI directly (not LVM commands), test harness from `lib/inittest`, and mapper node checks under `$DM_DEV_DIR`.
- **Risks/study notes:** Contains known udev/libdevmapper rename race (`FIXME` for mode=`none` renames); brittle checks depend on specific diagnostic strings.

## FILE: `sources/base-system/lvm2/test/shell/nomda-missing.sh`
- **Purpose:** Tests VG/LV activation behavior when different PVs are missing, especially with `--metadatacopies 0` PVs.
- **Important symbols/config:** Mixed LV types (`linear`, `snapshot`, `mirror`), repeated `aux disable_dev/enable_dev`, `not vgchange -aey`, `not vgck`.
- **Dependencies/integration:** Relies on LVM activation/deactivation logic and metadata validation when partial PV sets are visible.
- **Risks/study notes:** Behavior is topology-sensitive; coverage shows which LV types remain activatable under missing-PV scenarios.

## FILE: `sources/base-system/lvm2/test/shell/nomda-restoremissing.sh`
- **Purpose:** Verifies `vgextend --restoremissing` handling for a reappeared PV with no metadata area.
- **Important symbols/config:** `pvchange --metadataignore y`, mirror create/remove attempts, log grep for `"missing 1 physical volume"`.
- **Dependencies/integration:** Exercises missing-PV flag handling (`MISSING_PV`) and write-path restrictions until restore.
- **Risks/study notes:** Script comments document nuanced semantics: no-MDA does not imply invalid data; future flag-clearing behavior may change.

## FILE: `sources/base-system/lvm2/test/shell/open-file-limit.sh`
- **Purpose:** Confirms LVM can raise soft FD limits to scan many PVs.
- **Important symbols/config:** `prlimit --nofile=100:`, `devices/obtain_device_list_from_udev` toggled 0/1, `prepare_pvs 200`.
- **Dependencies/integration:** Depends on `prlimit`; validates scanning path both with and without udev-provided device list.
- **Risks/study notes:** Assumes host permits raising limit; useful regression guard for descriptor-exhaustion failures.

## FILE: `sources/base-system/lvm2/test/shell/orphan-ondisk.sh`
- **Purpose:** Regression check that `vgreduce` on prepared VG does not emit parse errors.
- **Important symbols/config:** Single assertion: `vgreduce $vg "$dev1" | not grep -i 'parse error'`.
- **Dependencies/integration:** Minimal harness test around on-disk metadata parsing path.
- **Risks/study notes:** Very narrow test; catches parser regressions, not functional correctness of reduction outcomes.

## FILE: `sources/base-system/lvm2/test/shell/outdated-pv.sh`
- **Purpose:** Tests outdated-PV detection after `vgreduce --removemissing` and later PV reappearance.
- **Important symbols/config:** Grep for `"outdated"`, negative `pvs "$dev2"`, clear via `vgck --updatemetadata`, re-add with `vgextend`.
- **Dependencies/integration:** Integrates PV scan/reporting, VG usability with stale members, and metadata cleanup tooling.
- **Risks/study notes:** Ensures stale metadata does not block normal VG operations while still requiring explicit cleanup.

## FILE: `sources/base-system/lvm2/test/shell/pe-align.sh`
- **Purpose:** Validates PE start and metadata sizing/alignment calculations across many `pvcreate` parameter combinations.
- **Important symbols/config:** Alignment precedence comments (`--dataalignmentoffset` > `--dataalignment` > config chain), `check pv_field pe_start/mda_size/ba_*`.
- **Dependencies/integration:** Exercises formatter/layout logic for default alignment, metadata size, and bootloader area interactions.
- **Risks/study notes:** Expected values assume 4K page-size context (explicit in comments); likely architecture/page-size sensitive.

## FILE: `sources/base-system/lvm2/test/shell/pool-labels.sh`
- **Purpose:** Ensures LVM ignores legacy GFS pool-labeled devices and requires force to overwrite.
- **Important symbols/config:** `create_pool_label_` writes binary signatures via `printf | dd`; tests `not pvs` and `not pvcreate`.
- **Dependencies/integration:** Depends on signature detection in label scanning/probing path.
- **Risks/study notes:** Binary layout hard-coded; portable shell behavior caveats noted in comments (`printf`/escape handling).

## FILE: `sources/base-system/lvm2/test/shell/pr-local.sh`
- **Purpose:** End-to-end persistent reservation workflow for local (non-sanlock) VGs.
- **Important symbols/config:** Requires `LVM_TEST_DEVICE_LIST`; uses `lvmdevices`, `lvmpersist devtest/clear/check/read-reservation`, `vgchange --setpersist/--persist`.
- **Dependencies/integration:** Integrates device file management, PR keys, VG persist policy (`require`, `autostart`), and reservation lifecycle.
- **Risks/study notes:** Destructive on real devices; environment-dependent and skips without PR-capable hardware.

## FILE: `sources/base-system/lvm2/test/shell/pr-sanlock.sh`
- **Purpose:** Persistent reservation test in sanlock/lvmlockd shared-locking mode, intended pre-suite setup.
- **Important symbols/config:** `--with-lock-type-sanlock`, `prepare_sanlock`, `prepare_lvmlockd`, `vgcreate --shared`, `--lockstart/--lockstop`, key checks.
- **Dependencies/integration:** Crosses PR state with sanlock global locking and lvmlockd lifecycle.
- **Risks/study notes:** Uses real destructive devices and daemon control (`killall lvmlockd`, `sanlock shutdown`); timing-sensitive (`sleep`/`gets`).

## FILE: `sources/base-system/lvm2/test/shell/process-each-duplicate-pvs.sh`
- **Purpose:** Exhaustive test of duplicate-PV selection/reporting and mutation rules.
- **Important symbols/config:** `allow_changes_with_duplicate_pvs`, cloned headers via `dd`, fields `pv_duplicate`, `pv_allocatable`, warning parsing (`Not using device`, `prefers device`).
- **Dependencies/integration:** Validates `process_each_pv` selection, report modes (`pvs`, `pvs -a`, explicit args), filters, hint-cache refresh (`pvscan --cache`).
- **Risks/study notes:** Highly stateful and long; preference heuristic depends on active LV usage and may vary if scanning/hints drift.

## FILE: `sources/base-system/lvm2/test/shell/process-each-lv.sh`
- **Purpose:** Exercises `process_each_lv` selection semantics for `lvremove`/`lvs` across names, VG/LV tags, mixed args, and garbage inputs.
- **Important symbols/config:** `prepare_vgs_` fixture, heavy tag matrix (`@V23`, `@V5L234`, etc.), presence checks with `check lv_exists/lv_not_exists`.
- **Dependencies/integration:** Covers toollib argument resolution rules and command-specific error behavior when selectors are invalid.
- **Risks/study notes:** Massive combinatorial script; easy to break with subtle selector parsing changes.

## FILE: `sources/base-system/lvm2/test/shell/process-each-pv-nomda-all.sh`
- **Purpose:** Confirms `pvs -a` enumerates PVs with/without metadata and non-PV devices consistently.
- **Important symbols/config:** Mix of PVs in multiple VGs, orphans (`dev11`, `dev14`), non-PV devs (`dev12`, `dev13`).
- **Dependencies/integration:** Focuses on selection/reporting coverage for zero-MDA environments.
- **Risks/study notes:** Minimal assertions beyond listing presence; does not validate field correctness deeply.

## FILE: `sources/base-system/lvm2/test/shell/process-each-pv-nomda.sh`
- **Purpose:** Basic check that `pvdisplay -a -C` includes both normal and zero-MDA PVs.
- **Important symbols/config:** Two-device setup, `pvcreate --metadatacopies 0` for one PV.
- **Dependencies/integration:** Sanity coverage for PV display path with metadata-less members.
- **Risks/study notes:** Lightweight smoke test only.

## FILE: `sources/base-system/lvm2/test/shell/process-each-pv.sh`
- **Purpose:** Large matrix test for `process_each_pv` behavior in `pvdisplay` and `pvs` with names, tags, all-devices, orphans, and non-PVs.
- **Important symbols/config:** Multiple VGs, tag assignments (`V2D3`, `V3D9`, etc.), explicit negative/positive grep assertions, second phase with no-MDA PVs.
- **Dependencies/integration:** Directly validates selector resolution and error semantics used by PV report commands.
- **Risks/study notes:** Very sensitive to output format and selector precedence changes; high maintenance regression suite.

## FILE: `sources/base-system/lvm2/test/shell/process-each-pvresize.sh`
- **Purpose:** Tests `pvresize` target selection (names/tags/orphans/non-PVs/no-MDA) and resulting size behavior.
- **Important symbols/config:** Expected reduced sizes for in-VG PVs vs exact sizes for orphans; repeated reset loops; many mixed selector cases.
- **Dependencies/integration:** Exercises `process_each_pv` inside mutating command path (`pvresize`) with partial-success semantics.
- **Risks/study notes:** Comments acknowledge alignment-based size reductions may vary; exact numeric checks can be brittle.

## FILE: `sources/base-system/lvm2/test/shell/process-each-vg.sh`
- **Purpose:** Exercises `process_each_vg` selection logic using `vgremove` and `vgs`.
- **Important symbols/config:** Name/tag/garbage argument combinations, protected VGs with LVs (`vg5`, `vg6`) to verify rejection behavior.
- **Dependencies/integration:** Covers VG-level selector resolution and command error/partial-success behavior.
- **Risks/study notes:** Relies on stable `vgs` output greps; selector precedence is the key behavior under test.

## FILE: `sources/base-system/lvm2/test/shell/process-each-vgreduce.sh`
- **Purpose:** Validates `vgreduce` PV targeting by name/tag/`-a`, including no-MDA PV cases.
- **Important symbols/config:** Tag combinations (`V2D45`, `V2D5V3D9`), checks for last-PV removal failure, used-PV protection via `lvcreate`.
- **Dependencies/integration:** Connects `process_each_pv` selection to VG mutation safety rules.
- **Risks/study notes:** Setup carries legacy from split tests (`FIXME`), so some fixture complexity exceeds direct test needs.

## FILE: `sources/base-system/lvm2/test/shell/profiles-cache.sh`
- **Purpose:** Confirms cache/writecache parameters are sourced with correct precedence from config, metadata profile, and CLI.
- **Important symbols/config:** Profile files under `$LVM_SYSTEM_DIR/profile`, fields `chunksize`, `cachemode`, `cachepolicy`, `cachesettings`, writecache `high_watermark`.
- **Dependencies/integration:** Integrates profile parser with `lvcreate/lvconvert` for cache-pool/cache/writecache stacks.
- **Risks/study notes:** Duplicate `mq` blocks in profile intentionally test override behavior; version/feature gated by `have_cache`/`have_writecache`.

## FILE: `sources/base-system/lvm2/test/shell/profiles-thin.sh`
- **Purpose:** Tests thin profile-driven defaults (chunk policy and zeroing), including inherited VG profile behavior.
- **Important symbols/config:** `thin-performance` profile, scsi_debug device with known `optimal_io_size`, `$SHOULD` soft assertion for buggy kernels.
- **Dependencies/integration:** Exercises thin-pool creation via `lvcreate` and `lvconvert`, profile-to-allocation policy binding.
- **Risks/study notes:** Kernel/topology behavior may vary; test adapts by downgrading strictness.

## FILE: `sources/base-system/lvm2/test/shell/profiles-vdo.sh`
- **Purpose:** Verifies VDO parameters (compression/dedup/slab size) applied from profile/config.
- **Important symbols/config:** `vdo-test.profile`, checks via `lvdisplay -m` and `lv_field ... vdo_compression`.
- **Dependencies/integration:** Couples metadata profile parsing with VDO pool create/convert paths.
- **Risks/study notes:** Feature-gated (`have_vdo`); some checks validate behavior indirectly via report text.

## FILE: `sources/base-system/lvm2/test/shell/profiles.sh`
- **Purpose:** Core profile framework tests: valid/invalid profiles, profilable scope, attach/detach, and config merge visibility.
- **Important symbols/config:** Diagnostic message constants, `valid_cmd_profile` vs `valid_mda_profile`, `config/checks` toggle.
- **Dependencies/integration:** Tests profile parser/validator, command vs metadata profile separation, and `dumpconfig --profilable-*` usability.
- **Risks/study notes:** Strongly tied to exact warning strings; broad coverage but message text changes can cause noisy failures.

## FILE: `sources/base-system/lvm2/test/shell/pv-check-dev-size.sh`
- **Purpose:** Checks warning behavior when on-disk PV size exceeds actual device size.
- **Important symbols/config:** `metadata/check_pv_device_sizes` toggled 1/0, expected phrase `"smaller than corresponding PV size"`.
- **Dependencies/integration:** Hits safety check in PV scan/VG create paths.
- **Risks/study notes:** Depends on deterministic warning emission in stderr.

## FILE: `sources/base-system/lvm2/test/shell/pv-corruption.sh`
- **Purpose:** Regression that write failure on one PV does not misattribute errors to other PVs.
- **Important symbols/config:** `aux writeerror_dev`, failing `pvresize`, asserts output lacks `pv2`/`pv3`.
- **Dependencies/integration:** Uses dm-delay/write-error targets; then validates recovery (`enable_dev`, `pvck`, `vgdisplay`).
- **Risks/study notes:** Slower path (`pvck` comment notes runtime); target availability gated.

## FILE: `sources/base-system/lvm2/test/shell/pv-duplicate-uuid.sh`
- **Purpose:** Ensures duplicate PV UUID detection/warnings and single-preferred-device reporting.
- **Important symbols/config:** Forced UUID reuse with `pvcreate -u ... --norestorefile`, warning count checks, explicit `--devices` behavior.
- **Dependencies/integration:** Exercises duplicate resolution in `pvscan` and `pvs`.
- **Risks/study notes:** Preference can vary by chosen device, so assertions focus on counts/visibility.

## FILE: `sources/base-system/lvm2/test/shell/pv-ext-flags.sh`
- **Purpose:** Tests `PV_EXT_USED` semantics for metadata-less/ignored PVs and clearing paths.
- **Important symbols/config:** `pv_in_use` checks, expected error string `"is used by a VG but its metadata is missing"`, forced ops `-ff`, `vgck --updatemetadata`.
- **Dependencies/integration:** Covers PV header extension flags across failure, force, recovery, and `vgcfgrestore` flows.
- **Risks/study notes:** Uses raw signature backup/restore (`dd`) and device list edits; stateful and fragile if cleanup incomplete.

## FILE: `sources/base-system/lvm2/test/shell/pv-ext-update.sh`
- **Purpose:** Validates on-the-fly upgrade of PV extension header from version 1 to 2 under a write-locking LVM command.
- **Important symbols/config:** `create_pv_with_ext_vsn1_and_vg` writes handcrafted binary PV/VG metadata; checks `pv_ext_vsn`, `pv_in_use`, `vg_name`.
- **Dependencies/integration:** Exercises backward-compat parsing plus header rewrite trigger (`vgchange --addtag`).
- **Risks/study notes:** Very low-level byte blobs; highly sensitive to format assumptions and endian/layout compatibility.

## FILE: `sources/base-system/lvm2/test/shell/pv-min-size.sh`
- **Purpose:** Tests device visibility filtering via `devices/pv_min_size`.
- **Important symbols/config:** Set to `512` then `10240` then `-100`; checks PV visibility and invalid-config echo.
- **Dependencies/integration:** Uses config parser + scan filtering logic.
- **Risks/study notes:** Negative-value behavior intentionally checks surfaced configuration errors.

## FILE: `sources/base-system/lvm2/test/shell/pv-range-overflow.sh`
- **Purpose:** Regression for PE-range overflow parsing in `pvmove`.
- **Important symbols/config:** Checks correct bogus LV diagnostic and rejection of range `4294967296` (2^32).
- **Dependencies/integration:** Exercises CLI parser and bounds checking in pvmove range handling.
- **Risks/study notes:** Protects against silent truncation bugs from older implementations.

## FILE: `sources/base-system/lvm2/test/shell/pvchange-usage.sh`
- **Purpose:** Broad `pvchange` option semantics test (allocatable state, tags, metadataignore, UUID changes, validation).
- **Important symbols/config:** Helper `check_changed_uuid_`, loops over metadata copies, `pv_attr` expectations, invalid/fail argument cases.
- **Dependencies/integration:** Verifies behavior for orphan/in-VG PVs, active LV constraints, and LVM1 compatibility branches.
- **Risks/study notes:** Many assertions on field strings; can break on report-format or policy adjustments.

## FILE: `sources/base-system/lvm2/test/shell/pvck-dump.sh`
- **Purpose:** Verifies `pvck --dump` output correctness across headers, metadata copies, metadata search, and large metadata histories.
- **Important symbols/config:** Dumps `headers/metadata/metadata_all/metadata_area/metadata_search`; 500 LV creation stress; explicit seqno checks.
- **Dependencies/integration:** Exercises PV metadata introspection tooling and mda offset/size handling (including dual-MDA).
- **Risks/study notes:** Commented as fragile: expected numeric offsets/seqnos may shift with unrelated changes.

## FILE: `sources/base-system/lvm2/test/shell/pvck-repair.sh`
- **Purpose:** Exhaustive corruption-and-repair scenarios for PV headers/MDAs/metadata using `pvck --repair`.
- **Important symbols/config:** Helper setup `_prepare_vg`, `_prepare_vg_with_copy`; corruption via `dd`; repair sources from extracted metadata or `vgcfgbackup`; explicit `--settings` overrides.
- **Dependencies/integration:** Covers single/multi-PV and single/dual-MDA recovery paths, including no-MDA PV members and uuid override.
- **Risks/study notes:** Very stateful destructive testing; relies on exact offsets and recovery heuristics, with many potential timing/ordering sensitivities.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-bootloaderarea.sh`
- **Purpose:** Validates bootloader area placement/alignment and restore behavior.
- **Important symbols/config:** `--bootloaderareasize`, `--metadatasize`, `--dataalignment`; checks `ba_start`, `ba_size`, `pe_start`; overflow error grep.
- **Dependencies/integration:** Tests formatter layout math and `pvcreate --restorefile` consistency.
- **Risks/study notes:** Uses byte-unit mode and exact field assertions; sensitive to alignment logic changes.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-ff.sh`
- **Purpose:** Smoke test that `pvcreate -ff -y` can reinitialize a PV that belongs to a VG.
- **Important symbols/config:** Minimal flow: `pvcreate`, `vgcreate foo`, forced `pvcreate`, recreate VG.
- **Dependencies/integration:** Exercises forced overwrite path.
- **Risks/study notes:** Very narrow; no deep validation beyond command success.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-md-fake-hdr.sh`
- **Purpose:** Tests MD component detection when a RAID leg carries fake/copied PV headers.
- **Important symbols/config:** `mdadm_create`, copied header via `dd`, repeated `dmsetup info -c` open-count checks, stop/assemble/repair flow.
- **Dependencies/integration:** Integrates mdadm, udev, blkid, pv scanning, and md-component exclusion logic.
- **Risks/study notes:** Heavily timing-sensitive with auto-assembly races; script contains TODO for stronger checks.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-metadata0.sh`
- **Purpose:** Regression that VGs including a `metadatacopies=0` PV still support snapshot workflows and clean removal.
- **Important symbols/config:** One normal PV + one zero-MDA PV; create origin and snapshot; `vgremove -f`.
- **Dependencies/integration:** Covers metadata placement edge case with snapshot LV stack.
- **Risks/study notes:** Minimal assertions; success-path smoke test.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-operation-md.sh`
- **Purpose:** Validates `pvcreate` behavior/alignment on MD arrays and MD partitions under different alignment detection modes.
- **Important symbols/config:** Config toggles `md_chunk_alignment`, `data_alignment_detection`, `data_alignment_offset_detection`; partition test via `sfdisk`.
- **Dependencies/integration:** Crosses mdadm arrays, topology sysfs data (`optimal_io_size`, `alignment_offset`), and pvcreate alignment logic.
- **Risks/study notes:** Kernel-version gated and environment-sensitive; partition link creation via udev can fail/skips.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-operation.sh`
- **Purpose:** Broad pvcreate behavior/regression suite (duplicates, mounted FS, VG membership, label sectors, UUID/restore rules, swap signature wipe).
- **Important symbols/config:** Iterates metadata formats (`-M1/-M2`), checks specific diagnostics, exercises `--restorefile` compatibility and constraints.
- **Dependencies/integration:** Touches pvcreate parser, metadata restore, VG backup/restore, filesystem signature detection, and force semantics.
- **Risks/study notes:** Large mixed-purpose script; includes typos/quirks (e.g., `--uui`) and many message-string-dependent checks.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-partition.sh`
- **Purpose:** Ensures pvcreate behavior differs for empty partition tables vs devices with partitions.
- **Important symbols/config:** Helper `pvcreate_on_dev_with_part_table`; tests `dos` and `gpt`; expected `"device is partitioned"` error.
- **Dependencies/integration:** Uses `sfdisk`, `wipefs`, and pv signature checks.
- **Risks/study notes:** Depends on tool support for label types and exact error text.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-restore.sh`
- **Purpose:** Tests `pvcreate --restorefile` size-fit constraints using snapshot LVs as PV candidates.
- **Important symbols/config:** Creates large virtual-size snapshots, backs up VG metadata, removes PV, restores by UUID only on fitting device.
- **Dependencies/integration:** Integrates `scan_lvs=1`, devices filtering, restorefile validation against physical extent layout.
- **Risks/study notes:** Uses LV-backed devices and very large virtual sizes; environment and thin/snapshot support affect behavior.

## FILE: `sources/base-system/lvm2/test/shell/pvcreate-usage.sh`
- **Purpose:** Option validation and layout behavior tests for `pvcreate`.
- **Important symbols/config:** Validates negatives/limits for `--setphysicalvolumesize`, `--metadatasize`, `--metadatacopies`, `--labelsector`; alignment and `metadataignore` matrix.
- **Dependencies/integration:** Exercises parser validation plus PV/VG metadata count semantics and alignment math.
- **Risks/study notes:** Includes page-size-dependent expected values and extensive field-string assertions.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-abort-all.sh`
- **Purpose:** Verifies `pvmove --abort` cancels all in-flight moves across multiple VGs/PVs.
- **Important symbols/config:** Loops atomic/non-atomic and foreground/background; waits for `pvmove` LVs readiness; checks no `[pvmove*]` remains.
- **Dependencies/integration:** Covers pvmove orchestration, background pollers, and cleanup across concurrent operations.
- **Risks/study notes:** Concurrency/timing heavy; uses process killing and tagged cleanup.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-abort.sh`
- **Purpose:** Verifies `pvmove --abort <dev>` cancels targeted move while leaving others.
- **Important symbols/config:** Two simultaneous pvmoves, abort one source (`$dev1`), inspect remaining `pvmove1`.
- **Dependencies/integration:** Tests selective abort resolution and residual-state cleanup.
- **Risks/study notes:** Timing-sensitive around pvmove readiness and background polling.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-all-segtypes.sh`
- **Purpose:** Ensures pvmove works across common segment types (linear, stripe, mirror, snapshot).
- **Important symbols/config:** Shared-PV setup per case, checksum verification via `md5sum`, both full-device and `-n LV` targeted moves.
- **Dependencies/integration:** Validates data integrity and mapping updates across segtype-specific metadata.
- **Risks/study notes:** Snapshot case checks moved COW path behavior; relies on deterministic device placement.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-background.sh`
- **Purpose:** Confirms background pvmove (`-b`) completes and leaves clean state.
- **Important symbols/config:** Loop for `--atomic` and default mode; waits for pvmove LV disappearance; verifies LV now on destination.
- **Dependencies/integration:** Exercises lvpoll/lvmpolld completion path and pvmove LV teardown.
- **Risks/study notes:** Polling timeout loop can be flaky on slow environments.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-basic.sh`
- **Purpose:** Comprehensive functional matrix for pvmove options and corner cases.
- **Important symbols/config:** Fixture helpers (`prepare_lvs_`, `restore_lvs_`, `check_and_cleanup_lvs_`), range moves, alloc policy (`anywhere`/`contiguous`), abort/failure checks, checksums.
- **Dependencies/integration:** Deeply exercises segment splitting/merging, metadata restore (`vgcfgrestore`), and pvmove LV lifecycle.
- **Risks/study notes:** One of the highest-complexity scripts; many state transitions and implicit placement assumptions.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-cache-segtypes.sh`
- **Purpose:** Stress-tests pvmove interactions with cache/raid/thin stacked segment types.
- **Important symbols/config:** Feature gates for cache/thin/raid; multiple stacked constructions (cache-pool, cached RAID origin, thin-on-cached-RAID).
- **Dependencies/integration:** Validates pvmove does not corrupt/segfault on complex LV graphs and respects unsupported combinations.
- **Risks/study notes:** Comments acknowledge historical disablement/limitations; some data-integrity checks are intentionally omitted.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-lvs.sh`
- **Purpose:** Sanity check for pvmove with long multi-segment LV and abort behavior.
- **Important symbols/config:** Background `pvmove -b`, `lvs -a`, then `pvmove --abort`.
- **Dependencies/integration:** Exercises pvmove LV visibility in reports and abort path under throttled mirror target.
- **Risks/study notes:** Lightweight assertions; mostly regression smoke for stability.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-open.sh`
- **Purpose:** Tests failure/abort behavior when pvmove-related DM devices are intentionally held open.
- **Important symbols/config:** Helpers `_keep_open`, `_check_msg`; scenarios for open mirror legs, open `pvmove0`, and all pvmove volumes open.
- **Dependencies/integration:** Integrates dm-delay/throttling, pvmove activation/deactivation retries, orphan error-LV cleanup.
- **Risks/study notes:** Highly race-prone; explicit workarounds and sleeps indicate known synchronization gaps.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-raid-restart.sh`
- **Purpose:** Ensures interrupted pvmove on RAID LVs can be resumed after reactivation without raid health damage.
- **Important symbols/config:** Two RAID5 LVs, delayed destination, kill pvmove mid-run, `vgchange -ay`, health-bit checks, final abort.
- **Dependencies/integration:** Crosses pvmove restart logic with RAID health accounting.
- **Risks/study notes:** Timing-dependent interruption path; health assertions are key regression signal.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-raid-segtypes.sh`
- **Purpose:** Validates pvmove with RAID1/10/5 and raid sub-LV component moves.
- **Important symbols/config:** Uses `check lv_tree_on`, `check lv_on` for `_rimage/_rmeta`, checksums, collocation-prohibition negatives.
- **Dependencies/integration:** Exercises pvmove planner with RAID topology constraints and component-level targeting.
- **Risks/study notes:** Placement and collocation rules are subtle; script guards against illegal reshaping.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-restart.sh`
- **Purpose:** Simulates reboot during in-progress pvmove and verifies resumption/abort logic.
- **Important symbols/config:** Kill in-flight pvmove, forcibly remove DM maps, reactivate VG/LVs, then `pvmove --abort`.
- **Dependencies/integration:** Tests persistence of pvmove metadata and restart orchestration (with lvmpolld branch).
- **Risks/study notes:** Heavy manual DM teardown; race-sensitive and environment-dependent (requires delay target).

## FILE: `sources/base-system/lvm2/test/shell/pvmove-resume-1.sh`
- **Purpose:** Verifies multiple resume mechanisms for two concurrent pvmoves in two VGs.
- **Important symbols/config:** Resume methods via `lvchange`/`vgchange`/`pvmove` fg/bg; checks tagged process counts or lvmpolld request counts.
- **Dependencies/integration:** Covers resume triggering, poller spawning behavior, and eventual completion.
- **Risks/study notes:** Strong concurrency/timing coupling; dual-path logic for lvmpolld vs classic polling.

## FILE: `sources/base-system/lvm2/test/shell/pvmove-resume-2.sh`
- **Purpose:** Similar resume-method coverage, but variant with two LVs moved inside one VG.
- **Important symbols/config:** Single `pvmove0` affecting multiple LVs; same resume method matrix and poller-count assertions.
- **Dependencies/integration:** Focuses on one-VG multi-LV resume semantics and background process behavior.
- **Risks/study notes:** Includes known TODO/expectation mismatch for poller count in `lvchange_all`; timing-sensitive like resume-1.

