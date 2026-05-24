# Research: sources/graphics/mesa/src/gallium/drivers/v3d/v3d_query_perfcnt.c

Source group: `group-021151-e3c105225312`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/v3d/.editorconfig`
- **Purpose:** Local style rule for V3D driver C/C++ headers/sources.
- **Key config:** `indent_style = space`, `indent_size = 8` for `*.{c,h,cpp}`.
- **Integration role:** Keeps formatting consistent with Mesa’s traditional 8-space C style in this subtree.
- **Risks/study notes:** Low functional risk; automated formatters using different defaults can create noisy diffs.

## `sources/graphics/mesa/src/gallium/drivers/v3d/driinfo_v3d.h`
- **Purpose:** Declares V3D-specific DRI config options exposed to users.
- **Key symbols/config:** `DRI_CONF_V3D_NONMSAA_TEXTURE_SIZE_LIMIT(false)` in `DRI_CONF_SECTION_MISCELLANEOUS`.
- **Dependencies:** DRI config macro framework from Mesa.
- **Integration role:** Runtime driver behavior toggle without recompilation.
- **Risks/study notes:** Default is `false`; downstream packaging or user overrides can alter perf/compat behavior.

## `sources/graphics/mesa/src/gallium/drivers/v3d/meson.build`
- **Purpose:** Build graph for Gallium V3D driver static libs and dependency export.
- **Key symbols/config:** `files_libv3d`, `files_per_version`, `v3d_versions = ['42','71']`, `v3d_args`, `driver_v3d`.
- **Dependencies:** `dep_v3d_hw`, `dep_libdrm`, `dep_valgrind`, NIR headers/util libs, Broadcom helper libs.
- **Integration role:** Builds per-HW-version helpers (`v3d-v42`, `v3d-v71`) and links them into core `libv3d`; exports `driver_v3d` for Gallium integration.
- **Risks/study notes:** Version list is explicit; adding new HW requires touching build + per-version sources/macros.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_blit.c`
- **Purpose:** Central blit/mipmap path selection and specialized copy/resolve implementations.
- **Key symbols/config:** `v3d_blit`, `v3d_blitter_save`, `v3d_tfu_blit`, `v3d_tlb_blit_fast`, `v3d_tlb_blit`, `v3d_stencil_blit`, `v3d_sand8_blit`, `v3d_sand30_blit`, `v3d_generate_mipmap`.
- **Dependencies:** Gallium util_blitter, pipe resources/surfaces, V3D job system, TFU interface, NIR builder for custom YUV conversion shaders, format table helpers.
- **Integration role:** Tries fastest hardware path first (SAND conversions, fast TLB, TFU, TLB) then falls back to generic render blit; updates `info->mask` to chain partial handling.
- **Risks/study notes:** Complex fallback ordering makes correctness sensitive to mask/state handling; potential suspicious code in stencil sampler view layer calc (`PIPE_TEXTURE_3D ? ...`) appears constant-expression-like and merits verification; custom shader paths require careful constant buffer restore discipline.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_bufmgr.c`
- **Purpose:** BO allocation/import/export/mapping/waiting plus BO cache lifecycle.
- **Key symbols/config:** `v3d_bo_alloc`, `v3d_bo_from_cache`, `v3d_bo_last_unreference_locked_timed`, `v3d_bo_open_*`, `v3d_bo_get_dmabuf`, `v3d_bo_wait`, `v3d_bo_map(_unsynchronized)`, `v3d_bufmgr_destroy`.
- **Dependencies:** DRM ioctls (`CREATE_BO`, `GET_BO_OFFSET`, `MMAP_BO`, `WAIT_BO`, GEM open/close/flink), libdrm prime APIs, Mesa hash/list utilities, valgrind hooks.
- **Integration role:** Provides memory object backend used by command lists, resources, and job submission; bridges private BO cache and external handles.
- **Risks/study notes:** Cache eviction is time-based (2s) and can spike memory before cleanup; error paths are critical (some paths `abort()` on wait/map failure); `v3d_bo_flink` error path frees passed-in `bo`, which is unusual ownership behavior and worth auditing for caller assumptions.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_bufmgr.h`
- **Purpose:** Public BO/buffer-manager API and BO structure definition.
- **Key symbols/config:** `struct v3d_bo` fields (`handle`, `size`, `offset`, cache links, `private`), `v3d_bo_unreference` inline with private/non-private locking behavior.
- **Dependencies:** `v3d_screen`, Mesa reference counting/hash/list utilities.
- **Integration role:** Shared contract for all V3D modules that touch GPU memory objects.
- **Risks/study notes:** `private` flag drives synchronization and hash-table removal path; misuse can cause races/leaks.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_cl.c`
- **Purpose:** Command list (CL) buffer lifecycle and growth/chaining logic.
- **Key symbols/config:** `v3d_init_cl`, `v3d_cl_ensure_space`, `v3d_cl_ensure_space_with_branch`, `v3d_destroy_cl`; use of `cle_readahead` and reserved BRANCH room.
- **Dependencies:** BO manager, device info (`page_size`, `cle_readahead`), packet helpers/macros.
- **Integration role:** Guarantees writable CL space and BO chaining for bin/render/indirect CL streams in jobs.
- **Risks/study notes:** Readahead handling is hardware-sensitive; incorrect size bookkeeping can corrupt command streams.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_cl.h`
- **Purpose:** CL packing helpers, reloc model, emission macros, and CL struct definition.
- **Key symbols/config:** `struct v3d_cl`, `struct v3d_cl_reloc`, `cl_emit`, `cl_emit_with_prepacked`, `v3dx_pack`, `cl_pack_emit_reloc`.
- **Dependencies:** XML-generated packet packers (`v3dx_pack` family), job BO tracking (`v3d_job_add_bo`), alignment helpers.
- **Integration role:** Core low-level interface used across draw/state/job code to serialize V3D packets safely.
- **Risks/study notes:** Macro-heavy flow is powerful but brittle; correctness depends on caller ensuring space before emit and preserving alignment semantics.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_context.c`
- **Purpose:** Pipe-context lifecycle, flush/barrier behavior, reset handling, and shared utility functions.
- **Key symbols/config:** `v3d_context_create/destroy`, `v3d_flush`, `v3d_pipe_flush`, `v3d_memory_barrier`, `v3d_invalidate_resource`, `v3d_get_tile_buffer_size`, reset-counter query hooks.
- **Dependencies:** Gallium `pipe_context` API, DRM syncobj APIs, uploader/blitter utilities, job/program/query/resource subsystems.
- **Integration role:** Wires V3D implementations into Gallium callbacks and coordinates subsystem init/teardown.
- **Risks/study notes:** Destruction waits indefinitely for sync completion (`INT64_MAX`); barrier policy intentionally selective (SSBO/image), so correctness relies on accurate dirty/write tracking elsewhere.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_context.h`
- **Purpose:** Primary shared driver header for state, jobs, dirty flags, APIs, and per-version dispatch includes.
- **Key symbols/config:** Large `V3D_DIRTY_*` bitmask set, `enum v3d_flush_cond`, `enum v3d_blitter_op`, `struct v3d_context`, `struct v3d_job`, shader/sampler/resource-related structs.
- **Dependencies:** Gallium types, DRM uAPI, Broadcom compiler/util/simulator headers, per-version `v3dx_context.h`.
- **Integration role:** Defines cross-module data contracts for nearly all V3D driver components.
- **Risks/study notes:** Struct complexity is high; many subtle invariants (job state bits, BO/resource tracking, dirty propagation) must stay coherent across modules.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_disk_cache.c`
- **Purpose:** Optional on-disk cache for compiled shaders and metadata.
- **Key symbols/config:** `v3d_disk_cache_init`, `v3d_disk_cache_compute_key`, `v3d_disk_cache_retrieve`, `v3d_disk_cache_store`, `ENABLE_SHADER_CACHE`.
- **Dependencies:** Mesa disk cache + build-id APIs, blob serializer, NIR hash (`blake3`) from uncompiled shader.
- **Integration role:** Supplements in-memory shader variant cache to reduce recompilation across runs.
- **Risks/study notes:** Blob format must stay compatible with shader stage program-data layouts; several early-return paths after `disk_cache_get` do not free `buffer` on failure/overrun and deserve leak audit.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_fence.c`
- **Purpose:** Fence object implementation using sync-file FDs and syncobj bridging.
- **Key symbols/config:** `struct v3d_fence`, `v3d_fence_wait`, `v3d_fence_create_fd`, `v3d_fence_server_sync`, `v3d_fence_get_fd`, context/screen init hooks.
- **Dependencies:** libdrm syncobj APIs, libsync `sync_accumulate`, Gallium fence callbacks.
- **Integration role:** Provides CPU/GPU and cross-API synchronization surface for Gallium clients.
- **Risks/study notes:** Imports/exports create transient syncobjs; failure paths must be monitored to avoid sync leaks or stale waits.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_format_table.h`
- **Purpose:** Defines `struct v3d_format` and imports per-version generated format tables.
- **Key symbols/config:** `V3D_OUTPUT_IMAGE_FORMAT_NO`, `struct v3d_format` fields (`rt_type`, `tex_type`, `swizzle`, `return_size/channels`), `v3dX` include pattern.
- **Dependencies:** Generated `v3dx_format_table.h`, packet/context per-version macros.
- **Integration role:** Canonical format capability and mapping description consumed by format/blit/shader code.
- **Risks/study notes:** Cross-version include/macro indirection can hide ABI drift; table completeness directly controls advertised format support.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_formats.c`
- **Purpose:** Format support/accessor logic built atop generated format tables.
- **Key symbols/config:** `v3d_rt_format_supported`, `v3d_get_rt_format`, `v3d_get_tex_format`, `v3d_get_tex_return_size/channels`, `v3d_format_supports_tlb_resolve_and_blend`, `v3d_format_get_internal_type_and_bpp`.
- **Dependencies:** `v3d_format_table.h`, util format descriptions, debug flags (`TMU_16BIT`, `TMU_32BIT`).
- **Integration role:** Used by shader key generation, TLB/TFU/blit checks, and render-target configuration.
- **Risks/study notes:** Debug overrides can force non-default TMU return widths; depth/stencil special-casing is critical to avoid invalid internal-type selection.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_job.c`
- **Purpose:** Job creation, dependency tracking, hazard flushing, and kernel submit path.
- **Key symbols/config:** `v3d_get_job`, `v3d_get_job_for_fbo`, `v3d_job_add_bo`, `v3d_flush_jobs_{writing,reading}_resource`, `v3d_job_submit`, `enable_double_buffer_mode`.
- **Dependencies:** Hash/set infra, BO manager, CL emit modules, DRM submit ioctl, sync objects, CLIF dump/debug hooks.
- **Integration role:** Central scheduler-like unit bridging rendering state to kernel `DRM_IOCTL_V3D_SUBMIT_CL`.
- **Risks/study notes:** Resource hazard correctness depends on write/read sets and flush conditions; TF/primitive counter synchronization is subtle and stall-prone; double-buffer heuristic gating can affect perf unpredictably.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_program.c`
- **Purpose:** Shader state creation, NIR lowering, variant keying, compile/cache management for VS/GS/FS/CS.
- **Key symbols/config:** `v3d_uncompiled_shader_create`, `v3d_get_compiled_shader`, `v3d_update_compiled_{vs,gs,fs,cs}`, per-stage hash tables, transform-feedback spec packing.
- **Dependencies:** NIR/TGSI conversion and passes, V3D compiler backend, upload manager, optional disk cache, format helpers.
- **Integration role:** Produces compiled shader variants keyed by pipeline state and texture format traits; sets dirty bits to trigger state re-emission.
- **Risks/study notes:** Key construction is dense and easy to regress; shader cache key compare uses hardcoded `20` for blake3 compare (instead of symbolic length), worth consistency audit; spill BO resizing affects memory pressure.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_query.c`
- **Purpose:** Query API plumbing plus timestamp/cpu-submit multisync utilities.
- **Key symbols/config:** driver query info getters, generic query dispatchers (`create/begin/end/get_result`), `v3d_render_condition`, `v3d_get_timestamp`, `v3d_submit_timestamp_query`.
- **Dependencies:** query backends (`*_pipe`), perf counter descriptors, DRM V3D extension structs (`MULTI_SYNC`, CPU timestamp query), syncobj state from context.
- **Integration role:** Connects Gallium query entry points to per-query implementations and kernel-side timestamp collection.
- **Risks/study notes:** Multisync extension building has several allocation/error branches; correctness depends on `has_multisync` and valid sync handles.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_query.h`
- **Purpose:** Query subsystem interfaces and shared structs.
- **Key symbols/config:** `struct v3d_query_funcs`, `struct v3d_query`, `struct v3d_submit_sync_info`, function declarations for query creation and timestamp submission.
- **Dependencies:** `v3d_context.h`.
- **Integration role:** Abstraction boundary between generic query glue and concrete query implementations (pipe/perfcnt).
- **Risks/study notes:** Lightweight header; function-table correctness is enforced only at runtime.

## `sources/graphics/mesa/src/gallium/drivers/v3d/v3d_query_perfcnt.c`
- **Purpose:** Performance-counter query backend (batch driver-specific counters).
- **Key symbols/config:** `struct v3d_query_perfcnt`, `kperfmon_destroy`, `v3d_begin/end/get_query_result_perfcnt`, `v3d_create_batch_query_pipe`.
- **Dependencies:** DRM V3D perfmon ioctls (`CREATE/DESTROY/GET_VALUES`), fence wait for completion, screen perf counter metadata.
- **Integration role:** Manages one active perfmon per context and returns cumulative counter batches to Gallium.
- **Risks/study notes:** Strict single-active-query model can surprise callers; waits on last-job fence for result freshness; query count/ID validation relies on screen-provided max and caller discipline.

