# Research: sources/base-system/lvm2/test/shell/snapshot-create-warning-activate-error-raid.sh

Source group: `group-003870-18842271b945`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/test/shell/pvmove-resume-multiseg.sh`
- Purpose: validates multiple pvmove resume paths on a VG containing two simultaneous pvmove LVs (`pvmove0`, `pvmove1`), including restart after interruption.
- Key symbols/config: `test_pvmove_resume`, resume methods (`lvchange_single`, `lvchange_all`, `vgchange_single`, `pvmove_fg/bg`, single-device variants), delayed devices via `aux delay_dev`, `LOCAL_LVMPOLLD` checks.
- Dependencies: LVM shell harness (`lib/inittest`), dm-delay support (`HAVE_DM_DELAY`), optional `lvmpolld`.
- Integration role: regression coverage for resume semantics and polling orchestration consistency (foreground/background and lvmpolld/non-lvmpolld paths).
- Risks: timing-sensitive kill/restart flow; poller count assertions may be brittle under environment noise.
- Study notes: track how tagged process cleanup and `--poll n` assertions prevent stray background polling from masking failures.

## `sources/base-system/lvm2/test/shell/pvmove-segment-size-limit.sh`
- Purpose: tests `allocation/pvmove_max_segment_size_mb` behavior (split vs no-split vs unlimited).
- Key symbols/config: sets 4 MiB extent VG, striped 36 MiB LV, checks split log patterns (`Split segment...`), validates expected split counts for limits `4`, `64`, and `0`.
- Dependencies: verbose pvmove logging (`-vvv`), harness `check lv_on`.
- Integration role: verifies planner chunking aligns to stripe/extents and logs config-aware decisions.
- Risks: log-message matching is string fragile; assumptions on exact split count depend on stripe alignment behavior.
- Study notes: useful for understanding internal segment-splitting heuristics and user-visible diagnostics.

## `sources/base-system/lvm2/test/shell/pvmove-single.sh`
- Purpose: ensures pvmove works on a single PV by relocating an extent range within the same device.
- Key symbols/config: `pvmove --alloc anywhere "$dev1:12-19" "$dev1"` and segment-size count checks (`12` and `4` extents per LV).
- Dependencies: standard inittest harness, no lvmlockd.
- Integration role: regression for in-place extent remapping logic.
- Risks: relies on deterministic segment reporting format.
- Study notes: quick sanity case for single-PV fragmentation behavior.

## `sources/base-system/lvm2/test/shell/pvmove-thin-segtypes.sh`
- Purpose: validates pvmove with thin and thin-on-RAID segment types, with and without `--atomic`.
- Key symbols/config: loop over `mode in "--atomic" ""`; md5 checks before/after moves; `-n` selective move of one LV.
- Dependencies: thin + raid target availability, `md5sum`, harness tree checks (`check lv_tree_on`).
- Integration role: cross-segtype pvmove safety/data-integrity coverage.
- Risks: stacked topologies increase race/complexity; atomic mode behavior can differ by kernel/target.
- Study notes: good map of how pvmove should preserve data and placement across composite LV topologies.

## `sources/base-system/lvm2/test/shell/pvremove-thin.sh`
- Purpose: regression for removing PV labels from an LV device (thin LV) without self-device scanning issues.
- Key symbols/config: enables `devices/scan_lvs=1`, converts thin LV path into PV via `pvcreate` then `pvremove`.
- Dependencies: thin support; device filter extension helpers.
- Integration role: protects code paths where LVs are scanned as candidate PVs.
- Risks: path-based scanning behavior depends on filter/device setup.
- Study notes: tied to historical bug about reading own devices.

## `sources/base-system/lvm2/test/shell/pvremove-usage.sh`
- Purpose: broad `pvremove` semantics test (argument validation, force levels, VG membership behavior, wipe correctness).
- Key symbols/config: loops `metadatacopies` values, tests `-f`, `-ff`, `-y` combinations, verifies “is used” diagnostics and non-PV wipe refusal.
- Dependencies: pvs/pvscan output matching and harness `not`.
- Integration role: command UX/safety contract coverage for destructive PV operations.
- Risks: message-text matching can be locale/version sensitive.
- Study notes: clarifies nuanced force/confirmation matrix.

## `sources/base-system/lvm2/test/shell/pvremove-warnings.sh`
- Purpose: ensures `pvremove` does not emit misleading warnings in normal and forced-in-VG cases.
- Key symbols/config: greps absence of “No physical” and “device missing”.
- Dependencies: stderr/stdout capture with `tee`.
- Integration role: diagnostic quality regression guard.
- Risks: exact warning strings may evolve.
- Study notes: concise signal/noise test for command output.

## `sources/base-system/lvm2/test/shell/pvresize-mdas.sh`
- Purpose: validates pvresize with metadata area constraints and MDA count preservation.
- Key symbols/config: resize from 8M→4M while keeping `pv_mda_count`, negative test when size below PE start from metadata layout.
- Dependencies: precise field checks (`pv_size`, `pv_mda_count`), error message grep.
- Integration role: guards PV size validation against metadata footprint/alignment.
- Risks: sector-offset error text may vary.
- Study notes: useful to understand lower bound calculation (`physical extent start`).

## `sources/base-system/lvm2/test/shell/pvscan-autoactivate.sh`
- Purpose: comprehensive event activation behavior test for `pvscan --cache -aay`.
- Key symbols/config: online files dirs (`pvs_online`, `vgs_online`, `pvs_lookup`), `_clear_online_files`, cases for metadata/no-metadata PVs, foreign VG/system_id behavior, final-PV-without-metadata activation.
- Dependencies: `event_activation=1`, optional `/etc/machine-id`, udev wait helpers.
- Integration role: core coverage for autoactivation state machine and cache file protocol.
- Risks: highly timing/order sensitive; depends on device discovery order and runtime dirs.
- Study notes: central reference for online-file semantics and foreign-VG exclusion.

## `sources/base-system/lvm2/test/shell/pvscan-autoactivation-polling.sh`
- Purpose: checks that autoactivation triggers background polling completion of snapshot merge.
- Key symbols/config: `setup_merge_`, `lvconvert --merge`, post-`pvscan` loop waiting for snapshot LV removal.
- Dependencies: dm-snapshot-merge target, ext3 tools.
- Integration role: links event activation with deferred merge completion lifecycle.
- Risks: polling timeout sensitivity.
- Study notes: minimal but important end-to-end of autoactivation + merge poller.

## `sources/base-system/lvm2/test/shell/pvscan-cache.sh`
- Purpose: validates `pvscan --cache` behavior with exported VGs and metadata-ignore PV handling.
- Key symbols/config: disallow activation on exported VGs via both `lvchange` and `pvscan -aay`; `pvchange --metadataignore y` path.
- Dependencies: event activation config, online dirs cleanup.
- Integration role: protects against unintended activation and stale metadata usage.
- Risks: fallback scan behavior may differ across versions.
- Study notes: good case for “ignored MDA must truly be ignored”.

## `sources/base-system/lvm2/test/shell/pvscan-nomda-bg.sh`
- Purpose: verifies background pvscan activation when one PV has no metadata.
- Key symbols/config: pre-create sentinel in `pvs_online` to avoid init full-scan path; sequential background scans of metadata and non-metadata PVs.
- Dependencies: event activation internals, runtime online-file behavior.
- Integration role: regression for completion logic in mixed-MDA VGs.
- Risks: depends on daemon/background processing timing.
- Study notes: targeted test for partial-information activation gating.

## `sources/base-system/lvm2/test/shell/read-ahead.sh`
- Purpose: tests read-ahead setting/inheritance and field reporting (`lv_read_ahead`, `lv_kernel_read_ahead`).
- Key symbols/config: `lvchange -r`, underlying `blockdev --setra`, checks inactive/active default semantics.
- Dependencies: blockdev tool, striped LV creation.
- Integration role: ensures user-configured and inherited readahead values are applied/reportable.
- Risks: external services may modify blockdev readahead, partially mitigated in script.
- Study notes: distinguishes configured RA vs kernel effective RA fields.

## `sources/base-system/lvm2/test/shell/relative-sign-options.sh`
- Purpose: exercises relative/absolute sign parsing for size/extent options across create/resize/extend/reduce, plus thin pool metadata sizing.
- Key symbols/config: `-l/+/-`, `-L/+/-`, `%FREE`, thin `--poolmetadatasize +/-`.
- Dependencies: optional thin support.
- Integration role: parser/CLI semantics regression for toollib LV processing.
- Risks: some invalid-case expectations are strict and parser-change sensitive.
- Study notes: compact matrix of allowed/forbidden relative forms per command.

## `sources/base-system/lvm2/test/shell/report-fields.sh`
- Purpose: checks report field set composition with `-o`, `-o+`, `-o-`, and compact output controls.
- Key symbols/config: `--nameprefixes --rows`, `report/pvs_cols`, `compact_output(_cols)`, `-o#field` behavior.
- Dependencies: deterministic prefixed output parsing.
- Integration role: protects report field selection/compaction logic.
- Risks: field naming aliases or defaults may shift.
- Study notes: key reference for output field set precedence order.

