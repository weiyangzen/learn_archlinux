# Research: sources/base-system/lvm2/man/vgimportdevices.8_pregen

Source group: `group-003855-87a28249e1fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/man/vgcreate.8_pregen`
- **Purpose:** Full pre-generated man page for `vgcreate`; defines creating a VG and optionally initializing PVs inline.
- **Important symbols/config:** Troff option macros (`.de O_*`) plus key command options: `--physicalextentsize`, `--metadatasize`, `--pvmetadatacopies`, `--vgmetadatacopies`, `--shared`/`--locktype`, `--systemid`, `--setpersist`/`--persist`.
- **Dependencies/integration:** Cross-references `pvcreate(8)`, `lvmlockd(8)`, `lvm.conf(5)`, `lvmreport(7)`, `lvmsystemid(7)`; shares common LVM option set and unit parsing rules.
- **Risks:** Mis-sizing PE/metadata is hard to reverse; `--force`, `--yes`, `--nolocking`, and PR/lock options can cause destructive or multi-host conflicts.
- **Study notes:** Explicitly says existing PV geometry/settings win over conflicting `vgcreate` args unless PV is wiped/reinitialized.

### FILE: `sources/base-system/lvm2/man/vgdisplay.8_des`
- **Purpose:** Short description snippet: `vgdisplay` shows VG/PV/LV attributes.
- **Important symbols/config:** Recommends `vgs(8)` as preferred modern interface.
- **Dependencies/integration:** Serves as the DESCRIPTION fragment used in assembled man output.
- **Risks:** Users may rely on legacy output instead of structured/reportable `vgs`.
- **Study notes:** Confirms functional overlap with `vgs` but less configurable formatting.

### FILE: `sources/base-system/lvm2/man/vgdisplay.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Included by manpage build pipeline when present.
- **Risks:** None in current empty state.
- **Study notes:** No extra notes/examples provided.

### FILE: `sources/base-system/lvm2/man/vgdisplay.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = reporting`.
- **Dependencies/integration:** Likely used by doc tooling/indexing/grouping.
- **Risks:** Wrong category would misgroup docs/navigation.
- **Study notes:** Aligns with command behavior (reporting, not mutation).

### FILE: `sources/base-system/lvm2/man/vgdisplay.8_pregen`
- **Purpose:** Full pre-generated man page for legacy `vgdisplay`.
- **Important symbols/config:** Output mode switches `--columns`, `--colon`, `--short`; reporting controls `-o`, `-S`, `-O`, `--units`, `--reportformat`, `--nameprefixes`.
- **Dependencies/integration:** Effectively wraps/reporting stack similar to `vgs`; references `lvmreport(7)` and shared LVM globals.
- **Risks:** Script consumers can break across display modes (`colon` vs columns vs headings/noheadings).
- **Study notes:** Explicitly documents `--columns` as equivalent to `vgs`.

### FILE: `sources/base-system/lvm2/man/vgexport.8_des`
- **Purpose:** Description of exporting a VG to offline/unusable state until import.
- **Important symbols/config:** Requires all LVs inactive; export marks visible in `vgs`/`pvs`; clears VG system ID.
- **Dependencies/integration:** Paired with `vgimport(8)` for portability between systems.
- **Risks:** Export blocks normal LVM operations; forgetting import/system ID steps can strand VG.
- **Study notes:** Good operational rationale: avoid accidental activation during disk moves.

### FILE: `sources/base-system/lvm2/man/vgexport.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Build-time append slot.
- **Risks:** None.
- **Study notes:** No examples/notes added.

### FILE: `sources/base-system/lvm2/man/vgexport.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Used by doc categorization.
- **Risks:** Minimal.
- **Study notes:** Correctly grouped with VG lifecycle commands.

