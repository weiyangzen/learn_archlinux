# Research: sources/base-system/lvm2/man/vgcfgrestore.8_pregen

Source group: `group-003854-0c974d098e88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/man/lvreduce.8_pregen`
- **Purpose:** Full generated man page for `lvreduce`; documents shrinking logical volumes and optional filesystem handling.
- **Important symbols/config:** Roff option macros (`.de O_*`), core flags `--size|--extents`, `--resizefs/--fs/--fsmode`, `--force`, `--nofsck`; warns that reduction can destroy data if FS is not shrunk first.
- **Dependencies:** References `lvconvert(8)`, fs tools (`resize2fs`, `xfs_growfs`, `btrfs`), `lvm.conf(5)`, `lvmreport(7)`, `lvmlockd(8)`.
- **Integration role:** Canonical CLI contract for reducers and automation; shares common LVM option model and environment-variable conventions.
- **Risks:** High data-loss risk on shrink path; nuanced exit-code behavior when LV size is unchanged but FS resize is requested can surprise scripts.
- **Study notes:** Pay attention to relative size syntax (`+/-`) and percent targets (`%VG`, `%FREE`, `%PVS`, `%ORIGIN`) and to `checksize` vs `resize` vs `ignore`.

### FILE: `sources/base-system/lvm2/man/lvremove.8_des`
- **Purpose:** Description fragment for LV deletion semantics.
- **Important symbols/config:** Single `-f` skips confirmation; `-ff` may be needed for damaged LVs; `metadata/record_lvs_history` controls historical-LV retention.
- **Dependencies:** Ties to snapshot/origin behavior and historical fields (`lv_time_removed`, `lv_uuid`, etc.).
- **Integration role:** Source text used in generated `lvremove` man page.
- **Risks:** Removing origin deletes dependent snapshots; confusion between real LV removal and retained historical record.
- **Study notes:** Historical LVs are prefixed with `-` and need a second `lvremove` to purge lineage records.

### FILE: `sources/base-system/lvm2/man/lvremove.8_end`
- **Purpose:** Example fragment for `lvremove`.
- **Important symbols/config:** Shows `lvremove -f vg00/lvol1` and whole-VG removal by `lvremove vg00`.
- **Dependencies:** Appended into final man page composition.
- **Integration role:** User-facing usage sanity checks.
- **Risks:** Example “remove all LVs in VG” is operationally destructive if copied blindly.
- **Study notes:** Good quick reference for active LV forced removal.

### FILE: `sources/base-system/lvm2/man/lvremove.8_meta`
- **Purpose:** Metadata tag for classification.
- **Important symbols/config:** `category = lv`.
- **Dependencies:** Consumed by doc/build/index tooling.
- **Integration role:** Places this page in LV command taxonomy.
- **Risks:** Misclassification would affect grouping/navigation.
- **Study notes:** No command behavior here.

### FILE: `sources/base-system/lvm2/man/lvremove.8_pregen`
- **Purpose:** Full generated man page for `lvremove`.
- **Important symbols/config:** Options include `--force`, `--nohistory`, `--select`, `--noudevsync`, reporting/common LVM flags.
- **Dependencies:** `lvm.conf(5)`, `lvmreport(7)`, `lvmlockd(8)`; historical LV behavior depends on `metadata/record_lvs_history`.
- **Integration role:** Defines removal behavior, selection-based bulk operations, and history retention controls.
- **Risks:** Forced removal and `--select` can broaden blast radius; `--nohistory` may remove forensics/ancestry.
- **Study notes:** Positional args accept `VG|LV|Tag|Select`, making scope-expansion easy in scripted use.

### FILE: `sources/base-system/lvm2/man/lvrename.8_des`
- **Purpose:** Description fragment for LV rename command.
- **Important symbols/config:** Supports renaming existing and historical LVs.
- **Dependencies:** Historical LV concept explicitly tied to `lvremove`.
- **Integration role:** Semantic description for generated `lvrename` page.
- **Risks:** Renaming historical entries may confuse lineage tracking if naming policies are weak.
- **Study notes:** Very narrow operation compared to other LV mutators.

### FILE: `sources/base-system/lvm2/man/lvrename.8_end`
- **Purpose:** Example fragment for `lvrename`.
- **Important symbols/config:** Shows both path-style and split-arg syntax.
- **Dependencies:** Injected into final man page.
- **Integration role:** Clarifies equivalent invocation forms.
- **Risks:** None beyond usual naming mistakes.
- **Study notes:** Confirms parser supports `VG old new` shorthand.

### FILE: `sources/base-system/lvm2/man/lvrename.8_meta`
- **Purpose:** Metadata category declaration.
- **Important symbols/config:** `category = lv`.
- **Dependencies:** Doc indexing/grouping.
- **Integration role:** Keeps rename in LV section.
- **Risks:** Low.
- **Study notes:** No runtime semantics.

