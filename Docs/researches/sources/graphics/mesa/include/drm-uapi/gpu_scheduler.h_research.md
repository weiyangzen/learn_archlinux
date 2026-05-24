# Research: sources/graphics/mesa/include/drm-uapi/gpu_scheduler.h

Source group: `group-020659-e9f5a5e3990e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/drm-uapi/drm_mode.h`
- **Purpose:** Core DRM/KMS modesetting UAPI header shared across drivers; defines display objects, mode flags, framebuffer metadata, atomic commit/pageflip APIs, leasing, blobs, and color/HDR metadata structures.
- **Important symbols/configuration:** `DRM_MODE_FLAG_*`, `DRM_MODE_TYPE_*`, connector/encoder enums, property flags (`DRM_MODE_PROP_*`), object types (`DRM_MODE_OBJECT_*`), atomic/page-flip flags, and major structs like `drm_mode_modeinfo`, `drm_mode_get_connector`, `drm_mode_fb_cmd2`, `drm_mode_atomic`, `drm_mode_create_blob`, `drm_mode_create_lease`.
- **Dependencies:** Includes `drm.h`; references FourCC/modifier concepts from `drm_fourcc.h` in comments/API contracts.
- **Integration role:** Baseline userspace↔kernel contract for KMS ioctls used by compositors, X/Wayland stacks, and Mesa winsys/display code.
- **Risks:** Very strict ABI compatibility (xrandr flag bit compatibility, deprecated-but-still-present fields, MBZ/padding requirements). Two-phase “count then fetch” ioctls are racy under hotplug and must be retried.
- **Study notes:** Learn object model first (CRTC/plane/connector/property/blob), then atomic path (`drm_mode_atomic`) and FB lifecycle (`ADDFB2`/`GETFB2`/closefb).

## `sources/graphics/mesa/include/drm-uapi/ethosu_accel.h`
- **Purpose:** DRM UAPI for Arm Ethos-U NPU accelerator: device query, BO lifecycle, cmdstream BO creation, submit.
- **Important symbols/configuration:** ioctl IDs (`DRM_ETHOSU_*`), query type enum, `drm_ethosu_npu_info`, BO flags (`DRM_ETHOSU_BO_NO_MMAP`), submit path via `drm_ethosu_job` and `drm_ethosu_submit`.
- **Dependencies:** Includes `drm.h`; ioctl numbers built with `DRM_IOCTL_ETHOSU(...)`.
- **Integration role:** Driver-specific compute/NPU submission ABI layered on DRM command space.
- **Risks:** ABI evolution rules rely on append-only enums and size-negotiated query structs; callers must honor `size`/`pointer` semantics and zero/MBZ pads.
- **Study notes:** Track full submit sequence: query caps → create/map BOs/cmdstream BO → submit jobs with region BO handles.

## `sources/graphics/mesa/include/drm-uapi/etnaviv_drm.h`
- **Purpose:** Etnaviv GPU UAPI for params, GEM allocation/mapping/cpu sync, command submission, fences, userptr, and perf monitor queries.
- **Important symbols/configuration:** `ETNAVIV_PARAM_*`, BO flags (`ETNA_BO_*`), submit flags (`ETNA_SUBMIT_*`), per-submit tables (`drm_etnaviv_gem_submit_bo`, `_reloc`, `_pmr`), fence wait structs.
- **Dependencies:** Includes `drm.h`; uses custom ABI-safe `drm_etnaviv_timespec`.
- **Integration role:** Userspace command submission and memory management contract for Vivante GPUs in Mesa/driver stacks.
- **Risks:** Relocs must be sorted by `submit_offset`; softpin mode shifts VA management burden to userspace; explicit fence FD flags require careful in/out handling.
- **Study notes:** Focus on `drm_etnaviv_gem_submit` layout and synchronization model (`CPU_PREP` vs `WAIT_FENCE`/`GEM_WAIT`).

## `sources/graphics/mesa/include/drm-uapi/gpu_scheduler.h`
- **Purpose:** Minimal exported scheduler priority enum without pulling Linux-internal headers.
- **Important symbols/configuration:** `enum drm_sched_priority` (`MIN`, `NORMAL`, `HIGH`, `KERNEL`, `COUNT`, `UNSET=-2`).
- **Dependencies:** Standalone in this snippet.
- **Integration role:** Shared priority vocabulary for UAPIs/components that need scheduler class values.
- **Risks:** Enum ordinal stability matters because values are used as array indices and ABI-facing constants.
- **Study notes:** Small but foundational; check where these constants are consumed in per-driver submit/context priority APIs.

## `sources/graphics/mesa/include/drm-uapi/i915_drm.h`
- **Purpose:** Large Intel i915 UAPI header covering legacy DRI ioctls and modern GEM/context/engine/query/perf/memory-region/VM APIs.
- **Important symbols/configuration:**  
  - Extension chaining base: `i915_user_extension`.  
  - Engine model: `drm_i915_gem_engine_class`, `i915_engine_class_instance`, context engines extensions (`LOAD_BALANCE`, `BOND`, `PARALLEL_SUBMIT`).  
  - Exec path: `drm_i915_gem_execbuffer2`, `drm_i915_gem_exec_object2`, `I915_EXEC_*` flags, exec fences and timeline fence extension.  
  - Memory/object APIs: `gem_create`, `gem_create_ext` + extensions (`MEMORY_REGIONS`, `PROTECTED_CONTENT`, `SET_PAT`), mmap offset modes, caching/tiling, userptr.  
  - Discovery/query: `DRM_IOCTL_I915_QUERY`, `drm_i915_query_*` blobs (engines, topology, perf configs, memory regions, GuC submission version).  
  - Perf/OA interfaces and context param matrix (`I915_CONTEXT_PARAM_*`).
