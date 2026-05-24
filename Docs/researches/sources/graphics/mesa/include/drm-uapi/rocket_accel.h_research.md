# Research: sources/graphics/mesa/include/drm-uapi/rocket_accel.h

Source group: `group-020660-7cb039227584`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/drm-uapi/panthor_drm.h`
- **Purpose:** Full UAPI contract for Arm Mali “Panthor” DRM driver: device query, VM lifecycle/bind, BO management, scheduling groups, tiler heaps, BO sync/query, and user-MMIO selection.
- **Important symbols/configuration:** `drm_panthor_ioctl_id`, `DRM_IOCTL_PANTHOR_*`; extensibility helpers `drm_panthor_obj_array` + `DRM_PANTHOR_OBJ_ARRAY`; strict MBZ/padding/alignment rules; 32/64-bit MMIO offsets (`DRM_PANTHOR_USER_MMIO_OFFSET_*`); rich query structs (`drm_panthor_gpu_info`, `drm_panthor_csif_info`, etc.); async VM bind and sync op flags.
- **Dependencies:** `drm.h`, fixed-width UAPI integer types, userspace `uintptr_t` for array pointer packing.
- **Integration role:** Mesa Panthor backend uses this as the ABI source of truth for all ioctl payloads and feature/version probing.
- **Risks:** Any non-zero padding or bad flag combos are rejected; async VM failures can permanently mark VM unusable; wrong MMIO offset choice in emulation/compat environments can break mmap.
- **Study notes:** Track append-only enums and version-gated fields; review VM/group failure-state handling and imported BO sync path (`DRM_PANTHOR_BO_SYNC`).

## `sources/graphics/mesa/include/drm-uapi/pvr_drm.h`
- **Purpose:** PowerVR DRM UAPI for dev queries, BO/VM/context lifecycle, freelists/HWRT datasets, and multi-job submission with sync objects.
- **Important symbols/configuration:** `PVR_IOCTL()` and `DRM_IOCTL_PVR_*`; zeroed explicit padding policy; `drm_pvr_obj_array`; dev-query enum/containers (GPU/runtime/quirks/enhancements/heaps/static-data-areas); BO flags mask; job types and submit command flag sets (`GEOM/FRAG/COMPUTE/TRANSFER`).
- **Dependencies:** `drm.h`, `<linux/const.h>`, `<linux/types.h>`.
- **Integration role:** Defines the ABI Mesa PowerVR userspace must follow for memory mapping, address-space management, firmware-facing render setup, and explicit sync wiring.
- **Risks:** Strict validity constraints (heap ranges, page alignment, context/job-type compatibility, free-list invariants); many “must be zero” fields; optional quirks/enhancements require userspace opt-in logic.
- **Study notes:** Map dev-query outputs to runtime capability tables; verify submit-path flag validation against context type and HWRT/free-list prerequisites.

## `sources/graphics/mesa/include/drm-uapi/radeon_drm.h`
- **Purpose:** Legacy + KMS-era Radeon UAPI header spanning old command-buffer/SAREA interfaces and newer GEM/CS/VA/query ioctls.
- **Important symbols/configuration:** Large macro sets for legacy packet/state emission (`RADEON_EMIT_*`, `R200_*`, `R300_*`), ioctl IDs/macros (`DRM_IOCTL_RADEON_*`), GEM/tiling/VA domains and flags, CS chunk IDs, info query IDs (`RADEON_INFO_*`), many legacy structs (`drm_radeon_*`).
- **Dependencies:** `drm.h`; shared ABI assumptions with X server headers are explicitly noted.
- **Integration role:** Compatibility bridge: Mesa/radeon userspace and old stacks depend on stable numeric constants/struct layouts; modern paths rely on GEM/CS portions.
- **Risks:** Very high ABI fragility due to historical baggage; mixed legacy and modern semantics; userptr explicitly documented as unreliable; accidental changes can break old userspace.
- **Study notes:** Separate analysis into “legacy CP/SAREA” vs “KMS GEM/CS” to avoid confusion; focus on which subsets current Mesa drivers still consume.

## `sources/graphics/mesa/include/drm-uapi/rknpu_ioctl.h`
- **Purpose:** Rockchip NPU ioctl ABI for action controls, job submit, memory create/map/destroy/sync.
- **Important symbols/configuration:** Register offsets/constants; version encode/decode macros; enums for memory type/sync mode/job mode/actions; structs `rknpu_mem_*`, `rknpu_task`, `rknpu_submit`, `rknpu_action`; both DRM-style and raw ioctl macros.
- **Dependencies:** `<linux/ioctl.h>`, `<linux/types.h>`, later `<drm.h>`; custom `__packed` and `__user` guards.
- **Integration role:** Provides userspace NPU runtime with kernel control plane and BO-like memory lifecycle; dual ioctl namespace supports different integration styles.
- **Risks:** `__packed` task struct can create alignment pitfalls across toolchains; broad bitmask flags require careful validation; hardware-register-oriented fields increase portability/robustness burden.
- **Study notes:** Confirm which ioctl namespace Mesa path uses; audit fence/nonblock combinations and memory cacheability flags in submit/sync flows.

## `sources/graphics/mesa/include/drm-uapi/rocket_accel.h`
- **Purpose:** Minimal DRM UAPI for “Rocket” accelerator/NPU: BO create/prep/fini and batched job/task submission.
- **Important symbols/configuration:** IOCTL IDs `DRM_ROCKET_*`; structs `drm_rocket_create_bo`, `drm_rocket_prep_bo`, `drm_rocket_fini_bo`, `drm_rocket_task`, `drm_rocket_job`, `drm_rocket_submit`; explicit reserved/MBZ fields.
- **Dependencies:** `drm.h`.
- **Integration role:** Lightweight submission ABI likely for early/experimental accelerator enablement in userspace stacks.
- **Risks:** Small API surface means missing capability negotiation/versioning patterns; pointer/struct-size fields make forward-compat dependent on strict userspace/kernel agreement.
- **Study notes:** Check kernel-side validation for `task_struct_size/job_struct_size` and BO access dependency tracking (`in_bo_handles`/`out_bo_handles`).

## `sources/graphics/mesa/include/drm-uapi/sync_file.h`
- **Purpose:** Cross-driver sync_file fence ABI (`SYNC_IOC_MERGE`, `SYNC_IOC_FILE_INFO`) used for explicit synchronization.
- **Important symbols/configuration:** `sync_merge_data`, `sync_fence_info`, `sync_file_info`; Linux/BSD compatibility typedef block; ioctl magic `SYNC_IOC_MAGIC`.
- **Dependencies:** Linux path uses `<linux/ioctl.h>/<linux/types.h>`; BSD path uses stdint/sys ioctl headers.
- **Integration role:** Shared synchronization primitive Mesa/drivers use to merge/query fence FDs across subsystems.
- **Risks:** Caller must handle two-phase query (`num_fences==0` then fetch array); ABI depends on fixed struct sizes and zeroed padding.
- **Study notes:** Useful baseline when comparing syncobj/timeline-syncobj-based driver-specific sync extensions.

## `sources/graphics/mesa/include/drm-uapi/tegra_drm.h`
- **Purpose:** Comprehensive Tegra DRM UAPI with both legacy host1x channel/syncpoint submit flow and newer channel-map-submit/syncpoint ioctls.
- **Important symbols/configuration:** Legacy GEM/syncpoint/channel structs + `DRM_IOCTL_TEGRA_*` 0x00–0x0d; new channel API (`drm_tegra_channel_open/map/submit`), mapping flags, submit command types (`GATHER_UPTR`, syncpt waits), syncobj in/out integration, syncpoint allocation/wait ioctls.
- **Dependencies:** `drm.h`.
- **Integration role:** Defines how userspace command streams are built, patched (relocs), synchronized, and submitted to Tegra engines via DRM.
- **Risks:** Coexistence of legacy and new UAPI can cause wrong-path usage; many pointer-to-array contracts rely on exact counts; timeout/syncpoint semantics are easy to misuse.
- **Study notes:** Distinguish “legacy STAGING-enabled” section from “new Tegra UAPI”; track capability flag `DRM_TEGRA_CHANNEL_CAP_CACHE_COHERENT` for cache strategy.

## `sources/graphics/mesa/include/drm-uapi/v3d_drm.h`
- **Purpose:** Broadcom V3D UAPI for CL/TFU/CSD/CPU queue submissions, BO lifecycle, params, sync extensions, and perfmon/query infrastructure.
- **Important symbols/configuration:** IOCTL IDs and macros `DRM_IOCTL_V3D_*`; submit structs (`drm_v3d_submit_cl/tfu/csd/cpu`); extension chain base `drm_v3d_extension` with multiple extension IDs (multisync, indirect CSD, timestamp/perf query ops); queue enum; perf counter query/create APIs.
- **Dependencies:** `drm.h`.
- **Integration role:** Core ABI used by Mesa’s V3D driver for rendering, compute, explicit sync integration, and performance tooling.
- **Risks:** Complex extension-linked ABI increases validation burden; deprecated perf counter enum may mislead callers; cross-queue sync correctness depends on correct syncobj usage.
- **Study notes:** Build a matrix of which submit path supports which extension ID; prefer `GET_PARAM`/`PERFMON_GET_COUNTER` over deprecated fixed counter assumptions.

## `sources/graphics/mesa/include/drm-uapi/vc4_drm.h`
- **Purpose:** Broadcom VC4 UAPI for command list submission, BO/shader BO management, waits, tiling/modifiers, labels, madvise, and perfmon.
- **Important symbols/configuration:** `DRM_IOCTL_VC4_*`; central `drm_vc4_submit_cl` (bin CL, shader records, uniforms, RCL surface setup, syncobjs, perfmon); shader BO creation constraints; hang-state capture struct; parameter IDs and perf events.
- **Dependencies:** `drm.h`.
- **Integration role:** Mesa VC4 backend uses it for validated command submission on MMU-limited hardware and for debug/perf instrumentation.
- **Risks:** Validation-sensitive userspace memory inputs (non-BO command payload model); strict shader BO immutability security model; many size/count fields must stay coherent.
- **Study notes:** Understand VC4’s kernel-copy-and-validate model and how it differs from V3D BO-based command addresses; review fixed RCL ordering flags for overlap-safe blits.

## `sources/graphics/mesa/include/drm-uapi/virtgpu_drm.h`
- **Purpose:** Virtio-GPU DRM UAPI for mapping, command execution, resource create/info/transfer, waiting, capability query, blob resources, and context init.
- **Important symbols/configuration:** IOCTL IDs `DRM_VIRTGPU_*`; execbuffer flags (`FENCE_FD_IN/OUT`, ring index, syncobj arrays); param IDs (`VIRTGPU_PARAM_*`); capset IDs (virgl/venus/gfxstream/etc.); blob mem/flag modes; context param init structures.
- **Dependencies:** `drm.h`.
- **Integration role:** Mesa virgl/venus paths depend on this ABI for guest-host GPU protocol transport and feature negotiation.
- **Risks:** Mixed legacy fence-fd and syncobj mechanisms can be misconfigured; blob/context init requires strict param discipline; all pointer-like data passed as `__u64` must be 32/64-safe.
- **Study notes:** Track feature gating via `GETPARAM` before using blob/context/supported-capset paths; map ring/sync behavior to userspace queue model.

