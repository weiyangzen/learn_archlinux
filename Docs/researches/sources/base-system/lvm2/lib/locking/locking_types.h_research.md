# Research: sources/base-system/lvm2/lib/locking/locking_types.h

Source group: `group-003814-4dee65988ea4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/lib/locking/.exported_symbols`
- **Purpose:** Defines exported locking ABI symbols for this library slice.
- **Important symbols:** `locking_init`, `locking_end`, `lock_resource`, `query_resource`, `reset_locking`.
- **Integration role:** Acts as linker/export contract between internal locking code and external consumers/plugins.
- **Risks:** Symbol list drift vs actual implementations can cause runtime/link failures; exported names imply compatibility obligations.
- **Study notes:** Verify where each symbol is implemented and whether aliases/wrappers map to newer names (`init_locking`/`fin_locking` etc.).

---

### FILE: `sources/base-system/lvm2/lib/locking/file_locking.c`
- **Purpose:** Implements local file-based VG/global locking backend (flock-style).
- **Important symbols/config:**
  - `init_file_locking()` initializes backend callbacks and lock directory.
  - `_file_lock_resource()` maps `VG_GLOBAL` to `P_*` files and VGs to `V_*` files.
  - `_fin_file_locking()`/`_reset_file_locking()` release held flocks.
  - Config key: `global_locking_dir_CFG`.
- **Dependencies:** `lvm-flock` helpers (`init_flock`, `lock_file`, `release_flocks`), config tree reads, SELinux context prep, directory creation.
- **Integration role:** Populates `struct locking_type` used by higher-level logic in `locking.c`.
- **Risks:** Path length handling and lock filename scheme correctness are critical; read-only FS check uses `access`+`EROFS` path and can disable locking.
- **Study notes:** Track `VG_GLOBAL` naming convention (`resource + 1`) and ensure lock directory permissions/SELinux context are valid during startup.

---

### FILE: `sources/base-system/lvm2/lib/locking/locking.c`
- **Purpose:** Core lock orchestration for command runtime: file-lock setup, policy gates, VG/global lock calls, and lock state accounting.
- **Important symbols/config:**
  - Lifecycle: `init_locking`, `fin_locking`, `reset_locking`.
  - Main API: `lock_vol`, `lockf_global*`, `lock_global*`, `activate_lvs`.
  - Flags/state: `_vg_lock_count`, `_vg_write_lock_held`, readonly/sysinit/ignorefail knobs, `global_wait_for_locks_CFG`.
  - Lock constants from `locking.h` (`LCK_READ/WRITE/UNLOCK`, nonblock/convert).
- **Dependencies:** file backend (`init_file_locking`), lvmlockd path (`lockd_global`), lvmcache lock bookkeeping, signal/memlock/fs sync helpers.
- **Integration role:** Policy bridge between CLI/config semantics (`--readonly`, `--sysinit`, `--ignorelockingfailure`, metadata_read_only) and concrete lock operations.
- **Risks:** Complex option matrix can create subtle behavior differences (especially activation exceptions); lock-count/signal unblock correctness depends on balanced calls.
- **Study notes:** Read this with command option parsing and `process_each` flow; understand when locks are “real” vs “granted logically” under readonly/failure modes.

---

### FILE: `sources/base-system/lvm2/lib/locking/locking.h`
- **Purpose:** Public lock API and lock-mode constants for the LVM command layer.
- **Important symbols/config:**
  - APIs: `init_locking`, `lock_vol`, `lock_global*`, `sync_local_dev_names`, `activate_lvs`.
  - Constants: `LCK_*`, `VG_GLOBAL`, `VG_ORPHANS`.
  - Macros: `unlock_vg`, `unlock_and_release_vg` enforce backup/release behavior.
- **Dependencies:** `cmd_context`, VG/LV metadata types, helper predicates like `is_real_vg`.
- **Integration role:** Common contract used throughout metadata/command paths for safe VG/global serialization.
- **Risks:** Macros hide side effects (backup, unlock, release); lock ordering requirement (alphabetical VG names) is documented but easy to violate.
- **Study notes:** Treat this as the lock API reference before reading call sites in command handlers.