### FILE: `sources/base-system/lvm2/man/lvrename.8_pregen`
- **Purpose:** Full generated man page for renaming LVs.
- **Important symbols/config:** Two usage forms; command-specific options mainly `--autobackup`, `--noudevsync`, `--reportformat`.
- **Dependencies:** Standard common-LVM framework and config/profile/journal plumbing.
- **Integration role:** Minimal mutation command with standard safety/logging controls.
- **Risks:** Rename in automation can break hardcoded `/dev/VG/LV` consumers if not coordinated.
- **Study notes:** No special rename-only safety prompts documented; relies on standard LVM checks.

### FILE: `sources/base-system/lvm2/man/lvresize.8_des`
- **Purpose:** Description fragment: `lvresize` unifies extend/reduce behavior.
- **Important symbols/config:** `--size` can be replaced by `--extents`.
- **Dependencies:** Delegates semantics to `lvextend(8)` and `lvreduce(8)`.
- **Integration role:** High-level synopsis text for full page.
- **Risks:** Users may overlook reduce-specific data-loss caveats unless they follow cross-references.
- **Study notes:** Treat as umbrella command.

### FILE: `sources/base-system/lvm2/man/lvresize.8_end`
- **Purpose:** Example fragment for `lvresize`.
- **Important symbols/config:** Shows `-L+16M` with specific PV extents and percent-of-VG sizing `-l50%VG`.
- **Dependencies:** Combined into final page.
- **Integration role:** Demonstrates both absolute and relative sizing workflows.
- **Risks:** Percent sizing can allocate more/less than users expect if VG state changes.
- **Study notes:** Example highlights explicit PE targeting syntax.

### FILE: `sources/base-system/lvm2/man/lvresize.8_meta`
- **Purpose:** Category metadata.
- **Important symbols/config:** `category = lv`.
- **Dependencies:** Documentation taxonomy.
- **Integration role:** LV command grouping.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/lvresize.8_pregen`
- **Purpose:** Full generated man page for resizing LVs (grow/shrink and related segment options).
- **Important symbols/config:** Key flags: `--size/--extents`, `--resizefs/--fs/--fsmode`, `--alloc`, `--stripes/--stripesize`, `--type`, `--poolmetadatasize`, `--nosync`.
- **Dependencies:** Touches RAID/thin/cache/vdo docs (`lvmraid`, `lvmthin`, `lvmcache`, `lvmvdo`), fs resizers, `lvm.conf`.
- **Integration role:** Central mutation command crossing filesystem, allocation policy, and LV segtype concerns.
- **Risks:** Combines high-risk shrink semantics with complex RAID/thin options; `--nosync` can trade safety for speed.
- **Study notes:** Distinguish “resize by amount” vs “resize by PV extents”; understand `LV1` type constraints for pool metadata resize.

### FILE: `sources/base-system/lvm2/man/lvs.8_des`
- **Purpose:** Short description for LV reporting command.
- **Important symbols/config:** `lvs` outputs formatted LV data.
- **Dependencies:** Extended by full pregen options/report framework.
- **Integration role:** Entry description for reporting toolchain.
- **Risks:** None directly (read/report path).
- **Study notes:** Prefer this over `lvdisplay` when scriptability is needed.

### FILE: `sources/base-system/lvm2/man/lvs.8_end`
- **Purpose:** Notes fragment defining `lv_attr` bit meanings.
- **Important symbols/config:** 10-position attribute decoding (type, perms, alloc policy, active/state/health/skip-activation, etc.).
- **Dependencies:** Interprets fields produced by `lvs` reports.
- **Integration role:** Critical legend for operational triage.
- **Risks:** Misreading bits can lead to wrong incident response.
- **Study notes:** Health-related bits (`partial`, thin-pool `D/M/F`, raid `m/r/w`) are especially important for monitoring.

### FILE: `sources/base-system/lvm2/man/lvs.8_meta`
- **Purpose:** Reporting category tag.
- **Important symbols/config:** `category = reporting`.
- **Dependencies:** Doc categorization.
- **Integration role:** Reporting command index.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/lvs.8_pregen`
- **Purpose:** Full generated man page for LV reporting/query.
- **Important symbols/config:** Powerful format/filter controls: `-o`, `-O`, `-S`, `--segments`, `--units`, `--reportformat json/json_std`, `--history`.
- **Dependencies:** `lvmreport(7)`, `lvm.conf(5)`, `lvmsystemid(7)`, locking options.
- **Integration role:** Primary structured reporting interface for tools and automation.
- **Risks:** Parsing plain text output is fragile unless `--reportformat json(_std)` and explicit fields are used.
- **Study notes:** `--nameprefixes` + `--noheadings` supports env-style key-value export; `--history` surfaces historical LVs when enabled.

### FILE: `sources/base-system/lvm2/man/lvscan.8_des`
- **Purpose:** Description fragment for simple LV scan/list command.
- **Important symbols/config:** One-line-per-LV summary (active/snapshot/origin/size/policy); points to `lvs`/`lvdisplay` for detail.
- **Dependencies:** Read-only discovery path over VGs/devices.
- **Integration role:** Quick human inventory command.
- **Risks:** Limited output can hide state details needed for automation.
- **Study notes:** Use for quick health glance, not deep inspection.

