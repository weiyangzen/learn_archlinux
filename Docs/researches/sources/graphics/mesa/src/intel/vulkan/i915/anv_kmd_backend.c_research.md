# Research: sources/graphics/mesa/src/intel/vulkan/i915/anv_kmd_backend.c

Source group: `group-021569-c3d83dad8d42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_batch_chain.c`
- **Purpose:** Builds and submits i915 `execbuffer2` submissions for Vulkan queues (regular, async, empty, and companion-RCS paths), including BO lists, syncobj fences, and context/engine selection.
- **Important symbols/config:** `struct anv_execbuf`; `anv_execbuf_add_bo*`, `anv_execbuf_add_sync*`; `setup_execbuf_for_cmd_buffers`, `setup_async_execbuf`; `i915_queue_exec_locked`, `i915_queue_exec_async`; i915 flags (`I915_EXEC_NO_RELOC`, `I915_EXEC_HANDLE_LUT`, `I915_EXEC_FENCE_ARRAY`, timeline fence extension).
- **Dependencies:** i915 UAPI structs/ioctls, `anv_private.h` object model (`anv_bo`, `anv_cmd_buffer`, pools/heaps/lists), `vk_sync` DRM syncobj types, perf (`intel_perf_stream_set_metrics_id`), measurement/debug helpers.
- **Integration role:** Core submission bridge between ANV command buffers and kernel exec; aggregates per-cmdbuf BO deps plus global/state BOs; handles fence wiring; executes pre-pass for perf queries; chains command buffers; performs post-submit queue bookkeeping.
- **Risks:** Submission list inflation (adds all memory/image private BOs) can hurt CPU/kernel overhead; correctness depends on mutable `bo->exec_obj_index` bookkeeping and “batch BO must be last” swap logic; sync semantics depend on timeline value handling (`0` skipped for timeline signal/wait); lock-sensitive sections (TRTT/shader heap).
- **Study notes:** Trace two flows first: `i915_queue_exec_locked` (main path) and `setup_execbuf_for_cmd_buffers` (BO population strategy). Then compare with `setup_async_execbuf` to understand utrace and async signal-only follow-up submits.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_batch_chain.h`
- **Purpose:** Public i915 submission API declarations for ANV queue code.
- **Important symbols/config:** `i915_queue_exec_async`, `i915_queue_exec_locked`.
- **Dependencies:** Vulkan core types; `vk_sync_wait` / `vk_sync_signal`; forward declarations for queue/cmd/perf/utrace structs.
- **Integration role:** Contract layer consumed by i915 backend/queue orchestration.
- **Risks:** Minimal; ABI drift risk if signatures change without all callers updated.
- **Study notes:** Read alongside `anv_kmd_backend.c` function-pointer wiring to see runtime dispatch.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_device.c`
- **Purpose:** i915-specific device/physical-device setup: capability probing, memory type exposure, context/VM creation, queue priority setup, and reset-status health checks.
- **Important symbols/config:** `anv_i915_physical_device_get_parameters`, `anv_i915_physical_device_init_memory_types`, `anv_i915_device_setup_context`, `anv_i915_set_queue_parameters`, `anv_i915_device_check_status`; i915 params (`HAS_EXECBUF2`, `HAS_EXEC_SOFTPIN`, timeline fences, etc.).
- **Dependencies:** Intel GEM helpers (`intel_gem_get_param`, context create/destroy), i915 reset/vm ioctls, Vulkan error/reporting helpers, queue/global-priority structs.
- **Integration role:** Gates driver initialization on required kernel features; configures execution model (legacy single context vs VM-control + per-queue contexts) and reports device lost conditions.
- **Risks:** Hard fail on missing kernel features (expected but strict); priority mapping/permission behavior can surface `VK_ERROR_NOT_PERMITTED_KHR`; reset check coverage differs between VM-control and legacy modes.
- **Study notes:** Focus on feature probes to understand minimum kernel contract; then inspect memory-type branches (VRAM vs LLC vs non-LLC) because they affect app-visible memory behavior.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_device.h`
- **Purpose:** Declarations for i915 device/physical-device lifecycle and queue-parameter helpers.
- **Important symbols/config:** Prototypes for parameter probing, memory init, context setup, VM setup/destroy, status checks, and queue priority setup.
- **Dependencies:** `VkDeviceCreateInfo`, queue-priority extension struct, `vk_device`.
- **Integration role:** Header boundary between common ANV core and i915-specific implementation.
- **Risks:** Low; mostly interface consistency.
- **Study notes:** Use as map of i915 init/status entrypoints before diving into callsites.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_gem.c`
- **Purpose:** i915 GEM utility wrappers for tiling, wait, and imported-BO flag reconciliation.
- **Important symbols/config:** `anv_i915_gem_get_tiling`, `anv_i915_gem_set_tiling`, `anv_i915_gem_wait`, `anv_i915_gem_import_bo_alloc_flags_to_bo_flags`.
- **Dependencies:** i915 ioctl UAPI, `anv_bo` flags, backend callback `bo_alloc_flags_to_bo_flags`.
- **Integration role:** Encapsulates low-level GEM interactions and enforces consistency when the same external BO is imported with potentially conflicting allocation intents.
- **Risks:** Tiling ioctls are unavailable on some discrete platforms (explicit FIXME); import-flag conflict paths intentionally error (`VK_ERROR_INVALID_EXTERNAL_HANDLE`) and can be app-visible.
- **Study notes:** The flag merge logic is key for external-memory correctness; review bitwise rules and conflict checks carefully.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_gem.h`
- **Purpose:** Public prototypes for i915 GEM helper functions.
- **Important symbols/config:** Tiling get/set, wait, import-flag conversion API.
- **Dependencies:** Vulkan result/type defs; forward decls for `anv_device`, `anv_bo`.
- **Integration role:** Shared utility interface for i915-specific and possibly common ANV paths.
- **Risks:** Low; declaration drift risk only.
- **Study notes:** Pair with `anv_gem.c` to track all external-memory and wait-related call paths.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_kmd_backend.c`
- **Purpose:** Implements i915 `anv_kmd_backend` vtable: BO create/close/map, userptr, VM-bind stubs, queue exec hooks, and BO-flag derivation.
- **Important symbols/config:** `i915_gem_create` (legacy and `CREATE_EXT` paths), `i915_gem_mmap*`, `anv_bo_get_mmap_mode`, `mmap_calc_flags`, `i915_bo_alloc_flags_to_bo_flags`, `anv_i915_kmd_backend_get`.
- **Dependencies:** i915 GEM create/mmap/caching/userptr ioctls, physical-device memory-region metadata, PAT support, queue exec functions from `anv_batch_chain`.
- **Integration role:** Central backend adapter selected for i915 KMD; translates ANV allocation/sync policy into concrete GEM/UAPI behavior.
- **Risks:** `i915_vm_bind*` are stubs returning success (must be understood in context of i915 path expectations); mapping path has offset over-map/unmap complexity; cache-mode behavior varies by platform capability bits.
- **Study notes:** Start with `anv_i915_kmd_backend_get` to see active hooks, then inspect `i915_gem_create` and `i915_gem_mmap` since they encode most platform-conditional behavior.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_queue.c`
- **Purpose:** Creates/destroys i915 queue engines/contexts based on queue family, kernel capabilities, and queue flags.
- **Important symbols/config:** `anv_i915_create_engine`, `anv_i915_destroy_engine`; legacy `exec_flags` mapping (`RENDER/BLT/BSD`), VM-control context creation, optional companion RCS for copy/compute queues, low-latency/protected flags.
- **Dependencies:** Engine metadata (`intel_engine_class`), GEM context create/destroy helpers, queue-priority setup helper in `anv_device.c`.
- **Integration role:** Prepares per-queue execution identity consumed later by submit code (`context_id`, `companion_rcs_id`, or `exec_flags` index).
- **Risks:** Multiple branches (legacy vs VM-control vs new engine API) increase config complexity; cleanup on partial failures is handled but sensitive; companion RCS is conditional and easy to miss in debugging.
- **Study notes:** Read with `get_context_and_exec_flags` in `anv_batch_chain.c` to connect queue creation choices to submission behavior.

## `sources/graphics/mesa/src/intel/vulkan/i915/anv_queue.h`
- **Purpose:** Declarations for i915 queue engine lifecycle functions.
- **Important symbols/config:** `anv_i915_create_engine`, `anv_i915_destroy_engine`.
- **Dependencies:** Vulkan queue-create info and forward decls.
- **Integration role:** Minimal interface boundary used during queue initialization/teardown.
- **Risks:** Low; straightforward API surface.
- **Study notes:** Useful as quick entrypoint index for queue bring-up in i915 path.