## `sources/base-system/lvm2/test/shell/report-format.sh`
- Purpose: validates `basic`, `json`, `json_std` formatting and command-log embedding behavior.
- Key symbols/config: `check_json_vs_log`, `log/report_command_log`, pattern checks for numeric/null/list typing differences.
- Dependencies: thin support, stable error text for missing LV.
- Integration role: compatibility guard for report serializers and log channel policy.
- Risks: whitespace/serialization formatting changes can break regex-based assertions.
- Study notes: highlights semantic difference between `json` (stringy) and `json_std` (typed).

## `sources/base-system/lvm2/test/shell/report-headings.sh`
- Purpose: validates heading modes (`none`, abbrev, full) and `--rows` interactions.
- Key symbols/config: `report/headings` values (`0/1/2/out-of-range`), `--nameprefixes` override behavior.
- Dependencies: predictable report headings text.
- Integration role: CLI/report UX consistency test.
- Risks: exact heading labels can change with field renames.
- Study notes: documents precedence between config and CLI flags.

## `sources/base-system/lvm2/test/shell/report-hidden.sh`
- Purpose: checks hidden LV name marking via `report/mark_hidden_devices`.
- Key symbols/config: mirrored LV internal image names with bracketed vs unbracketed output.
- Dependencies: mirror support.
- Integration role: reporting visibility semantics for internal devices.
- Risks: internal naming conventions could evolve.
- Study notes: simple but useful for scripts parsing hidden components.

## `sources/base-system/lvm2/test/shell/report-sort.sh`
- Purpose: broad `-O` sorting coverage across field types (STR/SIZ/NUM/STR_LIST/BIN/TIM/PCT), including multi-key and directionality.
- Key symbols/config: `ROPTS="--noheadings --rows --separator :"`, test LVs crafted for distinct sort keys, snapshot percent and time sorting.
- Dependencies: snapshot and dd behavior, predictable colon-joined row output.
- Integration role: high-value regression for report engine comparator correctness.
- Risks: tie-order unspecified in some checks; percent/time tests can be timing/data sensitive.
- Study notes: strong template for adding new sortable field tests.

## `sources/base-system/lvm2/test/shell/scan-lvs.sh`
- Purpose: tests `devices/scan_lvs` config effect on discovering LVs as PVs.
- Key symbols/config: enable scan, create PV on LV path, disable scan and verify commands fail unless overridden via `--config`.
- Dependencies: device filter extension and DM path visibility.
- Integration role: guards scan policy enforcement and per-command override behavior.
- Risks: environmental device filters can affect discoverability.
- Study notes: demonstrates security/safety boundary of scanning logical devices.

## `sources/base-system/lvm2/test/shell/select-report.sh`
- Purpose: exhaustive selection expression language test for reports (`--select`).
- Key symbols/config: helper `sel()` validates count/names and rejects syntax/range/reserved-value errors; covers string/list/num/size/percent/regex, operators, grouping/negation.
- Dependencies: unique object names, snapshot target behavior for percent cases.
- Integration role: core parser/evaluator regression suite for selection DSL.
- Risks: very text- and grammar-sensitive; failures can be noisy to triage.
- Study notes: primary reference for supported selection syntax and edge conditions.

## `sources/base-system/lvm2/test/shell/select-tools-thin.sh`
- Purpose: tests selection semantics in tool operations with thin origin/snapshot relationship during removal.
- Key symbols/config: `lvremove -S 'lv_name=thin_orig || origin=thin_orig'` should remove both matched objects from initial state.
- Dependencies: thin support.
- Integration role: validates snapshot/origin relation-based selection stability during mutating iteration.
- Risks: ordering bugs in iterator can regress this behavior.
- Study notes: focused regression for “selection over changing set” semantics.