### FILE: `sources/base-system/lvm2/man/lvscan.8_end`
- **Purpose:** End fragment is empty.
- **Important symbols/config:** No examples/notes provided.
- **Dependencies:** None.
- **Integration role:** Placeholder for template consistency.
- **Risks:** No user guidance examples here.
- **Study notes:** Must rely on pregen usage/options.

### FILE: `sources/base-system/lvm2/man/lvscan.8_meta`
- **Purpose:** Category classification.
- **Important symbols/config:** `category = scanning`.
- **Dependencies:** Doc build taxonomy.
- **Integration role:** Groups with scan/discovery commands.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/lvscan.8_pregen`
- **Purpose:** Full generated man page for scanning all LVs.
- **Important symbols/config:** Options include `--all`, `--readonly`, `--ignorelockingfailure`, plus standard reporting/common options.
- **Dependencies:** Common LVM config/locking stack.
- **Integration role:** Lightweight scan command complementing richer `lvs`.
- **Risks:** `--nolocking` and stale state can yield misleading reads in concurrent environments.
- **Study notes:** `--all` surfaces internal LVs; useful for debugging complex layouts.

### FILE: `sources/base-system/lvm2/man/pvchange.8_des`
- **Purpose:** Description fragment for changing PV attributes.
- **Important symbols/config:** Usage model: one of several primary modifiers is required.
- **Dependencies:** Applies within VG context.
- **Integration role:** Defines scope for PV attribute mutation docs.
- **Risks:** Attribute toggles can affect allocation/metadata behavior.
- **Study notes:** Read with pregen usage constraints.

### FILE: `sources/base-system/lvm2/man/pvchange.8_end`
- **Purpose:** Example fragment.
- **Important symbols/config:** `pvchange -x n /dev/sdk1` disables allocation on a PV.
- **Dependencies:** Relates to later `pvmove/vgreduce` workflows.
- **Integration role:** Shows maintenance prep pattern.
- **Risks:** Marking non-allocatable can strand capacity if forgotten.
- **Study notes:** Good first step before planned PV retirement.

### FILE: `sources/base-system/lvm2/man/pvchange.8_meta`
- **Purpose:** Metadata tag.
- **Important symbols/config:** `category = pv`.
- **Dependencies:** Documentation grouping.
- **Integration role:** PV command indexing.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvchange.8_pregen`
- **Purpose:** Full generated man page for PV attribute changes.
- **Important symbols/config:** Core toggles `--allocatable`, `--metadataignore`, tagging (`--addtag/--deltag`), `--uuid`, selection via `--select`.
- **Dependencies:** `lvmreport(7)`, `lvm.conf`, `vgcfgbackup(8)`, lock stack.
- **Integration role:** Fine-grained PV lifecycle and metadata-placement control.
- **Risks:** `--uuid` changes identity; incorrect use can break VG metadata coherence expectations.
- **Study notes:** Parenthesized usage indicates required choice set; this command is structurally stricter than many peers.

### FILE: `sources/base-system/lvm2/man/pvck.8_des`
- **Purpose:** Detailed description fragment for PV metadata check/repair tooling.
- **Important symbols/config:** Dump modes (`headers`, `metadata`, `metadata_all`, `metadata_search`, `metadata_area`), repair modes (`--repair`, `--repairtype`), and critical `--settings` keys (`pv_uuid`, `mda_*`, `metadata_offset`).
- **Dependencies:** Works with raw on-disk LVM structures and backup files (`#DEFAULT_BACKUP_DIR#`).
- **Integration role:** Deep recovery/forensics documentation for damaged PV metadata.
- **Risks:** High; wrong `pv_uuid` or mda geometry during repair can mis-associate or corrupt metadata.
- **Study notes:** Explicitly explains on-disk offsets (label sector, mda header at 4096 bytes) and multi-PV recovery caveats.

### FILE: `sources/base-system/lvm2/man/pvck.8_end`
- **Purpose:** Example fragment.
- **Important symbols/config:** Demonstrates `--labelsector` scanning at computed sector offset for lost/corrupt partition tables.
- **Dependencies:** Depends on sector arithmetic and device-level probing.
- **Integration role:** Practical recovery scenario anchor.
- **Risks:** Scanning wrong offsets may miss valid labels or waste recovery time.
- **Study notes:** Example encodes byte-to-sector conversion logic.