### FILE: `sources/base-system/lvm2/man/vgexport.8_pregen`
- **Purpose:** Full man page for `vgexport`.
- **Important symbols/config:** Supports exporting specific VGs/Tags/`--select`, or `--all`; optional `--persist stop`; reporting format selection.
- **Dependencies/integration:** Uses common LVM config/device visibility stack; ties into PR semantics and system ID handling.
- **Risks:** `--all` broad scope; `--nolocking`/`--force`-style workflows can cause inconsistent cluster behavior.
- **Study notes:** Export state is both protective and restrictive; command is part of controlled migration workflow.

### FILE: `sources/base-system/lvm2/man/vgextend.8_des`
- **Purpose:** Description of adding PVs to an existing VG.
- **Important symbols/config:** Supports re-adding transiently missing PVs via `--restoremissing`; can auto-`pvcreate` new disks.
- **Dependencies/integration:** Bridges VG growth and PV initialization settings.
- **Risks:** Wrong disk init parameters may be applied when implicit `pvcreate` occurs.
- **Study notes:** Good reminder that `vgextend` is both capacity and recovery path.

### FILE: `sources/base-system/lvm2/man/vgextend.8_end`
- **Purpose:** Provides example usage.
- **Important symbols/config:** Example: `vgextend vg00 /dev/sda4 /dev/sdn1`.
- **Dependencies/integration:** Example block appended to full man.
- **Risks:** Example assumes safe target disks; real usage requires validation.
- **Study notes:** Confirms multi-PV add in one command.

### FILE: `sources/base-system/lvm2/man/vgextend.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Doc grouping.
- **Risks:** None significant.
- **Study notes:** Matches command scope.

### FILE: `sources/base-system/lvm2/man/vgextend.8_pregen`
- **Purpose:** Full man page for extending VGs with additional PVs.
- **Important symbols/config:** Key knobs inherited from `pvcreate`: `--labelsector`, `--metadatasize`, `--metadataignore`, `--pvmetadatacopies`, `--dataalignment*`, `--zero`; plus `--restoremissing`.
- **Dependencies/integration:** Integrates VG metadata backup (`--autobackup`) and report formatting with standard LVM plumbing.
- **Risks:** `--force`/`--zero` can overwrite signatures; metadata copy choices affect future split/recovery flexibility.
- **Study notes:** Explicit separation between reusing existing PVs and initializing new PVs is central.

### FILE: `sources/base-system/lvm2/man/vgimport.8_des`
- **Purpose:** Description of re-registering exported VGs.
- **Important symbols/config:** Restores usability; sets VG system ID to importing host’s ID when defined.
- **Dependencies/integration:** Counterpart to `vgexport`.
- **Risks:** System ID mismatch/expectations in multi-host setups.
- **Study notes:** Minimal text but core semantic is system ownership transition.

### FILE: `sources/base-system/lvm2/man/vgimport.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Build append slot.
- **Risks:** None.
- **Study notes:** No examples.

### FILE: `sources/base-system/lvm2/man/vgimport.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Indexing/grouping.
- **Risks:** None.
- **Study notes:** Expected category.

### FILE: `sources/base-system/lvm2/man/vgimport.8_pregen`
- **Purpose:** Full man page for importing exported VGs.
- **Important symbols/config:** `--all`, object selection (`VG|Tag|--select`), optional `--persist start`, optional `--force`.
- **Dependencies/integration:** Uses shared LVM option ecosystem and reporting; linked operationally to export + PR workflows.
- **Risks:** Importing wrong VG set with `--all`; forcing may bypass safety checks.
- **Study notes:** Completes export/import state machine with system-id rebinding.

### FILE: `sources/base-system/lvm2/man/vgimportclone.8_des`
- **Purpose:** Description of importing duplicated/cloned PV sets by renaming and UUID regeneration.
- **Important symbols/config:** Avoids VG name/UUID collisions with original.
- **Dependencies/integration:** Typical for hardware snapshot clones.
- **Risks:** Operating clone without UUID/name changes causes collisions and command refusal.
- **Study notes:** Core concept is “coexistence with original VG”.