## `sources/base-system/lvm2/test/shell/select-tools.sh`
- Purpose: tests `-S` selection integration in mutating tools (`vgchange`, `lvchange`, `pvchange`, `vgremove`).
- Key symbols/config: cross-domain field selection, explicit disallowed LV+PV field combos, intersection semantics with explicit args/tags.
- Dependencies: multi-VG/PV layout with intentionally overlapping LV names.
- Integration role: ensures `process_each_*` selection behavior is consistent and safe.
- Risks: complex matrix can hide partial regressions if one path changes.
- Study notes: complements `select-report.sh` by validating real command-side effects.

## `sources/base-system/lvm2/test/shell/snapshot-autoumount-dmeventd.sh`
- Purpose: verifies dmeventd auto-unmount when classic snapshot overflows and becomes invalid.
- Key symbols/config: disable autoextend, monitor snapshot, fill snapshot via mounted FS, poll dm open-count to zero.
- Dependencies: dmeventd, ext2 tools, snapshot monitoring.
- Integration role: operational safety path for mounted invalid snapshots.
- Risks: asynchronous unmount timing and mount-state races.
- Study notes: observes practical recovery signal (`dmsetup info open==0`).

## `sources/base-system/lvm2/test/shell/snapshot-cluster.sh`
- Purpose: regression for snapshot rename flow (cluster-related historical bug).
- Key symbols/config: create origin+snapshot, rename snapshot, remove origin.
- Dependencies: basic snapshot operations.
- Integration role: ensures metadata consistency through rename/remove sequence.
- Risks: minimal assertions; mainly crash/regression sentinel.
- Study notes: short targeted bug regression.

## `sources/base-system/lvm2/test/shell/snapshot-cow-reduce.sh`
- Purpose: ensures `lvreduce` rejects snapshot COW truncation that would discard allocated exceptions; also rejects invalid snapshots.
- Key symbols/config: active/inactive reduce checks, direct writes to induce COW allocations and overflow (`state a/I`), size unchanged assertions.
- Dependencies: direct I/O behavior and snapshot state bits.
- Integration role: data-safety guard for destructive resize operations.
- Risks: overflow behavior timing may vary by kernel target.
- Study notes: maps policy: inactive/invalid/allocated-COW reductions are blocked.

## `sources/base-system/lvm2/test/shell/snapshot-create-warning-activate-error-raid.sh`
- Purpose: tests warning/error messaging and activation behavior for classic snapshots of RAID1 when snapshot backing PV disappears.
- Key symbols/config: grep for warning on create; fail activation with partial snapshot; remove snapshot then activation succeeds silently.
- Dependencies: raid support and sync wait helper.
- Integration role: RAID+snapshot fault-handling UX and recovery coverage.
- Risks: warning/error string matching is fragile.
- Study notes: captures expected operator flow after partial snapshot loss.

## `sources/base-system/lvm2/test/shell/snapshot-maxsize.sh`
- Purpose: validates snapshot sizing avoids invalidation under write load in small-extent VG setup.
- Key symbols/config: 4K extent VG, 1-unit origin + larger snapshot, direct write then check snapshot remains active (`state a`).
- Dependencies: snapshot target behavior.
- Integration role: regression for snapshot size calculation bug.
- Risks: small-size edge behavior can depend on target metadata accounting versions.
- Study notes: tiny but valuable boundary check.

## `sources/base-system/lvm2/test/shell/snapshot-merge-stack.sh`
- Purpose: exercises snapshot merge robustness in stacked scenarios, including delayed/error devices and merge recovery.
- Key symbols/config: `snap_and_merge` function, background merge, device delay/error injection, state checks (`lv_merging`, `lv_merge_failed`, attr bits), reactivation completion.
- Dependencies: snapshot-merge target, ext3/fsck, DM fault injection helpers.
- Integration role: stress/regression for merge state transitions under I/O faults.
- Risks: highly timing-sensitive and environment-dependent.
- Study notes: strong scenario for understanding merge fault tolerance.

## `sources/base-system/lvm2/test/shell/snapshot-merge-thin.sh`
- Purpose: tests old snapshot merge behavior when origin/snapshot involve thin volumes.
- Key symbols/config: merge with blocking open handle, retry-deactivation disabled, second phase with delayed device and polling merge completion.
- Dependencies: dm-snapshot-merge + thin support.
- Integration role: compatibility coverage for mixed classic/thin merge paths.
- Risks: race around immediate merge status check acknowledged by comments.
- Study notes: verifies cleanup of `-real` and `-cow` devices post-merge.

## `sources/base-system/lvm2/test/shell/snapshot-merge.sh`
- Purpose: broad classic snapshot merge suite (single/multiple snapshots, on-activate behavior, tags, read-only origin rejection).
- Key symbols/config: helpers `lvdev_`, `setup_merge_`; checks explicit-arg requirement, exclusive lock preservation, merge conflict cases, mounted-origin defer.
- Dependencies: snapshot-merge target, ext3/mount workflow.
- Integration role: baseline functional contract for classic snapshot merge.
- Risks: asynchronous merge progress and target timing variability.
- Study notes: canonical reference for expected merge constraints.

## `sources/base-system/lvm2/test/shell/snapshot-raid.sh`
- Purpose: comprehensive snapshot behavior testing over RAID1 origins, including missing image, add/remove/replace/repair image, merge/extend/fill snapshot, optional integrity mode.
- Key symbols/config: multiple helper test functions; mount-based divergence checks; `lvconvert` repair/replace/mirror-count changes; overflow state checks.
- Dependencies: raid (and optional integrity), ext4, mount/umount, sync helpers.
- Integration role: large integration test for RAID+snapshot correctness under maintenance/failure.
- Risks: very long and stateful; high flake potential from sync timing and device faults.
- Study notes: valuable scenario catalog for combined RAID/snapshot operations.

## `sources/base-system/lvm2/test/shell/snapshot-reactivate.sh`
- Purpose: checks snapshot metadata/data consistency across deactivate/reactivate cycles while origin changes.
- Key symbols/config: md5 baseline on snapshot device `s`; repeated writes to origin `o`; `check_s_` after each phase.
- Dependencies: `md5sum`, direct writes.
- Integration role: regression for kernel snapshot metadata inconsistency around activation cycles.
- Risks: depends on stable snapshot semantics with specific write patterns.
- Study notes: concise integrity-focused regression.

