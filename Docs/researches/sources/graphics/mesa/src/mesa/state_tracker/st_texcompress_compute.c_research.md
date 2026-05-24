# Research: sources/graphics/mesa/src/mesa/state_tracker/st_texcompress_compute.c

Source group: `group-021635-e591d1134262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/state_tracker/st_sampler_view.c`
- **Purpose:** Owns creation, caching, lookup, and teardown of Gallium `pipe_sampler_view` objects for GL texture objects (both texture and buffer-backed), including per-context reuse and format/swizzle correctness.
- **Important symbols/configuration:** `st_texture_set_sampler_view`, `st_texture_get_current_sampler_view`, `st_get_texture_sampler_view_from_stobj`, `st_get_buffer_sampler_view_from_stobj`, `st_get_sampler_view_format`, `st_texture_release_*`, `st_delete_texture_sampler_views`; `glsl130_or_later` influences swizzle choice; `ignore_srgb_decode` and sampler `sRGBDecode` affect view format; `num_norelease_views`/`norelease_views` protects in-use views from release.
- **Dependencies:** Gallium `pipe_context`/`pipe_sampler_view`; Mesa texture state (`gl_texture_object`, levels/layers, swizzle fields, ASTC decode precision); util format helpers (`util_format_linear`, stencil-only conversion).
- **Integration role:** Central bridge between GL texture/sampler semantics and Gallium view objects used by shader binding paths. Also handles cross-context lifetime edge cases via zombie sampler-view transfer.
- **Risks:** Concurrency complexity (atomic publication of resized view containers + lock discipline); potential stale pointer hazards if callers misuse `norelease_views`; frequent state changes can force view churn; format-lowering paths for YUV/depth/stencil are correctness-sensitive.
- **Study notes:** Focus on the lock/atomic pattern around `stObj->sampler_views`; trace when reuse is allowed vs re-create; verify invariants in debug asserts (swizzle, levels/layers, format, target) because they encode expected GL→Gallium mapping rules.

### `sources/graphics/mesa/src/mesa/state_tracker/st_sampler_view.h`
- **Purpose:** Public interface for sampler-view management utilities and inline default-view creation helpers.
- **Important symbols/configuration:** `st_create_texture_sampler_view_format`, `st_create_texture_sampler_view`, `st_get_texture_sampler_view_from_stobj`, `st_get_buffer_sampler_view_from_stobj`, `st_get_sampler_view_format`, release/delete APIs.
- **Dependencies:** `pipe/p_context.h`, `pipe/p_state.h`, `util/u_sampler.h`; relies on `st_context` and GL texture/sampler types from included state-tracker headers.
- **Integration role:** Shared contract for other state tracker modules that need sampler views without duplicating template setup.
- **Risks:** Inline helpers use default templates; callers needing non-default swizzle/levels must use richer APIs.
- **Study notes:** Use this header as the entry map before diving into `.c` lifetime/reuse logic.

### `sources/graphics/mesa/src/mesa/state_tracker/st_scissor.c`
- **Purpose:** Converts GL `EXT_window_rectangles` state into Gallium blit window-rectangle fields.
- **Important symbols/configuration:** `st_window_rectangles_to_blit`; copies rectangle count/mode and clamps min/max coordinates to non-negative values.
- **Dependencies:** `gl_context` scissor state, `pipe_blit_info`, `pipe_scissor_state`.
- **Integration role:** Small adapter used when blit operations must honor GL window-rectangle clipping semantics.
- **Risks:** Only non-negative clamping here; out-of-range/high bounds handling depends on downstream Gallium/blit logic.
- **Study notes:** Straight mapping utility; verify callers set up destination limits and enable path only when extension/state is active.

### `sources/graphics/mesa/src/mesa/state_tracker/st_scissor.h`
- **Purpose:** Declaration header for scissor-to-blit conversion helper.
- **Important symbols/configuration:** `st_window_rectangles_to_blit`.
- **Dependencies:** Forward declarations only (`gl_context`, `pipe_blit_info`).
- **Integration role:** Lightweight shared interface for modules issuing blits.
- **Risks:** Minimal; correctness is in implementation.
- **Study notes:** Keep as API boundary reference.

### `sources/graphics/mesa/src/mesa/state_tracker/st_shader_cache.c`
- **Purpose:** Serializes/deserializes state-tracker shader IR (NIR + stage-specific metadata) for disk-cache/program-binary workflows.
- **Important symbols/configuration:** `st_serialise_nir_program`, `st_deserialise_nir_program`, `st_load_nir_from_disk_cache`, `st_store_nir_in_disk_cache`, `st_get_program_binary_driver_blake3`; stage-specific payload includes vertex inputs/attrib map and stream-output state.
- **Dependencies:** NIR serialization utilities, Mesa shader/program objects, blob reader/writer, disk cache keying, uniform storage association, variant lifecycle (`st_release_variants`, `st_finalize_program`).
- **Integration role:** Reduces shader startup/compile cost by restoring ready-to-finalize IR after link metadata cache hit.
- **Risks:** Binary layout/version coupling (writer/reader must stay in lockstep); malloc/copy path assumes trusted blob sizes; cache corruption detected by overrun/end checks but still asserts in debug.
- **Study notes:** Track exact serialization order; any field addition requires synchronized read/write update and likely cache invalidation strategy.

### `sources/graphics/mesa/src/mesa/state_tracker/st_shader_cache.h`
- **Purpose:** Public API for shader-cache serialization/deserialization operations.
- **Important symbols/configuration:** declarations for load/store/serialize/deserialize and driver blake3 key fetch.
- **Dependencies:** `st_context`, Gallium state types, blob/disk-cache/Blake3 utilities.
- **Integration role:** Contract used by link/program-binary/cache code paths.
- **Risks:** API-level misuse if callers invoke deserialize without populated `driver_cache_blob`.
- **Study notes:** Pair this with `.c` to understand required preconditions per call.