### FILE: `sources/base-system/lvm2/man/vgimportclone.8_end`
- **Purpose:** Example-driven end section.
- **Important symbols/config:** Example uses `--basevgname vg00_snap` on cloned PVs.
- **Dependencies/integration:** Demonstrates snapshot import workflow concretely.
- **Risks:** Wrong PV selection could rename unintended clone set.
- **Study notes:** Example highlights deterministic naming via base name.

### FILE: `sources/base-system/lvm2/man/vgimportclone.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Doc taxonomy.
- **Risks:** None.
- **Study notes:** Fits migration/recovery VG operations.

### FILE: `sources/base-system/lvm2/man/vgimportclone.8_pregen`
- **Purpose:** Full man page for clone import/rehoming.
- **Important symbols/config:** `--basevgname`, `--import` (include exported VGs), `--importdevices` (update devices file).
- **Dependencies/integration:** Touches devices-file and identity layers (VG/PV UUID); shared LVM options/config.
- **Risks:** Misuse can mutate production-visible clone identities unexpectedly.
- **Study notes:** `--import` gate for exported clone handling is easy to miss.

### FILE: `sources/base-system/lvm2/man/vgimportdevices.8_des`
- **Purpose:** Description of adding VG’s PV devices to `system.devices` and embedding device IDs in VG metadata.
- **Important symbols/config:** Can create devices file if absent; applies regex filter specially when searching VGs; `-a` for all VGs.
- **Dependencies/integration:** Bridges `lvmdevices` management and VG metadata consistency.
- **Risks:** Importing incomplete/wrong VG set can constrain later device visibility.
- **Study notes:** Important nuance: regex filter usually ignored with devices file, but not for this command’s discovery phase.

### FILE: `sources/base-system/lvm2/man/vgimportdevices.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Build append slot.
- **Risks:** None.
- **Study notes:** No examples/notes.

### FILE: `sources/base-system/lvm2/man/vgimportdevices.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = devices_file`.
- **Dependencies/integration:** Distinguishes from generic VG ops.
- **Risks:** None.
- **Study notes:** Category reflects configuration-management focus.

### FILE: `sources/base-system/lvm2/man/vgimportdevices.8_pregen`
- **Purpose:** Full man page for importing VG devices into devices file.
- **Important symbols/config:** Modes: per-VG, `--all`, `--rootvg`; `--auto` one-time first-boot behavior gated by files in `#DEFAULT_SYS_DIR#/devices/`; optional `--foreign`.
- **Dependencies/integration:** Depends on `lvmdevices`, system.devices lifecycle, root VG bootstrapping flows.
- **Risks:** `--rootvg --auto` logic can be silently no-op depending on file presence; visibility/filter interactions can confuse troubleshooting.
- **Study notes:** One of the few commands explicitly encoding first-boot automation semantics.

### FILE: `sources/base-system/lvm2/man/vgmerge.8_des`
- **Purpose:** Description of merging source VG into destination VG.
- **Important symbols/config:** Source must be inactive; PE size compatibility and LV/PV count limits must fit destination.
- **Dependencies/integration:** Structural VG consolidation command.
- **Risks:** Incompatibility constraints can block merge; metadata planning needed beforehand.
- **Study notes:** Concise prerequisite summary for merge feasibility checks.

### FILE: `sources/base-system/lvm2/man/vgmerge.8_end`
- **Purpose:** Example block.
- **Important symbols/config:** Example `vgmerge -v databases vg00`.
- **Dependencies/integration:** Demonstrates verbose merge call with inactive source.
- **Risks:** Example omits prerequisite validation steps.
- **Study notes:** Confirms source VG is second positional argument.

### FILE: `sources/base-system/lvm2/man/vgmerge.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Doc grouping.
- **Risks:** None.
- **Study notes:** Expected placement.

