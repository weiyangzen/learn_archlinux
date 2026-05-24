# Research: sources/base-system/lvm2/udev/12-dm-permissions.rules

Source group: `group-003880-0b2f00036d39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/udev/.gitignore`
- **Purpose**: Ignores generated udev rule outputs so only `.in` templates and source files are tracked.
- **Important symbols/config**: Lists concrete generated files: `10-dm.rules`, `11-dm-lvm.rules`, `13-dm-disk.rules`, `69-dm-lvm.rules`, `69-dm-lvm-metad.rules`, `95-dm-notify.rules`.
- **Dependencies**: Tied to `Makefile.in` generation targets and install flow.
- **Integration role**: Keeps build artifacts out of VCS; reinforces template-driven rule generation.
- **Risks**: If rule outputs are manually edited, changes are lost/regenerated and not tracked.
- **Study notes**: Compare ignore list against `DM_RULES`/`LVM_RULES` in `Makefile.in`; `69-dm-lvm-metad.rules` appears ignored but not in current build targets.

### `sources/base-system/lvm2/udev/10-dm.rules.in`
- **Purpose**: Core device-mapper udev pipeline; initializes DM metadata, flags, activation state handling, and base symlink creation (`/dev/(DM_DIR)/<DM_NAME>`).
- **Important symbols/config**: `DM_UDEV_RULES_VSN=3`, `DM_UDEV_*` disable flags, `DM_COOKIE` decoding, `.DM_SUSPENDED`, `DM_ACTIVATION`, `DM_UDEV_PRIMARY_SOURCE_FLAG`, `OPTIONS+="db_persist"`, `OPTIONS:="nowatch"`.
- **Dependencies**: `dmsetup` (`udevflags`, `info`), kernel sysfs `dm/*`, placeholder substitutions `(DM_EXEC_RULE)`, `(DM_EXEC)`, `(DM_DIR)` from build.
- **Integration role**: Foundational rule that exports state consumed by later rules (`11-*`, `13-*`, `69-*`, `95-*`); defines compatibility contract for downstream logic.
- **Risks**: Complex event classification (`add/change`, coldplug/spurious) is sensitive; incorrect flag propagation can suppress scanning or cause duplicate processing. Legacy kernel fallback path depends on `dmsetup` output format.
- **Study notes**: Trace labels `dm_no_cookie -> dm_flags_done -> dm_no_coldplug` and the disable branch `dm_disable`; this file establishes most DM rule “API” semantics.

### `sources/base-system/lvm2/udev/11-dm-lvm.rules.in`
- **Purpose**: LVM-specific DM rule extension; derives VG/LV names and creates `/dev/<VG>/<LV>` symlinks for top-level LVs.
- **Important symbols/config**: `DM_UUID` prefix gate `LVM-*`, `dmsetup splitname`, `DM_SUBSYSTEM_UDEV_FLAG0` (`NOSCAN`) handling via `.DM_NOSCAN`, symlink filter rules for `pvmove*`, `*_vorigin`, and layered LVs.
- **Dependencies**: Requires prior execution of `10-dm.rules` (`DM_UDEV_RULES_VSN`, `DM_NAME`, disable flags), uses `(DM_EXEC)`.
- **Integration role**: Adds LVM naming layer while respecting global DM suppression controls.
- **Risks**: “Private device suffix” handling is marked FIXME/commented out, so edge naming/suffix cases may rely on behavior elsewhere. Aggressive filtering can hide expected symlinks for special LV types.
- **Study notes**: Focus on how `NOSCAN` sets `DM_UDEV_DISABLE_OTHER_RULES_FLAG` without persisting override logic here (delegated to `10-dm.rules` state model).

### `sources/base-system/lvm2/udev/12-dm-permissions.rules`
- **Purpose**: User-editable template for ownership/mode policies on DM/LVM/crypt/multipath devices.
- **Important symbols/config**: Demonstration match keys (`DM_NAME`, `DM_UUID`, `DM_VG_NAME`, `DM_LV_NAME`, etc.), commented `OWNER/GROUP/MODE` examples.
- **Dependencies**: Assumes environment variables populated by prior DM/LVM rules (`10`/`11`).
- **Integration role**: Optional policy extension typically copied into `/etc/udev/rules.d`; not active by default as-shipped.
- **Risks**: If copied with broad patterns, can over-apply permissions. Stale examples (`CRYPT-LUKS1-*`) may not reflect newer format variants in other environments.
- **Study notes**: Treat as documentation/template rather than runtime logic in this tree.