### FILE: `sources/base-system/lvm2/man/pvck.8_meta`
- **Purpose:** Category marker.
- **Important symbols/config:** `category = check`.
- **Dependencies:** Documentation taxonomy.
- **Integration role:** Groups with integrity-check commands.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvck.8_pregen`
- **Purpose:** Full generated man page for checking/repairing PV metadata.
- **Important symbols/config:** Command paths for check, dump, repair-type, full repair; options `--dump`, `--repair`, `--repairtype`, `--settings`, `--file`, `--labelsector`, `--pvmetadatacopies`.
- **Dependencies:** `lvm.conf`, backup archives, and PV header/metadata structure assumptions.
- **Integration role:** Primary operator reference for metadata recovery workflows.
- **Risks:** Repair operations are invasive and can propagate wrong metadata across VG if input file/version is incorrect.
- **Study notes:** Distinguish header-only repair vs metadata repair; order matters (`pv_header` before `metadata` when needed).

### FILE: `sources/base-system/lvm2/man/pvcreate.8_des`
- **Purpose:** Description fragment for PV initialization.
- **Important symbols/config:** Explains label/metadata geometry, PE start alignment, `--metadatasize`, `--dataalignment`, `--dataalignmentoffset`, `-ff`.
- **Dependencies:** `vgcreate`, `vgextend`, `pvremove`, `lvm.conf` alignment settings.
- **Integration role:** Foundational storage layout semantics for all VG/LV operations.
- **Risks:** Irreversible geometry choices (notably `mda_size`) and alignment mistakes can constrain future metadata growth/performance.
- **Study notes:** Strongly emphasizes checking resultant `pe_start`/`mda_size` after custom alignment settings.

### FILE: `sources/base-system/lvm2/man/pvcreate.8_end`
- **Purpose:** Example fragment.
- **Important symbols/config:** Basic initialization and 4KiB-alignment offset example (`--dataalignmentoffset 7s`).
- **Dependencies:** Device sector geometry awareness.
- **Integration role:** Practical alignment tuning illustration.
- **Risks:** Wrong offset hurts I/O alignment/performance.
- **Study notes:** Example references legacy partition alignment quirks.

### FILE: `sources/base-system/lvm2/man/pvcreate.8_meta`
- **Purpose:** Category metadata.
- **Important symbols/config:** `category = pv`.
- **Dependencies:** Doc grouping.
- **Integration role:** PV lifecycle sectioning.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvcreate.8_pregen`
- **Purpose:** Full generated man page for creating PVs.
- **Important symbols/config:** Critical flags: `--metadatasize`, `--pvmetadatacopies`, `--dataalignment*`, `--bootloaderareasize`, `--uuid`, `--restorefile`, `--zero`, `--setphysicalvolumesize`, `--labelsector`.
- **Dependencies:** Integrates with `vgcfgbackup/restore`, `lvmdevices`, system page size/alignment logic.
- **Integration role:** Entry point for bringing block devices into LVM with durable metadata layout decisions.
- **Risks:** Force/UUID/restore misuse can overwrite labels or create duplicate identity issues.
- **Study notes:** `--uuid` usually requires `--restorefile` unless explicitly bypassed with `--norestorefile`.

### FILE: `sources/base-system/lvm2/man/pvdisplay.8_des`
- **Purpose:** Description fragment for PV attribute display.
- **Important symbols/config:** Explicitly recommends `pvs(8)` as richer alternative.
- **Dependencies:** Shares reporting ecosystem with `pvs`.
- **Integration role:** Legacy/human-readable display entry.
- **Risks:** Scripts relying on older display style may be less stable than fielded reports.
- **Study notes:** Treat as compatibility/interactive command.

### FILE: `sources/base-system/lvm2/man/pvdisplay.8_end`
- **Purpose:** End fragment is empty.
- **Important symbols/config:** No examples/notes.
- **Dependencies:** None.
- **Integration role:** Template placeholder.
- **Risks:** Missing examples may slow onboarding.
- **Study notes:** Use pregen usage options instead.

### FILE: `sources/base-system/lvm2/man/pvdisplay.8_meta`
- **Purpose:** Category tag.
- **Important symbols/config:** `category = reporting`.
- **Dependencies:** Documentation grouping.
- **Integration role:** Reporting family membership.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvdisplay.8_pregen`
- **Purpose:** Full generated man page for PV display in multiple formats.
- **Important symbols/config:** Modes: default/`--maps`/`--short`, `--columns` (equivalent to `pvs`), `--colon`; supports report-format and field-selection controls.
- **Dependencies:** `lvmreport(7)`, `pvs(8)` output model, standard lock/read options.
- **Integration role:** Bridges legacy output and modern columnar reporting.
- **Risks:** Colon output field order is fixed and older; parsing assumptions may break if mixed with new options.
- **Study notes:** `--segments` option text appears minimal here; inspect `pvs` docs for richer segment semantics.

### FILE: `sources/base-system/lvm2/man/pvmove.8_des`
- **Purpose:** Description fragment for moving allocated extents between PVs.
- **Important symbols/config:** Resume behavior (rerun without PV args), abort semantics, optional LV-specific moves via `-n`.
- **Dependencies:** Allocation rules, checkpointing metadata, concurrency behavior.
- **Integration role:** Online migration primitive for PV maintenance/rebalancing.
- **Risks:** Concurrent moves can skip LVs already being transformed; partial-progress outcomes depend on atomic mode.
- **Study notes:** Resume/abort semantics are central for operations run under failure conditions.

### FILE: `sources/base-system/lvm2/man/pvmove.8_end`
- **Purpose:** Notes + examples fragment with internal algorithm description.
- **Important symbols/config:** Temporary `pvmove` LV/mirror workflow, checkpoint updates, `allocation/pvmove_max_segment_size_mb`, `--atomic` behavior differences.
- **Dependencies:** Metadata update cycles, daemon polling, mirror/raid internals.
- **Integration role:** Explains why pvmove can be resumed and how interruption costs are controlled.
- **Risks:** Large unsplit segments cause expensive remirroring after interruption; misunderstanding atomic mode affects rollback expectations.
- **Study notes:** Excellent operational deep-dive; segment-size limit is a practical reliability tuning knob.

### FILE: `sources/base-system/lvm2/man/pvmove.8_meta`
- **Purpose:** Category marker.
- **Important symbols/config:** `category = pv`.
- **Dependencies:** Doc taxonomy.
- **Integration role:** PV operation grouping.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvmove.8_pregen`
- **Purpose:** Full generated man page for pvmove operations.
- **Important symbols/config:** `--abort`, `--atomic`, `--alloc`, `-n/--name`, `--background`, `--interval`, `--noudevsync`.
- **Dependencies:** Uses allocation policy framework, polling/daemon mechanisms, backup/logging stack.
- **Integration role:** Formal contract for online data relocation command set.
- **Risks:** `--abort` results differ with/without `--atomic`; destination scoping mistakes can impair performance.
- **Study notes:** Usage split between “move extents” and “continue/abort existing operations” is operationally important.