### FILE: `sources/base-system/lvm2/man/vgmerge.8_pregen`
- **Purpose:** Full man page for VG merge operations.
- **Important symbols/config:** `--list` (post-merge display), `--poolmetadataspare`, `--autobackup`.
- **Dependencies/integration:** Consumes standard LVM config/locking stack; affects thin-pool spare metadata policy on resulting VG.
- **Risks:** Merge is high-impact metadata rewrite; locking/visibility restrictions can produce partial operational visibility during maintenance windows.
- **Study notes:** `--list` outputs merged VG akin `vgdisplay -v`, useful for immediate validation.

### FILE: `sources/base-system/lvm2/man/vgmknodes.8_des`
- **Purpose:** Description of repairing LVM device nodes under `/dev`.
- **Important symbols/config:** Not usually needed unless system integration (e.g., udev) is broken.
- **Dependencies/integration:** Works with active LV state and node inventory.
- **Risks:** Manual node reconstruction can diverge from udev-managed expectations.
- **Study notes:** Points readers to udev guidance in notes section.

### FILE: `sources/base-system/lvm2/man/vgmknodes.8_end`
- **Purpose:** Operational note for udev environments.
- **Important symbols/config:** Recommends `--refresh` to regenerate udev events and apply rules/permissions.
- **Dependencies/integration:** Strongly tied to udev DB consistency and symlink/permission correctness.
- **Risks:** Running without `--refresh` may leave stale udev records and wrong permissions.
- **Study notes:** Critical troubleshooting detail; explains downstream component failures due to udev DB mismatch.

### FILE: `sources/base-system/lvm2/man/vgmknodes.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Grouped with VG utilities despite node-management focus.
- **Risks:** Category may hide it from users searching “udev/devnodes”.
- **Study notes:** Still command-family consistent.

### FILE: `sources/base-system/lvm2/man/vgmknodes.8_pregen`
- **Purpose:** Full man page for creating/removing necessary LVM `/dev` nodes.
- **Important symbols/config:** `--refresh`, `--ignorelockingfailure`, optional targeting by `VG|LV|Tag`.
- **Dependencies/integration:** Integrates with udev event/rule application and standard LVM locking/config/report options.
- **Risks:** `--nolocking` and partial targeting can produce inconsistent node state if done during concurrent operations.
- **Study notes:** Distinguishes pure node fix-up from metadata-changing commands.

### FILE: `sources/base-system/lvm2/man/vgreduce.8_des`
- **Purpose:** Minimal description of removing unused PVs from a VG.
- **Important symbols/config:** “unused PVs” is the key safety condition.
- **Dependencies/integration:** Capacity contraction counterpart to `vgextend`.
- **Risks:** Removing wrong PVs can strand data unless truly unused/migrated.
- **Study notes:** Full semantics are in pregen file (removemissing/force behavior).

### FILE: `sources/base-system/lvm2/man/vgreduce.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Build append slot.
- **Risks:** None.
- **Study notes:** No examples provided.

### FILE: `sources/base-system/lvm2/man/vgreduce.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Documentation grouping.
- **Risks:** None.
- **Study notes:** Standard.

### FILE: `sources/base-system/lvm2/man/vgreduce.8_pregen`
- **Purpose:** Full man page for reducing VG PV membership.
- **Important symbols/config:** Modes: explicit PV removal, `--all` empty PV removal, `--removemissing` (+ optional `--mirrorsonly`), plus `--force`/`--autobackup`.
- **Dependencies/integration:** Works with VG consistency after disk loss; references salvage path via partial activation.
- **Risks:** `--removemissing --force` can delete partial LVs and dependent snapshots irreversibly.
- **Study notes:** Strongly recovery-oriented semantics; not just routine shrink.

### FILE: `sources/base-system/lvm2/man/vgremove.8_des`
- **Purpose:** Description of deleting one or more VGs.
- **Important symbols/config:** LV removal confirmation behavior; `-ff` to skip confirmation; suggests `vgreduce --removemissing` when PVs are lost.
- **Dependencies/integration:** Terminal lifecycle operation for VGs.
- **Risks:** Highly destructive, especially with repeated force.
- **Study notes:** Includes practical precondition for inconsistent/lost-PV scenarios.

