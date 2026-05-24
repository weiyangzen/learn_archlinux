# Research: sources/base-system/lvm2/test/shell/vgreduce-removemissing-snapshot.sh

Source group: `group-003871-35eea43663ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/test/shell/vgcreate-usage.sh`
- **Purpose:** Broad negative/positive coverage of `vgcreate` option validation and implicit `pvcreate` behavior.
- **Important symbols/config:** `--physicalextentsize`, `--maxlogicalvolumes`, `--maxphysicalvolumes`, `--pvmetadatacopies`, `--metadatasize`, `--dataalignment[offset]`, `-M`; env gates `LVM_TEST_LVM1`, `LVM_TEST_LVMLOCKD`.
- **Dependencies:** `lib/inittest`, `aux prepare_devs`, `check vg_field/pv_field`, `not`, `grep`, `dd`, `strings`.
- **Integration role:** Regression safety for VG defaults, metadata placement, name validation, duplicate VG creation, and mixed-MDA PV sets.
- **Risks:** Some known limitation is documented (`FIXME` physical extent larger than PV size); error-string assertions are brittle to message changes.
- **Study notes:** Good reference for expected defaults (`vg_extent_size`, `max_lv/max_pv`, `vg_attr`) and implicit PV label sector semantics.

### `sources/base-system/lvm2/test/shell/vgextend-restoremissing.sh`
- **Purpose:** Validate `vgextend --restoremissing`/restore flows when PVs disappear and reappear.
- **Important symbols/config:** `--restoremissing`, `--restore`, `--metadataignore`, `--pvmetadatacopies`; mirror LV scenarios.
- **Dependencies:** `aux prepare_vg`, `aux disable_dev/enable_dev`, `vgck`, `lvcreate/lvremove`, `vgreduce`, `vgchange`.
- **Integration role:** Protects metadata rewrite logic for missing PV recovery and interactive confirmation handling.
- **Risks:** Behavior tied to specific option parsing errors (`--metadatacopies` rejection text).
- **Study notes:** Distinguishes restore of missing PV vs non-missing/non-existent PV; confirms writes blocked while VG incomplete.

### `sources/base-system/lvm2/test/shell/vgextend-usage.sh`
- **Purpose:** Usage and behavior tests for `vgextend` across metadata formats and implicit PV initialization.
- **Important symbols/config:** `-M1/-M2`, `--labelsector`, `--pvmetadatacopies`, `--metadatasize`, `--dataalignmentoffset`, `--metadataignore`.
- **Dependencies:** `aux prepare_devs`, `pvcreate/pvremove`, `check pv_field/vg_field`, `dd|strings`.
- **Integration role:** Ensures extension correctness, metadata-count accounting (`pv_mda_used_count`, `vg_mda_used_count`), and constraints (non-resizeable VG, PV in other VG).
- **Risks:** Assumes precise field semantics for MDA count calculations; can be sensitive to metadata policy changes.
- **Study notes:** Useful matrix for `metadataignore` + `pvmetadatacopies` interactions.

### `sources/base-system/lvm2/test/shell/vgimportclone.sh`
- **Purpose:** End-to-end tests for `vgexport/vgimport` and `vgimportclone` duplicate-PVID handling.
- **Important symbols/config:** `--basevgname/-n`, duplicate name suffix behavior (`1`, `2`), device-file interactions via `lvmdevices`.
- **Dependencies:** `dd` cloning, `aux hide_dev/unhide_dev`, `pvs/vgs/lvs`, `vgchange`, `vgremove/pvremove`.
- **Integration role:** Verifies clone import naming policy and activation usability for original + cloned VGs.
- **Risks:** Depends on devices-file ID mode assumptions and duplicate detection path; naming logic assertions are strict.
- **Study notes:** Contains valuable edge cases: incomplete device list rejection, nomda PV set handling, base name collision rules.

