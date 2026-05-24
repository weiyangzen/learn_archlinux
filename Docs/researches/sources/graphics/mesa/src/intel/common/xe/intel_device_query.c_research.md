# Research: sources/graphics/mesa/src/intel/common/xe/intel_device_query.c

Source group: `group-021469-2daf1e363820`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_device_query.c`
- **Purpose:** Provides a generic helper (`xe_device_query_alloc_fetch`) to run XE device queries that return variable-sized payloads.
- **Important symbols/config:**
  - `xe_device_query_alloc_fetch(int fd, uint32_t query_id, uint32_t *len)`
  - Two-phase `DRM_IOCTL_XE_DEVICE_QUERY` flow: first call to discover `query.size`, second call to fetch data into allocated buffer.
- **Dependencies:**
  - `drm-uapi/xe_drm.h` for `drm_xe_device_query` and query IDs.
  - `common/intel_gem.h` for `intel_ioctl`.
  - libc allocation (`calloc`, `free`).
- **Integration role:** Central utility reused by XE subsystems (e.g., engine enumeration) to avoid duplicating query-size/probe logic.
- **Risks:**
  - No explicit upper bound on `query.size` before allocation (kernel is trusted, but malformed/buggy responses could request large memory).
  - Caller owns returned buffer; leaks possible if not freed.
- **Study notes:** This is the canonical pattern for variable-length XE query payloads in Mesa’s XE path.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_device_query.h`
- **Purpose:** Public declaration for XE query allocation/fetch helper.
- **Important symbols/config:** `void *xe_device_query_alloc_fetch(int fd, uint32_t query_id, uint32_t *len);`
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Lightweight API boundary for cross-file reuse.
- **Risks:** Untyped `void *` return requires callers to cast correctly to expected query struct.
- **Study notes:** Header is intentionally minimal; type safety is pushed to call sites.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_engine.c`
- **Purpose:** XE engine-class translation, engine discovery, and GuC capability check for semaphore functionality.
- **Important symbols/config:**
  - `xe_engine_class_to_intel(uint16_t xe)` (static map XE → Mesa enum).
  - `intel_engine_class_to_xe(enum intel_engine_class intel)` (Mesa enum → XE class constant).
  - `xe_engine_get_info(int fd)` fetches `DRM_XE_DEVICE_QUERY_ENGINES`, converts to `intel_query_engine_info`.
  - `xe_engines_is_guc_semaphore_functional(...)` checks `DRM_XE_DEVICE_QUERY_UC_FW_VERSION` for GuC submission version.
  - GuC minimum version encoded as `1.1.3` (`min_ver = 0x00010103` layout by shift logic).
- **Dependencies:**
  - XE query helper (`common/xe/intel_device_query.h`).
  - XE uAPI (`drm-uapi/xe_drm.h`).
  - Generic ioctl wrapper (`common/intel_gem.h`).
- **Integration role:** Bridges XE kernel engine metadata into Mesa-common engine abstractions and gates features on firmware capability.
- **Risks:**
  - `intel_engine_class_to_xe` returns `uint16_t` but uses `return -1` for invalid class (wraps to `65535`), relying on later ioctl failure rather than explicit invalid handling.
  - GuC version inference intentionally disabled for non-mainline branches (`branch_ver != 0` -> treated unsupported), conservative but may under-enable on vendor branches.
  - `info` parameter in `xe_engines_is_guc_semaphore_functional` is unused here.
- **Study notes:** Good example of policy decision in userspace: capability derived from firmware semantic version, not only ioctl availability.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_engine.h`
- **Purpose:** Public XE-engine API surface for discovery, class mapping, and GuC semaphore capability check.
- **Important symbols/config:**
  - `xe_engine_get_info`
  - `intel_engine_class_to_xe`
  - `xe_engines_is_guc_semaphore_functional`
- **Dependencies:**
  - `common/intel_engine.h` for shared engine enums/structs.
  - C/C++ compatibility guards.