## `sources/base-system/lvm2/test/shell/snapshot-remove-dmsetup.sh`
- Purpose: tests `dmsetup --noflush` suspend/remove behavior for mounted snapshot in stacked setup.
- Key symbols/config: create snapshot-on-snapshot stack, suspend lower layer, non-blocking suspend check, forced remove behavior and `error` target verification.
- Dependencies: dmsetup advanced flags, ext2, scan_lvs support.
- Integration role: ensures DM control-plane operations behave safely under blocked lower layer.
- Risks: older target behavior differs (guarded by version check).
- Study notes: useful for diagnosing suspend/remove hangs in stacked DM trees.

## `sources/base-system/lvm2/test/shell/snapshot-rename.sh`
- Purpose: non-cluster snapshot rename regression (same bug family as cluster variant).
- Key symbols/config: create origin/snapshot, `lvrename`, remove origin.
- Dependencies: standard snapshot ops.
- Integration role: quick smoke for rename path stability.
- Risks: minimal assertions.
- Study notes: duplicate coverage intentionally separated by environment assumptions.

## `sources/base-system/lvm2/test/shell/snapshot-usage-exa.sh`
- Purpose: tests snapshot usability at very large virtual sizes (petabyte/exabyte-scale fields).
- Key symbols/config: virtual snapshot `--virtualsize 15P`, nested PV/VG creation on snapshot device, checks large-size fields (`7.50p`, `<8.00e`).
- Dependencies: environment capable of large sparse backends (`aux can_use_16T`), scan_lvs path.
- Integration role: boundary/format correctness for huge size math.
- Risks: architecture/storage emulation constraints.
- Study notes: primarily numeric overflow/format regression coverage.

## `sources/base-system/lvm2/test/shell/snapshot-usage.sh`
- Purpose: extensive snapshot sizing, percentage, autoextend, minimal-size, and header-wipe behavior tests across target versions.
- Key symbols/config: `fill()` helper, dynamic expectations by snapshot target version, `%ORIGIN` sizing, autoextend policy checks, read-only snapshot header cleanup checks.
- Dependencies: ext2 tools, target version checks, mount workflow.
- Integration role: broad legacy + modern snapshot behavior compatibility suite.
- Risks: heavy version-conditional logic; some expectations differ by kernel target implementation.
- Study notes: key file for historical behavior distinctions and metadata overhead effects.

## `sources/base-system/lvm2/test/shell/snapshots-of-mirrors.sh`
- Purpose: validates snapshot coexistence with mirror conversions/log-mode changes.
- Key symbols/config: mirror↔linear and mirror degree changes under snapshot, mirrorlog conversions (`core`, `mirrored`, `disk`), expected unsupported up-convert case.
- Dependencies: mirror support and config `support_mirrored_mirror_log=1`.
- Integration role: ensures snapshot does not break mirror transform operations.
- Risks: legacy mirror behavior may vary by target/back-end.
- Study notes: concise matrix of conversion operations under snapshot presence.

## `sources/base-system/lvm2/test/shell/stray-device-node.sh`
- Purpose: checks behavior with stray device node copies in DM devdir.
- Key symbols/config: copy dev node to `stray`, run mirror setup with missing PV recovery (`vgreduce --removemissing`), cleanup stray file.
- Dependencies: non-real `/dev` devdir requirement.
- Integration role: regression against accidental stray node interference.
- Risks: relies on test devdir isolation; skipped on real `/dev`.
- Study notes: guard against cache/scan confusion from bogus nodes.

## `sources/base-system/lvm2/test/shell/stress_multi_threads_1.sh`
- Purpose: concurrent stress on two independent VGs with IDM locking over 1000 iterations each.
- Key symbols/config: two background thread functions performing create/change/extend/reduce/remove with lock mode transitions (`sy` vs `ey`) and expected failure in shared mode.
- Dependencies: `--with-lock-type-idm`, multiple devices.
- Integration role: concurrency and locking regression under parallel VG operations.
- Risks: long runtime, potential flakiness under resource pressure.
- Study notes: emphasizes lock-mode correctness under contention.

## `sources/base-system/lvm2/test/shell/stress_multi_threads_2.sh`
- Purpose: multi-thread stress mixing VG create/remove, LV lifecycle loops, and concurrent pvcreate/pvremove on separate devices.
- Key symbols/config: three background threads with 1000-iteration loops.
- Dependencies: IDM locking and sufficient devices.
- Integration role: broader concurrency stress across command families.
- Risks: high operation volume; race-related nondeterminism.
- Study notes: useful for deadlock/regression hunting in metadata locking paths.

## `sources/base-system/lvm2/test/shell/stress_single_thread.sh`
- Purpose: single-thread high-iteration lifecycle stress with lock-mode transitions and minor number verification.
- Key symbols/config: 1000-loop create/activate/extend/deactivate/promote/reduce/remove; `dmsetup info` major/minor assertion.
- Dependencies: IDM locking.
- Integration role: repeatability baseline without multi-thread noise.
- Risks: long run can mask intermittent failures unless logs captured.
- Study notes: good control case paired with multithread stress tests.

## `sources/base-system/lvm2/test/shell/system_id.sh`
- Purpose: comprehensive system_id ownership/foreign-VG behavior suite.
- Key symbols/config: sources (`none`, `machineid`, `appmachineid`, `uname`, `lvmlocal`, `file`), helper `clear_df_systemid`, foreign visibility (`--foreign`), takeover with `extra_system_ids`, `majoritypvs`, max length/invalid char handling.
- Dependencies: system config files, optional machine-id/appmachineid support, devices file interactions.
- Integration role: central policy test for VG ownership, access control, and migration/takeover semantics.
- Risks: environment/stateful config interactions; message and visibility expectations sensitive to config precedence.
- Study notes: key reference for operational system_id workflows and edge cases.

## `sources/base-system/lvm2/test/shell/tags.sh`
- Purpose: validates VG/LV tag create/add/delete semantics and tag-based selection behavior.
- Key symbols/config: repeated add/remove idempotence, tag-based field checks, special case read-only tag affecting zeroing.
- Dependencies: standard tag/reporting support.
- Integration role: metadata tagging behavior regression coverage.
- Risks: tag-order formatting assumptions in checks.
- Study notes: confirms tags are set-level metadata with stable dedup behavior.