- **Dependencies:** Includes `drm.h`; many structs rely on shared DRM types and ioctl macros.
- **Integration role:** Primary userspace ABI for Intel rendering submission, synchronization, memory placement, profiling, and capability discovery.
- **Risks:** Mixed legacy/modern paths increase misuse risk; strict MBZ/reserved-bit rules; extension chain correctness is critical; many feature flags are capability-gated and kernel-version-sensitive.
- **Study notes:** Start with modern flow only: `QUERY` → `CONTEXT_CREATE_EXT`/engine map → `GEM_CREATE_EXT` → `EXECBUFFER2` with explicit fences.

## `sources/graphics/mesa/include/drm-uapi/lima_drm.h`
- **Purpose:** Lima (Mali-4xx) DRM UAPI for GPU params, GEM BOs, task submission for GP/PP pipes, waits, and context create/free.
- **Important symbols/configuration:** GPU IDs/params enums, BO flag `LIMA_BO_FLAG_HEAP`, submit frame structs (`drm_lima_gp_frame`, `drm_lima_m400_pp_frame`, `drm_lima_m450_pp_frame`), explicit fence submit flag.
- **Dependencies:** Includes `drm.h`.
- **Integration role:** Lightweight command ABI for Mali-400/450 userspace drivers.
- **Risks:** Frame struct choice must match GPU generation; absolute timeout semantics in waits; synchronization object handles must be managed correctly.
- **Study notes:** Understand per-pipe frame payload formats first, then BO table and syncobj-based submit ordering.

## `sources/graphics/mesa/include/drm-uapi/msm_drm.h`
- **Purpose:** Qualcomm MSM DRM UAPI for params, GEM BO management, command submission, submit queues, syncobjs/fence FDs, and newer VM_BIND flow.
- **Important symbols/configuration:** `MSM_PARAM_*`, BO flags (`MSM_BO_*`), GEM info selectors (`MSM_INFO_*`), submit structs (`drm_msm_gem_submit*`), sync object struct (`drm_msm_syncobj`), VM bind ops (`drm_msm_vm_bind_op`, `drm_msm_vm_bind`), submitqueue flags.
- **Dependencies:** Includes `drm.h`; ABI-safe `drm_msm_timespec`.
- **Integration role:** Full userspace submission and memory mapping API for Adreno-style MSM driver stacks.
- **Risks:** VM_BIND mode changes core behavior (no submit BO table, different IOVA rules, fault recovery implications); many mutually-dependent flags; stride fields for syncobj/op arrays must match userspace struct layout.
- **Study notes:** Treat as two execution models: legacy submit-BO relocation path vs VM_BIND resident-set path.

## `sources/graphics/mesa/include/drm-uapi/nouveau_drm.h`
- **Purpose:** Nouveau DRM UAPI spanning legacy channel/pushbuf APIs and newer VM_INIT/VM_BIND/EXEC synchronization model.
- **Important symbols/configuration:** GETPARAM constants, GEM domain/tile flags, pushbuf structs (`drm_nouveau_gem_pushbuf*`), sync abstraction (`drm_nouveau_sync`), VM ops (`drm_nouveau_vm_bind_op`), EXEC ops (`drm_nouveau_exec_push`), zcull info query.
- **Dependencies:** Includes `drm.h`; defines event flag `DRM_NOUVEAU_EVENT_NVIF`.
- **Integration role:** Userspace contract for NVIDIA open driver command submission, memory binding, and capability querying.
- **Risks:** Coexistence of deprecated and new paths can confuse integration; async VM_BIND requires explicit wait/signal sync arrays; strict op semantics for sparse/unmap behavior.
- **Study notes:** Prioritize modern path (`VM_INIT` + `VM_BIND` + `EXEC`) and use legacy pushbuf path only when required by older userspace.

## `sources/graphics/mesa/include/drm-uapi/panfrost_drm.h`
- **Purpose:** Panfrost DRM UAPI for BO lifecycle, job submission, sync integration, params, madvise, context management, BO sync operations, and BO metadata queries.
- **Important symbols/configuration:** ioctl ids `DRM_PANFROST_*`, submit struct `drm_panfrost_submit`, BO flags (`PANFROST_BO_*`), param enums (`drm_panfrost_param`), madvise, BO sync op types, JM context priority/create/destroy structs.
- **Dependencies:** Includes `drm.h`.
- **Integration role:** Userspace ABI for Arm Mali Midgard/Bifrost/Valhall job-manager workflows in Mesa.
- **Risks:** Some perf counter ioctls are explicitly unstable/debug-only; BO flags have constraints (`WB_MMAP` incompatible with `HEAP`); sync handle arrays and counts must be consistent.
- **Study notes:** Map normal execution path: create BOs → mmap/get offsets → submit with in/out syncs → wait/sync BO → madvise/cache policy handling.