### `sources/base-system/lvm2/test/shell/vgimportdevices.sh`
- **Purpose:** Comprehensive tests for `vgimportdevices` with/without existing `system.devices`.
- **Important symbols/config:** `devices/use_devicesfile=1`, `vgimportdevices -a` vs `vgimportdevices <vg>`, `DF=$LVM_SYSTEM_DIR/devices/system.devices`.
- **Dependencies:** `aux lvmconf`, repeated `dd` zeroing resets, `grep/not grep`, `vgcreate/lvcreate`.
- **Integration role:** Confirms only complete/discoverable VGs are imported into devices file and incomplete VGs are excluded.
- **Risks:** Heavy stateful setup/reset; failures can cascade if a reset step misses cleanup.
- **Study notes:** Good operational model for when imports should be additive, idempotent, or no-op.

### `sources/base-system/lvm2/test/shell/vgmerge-operation.sh`
- **Purpose:** Functional `vgmerge` tests with linear, snapshot, mirror, and thin-pool metadata spare handling.
- **Important symbols/config:** `check pvlv_counts`, duplicate LV name rejection, `--poolmetadataspare y/n`.
- **Dependencies:** `aux have_thin`, `lvcreate` variants, `vgchange -an`, `lvremove/vgremove`.
- **Integration role:** Ensures merged VG preserves LV topology and handles `lvol0_pmspare` sizing/creation rules.
- **Risks:** Coverage depends on feature availability (`have_thin`); pmspare name assumptions are specific.
- **Study notes:** Strong reference for expected pmspare behavior when merging pools with different metadata sizes.

### `sources/base-system/lvm2/test/shell/vgmerge-usage.sh`
- **Purpose:** Option/constraint validation for `vgmerge`.
- **Important symbols/config:** extent-size compatibility, `max_pv/max_lv` ceiling checks, inactive-LV requirement.
- **Dependencies:** `grep` on error outputs, `lvcreate`, `vgchange -an`.
- **Integration role:** Guards command-line and policy checks before operational merge logic runs.
- **Risks:** Error message matching may break on wording changes.
- **Study notes:** Clear minimal reproductions of key rejection modes.

### `sources/base-system/lvm2/test/shell/vgreduce-removemissing-snapshot.sh`
- **Purpose:** Validate `vgreduce --removemissing --force` with mirror/raid LVs plus snapshots.
- **Important symbols/config:** multi-way mirror repair path, snapshot removal expectations, optional RAID branch (`aux have_raid`).
- **Dependencies:** `aux disable_dev/enable_dev`, `lvconvert --repair`, `lvs -o +devices`.
- **Integration role:** Protects degraded recovery cleanup semantics (no `unknown` devices, dependent snapshots removed).
- **Risks:** Device-failure simulation via hide/disable can expose test environment timing sensitivity.
- **Study notes:** Encodes expected cascade deletion of snapshot + origin when missing PV breaks them.

### `sources/base-system/lvm2/test/shell/vgreduce-usage.sh`
- **Purpose:** Usage-level checks for `vgreduce`, including metadata-copy safety and `--removemissing`.
- **Important symbols/config:** metadata formats loop, `--all` rejection, last-MDA-copy protection, `--mirrorsonly`.
- **Dependencies:** `aux disable_dev`, `pvlv_counts`, `lv_field segtype`, `pvscan`.
- **Integration role:** Verifies data-safety constraints and mirror degradation behavior after missing PV removal.
- **Risks:** Contains commented/“CHECKME” history around `-c n`; indicates past behavioral drift.
- **Study notes:** Useful for understanding “cannot remove final metadata-bearing PV” policy.

### `sources/base-system/lvm2/test/shell/vgremove-corrupt-vg.sh`
- **Purpose:** Smoke test that `vgremove -f` handles corrupted VG metadata area without crashing.
- **Important symbols/config:** direct corruption via `dd if=/dev/urandom ... of="$dev2"`.
- **Dependencies:** `aux prepare_vg`, `lvcreate`, raw block overwrite.
- **Integration role:** Regression guard for robust removal path under metadata damage.
- **Risks:** Intentionally destructive and minimal assertions (success/failure only).
- **Study notes:** Short but high-value stability check.