## `sources/base-system/lvm2/test/shell/test-partition.sh`
- Purpose: exercises partition table scanning path; PV should be ignored after partition table written.
- Key symbols/config: custom device type config, `sfdisk` writes small partition table, `not pvs "$dev1"` assertion.
- Dependencies: `sfdisk`.
- Integration role: safeguards against treating partitioned raw device as PV unexpectedly.
- Risks: partition tooling behavior/version differences.
- Study notes: targeted regression for scan-path classification.

## `sources/base-system/lvm2/test/shell/thin-16g.sh`
- Purpose: validates thin-pool metadata around 16 GiB boundary and crop behavior.
- Key symbols/config: `allocation/thin_pool_crop_metadata`, checks DM table sector sizes (`33554432` vs `33161216`), resize/convert workflows.
- Dependencies: thin support and large VG space.
- Integration role: boundary-size and crop-policy correctness for thin metadata devices.
- Risks: exact size expectations tied to implementation constants.
- Study notes: helpful for understanding cropped vs uncropped metadata presentation.

## `sources/base-system/lvm2/test/shell/thin-autoumount-dmeventd.sh`
- Purpose: verifies dmeventd hook-driven unmount behavior for thin pool pressure when autoextend is disabled.
- Key symbols/config: custom `testcmd.sh` via `dmeventd/thin_command`, monitors two mounted thin LVs, open-count polling, holder process to delay unmount.
- Dependencies: thin + dmeventd + ext4; custom env vars in event command.
- Integration role: operational fail-safe behavior under pool exhaustion.
- Risks: asynchronous retries and timing windows with helper process.
- Study notes: practical model for custom dmeventd recovery scripting.

## `sources/base-system/lvm2/test/shell/thin-defaults.sh`
- Purpose: checks thin pool defaults read from `lvm.conf`.
- Key symbols/config: `thin_pool_chunk_size`, `thin_pool_discards`, `thin_pool_zero`; verifies new pool inherits configured values.
- Dependencies: thin support.
- Integration role: config-default propagation regression.
- Risks: defaults may change across versions, but this pins explicit configured values.
- Study notes: concise default-path validation.

## `sources/base-system/lvm2/test/shell/thin-dmeventd-warns.sh`
- Purpose: ensures dmeventd emits repeated warnings as thin pool crosses high usage thresholds multiple times.
- Key symbols/config: `wait_warn_` counting warning lines in dmeventd log; fill, overfill, discard, refill cycle.
- Dependencies: thin + dmeventd + `blkdiscard`.
- Integration role: user-warning cadence/threshold behavior regression.
- Risks: log timing and commit delay sensitivity (explicit sleep).
- Study notes: shows warned-state reset after usage drops.

## `sources/base-system/lvm2/test/shell/thin-errors.sh`
- Purpose: tests thin metadata transaction-id mismatch and recovery/error handling scenarios.
- Key symbols/config: backup/restore with altered `transaction_id`, repeated failing `lvcreate` until metadata restored, `lvchange -ay -K` activation checks.
- Dependencies: thin target with error support.
- Integration role: robustness against stale/inconsistent metadata restoration.
- Risks: relies on exact metadata text editing and failure semantics.
- Study notes: illustrates kernel/LVM mismatch handling and recovery path.

## `sources/base-system/lvm2/test/shell/thin-flags.sh`
- Purpose: verifies thin pool/volume health/status flags for metadata failure, out-of-data, and check-needed/recovery states.
- Key symbols/config: injected device error, overfill via `dd`, forced metadata-heavy state via prepared metadata and disabled thin_check.
- Dependencies: thin (with error semantics), cache support, target-version conditionals.
- Integration role: status-bit/reporting correctness under failure modes.
- Risks: version-specific state letters and behaviors differ.
- Study notes: strong reference for interpreting `lv_attr` health/state transitions.

## `sources/base-system/lvm2/test/shell/thin-foreign-dmeventd.sh`
- Purpose: tests dmeventd behavior when thin devices are created/used externally (foreign user via dm messages).
- Key symbols/config: manual `create_thin`/`set_transaction_id`, external thin device mapping, temporary inability to autoextend due to PV allocatable off, retry after refresh.
- Dependencies: thin + dmeventd + ext4.
- Integration role: ensures monitoring/resizing does not break foreign thin consumers.
- Risks: depends on foreign transaction-id divergence and timing for retries.
- Study notes: useful for interoperability expectations outside pure LVM-managed thin lifecycle.

## `sources/base-system/lvm2/test/shell/thin-foreign-repair.sh`
- Purpose: validates `lvconvert --repair` for thin pools touched by foreign transaction-id updates.
- Key symbols/config: foreign-created thin, transaction_id set to 2, deactivate/repair/reactivate, fsck of external thin mapping.
- Dependencies: thin support, ext4/fsck.
- Integration role: recovery path when external tooling altered pool metadata progression.
- Risks: dmsetup remove races handled with retry; still timing-sensitive.
- Study notes: compact foreign-interoperability repair scenario.

## `sources/base-system/lvm2/test/shell/thin-large.sh`
- Purpose: exercises thin pool boundary sizing around huge pool/chunk/metadata combinations.
- Key symbols/config: 250T pools, 16G metadata, chunk-size compatibility, conversion path with chunk validation.
- Dependencies: very large virtual backend support (`can_use_16T`) and thin support.
- Integration role: guards sizing constraint logic for large deployments.
- Risks: resource/emulation-dependent; coarse assertions.
- Study notes: emphasizes relationship between data size, chunk size, and required metadata size.

## `sources/base-system/lvm2/test/shell/thin-many-dmeventd.sh`
- Purpose: regression for potential dmeventd lock contention when many thin pools activate and auto-policy checks run.
- Key symbols/config: create/fill multiple pools, deactivate/reactivate all, then create more pools ensuring each create is <8s.
- Dependencies: thin + dmeventd.
- Integration role: performance/concurrency guard against internal library lock bottlenecks.
- Risks: timing threshold (`<8s`) environment-dependent.
- Study notes: targets activation storm and registration race conditions.

## `sources/base-system/lvm2/test/shell/thin-merge.sh`
- Purpose: thorough thin snapshot merge behavior test, including deferred merge on activation, hidden snapshot constraints, old snapshot interactions, and `--mergethin`.
- Key symbols/config: thin IDs checks, mount/unmount gating, merge conflict with additional snapshots, hidden LV operation prohibitions.
- Dependencies: thin support, ext2/fsck.
- Integration role: foundational thin-merge semantic coverage.
- Risks: multiple state transitions and mounted conditions can be flaky.
- Study notes: key source for thin merge lifecycle semantics and ID replacement behavior.