### FILE: `sources/base-system/lvm2/man/pvremove.8_des`
- **Purpose:** Description fragment for removing LVM label from devices.
- **Important symbols/config:** `-ff` forcibly removes PV in existing VG; recommends `vgreduce` instead in normal flow.
- **Dependencies:** VG/LV active-use constraints.
- **Integration role:** De-initialization endpoint of PV lifecycle.
- **Risks:** Forced label wipe can sever VG consistency if used on in-use PVs.
- **Study notes:** Guardrail text is explicit: avoid as substitute for structured VG shrink.

### FILE: `sources/base-system/lvm2/man/pvremove.8_end`
- **Purpose:** End fragment is empty.
- **Important symbols/config:** No extra notes/examples.
- **Dependencies:** None.
- **Integration role:** Placeholder.
- **Risks:** No contextual examples for safe usage.
- **Study notes:** Rely on pregen options/warnings.

### FILE: `sources/base-system/lvm2/man/pvremove.8_meta`
- **Purpose:** Category metadata.
- **Important symbols/config:** `category = pv`.
- **Dependencies:** Doc grouping.
- **Integration role:** PV command classification.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvremove.8_pregen`
- **Purpose:** Full generated man page for label removal.
- **Important symbols/config:** Minimal command-specific controls: `--force`, `--reportformat`; plus common LVM options.
- **Dependencies:** Uses standard device visibility/config/profile stack.
- **Integration role:** Simple destructive primitive with strong reliance on upstream checks.
- **Risks:** Forced removal from existing VG can create recovery scenarios.
- **Study notes:** Command surface is intentionally small; safety is mostly in confirmation/protection checks.

### FILE: `sources/base-system/lvm2/man/pvresize.8_des`
- **Purpose:** Description fragment for resizing PV metadata view to match device/partition size changes.
- **Important symbols/config:** Can operate while PV is in VG and LVs are active.
- **Dependencies:** Underlying block-device resize operations done externally first.
- **Integration role:** Synchronizes LVM’s PV size with physical reality.
- **Risks:** Shrink can fail if extents exist past new end.
- **Study notes:** Usually paired with partition growth/shrink workflows.

### FILE: `sources/base-system/lvm2/man/pvresize.8_end`
- **Purpose:** Notes/examples fragment.
- **Important symbols/config:** Explicit refusal on unsafe shrink; shows `--setphysicalvolumesize` for planned shrink.
- **Dependencies:** Requires operator-calculated safe target size.
- **Integration role:** Clarifies preflight constraints.
- **Risks:** Incorrect target size can block operation or risk later partition mismatch.
- **Study notes:** Order for shrink workflow matters: reduce LV/PV usage first, then shrink PV/partition.

### FILE: `sources/base-system/lvm2/man/pvresize.8_meta`
- **Purpose:** Category tag.
- **Important symbols/config:** `category = pv`.
- **Dependencies:** Doc taxonomy.
- **Integration role:** PV lifecycle grouping.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvresize.8_pregen`
- **Purpose:** Full generated man page for PV resize.
- **Important symbols/config:** `--setphysicalvolumesize`, `--autobackup`, `--reportformat` plus standard common options.
- **Dependencies:** Backup/logging/config subsystems.
- **Integration role:** Operational command for post-device-change reconciliation.
- **Risks:** Manual size override can diverge from actual device size if misused.
- **Study notes:** Keep `vgcfgbackup` discipline before shrink operations.

### FILE: `sources/base-system/lvm2/man/pvs.8_des`
- **Purpose:** Short description for PV reporting command.
- **Important symbols/config:** Formatted output about PVs.
- **Dependencies:** Extended by full reporting option set.
- **Integration role:** Main scripted PV report entrypoint.
- **Risks:** None (read path), except parsing ambiguities if defaults used.
- **Study notes:** Prefer explicit fields/report format for automation.

