# Research: sources/desktop/mutter/cogl/cogl/cogl-pipeline-snippet-private.h

Source group: `group-011547-d5ce1b29de13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline-layer.c`
- **Purpose:** Implements `CoglPipelineLayer` lifecycle and the layer-level copy-on-write/diff model (authority lookup, equality/diff, ancestry pruning, default layer init, pre-paint).
- **Important symbols/config:** `differences` bitmask, `has_big_state`/`big_state`, tree links (`parent/first_child/...`), `_cogl_pipeline_layer_pre_change_notify`, `_cogl_pipeline_layer_compare_differences`, `_cogl_pipeline_layer_equal`, `_cogl_pipeline_init_default_layers`.
- **Dependencies:** GObject/GLib; texture APIs (`cogl_texture_get_format`, `_cogl_texture_pre_paint`); pipeline backends via `_cogl_pipeline_{fragend,vertend,progend}` callbacks; snippet list helpers.
- **Integration role:** Layer state participates in pipeline hashing/equality/codegen decisions; `pipeline.c` relies on these helpers for layer mutation and cache coherence.
- **Risks:** Ownership/tree mutations are pointer-heavy; correctness depends on strict `differences` mask discipline. Multi-property sparse init and copy paths must stay in sync with enum additions.
- **Study notes:** Understand “authority” resolution first; then follow mutation path: `pre_change_notify` → possible layer copy → sparse init → backend notifications.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline-private.h`
- **Purpose:** Internal contract for pipeline state graph: state enums/masks, `CoglPipeline` structure, backend vtables, and internal API surface.
- **Important symbols/config:** `CoglPipelineStateIndex`, `CoglPipelineState`, masks (`ALL_SPARSE`, `NEEDS_BIG_STATE`, `MULTI_PROPERTY`), `CoglPipelineBigState`, flush options/flags, weak-copy and hashing/equality APIs.
- **Dependencies:** Core Cogl internals (`bitmask`, snippets, boxed values, framebuffer, layer-private headers), GLib types.
- **Integration role:** Central glue header used across pipeline/layer/state/codegen modules.
- **Risks:** Enum-index-to-bitmask coupling is fragile; many comments warn that adding state requires multi-file updates.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline-snippet-private.h`
- **Purpose:** Private snippet pipeline data model and helper API declarations.
- **Important symbols/config:** `CoglPipelineSnippetList`, `CoglPipelineSnippetData` (hook, chain function, generated function naming, argument/return metadata), list/hash/equality helpers.
- **Dependencies:** `CoglSnippet` API and GLib (`GList`, `GString`).
- **Integration role:** Used by pipeline and backend codegen to compose shader source from snippet chains.
- **Risks:** Semantics are pointer/list based; equality/hash are by snippet identity, not deep source content.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline-snippet.c`
- **Purpose:** Implements snippet code generation and snippet list memory/utility operations.
- **Important symbols/config:** `_cogl_pipeline_snippet_generate_code` (supports replace-chain semantics), `_generate_declarations`, `_snippet_list_{add,copy,free,hash,equal}`.
- **Dependencies:** `cogl-snippet-private.h` getters (`get_pre/post/replace/declarations`), GLib lists/strings.
- **Integration role:** Backend shader generation consumes emitted wrapper functions; pipeline state hashing/equality for snippet-related state calls list hash/equal.
- **Risks:** Generated source correctness depends on hook filtering and chain ordering; replace-snippet behavior intentionally truncates previous chain and is easy to misunderstand.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline-state-private.h`
- **Purpose:** Private declarations for pipeline state comparators, hashers, snippet presence checks, and uniform-difference computation.
- **Important symbols/config:** `_equal` and `_hash_*` families per state group; `_cogl_pipeline_compare_uniform_differences`.
- **Dependencies:** `CoglPipeline`, `CoglPipelineHashState`.
- **Integration role:** Called by `cogl-pipeline.c` for canonical equality/hashing and blend-decision paths.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline-state.c`
- **Purpose:** Implements public state mutators/getters plus internal comparison/hash logic for pipeline state groups.
- **Important symbols/config:** Repeated mutation template (`_cogl_pipeline_pre_change_notify` + write + authority update), blend string parsing (`_cogl_blend_string_compile`), uniform override storage (`override_mask` + packed `override_values`), snippet attachment APIs.
- **Dependencies:** Blend parser, bitmask utilities, boxed value helpers, snippet list helpers, context uniform-name tables.
- **Integration role:** Main implementation behind `cogl-pipeline-state.h`; drives lazy blend enable recalculation and snippet capability tagging.
- **Risks:** Uniform override array insertion is O(n) and sensitive to bitmask/index coherence. `_cogl_pipeline_hash_uniforms_state` is intentionally unimplemented (`g_warn_if_reached`). `cogl_pipeline_set_per_vertex_point_size` passes `_cogl_pipeline_point_size_equal` to authority update, which looks inconsistent with the target state.
- **Study notes:** Track one state end-to-end (e.g., blend or uniforms) to internalize authority/copy-on-write mechanics.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline-state.h`
- **Purpose:** Public API declarations/docs for pipeline render-state configuration (color, alpha test, blend, depth, cull, point size, uniforms, snippets, user program).
- **Important symbols/config:** Public enums (`CoglPipelineAlphaFunc`, `CoglPipelineCullFaceMode`) and setter/getter APIs.
- **Dependencies:** Public Cogl headers (`cogl-pipeline.h`, `cogl-color.h`, `cogl-depth-state.h`, deprecated `cogl-program.h`).
- **Integration role:** User-facing entry points mapped to internal logic in `cogl-pipeline-state.c`.
- **Risks:** API includes legacy shader-program path (documented as transitional/deprecation direction toward snippets).

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline.c`
- **Purpose:** Core `CoglPipeline` object implementation: tree structure, weak/strong ancestry, copy-on-write mutation, layer cache management, blending necessity analysis, equality/hash/deep copy, capability tagging.
- **Important symbols/config:** `_cogl_pipeline_pre_change_notify`, `_cogl_pipeline_copy_differences`, `_cogl_pipeline_update_layers_cache`, `_cogl_pipeline_equal`, `_cogl_pipeline_hash`, `_cogl_pipeline_find_equivalent_parent`, weak copy machinery, backend vtable globals.
- **Dependencies:** Pipeline/layer/state private modules, context/journal/texture/snippet internals, GLib/GObject, GLSL backend private headers.
- **Integration role:** Orchestrator for nearly all pipeline lifecycle and render-state coherency behavior; central for batching/journal state comparisons.
- **Risks:** High complexity around weak pipelines and reparenting; cache invalidation must be exact. Hash/equality correctness depends on matching comparator/hash function tables. In layer hash init, vertex-snippet index is wired to point-sprite hash function, which appears suspicious and worth verification.
- **Study notes:** Read in this order: object lifecycle → pre-change/COW path → layer cache/update path → equality/hash path.

## `sources/desktop/mutter/cogl/cogl/cogl-pipeline.h`
- **Purpose:** Public `CoglPipeline` type and core API (create/copy, layer iteration, uniform location lookup, capabilities, static naming).
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, `cogl_pipeline_new/copy`, `CoglPipelineLayerCallback`, `cogl_pipeline_get_uniform_location`, capability query APIs.
- **Dependencies:** Public context/types/snippet headers and GObject.
- **Integration role:** Stable external facade over internals in `cogl-pipeline.c` and `cogl-pipeline-state.c`.
- **Risks:** `cogl_pipeline_get_uniform_location` docs emphasize context-global IDs (not OpenGL-style `-1` semantics), which can surprise users expecting per-program lookup behavior.

## `sources/desktop/mutter/cogl/cogl/cogl-pixel-buffer-private.h`
- **Purpose:** Private class layout for `CoglPixelBuffer` as a thin subclass of `CoglBuffer`.
- **Important symbols/config:** `_CoglPixelBuffer` and class structs embedding `CoglBuffer`/`CoglBufferClass`.
- **Dependencies:** `cogl-buffer-private.h`, GLib.
- **Integration role:** Internal type declaration used by pixel-buffer implementation and type system.

## `sources/desktop/mutter/cogl/cogl/cogl-pixel-buffer.c`
- **Purpose:** Implements `CoglPixelBuffer` type and constructor helper.
- **Important symbols/config:** `cogl_pixel_buffer_new(context,size,data)` creates buffer with default target `COGL_BUFFER_BIND_TARGET_PIXEL_UNPACK` and static update hint, optionally uploads initial data.
- **Dependencies:** context/driver buffer-impl creation, `cogl_buffer_set_data`.
- **Integration role:** Provides upload-side pixel buffer object used for texture/data transfer paths.
- **Risks:** Constructor returns `NULL` on initial upload failure after cleanup; callers must handle nullability and backend allocation failures.