### FILE: `sources/base-system/lvm2/man/vgremove.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Build append slot.
- **Risks:** None.
- **Study notes:** No additional notes/examples.

### FILE: `sources/base-system/lvm2/man/vgremove.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Grouping.
- **Risks:** None.
- **Study notes:** Expected.

### FILE: `sources/base-system/lvm2/man/vgremove.8_pregen`
- **Purpose:** Full man page for VG deletion.
- **Important symbols/config:** Supports selectors (`VG|Tag|--select`), `--force`, `--noudevsync`, `--reportformat`.
- **Dependencies/integration:** Interacts with udev synchronization and locking; common LVM config/device scoping applies.
- **Risks:** `--noudevsync` can race with background udev; force options can bypass safety prompts.
- **Study notes:** Useful for automation, but synchronization behavior must be understood.

### FILE: `sources/base-system/lvm2/man/vgrename.8_des`
- **Purpose:** Description of VG rename operation and duplicate-name remediation.
- **Important symbols/config:** Allows using VG UUID as source identifier when names collide.
- **Dependencies/integration:** Important when moving disks between systems or changing filters.
- **Risks:** Duplicate VG names can break boot or block LVM commands; renaming wrong VG in collision cases.
- **Study notes:** Highlights a real boot-risk scenario for root VG name collisions.

### FILE: `sources/base-system/lvm2/man/vgrename.8_end`
- **Purpose:** Example usage section.
- **Important symbols/config:** Shows rename by name and rename by UUID.
- **Dependencies/integration:** Practical operator guidance for collision handling.
- **Risks:** UUID typo can target wrong object if not validated.
- **Study notes:** Confirms UUID accepted as positional `String`.

### FILE: `sources/base-system/lvm2/man/vgrename.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** Doc taxonomy.
- **Risks:** None.
- **Study notes:** Standard.

### FILE: `sources/base-system/lvm2/man/vgrename.8_pregen`
- **Purpose:** Full man page for renaming VGs.
- **Important symbols/config:** Two forms: `VG VG_new` and `UUID VG_new`; command options include `--autobackup`, `--force`, `--reportformat`.
- **Dependencies/integration:** Uses normal LVM visibility/config stack and environment variable substitution support.
- **Risks:** Renaming in multi-host/filtered environments can create temporary ambiguity if not coordinated.
- **Study notes:** Designed for both routine renames and conflict resolution.

### FILE: `sources/base-system/lvm2/man/vgs.8_des`
- **Purpose:** Concise description of `vgs` as formatted VG reporting tool.
- **Important symbols/config:** Emphasizes output/reporting role.
- **Dependencies/integration:** Primary replacement for legacy `vgdisplay`.
- **Risks:** None in description itself.
- **Study notes:** Full behavior lives in pregen + notes files.

### FILE: `sources/base-system/lvm2/man/vgs.8_end`
- **Purpose:** Notes section documenting `vg_attr` bit meanings.
- **Important symbols/config:** Bit semantics for permissions, resize, exported, partial, allocation policy, clustered/shared, persistent reservation state.
- **Dependencies/integration:** Essential for parsing/interpreting `vgs` default attribute column.
- **Risks:** Misreading attribute bits can lead to bad operational decisions (e.g., ignoring partial/exported state).
- **Study notes:** High-value cheat sheet for incident/debug work.

### FILE: `sources/base-system/lvm2/man/vgs.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = reporting`.
- **Dependencies/integration:** Aligns with report-family commands.
- **Risks:** None.
- **Study notes:** Correctly separated from mutating VG commands.

