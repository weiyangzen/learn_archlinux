# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_program_state.hpp

Source group: `group-021167-49f869a8adaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_program.c`
- **Purpose:** Core program/shader lifecycle for Zink: shader keying, module variant caching, gfx/mesh/compute program creation, async precompile, pipeline layout setup, and Gallium shader bind/create hooks.
- **Important symbols/config:** `ZINK_MAX_INLINED_VARIANTS`; shader key match/hash helpers (`shader_key_matches*`, `shader_module_hash`); variant update paths (`update_gfx_program*`, `update_cs_shader_module`); separable/optimized flow (`create_gfx_program_separable`, `replace_separable_prog`); async jobs (`gfx_program_precompile_job`, `optimized_compile_job`).
- **Dependencies:** `zink_compiler`, `zink_pipeline`, `zink_descriptors`, `zink_render_pass`, `zink_resource`, Vulkan entrypoints (`VKSCR/VKCTX`), Mesa util hash/set/dynarray/queue/fence, NIR serialize/deserialize.
- **Integration role:** Sits at draw/dispatch critical path. Converts pipeline state + shader keys into cached Vulkan shader modules/pipelines; coordinates with descriptor layout init and pipeline cache persistence; exports state bind/create/delete callbacks in `zink_program_init`.
- **Risks/hotspots:** High complexity around variant correctness (inline uniforms, nonseamless mask, shadow swizzle). Concurrency/fence correctness is critical (background compile + cache fence waits). Multiple fallback paths (GPL/shader objects/non-optimal) can diverge behavior/perf.
- **Study notes:** Track two paradigms: legacy full shader keys vs `optimal_key` compact key path. Follow hash composition (`final_hash`, `module_hash`, variant hashes) to understand cache hits/misses. Generated GS/TCS paths are important for GL emulation behavior.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_program.h`
- **Purpose:** Public/internal interface for program management and key helpers.
- **Important symbols/config:** Descriptor/topology mappers (`zink_desc_type_from_vktype`, `zink_primitive_topology`), program refcount wrappers, key mutators/getters (`zink_set_fs_base_key`, `zink_set_tcs_key_patches`, etc.), capability gates (`zink_can_use_pipeline_libs*`, `zink_can_use_shader_objects*`), optimal key sanitizers.
- **Dependencies:** `zink_types.h`, `zink_context.h`, Gallium `u_prim.h`, Vulkan enums/handles.
- **Integration role:** Contract surface used across zink program/pipeline/query/render code for consistent shader-key mutation and program feature gating.
- **Risks/hotspots:** Inline mutators have side effects (mark dirty stages). Capability predicates encode subtle correctness constraints; misuse can create invalid separable/GPL usage.
- **Study notes:** Read this with `zink_program.c` and `zink_program_state.hpp`; this header defines the policy knobs the cpp template machinery consumes.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_program_state.hpp`
- **Purpose:** Templated high-performance pipeline state hash/equality + pipeline lookup/build path selection.
- **Important symbols/config:** `hash_gfx_pipeline_state<>`, `equals_gfx_pipeline_state<>`, `zink_get_gfx_pipeline<>`, runtime selector `zink_get_gfx_pipeline_eq_func`; dynamic-state template parameters and stage masks.
- **Dependencies:** `zink_pipeline.h`, `zink_program.h`, `zink_screen.h`, XXHash, Mesa hash tables.
- **Integration role:** Main graphics pipeline cache engine. Decides whether to reuse fast-path pipeline, create GPL-combined/full pipeline, and schedule optimized async recompiles.
- **Risks/hotspots:** Template matrix is large; correctness depends on matching hash/equality coverage. Vertex dynamic stride legality (`check_vertex_strides`) is a Vulkan VUID-sensitive branch. Shadow swizzle special handling is intentionally outside compact key and easy to regress.
- **Study notes:** Start from `zink_get_gfx_pipeline` control flow, then map how `DYNAMIC_STATE` and `STAGE_MASK` alter compare behavior. Verify fast-path reuse assumptions (`last_finalized_hash`, no inline variants, no legacy shadow mask).

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_public.h`
- **Purpose:** Minimal external entry points for creating Zink screens.
- **Important symbols/config:** `zink_create_screen`, `zink_drm_create_screen`, `zink_win32_create_screen`.
- **Dependencies:** Gallium `pipe_screen`, winsys/renderonly abstractions.
- **Integration role:** Driver front-door API for platform-specific screen instantiation.
- **Risks/hotspots:** Very thin header; risk is mostly ABI consistency across platforms.
- **Study notes:** Implementation is elsewhere; this file is a stable interface marker.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_query.c`
- **Purpose:** Full query subsystem: allocation/pooling, begin/end/suspend/resume, result aggregation, predicate/conditional rendering integration, and timestamp retrieval.
- **Important symbols/config:** Pool/buffer/query structs (`zink_query_pool`, `zink_query_buffer`, `zink_vk_query`, `zink_query`), `NUM_QUERIES`, emulation logic for primitive-generated queries, QBO copy/update (`update_qbo`), result reduction (`check_query_results`), conditional render (`zink_render_condition`).
- **Dependencies:** `zink_context`, `zink_program` (rasterizer-discard workaround), `zink_resource`, `zink_clear`, Vulkan query commands/results, Gallium threaded query and buffer map APIs.
- **Integration role:** Bridges Gallium query model to Vulkan query pools and command buffers, including renderpass constraints and transform-feedback/statistics edge cases.
- **Risks/hotspots:** Complex state machine across active/suspended/deferred queries and batch lifetime. Emulated primgen path mixes pipeline statistics + XFB queries; easy correctness trap. Non-wait polling path has heuristics (`NOWAIT_CHECK_THRESHOLD`) with latency/perf tradeoffs.
- **Study notes:** Follow lifecycle: `create_query` -> `begin_query/end_query` -> `update_qbo` -> `get_query_result`. Pay attention to `started_in_rp` invariants and `needs_rast_discard_workaround` interactions.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_query.h`
- **Purpose:** Query subsystem interface.
- **Important symbols/config:** suspend/resume APIs, renderpass suspend hook, pruning/sync, conditional rendering start/stop, timestamp and driver-query info exports.
- **Dependencies:** `zink_types.h`, Gallium query info structs.
- **Integration role:** Used by context/renderpass/batch management to coordinate query state transitions.
- **Risks/hotspots:** Contract is stateful; callers must respect when suspend/resume is required around RP boundaries and CS query special cases.
- **Study notes:** Read together with `zink_render_pass.c` and batch code to see when these hooks are invoked.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_render_pass.c`
- **Purpose:** Render-pass attachment state derivation and related fixups (layouts/access/stages, attachment init, feedback/fbfetch handling, swapchain/depth fixup, transient shadow attachments).
- **Important symbols/config:** Layout helpers (`get_color_rt_layout`, `get_zs_rt_layout`), barrier info (`zink_render_pass_attachment_get_barrier_info`, `zink_tc_renderpass_info_parse`), attachment init (`zink_init_*_attachment`), shadow copy path (`zink_render_attachment_shadow`), swapchain adjustment (`zink_render_fixup_swapchain`).
- **Dependencies:** `zink_context`, `zink_query`, `zink_clear`, `zink_resource`, `zink_surface`, `zink_kopper`, util blitter/string/memory.
- **Integration role:** Computes per-attachment metadata consumed by renderpass/pipeline setup and ensures resources/layouts are valid for draw operations.
- **Risks/hotspots:** Layout/access decisions are correctness-critical for synchronization. Shadow/transient blit path temporarily mutates clear masks/state; fragile if state restoration regresses.
- **Study notes:** Compare normal vs threaded-context (`tc_*`) attachment init/parse paths. Track `feedback_loop`, `fbfetch`, clear flags, and `needs_write` derivation.

### `sources/graphics/mesa/src/gallium/drivers/zink/zink_render_pass.h`
- **Purpose:** Header for render-pass helper APIs.
- **Important symbols/config:** Barrier/layout queries, attachment initializers, renderpass init/fixup, shadow attachment helper.
- **Dependencies:** `zink_types.h`.
- **Integration role:** Shared contract for context/pipeline/render code to get consistent renderpass attachment metadata.
- **Risks/hotspots:** API-level only; risk is mismatched assumptions between callers and `.c` logic.
- **Study notes:** Use as function map; behavior details live in `zink_render_pass.c`.