## `sources/base-system/lvm2/test/shell/thin-overprovisioning.sh`
- Purpose: checks warning messages when sum of thin virtual sizes exceeds practical VG backing/free space.
- Key symbols/config: creates pool and thin LVs to cross thresholds; validates warning text variants; tests with second pool and resize.
- Dependencies: thin support.
- Integration role: user-facing capacity warning correctness.
- Risks: warning strings include size formatting that may vary.
- Study notes: clarifies overprovisioning policy messaging granularity.

## `sources/base-system/lvm2/test/shell/thin-resize-match.sh`
- Purpose: ensures thin-pool resize during active writes does not lose/corrupt data.
- Key symbols/config: concurrent `dd` write with two `lvextend` operations, md5 comparison pre/post, checks for no lingering inactive DM tables.
- Dependencies: thin support, md5sum.
- Integration role: critical data-integrity regression for live pool growth path.
- Risks: race timing between writes and resize operations.
- Study notes: practical integrity scenario for “resize while busy” cases.

## `sources/base-system/lvm2/test/shell/thin-restore.sh`
- Purpose: verifies `vgcfgrestore` semantics for thin metadata and mandatory `--force`.
- Key symbols/config: backup then restore fail/succeed paths; transaction_id check.
- Dependencies: thin support.
- Integration role: simple restore contract test.
- Risks: minimal.
- Study notes: confirms safety gating (`--force`) for restore operations.

## `sources/base-system/lvm2/test/shell/thin-vglock.sh`
- Purpose: tests thin snapshot merge behavior across reboot-like lockless sysinit activation and metadata update timing.
- Key symbols/config: thin merge before deactivation, `vgchange -ay --sysinit`, transaction_id and thin_id checks before/after `--refresh`.
- Dependencies: thin support, ext2.
- Integration role: validates activation path where metadata changes are logically visible before physical metadata update.
- Risks: subtle timing/ordering assumptions in transaction_id increments.
- Study notes: good for understanding delayed metadata commit model.

## `sources/base-system/lvm2/test/shell/thin-volume-list.sh`
- Purpose: checks behavior when `activation/volume_list` masks VG/LV activation for thin operations.
- Key symbols/config: deny activation for VG, create LV while pool active but leave LV inactive, fail create when pool inactive and masked.
- Dependencies: thin support.
- Integration role: policy enforcement between activation filters and thin provisioning ops.
- Risks: config interactions may change if activation policy semantics evolve.
- Study notes: distinguishes control-plane creation from runtime activation allowance.

## `sources/base-system/lvm2/test/shell/thin-zero-meta.sh`
- Purpose: validates `allocation/zero_metadata` effect on thin-pool metadata initialization and error handling.
- Key symbols/config: pre-seeded nonzero backend, loop over zero_metadata 0/1, hexdump sampling beyond initialized header area, injected error during full zeroing.
- Dependencies: thin + cache support, large devices.
- Integration role: ensures metadata zeroing policy is honored and failures are surfaced.
- Risks: heuristic hexdump line-count threshold is indirect but pragmatic.
- Study notes: practical verification of on-disk metadata sanitization behavior.

## `sources/base-system/lvm2/test/shell/topology-support.sh`
- Purpose: tests PV alignment/topology handling across various scsi_debug logical/physical/optimal I/O configurations.
- Key symbols/config: repeated scsi_debug setups, snapshot mount smoke test, PE start alignment checks with `optimal_io_size`.
- Dependencies: scsi_debug support, ext3, kernel version checks.
- Integration role: alignment/topology regression suite for device discovery and PE placement.
- Risks: kernel/scsi_debug behavior variance across versions.
- Study notes: useful map of topology-driven alignment decisions and fallbacks.

## `sources/base-system/lvm2/test/shell/udev-cookie-exhaust.sh`
- Purpose: verifies SysV semaphore exhaustion (udev cookie allocation failure) does not leave devices suspended and operations fail safely.
- Key symbols/config: manipulates `/proc/sys/kernel/sem`, `exhaust_sem_`/`restore_sem_`, tests activation/refresh/deactivation/create/snapshot, plus `--noudevsync` bypass success.
- Dependencies: udev sync enabled, writable kernel sem limits, SysV IPC tools.
- Integration role: robustness/safety for control-path failures under system resource exhaustion.
- Risks: modifies global kernel semaphore limits; cleanup correctness is critical.
- Study notes: strong resilience test for suspend/resume failure handling.

## `sources/base-system/lvm2/test/shell/udev-pvscan-vgchange.sh`
- Purpose: end-to-end udev/systemd lvm-activate behavior under many topologies and races.
- Key symbols/config: requires real device list env, runtime online file dirs, repeated scenarios (1 VG/1-3 PVs, concurrent triggers, no-metadata PVs, many LVs, mdraid PV, filter-by-symlink, devices-file ID refresh).
- Dependencies: real system integration (`udevadm`, `systemctl`, `journalctl`, possibly mdadm), devices file config.
- Integration role: high-level integration validation for udev rule → pvscan cache → vgchange activation pipeline.
- Risks: heavily environment dependent; destructive to listed real devices.
- Study notes: primary integration test for production-like autoactivation workflows.

## `sources/base-system/lvm2/test/shell/unknown-segment.sh`
- Purpose: ensures unknown segment types/flags in metadata are handled safely (activation refused, metadata roundtrip integrity).
- Key symbols/config: edit backup to replace segment types with unknown names/flags, expect activation failure, restore and diff normalized metadata.
- Dependencies: backup/restore tools and text editing.
- Integration role: parser/activation safety against unrecognized metadata.
- Risks: textual metadata transforms can be brittle if format changes.
- Study notes: protects against crashes/memory issues on unsupported segment descriptors.

## `sources/base-system/lvm2/test/shell/unlost-pv.sh`
- Purpose: tests detection and cleanup of inconsistent metadata after missing PV events and later reappearance.
- Key symbols/config: hide/unhide device, `vgreduce --removemissing`, `vgscan` message checks, `vgck --updatemetadata` to clear stale metadata.
- Dependencies: mirror LV path and missing-device simulation.
- Integration role: ensures stale PV metadata doesn’t persist unnoticed after topology changes.
- Risks: message matching sensitive; state transitions multi-step.
- Study notes: operational recovery pattern for “inconsistent metadata found” warnings.