### FILE: `sources/base-system/lvm2/man/vgs.8_pregen`
- **Purpose:** Full man page for configurable VG reporting.
- **Important symbols/config:** Rich reporting flags: `-o`, `-S`, `-O`, `--units`, `--separator`, `--rows`, `--nameprefixes`, `--reportformat`, `--foreign`, `--shared`.
- **Dependencies/integration:** Depends on LVM report engine (`lvmreport(7)`), filtering, locking and visibility layers.
- **Risks:** Script fragility if relying on human-friendly defaults instead of fixed machine format (`json_std`, fixed units, no headings).
- **Study notes:** Canonical interface for automation/monitoring compared to `vgdisplay`.

### FILE: `sources/base-system/lvm2/man/vgscan.8_des`
- **Purpose:** Short description of scanning all supported LVM block devices for VGs.
- **Important symbols/config:** Discovery operation.
- **Dependencies/integration:** Foundational for VG visibility refresh.
- **Risks:** Broad scan can surface unexpected foreign/shared VGs depending config.
- **Study notes:** Full operational knobs in pregen.

### FILE: `sources/base-system/lvm2/man/vgscan.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Build append slot.
- **Risks:** None.
- **Study notes:** No extra guidance.

### FILE: `sources/base-system/lvm2/man/vgscan.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = scanning`.
- **Dependencies/integration:** Distinct from reporting/vg mutation groups.
- **Risks:** None.
- **Study notes:** Appropriate taxonomy for discovery command.

### FILE: `sources/base-system/lvm2/man/vgscan.8_pregen`
- **Purpose:** Full man page for VG discovery scans.
- **Important symbols/config:** `--mknodes`, `--refresh`, `--notifydbus`, `--ignorelockingfailure`, `--reportformat`.
- **Dependencies/integration:** Bridges scanning with node refresh/udev workflows and optional D-Bus notification support.
- **Risks:** `--notifydbus` fails if build/config lacks support; `--nolocking`/`--nohints` affect scan behavior and safety.
- **Study notes:** `vgscan` can be used as maintenance orchestrator (scan + nodes + refresh), not just discovery.

### FILE: `sources/base-system/lvm2/man/vgsplit.8_des`
- **Purpose:** Description of splitting PVs/LV-backed PV sets from one VG to another/new VG.
- **Important symbols/config:** Destination auto-creation; cannot split a single LV across VGs; only whole PV moves.
- **Dependencies/integration:** Uses `vgcreate`-like properties when creating destination; contrasts with `pvmove` for partial PV moves.
- **Risks:** Attempting split with cross-PV LV layouts fails; topology planning required.
- **Study notes:** Important conceptual boundary: `vgsplit` is PV-granular, not extent-granular.

### FILE: `sources/base-system/lvm2/man/vgsplit.8_end`
- **Purpose:** End-fragment placeholder.
- **Important symbols/config:** None.
- **Dependencies/integration:** Build append slot.
- **Risks:** None.
- **Study notes:** No examples given here.

### FILE: `sources/base-system/lvm2/man/vgsplit.8_meta`
- **Purpose:** Metadata classification.
- **Important symbols/config:** `category = vg`.
- **Dependencies/integration:** VG operation grouping.
- **Risks:** None.
- **Study notes:** Standard.

### FILE: `sources/base-system/lvm2/man/vgsplit.8_pregen`
- **Purpose:** Full man page for splitting/migrating PVs between VGs.
- **Important symbols/config:** Two modes (`VG VG PV...` or `--name LV VG VG`); destination-creation controls include `--alloc`, `--maxlogicalvolumes`, `--maxphysicalvolumes`, `--vgmetadatacopies`, `--poolmetadataspare`, `--metadatatype`.
- **Dependencies/integration:** Strongly tied to VG metadata limits/policies and allocation behavior; common LVM globals apply.
- **Risks:** Mis-specified PV/LV scope can strand workloads; metadata copy/policy defaults on new VG may differ from source intent.
- **Study notes:** Functionally combines “extract subset” + optional “create tuned target VG” in one command.