### `sources/base-system/lvm2/test/shell/vgrename-usage.sh`
- **Purpose:** Test `vgrename` by name and UUID, including duplicate-name ambiguity scenarios.
- **Important symbols/config:** UUID path (`vgs -o vg_uuid`), hidden device to create duplicate VG names.
- **Dependencies:** `aux disable_dev/enable_dev`, `check vg_field`, `pvcreate --metadatacopies 0`.
- **Integration role:** Ensures rename resolution logic is correct when textual VG name is ambiguous.
- **Risks:** Relies on duplicate-name construction via partial device visibility.
- **Study notes:** Demonstrates why UUID-based rename is the deterministic fallback.

### `sources/base-system/lvm2/test/shell/vgsplit-cache.sh`
- **Purpose:** `vgsplit` behavior with dm-cache/cache-pool and pmspare handling.
- **Important symbols/config:** rejection of splitting cache origin/data/metadata components, `--poolmetadataspare y/n`.
- **Dependencies:** `aux have_cache`, `vgcfgbackup/restore`, `pvmove`, `lvconvert --type cache[-pool]`.
- **Integration role:** Guards atomicity of cache stack components across split operations.
- **Risks:** Complex multi-step state restores; can be fragile if any intermediate cleanup fails.
- **Study notes:** Explicitly tests both legacy cache-pool and `cachevol` forms.

### `sources/base-system/lvm2/test/shell/vgsplit-operation.sh`
- **Purpose:** Large scenario matrix for operational `vgsplit` across LV types and dependency graphs.
- **Important symbols/config:** helper `create_vg_`, `COMM`, mode matrix (`new/existing` × `PV/LV` arguments), many `pvlv_counts` assertions.
- **Dependencies:** mirror/snapshot/striped LV creation, `vgextend`, active/inactive checks.
- **Integration role:** Core behavioral regression suite for split dependency resolution and admissible PV/LV sets.
- **Risks:** Very broad; failures can be hard to localize without `LAST_TEST`.
- **Study notes:** Best source to learn implicit “associated segments must move together” rules.

### `sources/base-system/lvm2/test/shell/vgsplit-raid.sh`
- **Purpose:** Extend `vgsplit` validation to RAID and RAID+integrity LVs.
- **Important symbols/config:** `aux have_raid`, optional `aux have_integrity`, RAID types loop (`raid1/4/5/6/10`).
- **Dependencies:** `lvcreate --type raid*`, split by PV vs LV, error checks.
- **Integration role:** Ensures parity/integrity component coupling is respected during split.
- **Risks:** Feature-gated coverage; message-string checks for rejection reason.
- **Study notes:** Confirms that unrelated PV can still be split even when complex RAID LV exists.

### `sources/base-system/lvm2/test/shell/vgsplit-stacked.sh`
- **Purpose:** Regression for stacked LVM-on-LVM setup where split should fail cleanly (no segfault).
- **Important symbols/config:** `devices/scan_lvs=1`, top VG on LV-backed PV, `not vgsplit`.
- **Dependencies:** `aux extend_filter_LVMTEST`, `aux extend_devices`, nested PV creation.
- **Integration role:** Stability check for unusual stacked-device topology.
- **Risks:** Depends on scan/filter config correctness to expose stacked devices.
- **Study notes:** Targets historical crash class (RHBZ reference in comment).

### `sources/base-system/lvm2/test/shell/vgsplit-thin.sh`
- **Purpose:** `vgsplit` constraints for thin pools, thin snapshots, and external origins.
- **Important symbols/config:** `LVM_TEST_THIN_REPAIR_CMD`, `aux have_thin`, split/merge round trips.
- **Dependencies:** `lvcreate -T`, thin snapshot/external-origin creation, `vgmerge`.
- **Integration role:** Verifies thin-data, metadata, and external-origin coupling in split decisions.
- **Risks:** Conditional branches by thin feature level; active-state sensitivity.
- **Study notes:** Shows legal split sets vs illegal partial moves for thin components.

