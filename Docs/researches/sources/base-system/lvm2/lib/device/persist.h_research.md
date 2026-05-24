# Research: sources/base-system/lvm2/lib/device/persist.h

Source group: `group-003805-e3891afbd520`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/device/persist.c`

**Purpose**  
Implements LVM persistent reservation (PR) orchestration for VG/PV devices: key discovery/generation, registration/reservation state checks, lifecycle actions (`start/stop/remove/clear/read`), and sanlock generation-aware key handling.

**Important symbols and configuration**
- `setpersist_arg_flags()` parses `setpersist` options into bitflags (`SETPR_*`) with conflict validation.
- `dev_allow_pr()` gates PR support to SCSI, multipath, and (if compiled) NVMe.
- SCSI PR I/O path: `dev_read_reservation_scsi()`, `dev_find_key_scsi()` via `SG_IO` (`PRIN` READ RESERVATION / READ KEYS).
- Backend abstraction: `dev_read_reservation()` and `dev_find_key()` dispatch to NVMe or SCSI implementations.
- Key persistence helpers: `persist_key_file_remove_*`, `read_key_file()`, `write_key_file()` store local optimization state in `/var/lib/lvm/persist_key_<vg>_<vgid>`.
- Key computation: `get_our_key()` and `get_our_key_sanlock_start()` derive PR key from `local_pr_key`, `local_host_id`, and sanlock generation encoding.
- High-level control: `persist_start`, `persist_stop`, `persist_check`, `persist_start_extend`, `persist_vgcreate_begin/update`, `persist_upgrade_ex`, `persist_key_update`.

**Dependencies**
- LVM internals: `cmd_context`, `volume_group`, `pv_list`, device helpers, config tree access, memory pools, locking (`lvmlockd`), command execution (`exec_cmd`).
- External runtime: `/var/lib/lvm` filesystem for key files; external `lvmpersist` binary (`LVMPERSIST_PATH`).
- Kernel/device APIs: `open/ioctl/SG_IO` for SCSI PR inspection; endian conversion helpers.
- Compile-time backend split: NVMe functions declared externally and called here.

**Integration role**
- Acts as the PR policy/coordination layer inside LVM command flows (`vgcreate`, `vgextend`, `vgremove`, `vgchange` scenarios).
- Converts VG intent into concrete `lvmpersist` invocations and validates resulting device state.
- Bridges lock manager semantics (sanlock generation) with PR key format to mitigate stale-key races across host restarts.

**Risks and edge cases**
- Partial state handling is complex: registration may exist on subset of PVs; code detects but recovery depends on follow-up operations.
- Key file can become stale/inaccurate; treated as optimization, with fallback to device scans and opportunistic rewrite.
- Shared VG behavior is stricter and multi-host sensitive; wrong PR type/count can block extend/remove flows.
- External command dependency (`lvmpersist`) is a hard operational point of failure.
- SCSI/NVMe/multipath heterogeneity introduces backend-specific failure modes and duplicate-key dedup logic.
- Some cleanup paths are best-effort (`_run_stop(..., cleanup=1)`), so interrupted operations can leave residual PR artifacts.

**Study notes**
- Start with `persist_start()` and `_is_started()` to understand success criteria.
- Then trace sanlock-specific flow: `get_our_key_sanlock_start()` + `persist_key_update()`.
- Review shared-VG extend path `_persist_extend_shared()` for multi-host invariants.
- Compare `persist_check()` summary counters with failure conditions; it encodes operational diagnostics logic.

## `sources/base-system/lvm2/lib/device/persist.h`

**Purpose**  
Public interface and constants for PR support in LVM device layer.

**Important symbols/configuration**
- PR type/string constants: `PR_TYPE_*` and `PR_STR_*` (WE, EA, WERO, EARO, WEAR, EAAR).
- `SETPR_*` flags + `MAX_SETPR_ARGS` define CLI/config option space for persistence behavior.
- Exposed lifecycle APIs: `persist_start/stop/remove/clear/read/check`, VG create/extend/upgrade helpers.
- Exposed query/state APIs: `persist_is_started*`, `persist_is_started_by_other_hosts`, `vg_is_registered`.
- Exposed backend hooks: `dev_read_reservation_nvme`, `dev_find_key_nvme`, generic `dev_find_key`.
- Exposed key-file management helpers and argument parser (`setpersist_arg_flags`, `dev_allow_pr`).

**Dependencies**
- Relies on LVM core types (`cmd_context`, `volume_group`, `device`, `dm_list`) from included LVM headers in users of this interface.
- Pairs with `persist.c` implementation plus NVMe-specific implementations elsewhere.

**Integration role**
- Serves as contract between command/metadata layers and PR implementation.
- Encapsulates backend differences while exposing a unified API for VG-level operations.

**Risks/study notes**
- Many functions return `int` success/failure; callers must preserve and propagate partial/error semantics correctly.
- Flag combinations are constrained by parser logic in `persist.c`; header alone does not enforce valid combinations.
- For onboarding, map each prototype to its call sites in VG lifecycle commands to see when PR transitions are invoked.