### FILE: `sources/base-system/lvm2/man/pvs.8_end`
- **Purpose:** Notes fragment with `pv_attr` bit legend.
- **Important symbols/config:** Bits for duplicate/allocatable/used/exported/missing.
- **Dependencies:** Interprets `pvs` attribute columns.
- **Integration role:** Essential decoding for storage health and state.
- **Risks:** Misinterpretation can hide missing PV or duplicate identity conditions.
- **Study notes:** Small attribute alphabet; easy to embed in alert logic.

### FILE: `sources/base-system/lvm2/man/pvs.8_meta`
- **Purpose:** Reporting category tag.
- **Important symbols/config:** `category = reporting`.
- **Dependencies:** Doc index grouping.
- **Integration role:** Reporting suite organization.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvs.8_pregen`
- **Purpose:** Full generated man page for PV reporting.
- **Important symbols/config:** Report controls mirror `lvs`: `-o/-O/-S`, `--segments`, `--allpvs`, `--units`, `--reportformat`.
- **Dependencies:** `lvmreport(7)`, `lvmdevices` devices-file behavior, locking/read options.
- **Integration role:** Canonical PV inventory/query interface.
- **Risks:** Default columns can omit needed context; scripts should pin fields and machine format.
- **Study notes:** `--allpvs` is notable for exposing PVs outside device file governance.

### FILE: `sources/base-system/lvm2/man/pvscan.8_des`
- **Purpose:** Description fragment for PV scanning and event-driven cache/autoactivation behavior.
- **Important symbols/config:** Distinguishes plain listing vs `--cache`; `-aay`; `--listvg/--listlvs`; `--checkcomplete`; udev-facing output behavior.
- **Dependencies:** Autoactivation policy (`activation/auto_activation_volume_list`), `vgchange/lvchange`, `lvmautoactivation(7)`.
- **Integration role:** Key bridge between device events and automatic VG/LV activation.
- **Risks:** Misconfigured autoactivation or event paths can cause missed or unintended activations.
- **Study notes:** This command has both human and udev-machine invocation modes.

### FILE: `sources/base-system/lvm2/man/pvscan.8_end`
- **Purpose:** End fragment is empty.
- **Important symbols/config:** No examples/notes.
- **Dependencies:** None.
- **Integration role:** Placeholder.
- **Risks:** Lacks direct examples for complex cache workflows.
- **Study notes:** Depend on pregen usage section for mode matrix.

### FILE: `sources/base-system/lvm2/man/pvscan.8_meta`
- **Purpose:** Category marker.
- **Important symbols/config:** `category = scanning`.
- **Dependencies:** Documentation taxonomy.
- **Integration role:** Scan/autoactivation grouping.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/pvscan.8_pregen`
- **Purpose:** Full generated man page for pvscan in listing and cache/activation modes.
- **Important symbols/config:** Complex option set: `--cache`, `-a|--activate ay`, `--listvg`, `--listlvs`, `--checkcomplete`, `--udevoutput`, `--vgonline`, major/minor-device addressing.
- **Dependencies:** Event activation config, udev rules, lock/scan runtime state files.
- **Integration role:** Central event-based orchestration command in modern LVM boot/hotplug flows.
- **Risks:** Wrong mode/flags in udev context can create races or duplicate activation attempts.
- **Study notes:** `--autoactivation` flag signals event context and enables specific optimizations.

### FILE: `sources/base-system/lvm2/man/see_also.end`
- **Purpose:** Shared “SEE ALSO” block listing related man pages.
- **Important symbols/config:** Comprehensive cross-reference set across PV/VG/LV/reporting/daemon/topics.
- **Dependencies:** Included by multiple man pages during generation.
- **Integration role:** Navigation spine for the documentation suite.
- **Risks:** Stale links would hurt discoverability.
- **Study notes:** Useful map of conceptual layers: commands vs daemons vs topic guides (`lvmraid`, `lvmthin`, etc.).

### FILE: `sources/base-system/lvm2/man/segtypes.8_meta`
- **Purpose:** Metadata-only file for built-in manpage classification.
- **Important symbols/config:** `category = builtin`.
- **Dependencies:** Build/index system.
- **Integration role:** Marks `segtypes` docs as builtin-category.
- **Risks:** Low.
- **Study notes:** No functional content.

### FILE: `sources/base-system/lvm2/man/systemid.8_meta`
- **Purpose:** Metadata category file.
- **Important symbols/config:** `category = builtin`.
- **Dependencies:** Doc indexing.
- **Integration role:** Builtin topic classification.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/tags.8_meta`
- **Purpose:** Metadata category file.
- **Important symbols/config:** `category = builtin`.
- **Dependencies:** Doc grouping.
- **Integration role:** Builtin help taxonomy.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/version.8_meta`
- **Purpose:** Metadata category file.
- **Important symbols/config:** `category = builtin`.
- **Dependencies:** Documentation build metadata.
- **Integration role:** Builtin manpage categorization.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/vgcfgbackup.8_des`
- **Purpose:** Description fragment for backing up VG metadata.
- **Important symbols/config:** Default backup directory per VG file, template `%s` behavior with `-f`, explicit warning that LV data is not backed up.
- **Dependencies:** Recovery partner command `vgcfgrestore(8)`.
- **Integration role:** Core safety/recovery narrative for metadata lifecycle.
- **Risks:** False sense of full backup coverage if users miss “metadata only” limitation.
- **Study notes:** Also recommends backing up `#DEFAULT_SYS_DIR#`.

