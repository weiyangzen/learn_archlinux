# Research: sources/graphics/drm/include/drm/nouveau_drm.h

Source group: `group-020522-3fe0e12284bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/drm/include/drm/i915_drm.h`
- **Purpose:** Main Intel i915 DRM UAPI header; defines ioctl numbers, structs, enums, flags, and event names for GEM memory, exec submission, contexts, engine discovery, perf, and query interfaces.
- **Important symbols/config:** `DRM_I915_*` ioctl IDs; `DRM_IOCTL_I915_*` macros; `struct i915_user_extension` extension chaining; engine classes (`I915_ENGINE_CLASS_*`); execbuf flags (`I915_EXEC_*`); query IDs (`DRM_I915_QUERY_*`); context params (`I915_CONTEXT_PARAM_*`); create-ext extensions (`I915_GEM_CREATE_EXT_*`).
- **Dependencies:** `drm.h` types/macros (`DRM_IO*`, `drm_clip_rect`, `drm_tex_region`, integer uapi types); Linux syncobj/sync_file semantics via fence-related fields.
- **Integration role:** Contract used by userspace drivers/tooling (Mesa, media/compute stacks, perf tools) to discover hardware, create/manage BOs/VMs/contexts, submit workloads, and synchronize execution.
- **Risks:** ABI fragility (many MBZ/reserved fields must be zero), old and new APIs coexist (legacy DRI1-era + modern GEM/query), several deprecated/removed paths still present as constants, and pointer-compat pitfalls noted in comments (`int *value` in older ioctls).
- **Study notes:** Read by feature clusters: (1) GEM object lifecycle, (2) execbuf + reloc/fence modes, (3) context/engine map + virtual/parallel engines, (4) query/perf/memory region discovery, (5) protected content and modern create-ext flows.

### `sources/graphics/drm/include/drm/mach64_drm.h`
- **Purpose:** Legacy Mach64 DRM UAPI for old ATI hardware (DMA init, vertex/blit/clear/swap, basic params).
- **Important symbols/config:** `MACH64_UPLOAD_*` dirty-state bits, SAREA layout (`drm_mach64_sarea_t`), ioctl IDs (`DRM_MACH64_*`), primitives (`MACH64_PRIM_*`), clear flags (`MACH64_FRONT/BACK/DEPTH`).
- **Dependencies:** `drm.h` for ioctl macros, cliprects, texture-region structs.
- **Integration role:** Shared kernel/userspace DRI1 interface; comments explicitly require synchronized defines with Xorg Mach64 headers.
- **Risks:** Legacy pointer fields (`void *buf`, `void *value`) and fixed ABI assumptions; any struct/define drift vs Xserver-side headers breaks compatibility.
- **Study notes:** Focus on SAREA state handoff and the small ioctl surface (`INIT/IDLE/RESET/SWAP/CLEAR/VERTEX/BLIT/GETPARAM`).

### `sources/graphics/drm/include/drm/mga_drm.h`
- **Purpose:** Legacy Matrox G200/G400 DRM UAPI covering DMA bootstrap, command submission via buffers/indices/blits, fences, and SAREA state.
- **Important symbols/config:** WARP pipe flags (`MGA_WARP_*`), card types (`MGA_CARD_TYPE_*`), upload bits (`MGA_UPLOAD_*`), ioctl set (`DRM_MGA_*`), DMA bootstrap struct (`drm_mga_dma_bootstrap_t`).
- **Dependencies:** `drm.h`, Xserver-shared SAREA/define contracts.
- **Integration role:** DRI1-era user/kernel interface for Matrox acceleration, including AGP/PCI DMA setup and client throttling metadata.
- **Risks:** Deprecated design patterns (raw pointers, fixed-size legacy queues), AGP-mode complexity, and strict ABI coupling with userspace drivers.
- **Study notes:** Track three layers: init/bootstrap, per-submit payload structs, and SAREA synchronization/aging fields.