### `sources/base-system/lvm2/test/shell/vgsplit-usage.sh`
- **Purpose:** Command-option and policy validation for `vgsplit` (metadata formats, limits, active LV rules).
- **Important symbols/config:** `-M`, `--maxphysicalvolumes`, `--maxlogicalvolumes`, `--alloc`, default attribute inheritance checks.
- **Dependencies:** loops over metadata types, `check compare_vg_field`, error `grep`.
- **Integration role:** Front-door validation coverage complementing operation-heavy `vgsplit-operation.sh`.
- **Risks:** Includes legacy-LVM1 conditionals and a nested conditional that may rarely execute.
- **Study notes:** Good map of which options are only valid when destination VG is newly created.

### `sources/base-system/lvm2/test/shell/vgsplit-vdo.sh`
- **Purpose:** Split/merge behavior for VDO-backed LVs.
- **Important symbols/config:** `aux have_vdo`, `allocation/vdo_slab_size_mb`, active/inactive constraints.
- **Dependencies:** `lvcreate --vdo`, `vgsplit`, `vgmerge`, activation toggles.
- **Integration role:** Ensures VDO data components are moved as an inseparable unit and inactive for transitions.
- **Risks:** Requires VDO-capable environment; checks are mostly behavior-level, not deep state introspection.
- **Study notes:** Also validates merge constraint symmetry (active VDO blocks `vgmerge`).

### `sources/base-system/lvm2/test/shell/writecache-cache-blocksize-2.sh`
- **Purpose:** Data-integrity tests for writecache/dm-cache across mixed device logical/physical block sizes.
- **Important symbols/config:** helpers `_run_test`, `_check_env`; combinations of scsi_debug (512/4096 PBS) and loop (512/512); optional `mkfs.xfs -s`.
- **Dependencies:** `aux prepare_scsi_debug_dev`, `losetup`, `fallocate`, `mkfs.xfs`, mount/diff workflow.
- **Integration role:** Cross-device compatibility regression for cache attach/split and preserved data.
- **Risks:** Heavy environment orchestration; if loop/scsi setup is flaky, many downstream false failures.
- **Study notes:** Version “-2” focuses more on integrity than strict sector-size grep assertions.

### `sources/base-system/lvm2/test/shell/writecache-cache-blocksize.sh`
- **Purpose:** Similar block-size matrix as above, but explicitly validates observed sector-size behavior after attach.
- **Important symbols/config:** `_run_test` validates `sectsz` and `blockdev --getss`; explicit `--cachesettings "block_size=4096"` case.
- **Dependencies:** scsi_debug setups for (512/512), (512/4096), (4096/4096); `blkid` capability gate.
- **Integration role:** Verifies advertised LV sector-size outcomes for writecache vs dm-cache policy differences.
- **Risks:** Assumes specific textual `mkfs.xfs` output and blockdev values.
- **Study notes:** Key for expected LBS transitions: writecache can elevate visible sectsz where cache does not.

### `sources/base-system/lvm2/test/shell/writecache-large.sh`
- **Purpose:** Stress writecache detach/uncache with larger dirty data, ensuring cleaner/top-level wait behavior is correct.
- **Important symbols/config:** large origin/cache sizes, large file writes (`big1..big4`), `--splitcache` then `--uncache`.
- **Dependencies:** scsi_debug, xfs mount workload, `dmsetup table`, diff-based validation.
- **Integration role:** Regression for asynchronous flush/cleaner path handling during cache removal.
- **Risks:** Runtime-heavy and IO-heavy; timing/performance variance can affect stability.
- **Study notes:** Specifically targets non-immediate cleaner completion case.

