# Research: sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_arch_srv_job_transfer.c

Source group: `group-021454-167a573858ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_arch_srv_job_compute.c`
- **Purpose:** Rogue-arch compute submit path; decodes firmware command stream into `rogue_fwif_cmd_compute` and kicks compute via Services bridge.
- **Important symbols/configuration:** `pvr_srv_compute_cmd_stream_load()`, `pvr_srv_compute_cmd_ext_stream_load()`, `srv_compute_cmd_init()`, `PVR_PER_ARCH(srv_winsys_compute_submit)`, flags `ROGUE_FWIF_COMPUTE_FLAG_*`, feature/quirk gates (`compute_morton_capable`, `cluster_grouping`, `gpu_multicore_support`, BRN49927).
- **Dependencies:** `pvr_csb_unpack/pvr_cmd_length`, `pvr_srv_rgx_kick_compute2`, `vk_sync` payload helpers, sync-fd duplication via `os_dupfd_cloexec`.
- **Integration role:** Arch backend implementation selected by winsys ops in `pvr_srv.c` for compute submission.
- **Risks:** Heavy reliance on `assert` for stream length/layout validation; release builds may lose safety checks. Busy-retry loop on `VK_NOT_READY`.
- **Study notes:** Compare with non-arch `pvr_srv_job_compute.c` (context create/destroy) to see full compute lifecycle.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_arch_srv_job_render.c`
- **Purpose:** Rogue-arch render submit and HWRT dataset creation; parses TA/3D streams and submits TA+PR+FRAG jobs.
- **Important symbols/configuration:** Sample/tiling helpers (`pvr_rogue_get_cr_multisamplectl_val`, `pvr_rogue_get_cr_isp_mtile_size_val`, `pvr_rogue_ct_te_init`), stream loaders for geometry/fragment, `PVR_PER_ARCH(srv_winsys_render_submit)`, sync-prim fencing logic.
- **Dependencies:** Firmware structs (`pvr_rogue_fwif*`), bridge calls `pvr_srv_rgx_create_hwrt_dataset` and `pvr_srv_rgx_kick_render2`, device feature macros.
- **Integration role:** Core architecture-specific rendering path wired through winsys ops.
- **Risks:** Complex pointer/word-count parsing; mismatch with generated FW stream format can corrupt command state. Retry loop on `VK_NOT_READY` can spin.
- **Study notes:** Understand `sync_prim->value` progression and first-geometry fence behavior; it governs TA/3D ordering across submits.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_arch_srv_job_transfer.c`
- **Purpose:** Rogue-arch transfer submit path; decodes transfer command stream(s) and submits batched transfer prepares.
- **Important symbols/configuration:** `srv_transfer_cmd_stream_load`, `pvr_srv_transfer_cmds_init`, `PVR_PER_ARCH(srv_winsys_transfer_submit)`, per-cmd `ROGUE_FWIF_CMDTRANSFER_SINGLE_CORE`.
- **Dependencies:** `pvr_srv_rgx_submit_transfer2`, stack-array macros for dynamic per-submit command arrays, sync-fd import/export handling.
- **Integration role:** Arch backend for transfer dispatch used by winsys transfer ops.
- **Risks:** Asserts enforce exact stream length; malformed stream may only fail in debug. Submit path passes mostly-empty update arrays; assumptions must match kernel expectations.
- **Study notes:** Read alongside `pvr_srv_job_transfer.c` (context creation) and bridge command struct layout in `pvr_srv_bridge.h`.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv.c`
- **Purpose:** Central Services winsys implementation: device compatibility checks, memctx/heaps setup, ops table binding, runtime-info derivation, teardown.
- **Important symbols/configuration:** `pvr_srv_winsys_create/destroy`, `pvr_srv_memctx_init/finish`, `pvr_srv_winsys_device_info_init`, heap identifiers/constants, `SRV_WINSYS(rogue)` ops table, driver version gate `1.17`.
- **Dependencies:** BO/vma/free-list/job/sync modules; bridge API (`pvr_srv_bridge.*`); helper alloc/fill static memory utilities.
- **Integration role:** Entry point exported by `pvr_srv_public.h`; stitches all pvrsrvkm submodules into `pvr_winsys_ops`.
- **Risks:** Strict heap-name discovery and driver-version checks can hard-fail init on downstream variation. Cleanup ordering is sensitive to outstanding refs.
- **Study notes:** This is the control-plane map; use it first to locate which file owns each winsys op.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv.h`
- **Purpose:** Private core header for Services winsys types and constants.
- **Important symbols/configuration:** `struct pvr_srv_winsys`, heap-name constants, static carveout offsets/sizes, `PVR_SRV_CARVEOUT_SIZE_GRANULARITY`, `to_pvr_srv_winsys*` helpers.
- **Dependencies:** Sync/sync-prim types and generic `pvr_winsys` interfaces.
- **Integration role:** Shared state carrier across all pvrsrvkm implementation units.
- **Risks:** Constants must match firmware/kernel contracts; drift causes subtle memory/layout failures.
- **Study notes:** Track fields here while reading init/teardown in `pvr_srv.c`.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_bo.c`
- **Purpose:** Buffer object and GPU virtual memory management for Services backend (PMR alloc/import/export, heap alloc, map/unmap).
- **Important symbols/configuration:** `pvr_srv_winsys_buffer_create*`, `pvr_srv_winsys_vma_map/unmap`, `pvr_srv_heap_alloc_carveout`, refcounted `buffer_acquire/release`, flag translation via `pvr_srv_get_alloc_flags`.
- **Dependencies:** Bridge MM/dmabuf calls, DRM prime for display buffers, helper heap allocator, `pvr_mmap/pvr_munmap`.
- **Integration role:** Implements BO/VMA ops referenced by winsys ops table.
- **Risks:** Display-buffer path has stricter whole-PMR mapping constraints; misuse returns map failures. Refcount/mapping lifecycle errors can leak PMRs or unreserve ranges incorrectly.
- **Study notes:** Two mapping strategies exist: page mapping for normal BOs vs full PMR mapping for display BOs.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_bo.h`
- **Purpose:** BO/VMA API and Services memory-allocation flag definitions.
- **Important symbols/configuration:** `PVR_SRV_MEMALLOCFLAG_*` bitfields and masks, `struct pvr_srv_winsys_bo`, `struct pvr_srv_winsys_vma`, public BO/VMA function prototypes.
- **Dependencies:** Generic winsys and `pvr_srv.h`.
- **Integration role:** Contract between allocation/mapping users and `pvr_srv_bo.c`.
- **Risks:** Flag-mask misuse can produce incorrect cacheability/protection semantics.
- **Study notes:** Distinguish `*_PMRFLAGSMASK` (physical alloc) vs `*_VIRTUAL_MASK` (GPU map).

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_bridge.c`
- **Purpose:** Thin wrapper layer around DRM bridge ioctls; marshals command/return structs and normalizes Vulkan errors.
- **Important symbols/configuration:** `pvr_srv_bridge_call()`, `vk_bridge_err` macro, bridge wrappers for MM/sync/contexts/kicks, `PVR_SRV_ERROR_RETRY` mapped to `VK_NOT_READY` in submit paths.
- **Dependencies:** `DRM_IOCTL_SRVKM_*`, bridge struct definitions from `pvr_srv_bridge.h`.
- **Integration role:** Lowest user-space boundary to pvrsrvkm UAPI; all higher modules route through here.
- **Risks:** ABI coupling is strict (packed structs, pointer fields, sizes). Busy retry on destroy free-list and submit retries can spin.
- **Study notes:** If behavior differs across kernels, inspect this layer first for struct mismatch or bridge id/function id changes.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_bridge.h`
- **Purpose:** UAPI contract header: bridge IDs, ioctl numbers, error enums, packed command/return structs, and bridge prototypes.
- **Important symbols/configuration:** `PVR_SRV_BRIDGE_*` constants, `DRM_IOCTL_SRVKM_*`, `enum pvr_srv_error`, all bridge command structs (`PACKED`).
- **Dependencies:** DRM UAPI headers and local types.
- **Integration role:** Single schema source for bridge marshalling in `pvr_srv_bridge.c` and callers.
- **Risks:** Any mismatch with kernel-side layout/version breaks ioctls non-obviously.
- **Study notes:** Treat as protocol spec; verify offsets/field widths when debugging incompatibility.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_common.c`
- **Purpose:** Shared helper to create per-context sync timeline fd from render node.
- **Important symbols/configuration:** `pvr_srv_create_timeline()` opens render path from existing fd and initializes sync module.
- **Dependencies:** libdrm (`drmGetRenderDeviceNameFromFd`), bridge `pvr_srv_init_module`.
- **Integration role:** Used by compute/render/transfer context creation paths.
- **Risks:** Failure to open/init timeline blocks context creation.
- **Study notes:** Distinguishes Services module init on original render fd vs sync-module init on separate fd.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_common.h`
- **Purpose:** Shared job helpers and priority mapping.
- **Important symbols/configuration:** `pvr_srv_from_winsys_priority()` mapping winsys priority to RGX context priority constants; `pvr_srv_create_timeline()` prototype.
- **Dependencies:** `pvr_srv_bridge.h` for RGX priority constants.
- **Integration role:** Common utility included by multiple job-context modules.
- **Risks:** `UNREACHABLE` default means unexpected enum values are fatal.
- **Study notes:** Priority policy is centralized here.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_compute.c`
- **Purpose:** Compute context lifecycle (create/destroy), separate from arch-specific submit packing.
- **Important symbols/configuration:** `pvr_srv_winsys_compute_ctx_create/destroy`, static FW context state assembly from `create_info->static_state.rogue`, timeline fd creation.
- **Dependencies:** bridge context create/destroy APIs, `pvr_srv_job_common` priority/timeline helpers.
- **Integration role:** Supplies compute context object consumed by arch submit function.
- **Risks:** Returns early on unsupported/non-rogue assumptions via assert; reset framework currently stubbed.
- **Study notes:** Context and submit are split across this file and `pvr_arch_srv_job_compute.c`.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_compute.h`
- **Purpose:** Compute context type definition and API declarations.
- **Important symbols/configuration:** `struct pvr_srv_winsys_compute_ctx` (`handle`, `timeline`), `PVR_PER_ARCH(srv_winsys_compute_submit)` declaration.
- **Dependencies:** generic winsys and Vulkan sync forward declarations.
- **Integration role:** Interface boundary between generic compute context code and arch-specific submit code.
- **Risks:** None beyond standard ABI/header drift.
- **Study notes:** Use `to_pvr_srv_winsys_compute_ctx` macro when tracing submit path.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_null.c`
- **Purpose:** Implements “null job” synchronization-only submit by merging wait fences and signaling output sync.
- **Important symbols/configuration:** `pvr_srv_winsys_null_job_submit`, `sync_accumulate`, timeline sync disallowed assertions.
- **Dependencies:** `util/libsync`, srv sync payload helpers.
- **Integration role:** Fallback/no-op work submission op in winsys table.
- **Risks:** Assumes waits/signals are binary syncs; timeline leakage here is assertion-fatal.
- **Study notes:** Useful reference for fence-only dependency chaining without GPU commands.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_null.h`
- **Purpose:** Null-job API declaration.
- **Important symbols/configuration:** `pvr_srv_winsys_null_job_submit` prototype.
- **Dependencies:** Vulkan sync wait/signal types.
- **Integration role:** Exposes null-job op to winsys registration.
- **Risks:** Minimal.
- **Study notes:** Thin header; behavior is entirely in `.c`.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_render.c`
- **Purpose:** Render-side non-arch logic: free-list create/destroy, RT dataset destroy, render context create/destroy.
- **Important symbols/configuration:** `pvr_srv_winsys_free_list_create`, `pvr_srv_render_target_dataset_destroy`, `pvr_srv_winsys_render_ctx_create/destroy`, static render context state init.
- **Dependencies:** bridge render/free-list APIs, timeline helper, BO access for free-list PMR.
- **Integration role:** Pairs with arch render submit file; this file manages long-lived objects, arch file handles per-submit command packing.
- **Risks:** Free-list cleanup may hit kernel retry behavior (handled downstream). Reset framework still placeholder.
- **Study notes:** Split responsibilities mirror compute/transfer module patterns.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_render.h`
- **Purpose:** Render resource/context API declarations and per-arch submit/init hooks.
- **Important symbols/configuration:** free-list, RT dataset, render context prototypes; `PVR_PER_ARCH` declarations for render submit and command init helpers.
- **Dependencies:** forward declarations for FW command structs and winsys types.
- **Integration role:** Shared interface for `pvr_srv.c`, `pvr_srv_job_render.c`, and arch render implementation.
- **Risks:** None notable.
- **Study notes:** Entry points here map directly to winsys ops and arch shims.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_transfer.c`
- **Purpose:** Transfer context lifecycle management.
- **Important symbols/configuration:** `pvr_srv_winsys_transfer_ctx_create/destroy`, packed CCB size composition via `PVR_U8888_TO_U32`, timeline creation.
- **Dependencies:** bridge transfer context create/destroy, common priority/timeline helpers.
- **Integration role:** Provides context used by arch-specific transfer submit implementation.
- **Risks:** Reset framework unimplemented placeholder persists.
- **Study notes:** CCB sizing constant choices are explicit here; adjust here for queue depth tuning.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_job_transfer.h`
- **Purpose:** Transfer context struct and API declarations.
- **Important symbols/configuration:** `struct pvr_srv_winsys_transfer_ctx` (`handle`, `timeline_3d`), `PVR_PER_ARCH(srv_winsys_transfer_submit)` declaration.
- **Dependencies:** winsys and Vulkan headers.
- **Integration role:** Interface between transfer context management and arch submit logic.
- **Risks:** Minimal.
- **Study notes:** Mirrors compute header shape.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_public.h`
- **Purpose:** Public entry point declaration for Services winsys creation.
- **Important symbols/configuration:** `pvr_srv_winsys_create(render_fd, display_fd, alloc, ws_out)`.
- **Dependencies:** generic `pvr_winsys`.
- **Integration role:** External module boundary used by higher Vulkan driver setup code.
- **Risks:** Minimal.
- **Study notes:** Single-function public surface; rest is internal/private headers.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_sync.c`
- **Purpose:** Implements `vk_sync_type` for pvrsrvkm binary sync using sync-file fds plus cached signaled state.
- **Important symbols/configuration:** `pvr_srv_sync_type` feature set, payload setter `pvr_srv_set_sync_payload`, wait path `pvr_srv_sync_wait_many`, import/export sync-file, move semantics.
- **Dependencies:** libsync wait APIs, OS fd duplication/time helpers, presignaled sync helper in `pvr_srv.c`.
- **Integration role:** Synchronization primitive used across compute/render/transfer submit and null-job paths.
- **Risks:** Pending-state wait uses busy-yield loop; no kernel event wait path yet. Shared-sync move unsupported (`UNREACHABLE`).
- **Study notes:** `fd == -1` is overloaded: either signaled or “pending without fd”; check `signaled` flag together.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_sync.h`
- **Purpose:** Sync object type definition and helper casts.
- **Important symbols/configuration:** `struct pvr_srv_sync { bool signaled; int fd; }`, `pvr_srv_sync_type`, `to_srv_sync()`.
- **Dependencies:** Vulkan sync core and winsys types.
- **Integration role:** Shared sync abstraction consumed by job submitters and sync runtime.
- **Risks:** Correctness depends on maintaining `signaled`/`fd` invariants across all callers.
- **Study notes:** Cast helper validates sync type via `finish` function pointer identity.