### `sources/graphics/drm/include/drm/msm_drm.h`
- **Purpose:** MSM (Qualcomm/freedreno) DRM UAPI for GEM BOs, CPU prep/fini, cmdstream submit, fence wait, madvise, and submitqueue management.
- **Important symbols/config:** pipe IDs (`MSM_PIPE_*`), params (`MSM_PARAM_*`), BO flags (`MSM_BO_*`), submit flags (`MSM_SUBMIT_*`), submit tables (`drm_msm_gem_submit_bo/cmd/reloc`), queue API (`DRM_MSM_SUBMITQUEUE_*`).
- **Dependencies:** `drm.h`; ABI-safe u64-pointer conventions documented in header.
- **Integration role:** Primary userspace submission contract for freedreno stack; supports explicit/implicit sync modes and per-queue scheduling.
- **Risks:** Reloc ordering requirements (`submit_offset` sorted), fence-fd mode correctness, and strict flag validation paths.
- **Study notes:** Understand end-to-end flow: `GEM_NEW` -> `GEM_INFO/MMAP` -> `GEM_SUBMIT` (bos/cmds/relocs) -> `WAIT_FENCE`/CPU prep synchronization.

### `sources/graphics/drm/include/drm/nouveau_drm.h`
- **Purpose:** Nouveau DRM UAPI combining older channel/grobj interfaces and newer GEM pushbuf + SVM operations.
- **Important symbols/config:** get/set params (`NOUVEAU_GETPARAM_*`), GEM domains/tiling (`NOUVEAU_GEM_DOMAIN_*`, `NOUVEAU_GEM_TILE_*`), pushbuf structs (`drm_nouveau_gem_pushbuf*`), SVM bind protocol (`drm_nouveau_svm_bind`, header masks/commands).
- **Dependencies:** `drm.h`; fixed-width types; mixed deprecated and current ioctl families.
- **Integration role:** Userspace interface for BO management, command submission, synchronization, and GPU memory migration behavior.
- **Risks:** Deprecated entry points still defined, multiple generations of submission model in one header, and SVM bitfield/header validation requirements.
- **Study notes:** Separate “deprecated channel era” from “GEM pushbuf/SVM era” when reading or implementing callers.

### `sources/graphics/drm/include/drm/qxl_drm.h`
- **Purpose:** QXL virtual GPU DRM UAPI for GEM allocation/mapping, execbuffer command lists, reloc handling, updates, and client caps.
- **Important symbols/config:** domains (`QXL_GEM_DOMAIN_*`), ioctl IDs (`DRM_QXL_*`), command/reloc structs (`drm_qxl_command`, `drm_qxl_reloc`), surface allocation (`drm_qxl_alloc_surf`), params (`QXL_PARAM_*`).
- **Dependencies:** `drm.h`; ABI notes emphasize u64 in place of pointers.
- **Integration role:** Interface used by virtual graphics userspace to build command streams and relocate BO/surface references.
- **Risks:** Command/reloc pointer payload correctness is critical; mixed BO vs surface relocation types can be misused.
- **Study notes:** Follow object lifecycle (`ALLOC`/`MAP`) then submission (`EXECBUFFER`) and display update (`UPDATE_AREA`).

### `sources/graphics/drm/include/drm/r128_drm.h`
- **Purpose:** Legacy ATI Rage128 DRM UAPI with CCE control, vertex/index/blit/depth/stipple paths, and SAREA state sharing.
- **Important symbols/config:** upload bits (`R128_UPLOAD_*`), primitive IDs (`R128_*`), ioctl family (`DRM_R128_*`), init/stop structs (`drm_r128_init_t`, `drm_r128_cce_stop_t`), parameter query (`R128_PARAM_IRQ_NR`).
- **Dependencies:** `drm.h`; Xserver compatibility constraints for shared defines.
- **Integration role:** DRI1-era acceleration contract between kernel and old userspace DDX/3D clients.
- **Risks:** Pointer-heavy legacy structs (`int *x`, `unsigned int *buffer`, etc.) and tight coupling to obsolete command/queue models.
- **Study notes:** Treat as historical/compat UAPI; map by ioctl groups (CCE lifecycle, rendering ops, parameter queries).