### `sources/base-system/lvm2/test/shell/writecache-misc.sh`
- **Purpose:** Miscellaneous writecache behaviors: auto naming, `pvmove` constraints, activation in degraded/partial scenarios.
- **Important symbols/config:** auto-created `lvol0`, inability to move cachevol PV, failure of partial/degraded activation when components missing.
- **Dependencies:** `mkfs.xfs`, `pvmove`, `aux hide_dev/unhide_dev`, `lvs -o+devices`.
- **Integration role:** Covers operational edge behavior not centered on attach/detach only.
- **Risks:** Negative activation expectations depend on strict health policy; may shift with future fault-tolerance changes.
- **Study notes:** Clear distinction between moving origin extents vs moving cachevol extents.

### `sources/base-system/lvm2/test/shell/writecache-split.sh`
- **Purpose:** Exhaustive split/uncache behavior under normal, active, missing, partial, damaged, and RAID-origin conditions.
- **Important symbols/config:** forced split (`--force --yes`) on partial cachevol, `vgextend --restoremissing`, `--uncache` semantics (cache LV removed).
- **Dependencies:** device disable/enable, direct damage via `dd`, health-bit checks, vgsplit rejection assertions.
- **Integration role:** Major resiliency suite for safe cache detachment and topology invariants.
- **Risks:** Many destructive transitions; high chance of cascading failure if a recovery step is skipped.
- **Study notes:** Important for understanding when splitcache requires force and when uncache deletes cache LV.

### `sources/base-system/lvm2/test/shell/writecache.sh`
- **Purpose:** Core writecache lifecycle tests: attach/detach in active/inactive modes, data persistence, cleaner bypass.
- **Important symbols/config:** `lvconvert --type writecache --cachevol`, `--splitcache`, `--cachesettings cleaner=0`.
- **Dependencies:** scsi_debug, xfs, blockdev checks, diff-based data verification.
- **Integration role:** Baseline behavioral contract for writecache in shell suite.
- **Risks:** Environment-dependent tool output and mount operations; includes commented alternative device setups not exercised.
- **Study notes:** Good starter file for writecache semantics before reading stress/edge suites.

### `sources/base-system/lvm2/test/shell/zero-usage.sh`
- **Purpose:** Basic validation of `zero` target LV behavior and mixed-segment extension.
- **Important symbols/config:** `lvcreate --type zero`, later `lvextend` with `error/linear/striped/zero`, md5 comparison against `/dev/zero`.
- **Dependencies:** `md5sum`, `dd`, `check lv_field`.
- **Integration role:** Confirms zero-target read semantics and segment metadata/reporting.
- **Risks:** Minimal but relies on fixed PE-size expectation (`seg_size_pe "4"` comment context-specific).
- **Study notes:** Demonstrates multi-segment layout reporting (`layout "linear,error,zero"`).

### `sources/base-system/lvm2/test/shell/zz-lvmlockd-dlm-remove.sh`
- **Purpose:** Teardown script for DLM-based lvmlockd test environment.
- **Important symbols/config:** `--with-lock-type-dlm`, `lvmlockctl --stop-lockspaces`, stop `dlm` and `corosync`.
- **Dependencies:** system services and `killall`.
- **Integration role:** End-of-suite cleanup to avoid leaked lockspaces/daemons between tests.
- **Risks:** Assumes service names/processes exist; hard `killall` can affect shared hosts.
- **Study notes:** Named `zz-` to run late in ordering.

### `sources/base-system/lvm2/test/shell/zz-lvmlockd-idm-remove.sh`
- **Purpose:** Teardown script for IDM lock-type lvmlockd environment.
- **Important symbols/config:** `--with-lock-type-idm`, stop lockspaces, kill `lvmlockd` and `seagate_ilm`.
- **Dependencies:** `killall`, lvmlock tooling.
- **Integration role:** Mirrors DLM cleanup for IDM-specific lock manager runs.
- **Risks:** Process-kill based cleanup may be coarse on non-isolated systems.
- **Study notes:** Minimal cleanup-only script; no assertions besides command success.