## `sources/base-system/lvm2/test/shell/vdo-autoumount-dmeventd.sh`
- Purpose: verifies dmeventd command-based unmount behavior for VDO pool pressure when autoextend is disabled.
- Key symbols/config: custom `testcmd.sh`, threshold config, mounted LV with holder process delaying unmount, checks eventual unmount after holder exits.
- Dependencies: VDO support, ext4, dmeventd.
- Integration role: parity with thin/snapshot autoumount safety behavior for VDO stacks.
- Risks: asynchronous retry timing and mounted-open detection races.
- Study notes: demonstrates scripted dmeventd policy hooks for VDO.

## `sources/base-system/lvm2/test/shell/vdo-basic.sh`
- Purpose: basic VDO lifecycle/data persistence test across deactivate/reactivate.
- Key symbols/config: create VDO LV + ext4, write files, drop caches, deactivate both data LV and vdopool, reactivate and verify data.
- Dependencies: VDO support, ext4.
- Integration role: sanity baseline for VDO stop/start durability.
- Risks: depends on clean mount/unmount and activation order.
- Study notes: straightforward functional smoke derived from upstream VDO test.

## `sources/base-system/lvm2/test/shell/vdo-compress.sh`
- Purpose: tests VDO compression effectiveness, dedupe of compressed data, and TRIM reclamation.
- Key symbols/config: `--compression y`, `gen_data_blocks` with compressible pattern, `aux get_vdo_stat "data blocks used"`, tolerance around expected 1/3 usage.
- Dependencies: VDO support, blkdiscard, extended test helpers.
- Integration role: validates compression accounting and space reclamation semantics.
- Risks: compression ratio and overhead tolerance may vary by implementation details.
- Study notes: good quantitative benchmark-style regression.

## `sources/base-system/lvm2/test/shell/vdo-convert.sh`
- Purpose: tests importing legacy vdo-manager volumes into LVM VDO LVs across multiple scenarios.
- Key symbols/config: wrapper fallback (`lvm_vdo_wrapper`), `lvm_import_vdo` dry-run/real, rename cases, non-LV device conversion, large logical size, optional legacy header-move emulation, table diff validation.
- Dependencies: vdo tooling or wrappers, dmeventd, ext4/fsck.
- Integration role: migration-path compatibility test from external VDO management.
- Risks: heavy environment/tooling dependencies; many conditional branches.
- Study notes: central migration/interoperability test for VDO import logic.

## `sources/base-system/lvm2/test/shell/vdo-dedupe.sh`
- Purpose: validates VDO deduplication accounting and persistence across restart, plus trim reclaim behavior with shared references.
- Key symbols/config: write identical block sets at different offsets, check `data blocks used` unchanged, restart VDO stack, two-phase trim and usage checks.
- Dependencies: VDO + blkdiscard + extended helpers.
- Integration role: core dedupe correctness and refcount reclaim semantics.
- Risks: stat timing around sync/flush.
- Study notes: complements compression test by isolating pure dedupe behavior.

## `sources/base-system/lvm2/test/shell/vdo-rebuild.sh`
- Purpose: tests VDO dirty-shutdown recovery by dropping shutdown writes via dm-flakey.
- Key symbols/config: write/fsync “good” data, enable dropwrites, write expendable “crash” data, deactivate/reactivate, verify good data survives and crash pattern not guaranteed.
- Dependencies: VDO support and fault-injection helper (`dropwrites_dev`).
- Integration role: resilience test for crash recovery/journaling semantics.
- Risks: depends on accurate fault injection and recovery timing.
- Study notes: clear durability model distinction between synced and unsynced writes.

## `sources/base-system/lvm2/test/shell/vdo-scsi-convert.sh`
- Purpose: conversion test for VDO volumes on scsi_debug-backed device into LVM-managed VDO LV.
- Key symbols/config: large virtual scsi_debug device with wrap-around backing, `lvm_import_vdo` dry-run and real import, final size check.
- Dependencies: VDO support, scsi_debug, ext4.
- Integration role: migration-path validation with SCSI/devlink-like environment.
- Risks: unusual scsi_debug configuration; environment-sensitive.
- Study notes: targeted variant of VDO import focused on SCSI-backed devices.

## `sources/base-system/lvm2/test/shell/vg-check-devs-used.sh`
- Purpose: checks mismatch warnings when LV is actually using a different device than provided scope, and avoids false positives for sub-LV suffixes.
- Key symbols/config: copy dev data to induce mismatch, `pvs --devices ...` warning grep, snapshot sub-LV suffix sanity check.
- Dependencies: dm sysfs support (`driver_at_least 4.15`).
- Integration role: diagnostics correctness for device-usage mismatch detection.
- Risks: warning text dependence.
- Study notes: includes important false-positive regression around `-real/-cow` UUID suffixes.

## `sources/base-system/lvm2/test/shell/vg-name-from-env.sh`
- Purpose: tests `LVM_VG_NAME` environment variable default VG resolution behavior and interactions with explicit paths/tags.
- Key symbols/config: create same LV names across VGs, command variants with/without explicit VG, tag-based removal spanning all VGs.
- Dependencies: environment variable handling in CLI parser.
- Integration role: prevents ambiguous LV resolution regressions.
- Risks: output-based assertions assume stable default selection behavior.
- Study notes: clarifies that tag operations are global and not constrained by env VG.

## `sources/base-system/lvm2/test/shell/vg-raid-takeover-1.sh`
- Purpose: tests system_id takeover of foreign VG with RAID LVs under missing-device conditions and degraded activation.
- Key symbols/config: system_id file switching (`SID1/SID2`), `--majoritypvs` takeover, data integrity checks via mounted files, repair/rebuild path branches.
- Dependencies: raid support, ext4, system_id config/device hiding helpers.
- Integration role: failover/takeover correctness for RAID-based clustered ownership changes.
- Risks: multi-step stateful scenario; timing around resync and metadata updates.
- Study notes: base scenario reused by takeover variants 2/3/4.

## `sources/base-system/lvm2/test/shell/vg-raid-takeover-2.sh`
- Purpose: variant scenario where missing device reappears before repair; exercises `lvconvert --repair` and added spare PV usage.
- Key symbols/config: sources `vg-raid-takeover-1.sh` with continuation flags, repairs lv1/lv2 differently.
- Dependencies: same as base takeover script.
- Integration role: covers alternate operational sequence in failover recovery.
- Risks: depends on inherited state from sourced script.
- Study notes: focuses on repair path when device return order differs.