### `sources/graphics/mesa/src/mesa/state_tracker/st_texcompress_compute.c`
- **Purpose:** Implements GPU compute-assisted texture compression/transcoding pipeline, notably ASTC→RGBA decode and RGBA→BC1/BC4/BC3 encode, then upload into destination textures.
- **Important symbols/configuration:** compute-program cache (`enum compute_program_id`, `get_compute_program`), dispatch helpers (`bind_compute_state`, `dispatch_compute_state`), BC paths (`cs_encode_bc1`, `cs_encode_bc4`, `cs_encode_bc3`), ASTC paths (`cs_decode_astc`, LUT/partition table setup), lifecycle (`st_init_texcompress_compute`, `st_destroy_texcompress_compute`), public operation `st_compute_transcode_astc_to_dxt5`.
- **Dependencies:** GLSL shader source blobs compiled at runtime via `_mesa_CreateShaderProgramv_impl`; Gallium compute/image/sampler/SSBO APIs; ASTC CPU decode + LUT utilities; hash table for partition-table view cache.
- **Integration role:** Optional acceleration/fallback module inside state tracker for compressed texture handling when compute is available.
- **Risks:** Runtime shader compile/link failure path; state trampling on compute pipeline (mitigated by dirtying intersected affected states); resource lifetime and barriers are correctness-critical; several paths `UNREACHABLE` for unsupported CS state categories indicate assumptions about generated shaders.
- **Study notes:** Follow end-to-end dataflow: ASTC payload view + LUTs → compute decode → barrier → BC encode stages → copy region; pay attention to workgroup/grid sizing and format reinterpretation choices.

### `sources/graphics/mesa/src/mesa/state_tracker/st_texcompress_compute.h`
- **Purpose:** External interface for initializing/destroying compute texcompress subsystem and invoking ASTC→DXT5 transcode.
- **Important symbols/configuration:** `st_init_texcompress_compute`, `st_destroy_texcompress_compute`, `st_compute_transcode_astc_to_dxt5`.
- **Dependencies:** `st_context`, `mesa_format`, `pipe_resource`.
- **Integration role:** Called by broader texture/fallback machinery to gate and execute compute transcode path.
- **Risks:** Caller must ensure valid destination format/level/layer and active GL context compatibility, as noted in implementation assertions.
- **Study notes:** Header comment is key: compute programs are created in application GL context.

### `sources/graphics/mesa/src/mesa/state_tracker/st_texture.c`
- **Purpose:** Core texture utility implementation: resource creation, GL-dimension→Gallium-dimension mapping, image-resource compatibility checks, map/unmap/copy helpers, and bindless texture/image handle residency management.
- **Important symbols/configuration:** `st_texture_create`; `st_gl_texture_dims_to_pipe_dims`; `st_texture_match_image`; transfer tracking (`st_texture_image_insert_transfer`, map/unmap); `st_texture_image_copy`; bindless handle lifecycle (`st_make_bound_samplers_resident`, `st_make_bound_images_resident`, destroy helpers).
- **Dependencies:** Mesa texture/program/context state, Gallium resource/transfer/handle APIs, format chooser (`st_choose_format`), sampler/image conversion helpers from other state-tracker modules.
- **Integration role:** Foundational helper layer used by many state tracker paths for texture allocation, data movement, and bindless interop.
- **Risks:** Manual realloc-based handle/transfer arrays can fail silently only via OOM behavior; map/unmap indexing depends on immutable-layer offsets and face handling; bindless resident handles must be cleaned per stage to avoid leaks/stale residency.
- **Study notes:** Distinguish finalized texture-object resources vs per-image temporary resources (`st_texture_image_resource_level`/map logic); bindless path mutates uploaded constant data by replacing unit indices with 64-bit handles.

### `sources/graphics/mesa/src/mesa/state_tracker/st_texture.h`
- **Purpose:** Texture subsystem declarations plus key shared structs (`st_sampler_view`, `st_sampler_views`, transfer metadata).
- **Important symbols/configuration:** struct layouts for per-context sampler-view cache and transfer bookkeeping; public APIs for create/map/copy/sampler/image conversion/bindless residency; inline resource/object accessors.
- **Dependencies:** Gallium context/sampler APIs, Mesa `mtypes`.
- **Integration role:** Main state-tracker texture contract consumed across shader-state, sampler-view, image, and fallback code.
- **Risks:** Flexible-array `st_sampler_views` and external lifetime rules require strict allocation/free discipline in implementation.
- **Study notes:** This header is the structural glue between `st_texture.c` and `st_sampler_view.c`.

### `sources/graphics/mesa/src/mesa/state_tracker/st_util.h`
- **Purpose:** Miscellaneous inline state-tracker utilities for common checks/state validation.
- **Important symbols/configuration:** `st_util_vertex`; `st_invalidate_readpix_cache`; `st_user_clip_planes_enabled`; `st_point_size_per_vertex`; `st_validate_state`.
- **Dependencies:** `st_context`, GL context/program state, state-bitset macros and atom update table.
- **Integration role:** Lightweight helpers used broadly in draw/state paths; `st_validate_state` is a key dispatch mechanism that executes only dirty+active atoms.
- **Risks:** `st_validate_state` correctness depends on accurate `active_states` and `affected_states` tracking elsewhere; point-size logic has multiple API/profile branches and can regress subtly.
- **Study notes:** Good file for understanding state-tracker “dirty atom” execution model and profile-conditional behavior.

