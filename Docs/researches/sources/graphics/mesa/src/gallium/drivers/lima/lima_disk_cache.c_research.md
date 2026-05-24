# Research: sources/graphics/mesa/src/gallium/drivers/lima/lima_disk_cache.c

Source group: `group-021054-60f26867d7e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/driinfo_lima.h`
- **Purpose:** Placeholder for Lima-specific DRI config options.
- **Important symbols/config:** None yet; file only has a comment.
- **Dependencies/integration:** Likely intended to be consumed by Mesa XML/config plumbing via `xmlconfig`, but currently inert.
- **Risks/study notes:** No runtime effect; future options added here should be tracked against `lima_screen.c` env/config handling to avoid split configuration paths.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_blit.c`
- **Purpose:** Implements Lima-specific blit/reload path, including direct PLBU command packing for texture-to-RT/depth-stencil copies.
- **Important symbols/config:** `lima_pack_blit_cmd`, `lima_do_blit`; uses small in-stream packed state layout (`*_offset` constants), sample mask handling for MSAA, `dst_res->reload` tile-alignment policy.
- **Dependencies:** `lima_job`, `lima_texture_desc_set_res`, `lima_format_*`, PP shared program/indexes from `screen->pp_buffer`, Gallium `pipe_blit_info`.
- **Integration role:** Fast-path for blits and internal tilebuffer reloads; fallback goes through generic blitter in `lima_resource.c`.
- **Risks:** Rejects many cases (swizzle/scissor/non-2D/negative coords), so behavior depends on fallback quality; reload correctness depends on tile alignment heuristics and `reload_flags`/mask checks matching format semantics.
- **Study notes:** Follow path from `lima_resource.c:lima_blit` and `lima_job.c:lima_pack_reload_plbu_cmd` to see external blit vs internal reload reuse of the same command generator.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_blit.h`
- **Purpose:** Public interface for Lima blit helpers.
- **Important symbols/config:** `lima_pack_blit_cmd`, `lima_do_blit`.
- **Dependencies/integration:** Used by job submission/reload logic and resource blit entrypoint.
- **Risks/study notes:** Header exposes `struct lima_job` and Gallium types implicitly; include ordering matters in users.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_bo.c`
- **Purpose:** BO lifecycle, caching, map/unmap, import/export, wait, and handle tables.
- **Important symbols/config:** BO cache buckets (`MIN/MAX_BO_CACHE_BUCKET`, `NR_BO_CACHE_BUCKETS`), `lima_bo_create/unreference`, `lima_bo_export/import`, `lima_bo_wait`; debug flags `LIMA_DEBUG_NO_BO_CACHE`, `LIMA_DEBUG_BO_CACHE`.
- **Dependencies:** DRM ioctls (`GEM_CREATE/INFO/WAIT`, flink/open, prime fd conversions), Mesa hash tables/lists/atomics, `lima_screen` locks.
- **Integration role:** Core memory manager for all GPU objects, shared across context/job/resource/shader flows.
- **Risks:** Concurrency correctness relies on lock discipline around handle tables/cache lists; cached BO reuse checks only first fit in bucket and breaks on busy entry, which may miss later reusable entries.
- **Study notes:** Track lifetime edges: cacheable bit disabled for imported/exported BOs; unreference path first tries cache then frees.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_bo.h`
- **Purpose:** BO data model and API contract.
- **Important symbols/config:** `struct lima_bo` fields (`handle`, `va`, `offset`, `map`, cache metadata), reference helpers.
- **Dependencies/integration:** Included broadly by resource, job, context, shader upload, and screen initialization.
- **Risks/study notes:** `refcnt` is atomic-managed but typed `int`; callers must always use provided reference helpers.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_context.c`
- **Purpose:** Creates/destroys Gallium context, allocates per-context GPU state buffers/PLB structures, initializes subsystems.
- **Important symbols/config:** `lima_context_create`, `lima_context_destroy`, DRM ctx create/free, `lima_ctx_buff_*` helpers, `lima_ctx_num_plb`.
- **Dependencies:** `lima_state/draw/program/query/job/resource/fence` init, upload manager, blitter, BO creation, hash tables for PLB PP stream cache.
- **Integration role:** Central coordinator wiring Gallium callbacks and Lima subsystems.
- **Risks:** Large error-path surface; relies on `lima_context_destroy` being safe for partially initialized contexts.
- **Study notes:** PLB/heap allocation policy depends on `screen->has_growable_heap_buffer`; inspect with `lima_screen_query_info`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_context.h`
- **Purpose:** Defines the full Lima context state, shader key/state structs, dirty flags, buffer enums, and public helper prototypes.
- **Important symbols/config:** Dirty bitfield (`LIMA_CONTEXT_DIRTY_*`), shader key structs (`lima_vs_key`, `lima_fs_key`), PLB constants (`LIMA_CTX_PLB_*`), `LIMA_MAX_SAMPLES`.
- **Dependencies:** Gallium pipe types, upload/blitter/slab/list/hash utilities.
- **Integration role:** Cross-module ABI for draw/program/state/job/resource code.
- **Risks:** Many fields are shared mutable state; subtle bugs arise if dirty flags are not updated consistently.
- **Study notes:** Read alongside `lima_draw.c` and `lima_program.c` for where each dirty flag is consumed.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_disk_cache.c`
- **Purpose:** Shader disk cache store/retrieve for compiled VS/FS payloads.
- **Important symbols/config:** `lima_*_disk_cache_store/retrieve`, blob serialization layout, cache key from shader keys, `LIMA_DEBUG_DISK_CACHE`.
- **Dependencies:** Mesa `disk_cache`, `blob`, build-id helpers, ralloc.
- **Integration role:** Reduces shader compile cost across runs; used by `lima_program.c`.
- **Risks:** Blob layout is implicit and versioned only by key+build id; any struct layout mismatch can invalidate old entries (handled by cache miss, not migration).
- **Study notes:** `lima_disk_cache_init` seeds cache namespace with build-id SHA1 string.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_disk_cache.h`
- **Purpose:** Declares disk cache init and VS/FS store/retrieve APIs.
- **Important symbols/config:** Function prototypes only.
- **Dependencies/integration:** Included by program/screen modules.
- **Risks/study notes:** Keep retrieval/store struct packing assumptions synchronized with `.c` implementation.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_draw.c`
- **Purpose:** Main draw and clear implementation; packs GP/PP command streams and render state.
- **Important symbols/config:** `lima_draw_vbo`, `lima_clear`, `lima_pack_vs_cmd`, `lima_pack_plbu_cmd`, `lima_pack_render_state`; blend/stencil/depth mapping helpers; indexed min/max handling; `MAX_DRAWS_PER_JOB`.
- **Dependencies:** Context dirty state, compiled shaders, BO/job submission, texture updates, pan minmax cache.
- **Integration role:** Converts Gallium draw state into Mali Utgard command streams and job metadata.
- **Risks:** Hardware-specific command assumptions (`UNKNOWN*` commands, depth offset FIXME); wrong state packing can hang GPU.
- **Study notes:** Follow state flow: dirty flags -> `lima_update_*` -> command packing -> job arrays; indexed draws rely heavily on min/max index correctness.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_fence.c`
- **Purpose:** Native sync fence interop for Gallium screen/context.
- **Important symbols/config:** `pipe_fence_handle {reference, fd}`, `lima_fence_create`, `lima_fence_finish`, `create_fence_fd`, `fence_server_sync`.
- **Dependencies:** `libsync`, syncobj export/import paths in job code, OS fd helpers.
- **Integration role:** Enables explicit synchronization with external/native fence FDs.
- **Risks:** Timeout unit conversion in `lima_fence_finish` (`timeout / 1000000`) assumes Gallium timeout units match expected nanoseconds-to-ms conversion.
- **Study notes:** Synchronization chain is split: context accumulates incoming fence, job submit imports it into per-pipe syncobj.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_fence.h`
- **Purpose:** Fence API declarations.
- **Important symbols/config:** `lima_fence_create`, `lima_fence_screen_init`, `lima_fence_context_init`.
- **Dependencies/integration:** Screen/context setup code.
- **Risks/study notes:** Minimal; ownership rules are in `.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_format.c`
- **Purpose:** Maps Gallium `pipe_format` to Lima texel/pixel formats, swizzles, channel layouts, and swap flags.
- **Important symbols/config:** `lima_texel_formats[]`, `lima_pixel_formats[]`, `lima_format_get_texel_reload` (special Z24S8 reload format), support predicates.
- **Dependencies:** Mesa format descriptors and generated `lima_pack` enums.
- **Integration role:** Used across texture descriptors, render target writeback setup, blit support checks, and screen format capability checks.
- **Risks:** Getter functions index arrays directly (`lima_format_get_*`) without local bounds checks; callers must validate support first.
- **Study notes:** R/RG formats are emulated via swizzle remaps, relevant to blit path rejecting swizzled cases.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_format.h`
- **Purpose:** Declares format support/query/mapping APIs.
- **Important symbols/config:** Support checks, texel/pixel IDs, swap flags, swizzle and channel layout accessors.
- **Dependencies/integration:** Consumed by screen/resource/job/blit/texture code.
- **Risks/study notes:** Use support predicates before direct `get_*` to avoid invalid indexing paths.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_gpu.h`
- **Purpose:** Command/register struct definitions and macro DSL for packing VS/PLBU command streams.
- **Important symbols/config:** `struct lima_gp_frame_reg`, `struct lima_pp_wb_reg`, `PLBU_CMD_*`, `VS_CMD_*`.
- **Dependencies:** `util_dynarray`, assertions, hardware opcode encoding knowledge.
- **Integration role:** Shared low-level command emission layer used by draw, blit, and job assembly.
- **Risks:** Macros are unchecked beyond simple `assert(i <= max_n)`; wrong `max` estimate can corrupt streams in non-assert builds.
- **Study notes:** Parser module (`lima_parser.c`) mirrors these encodings and is useful for validation.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_job.c`
- **Purpose:** Job aggregation, BO tracking, command stream finalization, reload/resolve handling, and GP/PP submission.
- **Important symbols/config:** `lima_job_get*`, `lima_job_add_bo`, `lima_do_job`, framebuffer tiling/block partition (`lima_get_fb_info`), damage-aware PP stream cache, syncobj-based submit/wait.
- **Dependencies:** Context/resource/bo/fence/format/blit modules, DRM submit/wait APIs, screen PP shared buffer.
- **Integration role:** Execution engine bridging draw/blit-generated command arrays to kernel submissions.
- **Risks:** Complex state transitions (`resolve`, `reload`, `write_jobs`, `ctx->job`) are correctness-critical; PP stream cache eviction and keying bugs can cause stale rendering or memory growth.
- **Study notes:** Key control points: head PLBU packing (reload commands), GP first then PP, post-submit reload flag re-arming.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_job.h`
- **Purpose:** Job data structures and APIs.
- **Important symbols/config:** `struct lima_job`, `lima_job_key`, clear/fb metadata structs, `MAX_DRAWS_PER_JOB`.
- **Dependencies/integration:** Consumed by draw/blit/context code.
- **Risks/study notes:** Job key embeds `pipe_surface`; equality/hash rely on raw struct compare in `.c`, so initialization discipline is mandatory.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_parser.c`
- **Purpose:** Debug parser/disassembler for VS/PLBU command streams, shaders, render state, and textures.
- **Important symbols/config:** `lima_parse_vs`, `lima_parse_plbu`, `lima_parse_shader`, `lima_parse_render_state`, `lima_parse_texture_descriptor`.
- **Dependencies:** Generated pack/unpack printers, GP/PP IR disassemblers.
- **Integration role:** Used by dump/debug tooling to inspect emitted commands and diagnose GPU issues.
- **Risks:** Parser heuristics for opcode classification can drift from actual encoders; should be updated with command macro changes.
- **Study notes:** Strong companion when studying `lima_gpu.h`/`lima_draw.c` command emission.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_parser.h`
- **Purpose:** Parser API plus string lookup tables for compare/stencil/blend/wrap enums.
- **Important symbols/config:** `*_STRING[]` tables and `lima_get_*_string` helpers.
- **Dependencies/integration:** Used by parser/debug print paths.
- **Risks/study notes:** Table bounds in helpers are explicit but some enum ranges include “UNKNOWN_*”; useful for reverse-engineering gaps.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_program.c`
- **Purpose:** Shader state creation, NIR optimization/lowering pipelines, compile/upload, memory+disk cache integration for VS/FS.
- **Important symbols/config:** `vs_nir_options`, `fs_nir_options`, `lima_update_vs_state`, `lima_update_fs_state`, cache keying by serialized NIR BLAKE3 (+ FS texture/color format keying).
- **Dependencies:** NIR/TGSI conversion, Lima IR compilers (`gpir_compile_nir`, `ppir_compile_nir`), disk cache, BO upload.
- **Integration role:** Converts API shaders to hardware binaries and binds them into draw path via context dirty flags/caches.
- **Risks:** Optimization sequences are hardware-sensitive; incorrect lowering order can silently miscompile. FS key depends on texture swizzle/format and RT format, so key completeness is critical.
- **Study notes:** Distinguish uncompiled shader objects (NIR ownership/hash) from compiled cache entries (BO-backed binary + metadata).

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_program.h`
- **Purpose:** Program subsystem public entry points.
- **Important symbols/config:** Compiler options query and VS/FS state update functions.
- **Dependencies/integration:** Screen initialization and draw path.
- **Risks/study notes:** Minimal; behavior is in `.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_query.c`
- **Purpose:** Stub query implementation (primarily occlusion) returning zero results to satisfy API exposure requirements.
- **Important symbols/config:** `lima_query_init` installs create/destroy/begin/end/get_result callbacks; result always `0`.
- **Dependencies:** Gallium query interfaces.
- **Integration role:** Compatibility shim for GL expectations without real HW counters.
- **Risks:** Applications expecting meaningful query counters will observe always-zero behavior.
- **Study notes:** Explicitly documented intent; not a bug unless feature claims change.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_resource.c`
- **Purpose:** Resource allocation/import/export, tiling/layout decisions, mapping transfers, damage region management, and blit entrypoint.
- **Important symbols/config:** `_lima_resource_create_with_modifiers`, `setup_miptree`, `lima_transfer_map/unmap`, `lima_resource_set_damage_region`, `lima_blit`, `LAYOUT_CONVERT_THRESHOLD`.
- **Dependencies:** BO manager, renderonly, transfer helper, pan tiling/minmax cache, blitter, job flush/wait.
- **Integration role:** Owns memory layout policy (tiled vs linear), CPU-GPU data movement, and external buffer interop.
- **Risks:** Layout conversion (tiled->linear) heuristic can affect performance/consistency expectations; import validation is strict and can reject incompatible producer buffers.
- **Study notes:** Damage data feeds job PP stream generation (`lima_job.c`), so partial update correctness spans both modules.

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_resource.h`
- **Purpose:** Resource/transfer structs and resource subsystem init APIs.
- **Important symbols/config:** `struct lima_resource` (damage, bo, tiling, reload flags, miptree levels), `LIMA_MAX_MIP_LEVELS`, `LAYOUT_CONVERT_THRESHOLD`.
- **Dependencies/integration:** Shared by resource/job/blit/draw code.
- **Risks/study notes:** `reload` semantics are central to tilebuffer reload/resolve behavior; follow all writers (`clear`, `blit`, `job end`).

## FILE: `sources/graphics/mesa/src/gallium/drivers/lima/lima_screen.c`
- **Purpose:** Screen/device initialization, capability reporting, format support checks, env/debug/config parsing, and shared PP buffer setup.
- **Important symbols/config:** `lima_screen_create/destroy`, capability init, `lima_screen_is_format_supported`, env vars (`LIMA_DEBUG`, `LIMA_CTX_NUM_PLB`, `LIMA_PLB_MAX_BLK`, `LIMA_PPIR_FORCE_SPILLING`, `LIMA_PLB_PP_STREAM_CACHE_SIZE`), DRI config parsing.
- **Dependencies:** DRM param queries, BO/cache init, shader compiler options, fence/resource/disk-cache init, renderonly.
- **Integration role:** Entry point for driver bring-up and global policy defaults (PLB sizing, heap growth, modifier support).
- **Risks:** Capability declarations must match real HW/compiler behavior; over-claim can cause app-visible failures. PP shared buffer offsets/program blobs are hardcoded and tightly coupled to command packers.
- **Study notes:** This file is the best map of runtime tunables and hardware-dependent branching (Mali-400 vs Mali-450, growable heap, PLB limits).