### `sources/graphics/drm/include/drm/radeon_drm.h`
- **Purpose:** Large Radeon UAPI spanning legacy CP/DRI1 command paths and later KMS/GEM/CS interfaces in one header.
- **Important symbols/config:** legacy upload/state packet IDs (`RADEON_UPLOAD_*`, `RADEON_EMIT_*`, `R200_EMIT_*`), command buffer command enums, ioctl IDs (`DRM_RADEON_*`), KMS GEM/CS structs (`drm_radeon_gem_*`, `drm_radeon_cs*`), info queries (`RADEON_INFO_*`).
- **Dependencies:** `drm.h`; many structs shared historically with userspace/Xserver.
- **Integration role:** Backward-compatible bridge for old userspace plus modern GEM/CS-based stacks on radeon kernel driver.
- **Risks:** Extremely mixed-era API surface; deprecated legacy paths remain; many flags/packet encodings are hardware-generation-specific and easy to misuse.
- **Study notes:** Read in two passes: legacy CP/SAREA pipeline first, then KMS GEM/CS/VA/info ioctls as the modern operational path.

### `sources/graphics/drm/include/drm/savage_drm.h`
- **Purpose:** Legacy S3 Savage DRM UAPI for BCI initialization, command-buffer submission, and event emit/wait synchronization.
- **Important symbols/config:** ioctl IDs (`DRM_SAVAGE_BCI_*`), command types (`SAVAGE_CMD_*`), primitive/vertex-skip flags, clear targets, 64-bit command header union (`drm_savage_cmd_header`).
- **Dependencies:** `drm.h`; SAREA texture LRU structs.
- **Integration role:** Kernel/userspace ABI for submitting batched state/primitive commands with optional DMA buffers and cliprect lists.
- **Risks:** Complex packed command encoding in unions, legacy pointer payloads, and strict assumptions about command buffer unit sizes.
- **Study notes:** Decode submission flow via `drm_savage_cmdbuf_t` plus per-command header variants.

### `sources/graphics/drm/include/drm/sis_drm.h`
- **Purpose:** Minimal SiS DRM UAPI primarily for framebuffer/AGP memory init/alloc/free operations.
- **Important symbols/config:** ioctl IDs (`DRM_SIS_FB_ALLOC/FREE`, `DRM_SIS_AGP_INIT/ALLOC/FREE`, `DRM_SIS_FB_INIT`), memory structs (`drm_sis_mem_t`, `drm_sis_agp_t`, `drm_sis_fb_t`).
- **Dependencies:** `drm.h`.
- **Integration role:** Simple memory-management ABI for old SiS userspace components.
- **Risks:** Sparse API and legacy semantics; limited validation/context encoded in structs.
- **Study notes:** Small header; easiest to analyze by ioctl table and associated argument structs.

### `sources/graphics/drm/include/drm/tegra_drm.h`
- **Purpose:** Tegra DRM UAPI containing both legacy STAGING-era interfaces and newer channel/map/submit/syncpoint APIs.
- **Important symbols/config:** legacy ioctls (`DRM_TEGRA_GEM_CREATE` … `GEM_GET_FLAGS`), job submission structs (`drm_tegra_submit`, `drm_tegra_cmdbuf/reloc/waitchk`), new channel API (`drm_tegra_channel_*`), new submit command types (`DRM_TEGRA_SUBMIT_CMD_*`), syncpoint allocate/wait ioctls.
- **Dependencies:** `drm.h`; host1x/syncpoint concepts encoded in UAPI.
- **Integration role:** Userspace contract for Tegra GEM allocation, channel lifecycle, mapping, reloc patching, and fence/syncpoint-based execution control.
- **Risks:** Dual-API coexistence (legacy + new) can confuse callers; many reserved/padding fields must be zero; submit structures have strict count/pointer consistency requirements.
- **Study notes:** Distinguish “legacy UAPI” block from “new Tegra UAPI” block; trace modern flow as channel open -> map BOs -> submit commands -> wait/free syncpoints.