### FILE: `sources/base-system/lvm2/man/vgcfgbackup.8_end`
- **Purpose:** End fragment is empty.
- **Important symbols/config:** No examples/notes.
- **Dependencies:** None.
- **Integration role:** Placeholder.
- **Risks:** Missing quick usage examples.
- **Study notes:** Pre-gen usage is straightforward.

### FILE: `sources/base-system/lvm2/man/vgcfgbackup.8_meta`
- **Purpose:** Category marker.
- **Important symbols/config:** `category = vg`.
- **Dependencies:** Doc indexing.
- **Integration role:** VG command grouping.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/vgcfgbackup.8_pregen`
- **Purpose:** Full generated man page for VG metadata backup.
- **Important symbols/config:** `--file`, `--foreign`, `--readonly`, `--ignorelockingfailure`.
- **Dependencies:** Backup/archive paths, shared/foreign VG handling semantics.
- **Integration role:** Primary non-destructive metadata backup command used before risky changes.
- **Risks:** Backups can be incomplete operationally if foreign/shared VGs are unintentionally excluded.
- **Study notes:** Template filename expansion with `%s` matters in multi-VG backup automation.

### FILE: `sources/base-system/lvm2/man/vgcfgrestore.8_des`
- **Purpose:** Description fragment for restoring VG metadata from backup.
- **Important symbols/config:** `--file`, `--list`; warning about thin-pool metadata non-revertibility and required `--force`.
- **Dependencies:** Consumes `vgcfgbackup` outputs.
- **Integration role:** Restoration side of metadata recovery lifecycle.
- **Risks:** High data-loss risk with thin pools if metadata drift exists between kernel thin state and backup.
- **Study notes:** Default behavior uses latest backup if file omitted.

### FILE: `sources/base-system/lvm2/man/vgcfgrestore.8_end`
- **Purpose:** Notes fragment on replacing missing PVs before restore.
- **Important symbols/config:** Workflow using `vgdisplay --partial --verbose`, `pvcreate --restorefile --uuid`, then `vgcfgrestore`.
- **Dependencies:** Ties VG restore with PV identity reconstruction.
- **Integration role:** Critical disaster-recovery playbook.
- **Risks:** Wrong UUID/size when recreating replacement PVs can prevent or corrupt restore.
- **Study notes:** Emphasizes recreating all missing PV identities first.

### FILE: `sources/base-system/lvm2/man/vgcfgrestore.8_meta`
- **Purpose:** Category declaration.
- **Important symbols/config:** `category = vg`.
- **Dependencies:** Doc grouping.
- **Integration role:** VG maintenance taxonomy.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/vgcfgrestore.8_pregen`
- **Purpose:** Full generated man page for restore/list backup metadata files.
- **Important symbols/config:** Modes: restore latest, restore from file, list archives; command options `--force`, `--metadatatype`, `--list`, `--file`.
- **Dependencies:** Backup archive files and VG device availability.
- **Integration role:** Canonical restoration interface during VG metadata incidents.
- **Risks:** Forced restore with thin pools explicitly dangerous; can mismatch live thin metadata.
- **Study notes:** `--list` mode is non-mutating and useful as first diagnostic step.

### FILE: `sources/base-system/lvm2/man/vgchange.8_des`
- **Purpose:** Description fragment for broad VG attribute and activation maintenance command.
- **Important symbols/config:** Encompasses VG attrs, LV activation, and utility operations.
- **Dependencies:** Touches dmeventd, lvmlockd, autoactivation, persistent reservations, profiles.
- **Integration role:** High-surface control plane for VG lifecycle.
- **Risks:** Large option surface increases operator error potential.
- **Study notes:** Must be studied by sub-mode rather than as one command.

### FILE: `sources/base-system/lvm2/man/vgchange.8_end`
- **Purpose:** Notes/examples fragment.
- **Important symbols/config:** Snapshot out-of-space note; examples for activating all VGs and setting max LV count.
- **Dependencies:** Snapshot management ecosystem.
- **Integration role:** Highlights common admin actions and a specific snapshot cleanup signal.
- **Risks:** Global activation command (`-a y`) has broad impact.
- **Study notes:** Snapshot warning indicates deferred cleanup responsibility.