---

### FILE: `sources/base-system/lvm2/lib/locking/locking_types.h`
- **Purpose:** Defines pluggable locking backend interface used by core locking code.
- **Important symbols/config:**
  - `struct locking_type` with function pointers `lock_resource`, `reset_locking`, `fin_locking`, and `flags`.
  - Backend capability flag: `LCK_FLOCK`.
  - Entry point: `init_file_locking`.
- **Dependencies:** lightweight (`stdint`, forward declarations).
- **Integration role:** Abstraction boundary allowing core logic to call generic lock operations without backend-specific details.
- **Risks:** `flags == 0` means “locking disabled”; misuse can silently bypass locking.
- **Study notes:** Small but central glue; confirm every backend populates required callbacks before use.

---

### FILE: `sources/base-system/lvm2/lib/locking/lvmlockd.c`
- **Purpose:** Full client-side integration with `lvmlockd` for distributed locking (global/VG/LV) across `dlm`, `sanlock`, and `idm`.
- **Important symbols/config (major clusters):**
  - Connection/use state: `_use_lvmlockd`, `_lvmlockd_connected`, socket/pid checks, `lvmlockd_init/connect/disconnect`.
  - Request plumbing: `_lockd_send_with_pvs`, `_lockd_result`, `_lockd_request`, result-flag decoding (`LD_RF_*`).
  - VG lifecycle: `lockd_init_vg`, `lockd_start_vg`, `lockd_stop_vg`, `lockd_free_vg_before/final`, rename flows.
  - Global/VG/LV locks: `lockd_global(_create)`, `lockd_vg`, `lockd_lv(_name/_resize)`, query and refresh paths.
  - Sanlock internals: manage hidden `lvmlock` LV (create/extend/refresh/remove), host_id/align_size validation, lease-space checks.
  - Lock argument/options parsing: `lockd_lockargs_get_*`, `lockd_lockopt_get_flags`, `lockd_setlockargs`.
  - LV create/remove integration: thin/vdo/cow/cache-specific lock routing and deferred free queue.
- **Dependencies:** daemon client stack, metadata/activation/device APIs, lvmcache, persist/PR key management, many LV-type helpers.
- **Integration role:** Distributed concurrency authority for shared VGs; coordinates with metadata reads/writes, activation, and command options/retries.
- **Risks:**
  - Very high state complexity and many conditional fallbacks (shared-lock skip paths, retries, adoption/repair modes).
  - Error handling is nuanced; some failures are tolerated for read paths, others must hard-fail for write paths.
  - Sanlock bootstrap/global-lock edge cases can produce duplicate or missing global-lock states if environment is partially visible.
  - Large surface area means regressions can hide in uncommon command+LV-type combinations.
- **Study notes:** Best studied by flows: `vgcreate`, `vgchange --lockstart/stop`, `lvchange -a`, `lvcreate`(thin/vdo/snapshot), `lvremove`, `lvresize`; map each to `lock_gl -> lock_vg -> lock_lv` sequence and fallback semantics.

---

### FILE: `sources/base-system/lvm2/lib/locking/lvmlockd.h`
- **Purpose:** Public header for lvmlockd integration APIs, flags, and compile-time stubs.
- **Important symbols/config:**
  - Flags: `LDLV_*`, `LD_RF_*`, `LDST_*`, `LOCKOPT_*`.
  - Data: `struct lockd_state` (`flags`, `generation`), `LOCKD_SANLOCK_LV_NAME`.
  - API surface for VG/LV/global lock operations and lifecycle helpers.
  - `#ifdef LVMLOCKD_SUPPORT` split: full prototypes vs inline no-op/error stubs.
- **Dependencies:** daemon client/log headers and shared type declarations.
- **Integration role:** Central contract for callers; allows builds without lvmlockd while preserving call sites.
- **Risks:** Behavioral divergence between supported and stub builds can mask issues; callers must handle stub return semantics carefully.
- **Study notes:** Use this as the map of expected lockd entry points and flag meaning before tracing implementation logic in `lvmlockd.c`.