- **Integration role:** Enables other Mesa Intel XE components to remain backend-agnostic while using shared engine abstractions.
- **Risks:** API exposes mapping function that can encode invalid class as wrapped `uint16_t` sentinel.
- **Study notes:** Header establishes XE-specific backend hooks on top of common engine model.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_gem.c`
- **Purpose:** XE GEM utility functions for timestamp correlation, render capability probing, extension-chain assembly, and protected queue support probing.
- **Important symbols/config:**
  - `xe_gem_read_render_timestamp` delegates to correlation query on render engine instance 0.
  - `xe_gem_can_render_on_fd` probes `DRM_XE_DEVICE_QUERY_ENGINES` ioctl success.
  - `xe_gem_read_correlate_cpu_gpu_timestamp` uses `DRM_XE_DEVICE_QUERY_ENGINE_CYCLES`.
  - Clock-id allowlist (`CLOCK_MONOTONIC`, optional RAW/BOOTTIME/TAI, `CLOCK_REALTIME`) rejects others.
  - `intel_xe_gem_add_ext` prepends `drm_xe_user_extension` node to extension chain (`next_extension` linked list).
  - `xe_gem_supports_protected_exec_queue` probes `DRM_XE_DEVICE_QUERY_PXP_STATUS`; comment notes EBUSY window during init.
- **Dependencies:**
  - XE uAPI structs/ids.
  - Engine-class mapping (`common/xe/intel_engine.h`).
  - Generic ioctl wrapper and time helpers.
- **Integration role:** Provides low-level execution/timing/capability primitives used by higher scheduling and diagnostics paths.
- **Risks:**
  - No explicit guard if engine class maps to invalid XE class (possible ioctl failure path only).
  - `xe_gem_can_render_on_fd` only checks query ioctl success, not actual presence of render-class engine.
  - `gt_id` hardcoded to 0 in cycle query; multi-GT selection is not exposed here.
- **Study notes:** Timestamp correlation API is stricter than many wrappers due to explicit clock-id validation.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_gem.h`
- **Purpose:** Declarations and small inline helpers for XE GEM operations, including robust exec ioctl retry behavior.
- **Important symbols/config:**
  - Declarations for timestamp/correlation/probing functions.
  - `intel_xe_gem_add_ext` declaration.
  - `static inline xe_gem_exec_ioctl(...)`:
    - Skips ioctl when `info->no_hw` is set.
    - Retries `DRM_IOCTL_XE_EXEC` on `ENOMEM` up to `INTEL_EXEC_IOCTL_MAX_RETRIES`.
    - Warns once at `INTEL_EXEC_IOCTL_RETRY_WARN`.
    - Backoff via `intel_exec_ioctl_sleep_us(retries)` and `os_time_sleep`.
- **Dependencies:**
  - `common/intel_gem.h` (ioctl wrappers/retry constants/helper).
  - `common/intel_engine.h`, XE uAPI, `util/os_time.h`.
- **Integration role:** Shared include point for callers that submit execs and need consistent retry semantics.
- **Risks:**
  - Retry loop handles only `ENOMEM`; other transient errors are not retried.
  - Inline function depends on external constants/helpers; behavior tied to common GEM policy.
- **Study notes:** Retry policy is deliberately conservative and centralized to avoid ad-hoc exec error handling.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_queue.c`
- **Purpose:** Creates a syncobj that signals when an XE exec queue becomes idle.
- **Important symbols/config:**
  - `xe_queue_get_syncobj_for_idle(int fd, uint32_t exec_queue_id, uint32_t *syncobj)`
  - Uses `DRM_IOCTL_SYNCOBJ_CREATE`, then `DRM_IOCTL_XE_EXEC` with:
    - `num_syncs = 1`, sync type `DRM_XE_SYNC_TYPE_SYNCOBJ`, flag `DRM_XE_SYNC_FLAG_SIGNAL`
    - `num_batch_buffer = 0` special path to signal completion of prior queue work.
  - On error, destroys created syncobj via `DRM_IOCTL_SYNCOBJ_DESTROY`.
- **Dependencies:**
  - `drm-uapi/xe_drm.h` and syncobj ioctls.
  - `common/intel_gem.h` for `intel_ioctl`.
- **Integration role:** Queue lifecycle/control helper for waiting or teardown flows that need “queue drained” synchronization.
- **Risks:**
  - Caller must destroy returned syncobj; ownership is external.
  - Races with queue ban/destruction are expected; function returns negative errno instead of asserting.
- **Study notes:** Clever use of empty exec submission (`num_batch_buffer == 0`) as an ordering fence/signal primitive.

### FILE: `sources/graphics/mesa/src/intel/common/xe/intel_queue.h`
- **Purpose:** Public declaration for queue-idle syncobj helper.
- **Important symbols/config:** `int xe_queue_get_syncobj_for_idle(int fd, uint32_t exec_queue_id, uint32_t *syncobj);`
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Exposes queue-idle synchronization utility to other XE components.
- **Risks:** API contract relies on caller cleanup discipline (destroy syncobj later).
- **Study notes:** Minimal header, single focused API.