### FILE: `sources/base-system/lvm2/man/vgchange.8_meta`
- **Purpose:** Category marker.
- **Important symbols/config:** `category = vg`.
- **Dependencies:** Documentation taxonomy.
- **Integration role:** VG command grouping.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/vgchange.8_pregen`
- **Purpose:** Full generated man page for multi-mode VG mutation/activation operations.
- **Important symbols/config:** Extensive modes: attribute changes, `--activate`, `--refresh`, `--monitor`, `--poll`, lockspace (`--lockstart/--lockstop/--locktype`), system ID, PR controls (`--persist`, `--setpersist`, `--removekey`), metadata-copy tuning, autoactivation flags.
- **Dependencies:** `dmeventd(8)`, `lvmlockd(8)`, `lvmlocal.conf`, `lvm.conf`, reporting/select machinery.
- **Integration role:** Central administrative super-command coordinating kernel activation, clustering/locking, metadata policy, and automation behavior.
- **Risks:** Misuse can disable access, alter lock semantics, or change activation policies across many LVs; especially risky in shared/clustered setups.
- **Study notes:** Treat each usage subsection as separate subcommand; `--sysinit` behavior and `--setautoactivation` interactions are key for boot/event workflows.

### FILE: `sources/base-system/lvm2/man/vgck.8_des`
- **Purpose:** Description fragment for VG metadata consistency checking.
- **Important symbols/config:** Concise statement of consistency-check role.
- **Dependencies:** Companion to `pvck` for deeper damage.
- **Integration role:** Lightweight integrity validation entry.
- **Risks:** Users may overestimate repair capability without `--updatemetadata`.
- **Study notes:** Read with pregen options for mutation boundaries.

### FILE: `sources/base-system/lvm2/man/vgck.8_end`
- **Purpose:** End fragment is empty.
- **Important symbols/config:** No examples/notes.
- **Dependencies:** None.
- **Integration role:** Placeholder.
- **Risks:** Fewer guided examples for repair scenarios.
- **Study notes:** See option text in pregen.

### FILE: `sources/base-system/lvm2/man/vgck.8_meta`
- **Purpose:** Category declaration.
- **Important symbols/config:** `category = check`.
- **Dependencies:** Doc taxonomy.
- **Integration role:** Integrity-check command grouping.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/vgck.8_pregen`
- **Purpose:** Full generated man page for VG consistency check and metadata refresh.
- **Important symbols/config:** Two main paths: read/display vs `--updatemetadata`; report/common LVM options.
- **Dependencies:** Metadata write path and PV availability behavior.
- **Integration role:** Consistency remediation when stale/outdated metadata copies reappear.
- **Risks:** `--updatemetadata` writes state; should be used with clear understanding of missing/reappeared PV scenarios.
- **Study notes:** Docs explicitly defer severe header corruption cases to `pvck(8)`.

### FILE: `sources/base-system/lvm2/man/vgconvert.8_des`
- **Purpose:** Description fragment stating deprecation/removal.
- **Important symbols/config:** LVM1 format support removed; conversion requires older LVM.
- **Dependencies:** Historical compatibility only.
- **Integration role:** Prevents mistaken expectation that conversion still works.
- **Risks:** Legacy environments may fail if operators assume modern `vgconvert` functionality.
- **Study notes:** This is a “removed command” documentation stub.

### FILE: `sources/base-system/lvm2/man/vgconvert.8_end`
- **Purpose:** End fragment is empty.
- **Important symbols/config:** No examples.
- **Dependencies:** None.
- **Integration role:** Placeholder.
- **Risks:** None.
- **Study notes:** Behavior is entirely “not supported now.”

### FILE: `sources/base-system/lvm2/man/vgconvert.8_meta`
- **Purpose:** Category metadata.
- **Important symbols/config:** `category = vg`.
- **Dependencies:** Doc grouping.
- **Integration role:** Keeps historical command in VG index.
- **Risks:** Low.
- **Study notes:** None.

### FILE: `sources/base-system/lvm2/man/vgconvert.8_pregen`
- **Purpose:** Full generated stub man page marking `vgconvert` as removed.
- **Important symbols/config:** Still lists legacy-style options, but description makes command non-functional in current LVM.
- **Dependencies:** References broader common options and old metadata notions.
- **Integration role:** Compatibility/documentation artifact for users encountering old scripts/docs.
- **Risks:** Presence of option tables may mislead if description is skipped.
- **Study notes:** Key sentence in `DESCRIPTION` is authoritative: removed with LVM1 support.

### FILE: `sources/base-system/lvm2/man/vgcreate.8_des`
- **Purpose:** Description fragment for creating VGs and auto-initializing devices as PVs when needed.
- **Important symbols/config:** `vgcreate` can pass through `pvcreate` options; existing PV geometry values are retained even if conflicting options are passed.
- **Dependencies:** `pvcreate`, `pvremove`, VG metadata/layout semantics.
- **Integration role:** Root operation for creating new allocation domains.
- **Risks:** Operators may think `vgcreate` flags override existing PV geometry; docs explicitly say they do not.
- **Study notes:** To change existing PV metadata geometry, wipe/reinitialize PV first.

### FILE: `sources/base-system/lvm2/man/vgcreate.8_end`
- **Purpose:** Example fragment.
- **Important symbols/config:** Basic VG creation with two PVs.
- **Dependencies:** Simple operational example linked to default PE size behavior.
- **Integration role:** Quick-start usage illustration.
- **Risks:** None significant.
- **Study notes:** Example intentionally minimal.

### FILE: `sources/base-system/lvm2/man/vgcreate.8_meta`
- **Purpose:** Category tag.
- **Important symbols/config:** `category = vg`.
- **Dependencies:** Doc taxonomy.
- **Integration role:** VG command grouping.
- **Risks:** Low.
- **Study notes:** No runtime semantics.