## `sources/base-system/lvm2/test/shell/vg-raid-takeover-3.sh`
- Purpose: variant testing repair + mirror-leg reduction/addition flow when replacement capacity is constrained.
- Key symbols/config: repair lv1, force vgreduce before lv2 leg removal, later restore missing dev and re-add leg.
- Dependencies: base takeover script and raid operations.
- Integration role: covers constrained repair path and metadata update sequencing.
- Risks: complex lifecycle with missing/restored device transitions.
- Study notes: models practical “degrade then restore leg” operations.

## `sources/base-system/lvm2/test/shell/vg-raid-takeover-4.sh`
- Purpose: variant where missing device reappears early and `vgextend --restoremissing` is used directly.
- Key symbols/config: continuation from base scenario, no explicit lvconvert repair path before restoremissing.
- Dependencies: base takeover setup.
- Integration role: tests fast restoration path without deeper reshaping.
- Risks: relies on consistent inherited partial state.
- Study notes: shortest takeover recovery variant.

## `sources/base-system/lvm2/test/shell/vgcfgbackup-lvm1.sh`
- Purpose: conditional legacy LVM1 metadata backup test with missing PVs.
- Key symbols/config: runs only when `LVM_TEST_LVM1` set; disables auto backup; creates LVM1 VG with missing PV then backups.
- Dependencies: LVM1 support in environment.
- Integration role: legacy compatibility coverage.
- Risks: often skipped in modern environments; low routine coverage.
- Study notes: niche regression for historical metadata format path.

## `sources/base-system/lvm2/test/shell/vgcfgbackup-usage.sh`
- Purpose: tests vgcfgbackup/vgcfgrestore usage, naming collisions, listing archives, invalid arg handling, and restore with missing/recreated PV UUIDs.
- Key symbols/config: `backup/archive` config, `vgcfgrestore -l`, manual metadata edits for missing flags, UUID-preserving pvcreate with `--norestorefile -u`.
- Dependencies: backup/archive dirs and metadata text format.
- Integration role: command behavior and restore workflow reliability.
- Risks: file format edits and message checks can be fragile.
- Study notes: solid coverage of backup/restore operational scenarios.

## `sources/base-system/lvm2/test/shell/vgchange-many.sh`
- Purpose: performance/stability test activating/deactivating VG with many synthetic LVs.
- Key symbols/config: generates many LV stanzas via `awk` on backup metadata, restores modified metadata, `vgchange -ay/-an`.
- Dependencies: sufficient memory/storage, metadata manipulation pipeline.
- Integration role: stress/perf regression for large-LV-count activation paths.
- Risks: large-scale synthetic metadata may expose environment limits.
- Study notes: useful benchmark-style test for activation scalability.

## `sources/base-system/lvm2/test/shell/vgchange-maxlv.sh`
- Purpose: validates max LV count enforcement and interaction with snapshots/dmeventd monitoring.
- Key symbols/config: `vgcreate -l` limits, expected failure on exceeding max, monitor/deactivation log check (no “event server” issue).
- Dependencies: dmeventd prepared.
- Integration role: metadata limits + monitoring interaction regression.
- Risks: legacy race comments indicate historical flakiness.
- Study notes: combines limit checks with runtime monitoring path.

## `sources/base-system/lvm2/test/shell/vgchange-partial.sh`
- Purpose: ensures in partial VG state only safe `vgchange` operations are allowed.
- Key symbols/config: disable one PV, allow tag add/del, reject structural metadata changes (`-p`, `-x`, `-u`, `-s`, alloc, mda copies).
- Dependencies: partial VG setup via hidden device.
- Integration role: safety policy enforcement in degraded metadata conditions.
- Risks: command-permission matrix may evolve.
- Study notes: clear distinction between harmless and hazardous metadata edits.

## `sources/base-system/lvm2/test/shell/vgchange-pvs-online.sh`
- Purpose: tests `vgchange --autoactivation event` use of pvs_online/vgs_online files, fallback behavior, and cleanup.
- Key symbols/config: online dirs cleanup helper, `/dev`-based scan setup, devices file scenarios, strace I/O-count optimization checks, multiple standard/nonstandard activation patterns.
- Dependencies: driver constraints, real `/dev` behavior, optional `strace`.
- Integration role: verifies optimization/correctness of event autoactivation input state.
- Risks: environment-sensitive and timing-dependent; many branches.
- Study notes: paired conceptual companion to pvscan autoactivation tests.

## `sources/base-system/lvm2/test/shell/vgchange-sysinit.sh`
- Purpose: checks `vgchange --sysinit`/`--ignorelockingfailure` behavior when locking dir is on read-only mounted FS.
- Key symbols/config: sets custom `global/locking_dir` on mounted LV; normal activation fails; `--sysinit` bypass succeeds for activate/deactivate.
- Dependencies: ext3, mount, locking configuration.
- Integration role: early-boot/no-locking operational path regression.
- Risks: relies on mount/read-only behavior and trap cleanup.
- Study notes: validates lock-bypass semantics for boot contexts.

## `sources/base-system/lvm2/test/shell/vgchange-usage.sh`
- Purpose: broad `vgchange` diagnostics/usage matrix.
- Key symbols/config: exported VG prohibitions, invalid option combos, max PV/LV bounds, extent-size changes preserving LV sizes, resizeable flag checks.
- Dependencies: stderr message matching and field checks.
- Integration role: CLI contract and validation-path coverage.
- Risks: exact error wording and numeric-bound handling assumptions.
- Study notes: comprehensive usage regression for `vgchange`.

## `sources/base-system/lvm2/test/shell/vgck.sh`
- Purpose: checks checksum corruption detection via `vgscan` and `vgck`.
- Key symbols/config: random overwrite on PV sectors, grep “checksum” in outputs.
- Dependencies: ability to write raw PV sectors.
- Integration role: corruption detection path sanity test.
- Risks: direct device writes are destructive; output message coupling.
- Study notes: minimal integrity-check smoke test.

## `sources/base-system/lvm2/test/shell/vgcreate-many-pvs.sh`
- Purpose: exercises command performance/behavior with large PV count VGs.
- Key symbols/config: `LVM_TEST_PVS` variable (default 100), basic `vgs/lvs/pvs` and simple LV create/remove.
- Dependencies: many prepared devices.
- Integration role: scalability smoke for large-VG metadata operations.
- Risks: mostly perf-oriented; limited semantic assertions.
- Study notes: lightweight complement to heavier `vgchange-many.sh` scalability test.