### `sources/base-system/lvm2/udev/13-dm-disk.rules.in`
- **Purpose**: Creates `/dev/disk/*` links for DM devices, including by-id/by-uuid/by-label/by-part* entries, with suspended/NOSCAN safeguards.
- **Important symbols/config**: Gates on `DM_UDEV_RULES_VSN` and `DM_UDEV_DISABLE_DISK_RULES_FLAG`; uses `(BLKID_RULE)`; imports cached FS/partition IDs on special paths; `OPTIONS+="watch"` and low-priority link tuning.
- **Dependencies**: Upstream state from `10-dm.rules` (`.DM_SUSPENDED`, `DM_UDEV_PRIMARY_SOURCE_FLAG`, `DM_UDEV_LOW_PRIORITY_FLAG`), blkid builtin/program substitution.
- **Integration role**: Bridges DM identity to standard `/dev/disk` ecosystem expected by userspace/systemd tooling.
- **Risks**: Watch-based updates intentionally generate spurious events; correctness depends on import-vs-probe branching when suspended/NOSCAN to avoid stale metadata exposure.
- **Study notes**: Key control points are `dm_import`, `dm_link`, `dm_watch`; understand when probing is skipped and DB values are reused.

### `sources/base-system/lvm2/udev/69-dm-lvm.rules.in`
- **Purpose**: Late-stage LVM autoactivation hook: detects PV arrivals and triggers `pvscan`/`vgchange -aay` via systemd when a VG becomes complete.
- **Important symbols/config**: `ID_FS_TYPE=="LVM2_member"` gating, `LVM_PVSCAN_ON_LVS`, `DM_UDEV_DISABLE_OTHER_RULES_FLAG`, kernel pattern branches for `dm-*`, `md*`, `loop*`, activation markers `LVM_MD_PV_ACTIVATED`/`LVM_LOOP_PV_ACTIVATED`.
- **Dependencies**: Requires blkid output before this rule, lvm binary via `(LVM_EXEC)`, systemd-run via `(SYSTEMDRUN)`, and DM flags from earlier rules.
- **Integration role**: Connects udev device discovery to event-driven LVM activation workflow; avoids long blocking work in udev by offloading activation unit.
- **Risks**: Autoactivation behavior is highly stateful; incorrect gating can cause missed VG activation or unintended guest-PV scanning. Relies on persistent udev DB flags for MD/loop readiness.
- **Study notes**: Follow per-device-type readiness logic and the `pvscan --checkcomplete` contract (`LVM_VG_NAME_COMPLETE` output drives activation run).

### `sources/base-system/lvm2/udev/95-dm-notify.rules.in`
- **Purpose**: Completes DM udev cookie handshake by notifying waiting processes once rule processing reaches this stage.
- **Important symbols/config**: `ENV{DM_COOKIE}=="?*"`, `RUN+="(DM_EXEC)/dmsetup udevcomplete $env{DM_COOKIE}"`.
- **Dependencies**: `dmsetup`, cookie set by libdevmapper-initiated actions.
- **Integration role**: Synchronization endpoint for callers waiting on udev completion after DM operations.
- **Risks**: If this rule is missing/misordered, callers relying on cookie completion may stall or observe race conditions.
- **Study notes**: Minimal logic but operationally critical for reliable DM userspace orchestration.

### `sources/base-system/lvm2/udev/Makefile.in`
- **Purpose**: Generates concrete `.rules` from `.rules.in` templates and installs DM/LVM udev rules with environment-specific substitutions.
- **Important symbols/config**: `DM_RULES`, `LVM_RULES`, `DM_DIR` extraction from `dm-ioctl.h`, `UDEV_RULE_EXEC_DETECTION`, `UDEV_HAS_BUILTIN_BLKID`, placeholder substitutions for `(DM_EXEC*)`, `(LVM_EXEC*)`, `(BLKID_RULE)`, `(SYSTEMDRUN)`.
- **Dependencies**: `awk`, `sed`, install macros from `make.tmpl`, configure-time vars (`@...@`), availability of `dmsetup`, `lvm`, `blkid`.
- **Integration role**: Build-time glue that parameterizes runtime udev behavior across distro/layout differences (`/sbin` vs `/usr/sbin`, builtin blkid vs external).
- **Risks**: Incorrect configure substitutions can break rule execution paths silently. Divergence between ignore list and target lists suggests possible legacy artifact (`69-dm-lvm-metad.rules`).
- **Study notes**: Read alongside generated outputs to confirm expansion of placeholder tokens and final installed rule set order.

