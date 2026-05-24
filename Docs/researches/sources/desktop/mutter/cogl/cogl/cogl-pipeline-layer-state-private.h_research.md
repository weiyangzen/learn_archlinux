# Research: sources/desktop/mutter/cogl/cogl/cogl-pipeline-layer-state-private.h

Source group: `group-011546-d9152b311bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/cogl/cogl/cogl-list.h`
- **Purpose:** Intrusive doubly-linked list utility (Wayland-style) used across Cogl internals.
- **Important symbols/config:** `CoglList`, `_cogl_list_init/insert/remove/empty/insert_list`, `_cogl_container_of`, `_cogl_list_for_each`, `_cogl_list_for_each_safe`.
- **Dependencies:** `<stddef.h>` for `offsetof`; macro-heavy pointer arithmetic.
- **Integration role:** Foundation container for internal queues/chains (memory stacks, onscreen event queues, etc.) without heap overhead per node.
- **Risks:** Unsafe if element type/member is wrong; no type safety; caller must ensure list head init and lifetime correctness.
- **Study notes:** Treat as intrusive list API: each payload struct embeds a `CoglList` link node.

### `sources/desktop/mutter/cogl/cogl/cogl-macros.h`
- **Purpose:** Publicly visible macro definitions for symbol export and deprecation annotations.
- **Important symbols/config:** Include guard policy (`__COGL_H_INSIDE__`/`COGL_COMPILATION`), `COGL_DEPRECATED`, `COGL_DEPRECATED_FOR`, `COGL_EXPORT`, `COGL_EXPORT_TEST`.
- **Dependencies:** Compiler feature detection (`__GNUC__`, `_MSC_VER`, `_MSC_FULL_VER`), fallback to `G_DEPRECATED`.
- **Integration role:** Ensures ABI symbol visibility and compiler diagnostics consistency across toolchains.
- **Risks:** Attribute support differs by compiler/version; deprecation warnings can be globally disabled.
- **Study notes:** `COGL_EXPORT*` currently maps to default visibility `extern`, not platform-abstracted here.

### `sources/desktop/mutter/cogl/cogl/cogl-magazine-private.h`
- **Purpose:** Private fixed-size chunk allocator front-end over `CoglMemoryStack`.
- **Important symbols/config:** `CoglMagazine`, `CoglMagazineChunk`, `_cogl_magazine_new`, inline `_cogl_magazine_chunk_alloc/free`.
- **Dependencies:** `glib.h`; `cogl-memory-stack-private.h`.
- **Integration role:** Fast allocation/free path for uniform-sized internal objects (e.g., matrix entries).
- **Risks:** No thread-safety; freelist discipline required; freed chunk memory is reused as list node.
- **Study notes:** Free path is O(1) LIFO freelist push; no per-chunk release to system.

### `sources/desktop/mutter/cogl/cogl/cogl-magazine.c`
- **Purpose:** Constructor/setup logic for `CoglMagazine`.
- **Important symbols/config:** `ROUND_UP_8`, `_cogl_magazine_new`.
- **Dependencies:** GLib allocators (`g_new0`), `_cogl_memory_stack_new`.
- **Integration role:** Normalizes chunk size to at least `sizeof(CoglMagazineChunk)` and 8-byte alignment, pre-sizing memory stack.
- **Risks:** No destroy/shrink in this unit; memory growth is monotonic by design.
- **Study notes:** `initial_chunk_count` only influences initial stack size, not a prebuilt freelist.

### `sources/desktop/mutter/cogl/cogl/cogl-matrix-stack-private.h`
- **Purpose:** Internal representation of matrix stack entries and cache metadata.
- **Important symbols/config:** `CoglMatrixOp` enum, entry structs (`Translate/Rotate/Scale/Load/Save/...`), `CoglMatrixEntryFull`, `CoglMatrixEntryCache`.
- **Dependencies:** public matrix stack API, `CoglContext`, `CoglFramebuffer`, Graphene types.
- **Integration role:** Defines immutable DAG node schema used by runtime matrix composition and cache checks.
- **Risks:** Tagged-union style relies on correct `op`; misuse causes invalid casts.
- **Study notes:** `COGL_MATRIX_OP_SAVE` carries cached composed matrix for subtree reuse.

### `sources/desktop/mutter/cogl/cogl/cogl-matrix-stack.c`
- **Purpose:** Full matrix stack implementation: mutation operations, reference management, composition, cache update logic.
- **Important symbols/config:** `cogl_matrix_stack_*`, `cogl_matrix_entry_*`, `_cogl_matrix_stack_push_*`, `_cogl_matrix_entry_cache_*`, static `cogl_matrix_stack_magazine`.
- **Dependencies:** GLib object/type system, Graphene math, `CoglMagazine`, context identity entry.
- **Integration role:** Core transform tracking for scene traversal with immutable entries shared via parent chains and ref-counting.
- **Risks:** No locking; reference correctness is critical; `pop` assumes valid matching `SAVE` ancestry.
- **Study notes:** `load/set/frustum` use replacement optimization to avoid unbounded chain growth between saves; `calculate_translation` fast-path only succeeds for translation-only divergence.

### `sources/desktop/mutter/cogl/cogl/cogl-matrix-stack.h`
- **Purpose:** Public API/docs for matrix stack and matrix entries.
- **Important symbols/config:** `CoglMatrixStack`, `CoglMatrixEntry`, full transform API, entry comparison/introspection (`calculate_translation`, `is_identity`, ref/unref).
- **Dependencies:** Graphene and Cogl context types.
- **Integration role:** Exposes hierarchical transform model to callers while preserving immutability semantics.
- **Risks:** Returned `CoglMatrixEntry*` is ref-counted but not `GObject`; caller must use dedicated ref/unref APIs.
- **Study notes:** `cogl_matrix_stack_get`/`cogl_matrix_entry_get` may return direct internal matrix pointer for caching-friendly consumers.

### `sources/desktop/mutter/cogl/cogl/cogl-memory-stack-private.h`
- **Purpose:** Private interface for grow-only bump allocator.
- **Important symbols/config:** Opaque `CoglMemoryStack`, `_cogl_memory_stack_new`, `_cogl_memory_stack_alloc`.
- **Dependencies:** `glib.h`.
- **Integration role:** Low-level allocator backing higher-level pools like `CoglMagazine`.
- **Risks:** No free API here; lifecycle handled externally.
- **Study notes:** API intentionally minimal: create + allocate only.

### `sources/desktop/mutter/cogl/cogl/cogl-memory-stack.c`
- **Purpose:** Grow-only sub-stack allocator implementation with doubling strategy.
- **Important symbols/config:** `CoglMemorySubStack`, list of substacks, `_cogl_memory_stack_add_sub_stack`, `_cogl_memory_stack_alloc`.
- **Dependencies:** GLib memory helpers; `cogl-list` intrusive list.
- **Integration role:** Extremely cheap sequential allocations for transient/internal object pools.
- **Risks:** No random free; potential retained memory growth; allocator state must not be concurrently mutated.
- **Study notes:** On exhaustion, scans later substacks for a large-enough reusable block before allocating a bigger one.

### `sources/desktop/mutter/cogl/cogl/cogl-meta-texture.c`
- **Purpose:** Implements region iteration over meta-textures, including repeat/clamp emulation and slice mapping.
- **Important symbols/config:** `cogl_texture_foreach_in_region`, clamp helpers (`foreach_clamped_region`, `clamp_s_cb`, `clamp_t_cb`), padded-grid repeat logic (`create_grid_and_repeat_cb`).
- **Dependencies:** `CoglTexture` class vfunc `foreach_sub_texture_in_region`, spans helper, wrap modes, math/string utils.
- **Integration role:** Bridges high-level textures (atlas/sub/sliced) to low-level texture slices for draw batching and wrap-behavior emulation.
- **Risks:** Coordinate transform complexity; flipped coordinates and clamp edge handling are easy bug surfaces.
- **Study notes:** Converts to pixel-space for span logic, then renormalizes before user callback; repeats are batched by slice to improve draw batching potential.

### `sources/desktop/mutter/cogl/cogl/cogl-meta-texture.h`
- **Purpose:** Public contract for iterating low-level textures composing a high-level texture region.
- **Important symbols/config:** `CoglTextureForeachCallback`, `cogl_texture_foreach_in_region`.
- **Dependencies:** pipeline wrap mode enums and `CoglTexture`.
- **Integration role:** API used by higher-level drawing paths to manually resolve meta-texture composition.
- **Risks:** Callers must understand low-level vs meta coordinate spaces and wrap semantics.
- **Study notes:** Explicitly documents that low-level APIs don’t auto-handle meta-textures.

### `sources/desktop/mutter/cogl/cogl/cogl-mutter.h`
- **Purpose:** Tiny mutter-facing Cogl header exposing initialization entrypoint.
- **Important symbols/config:** `cogl_init(void)`.
- **Dependencies:** `cogl-macros.h` for export visibility.
- **Integration role:** Minimal API seam likely used by Mutter integration/bootstrap.
- **Risks:** No context in this file on idempotence/threading of init.
- **Study notes:** This header is intentionally narrow versus broader `cogl.h` surfaces.

### `sources/desktop/mutter/cogl/cogl/cogl-offscreen-private.h`
- **Purpose:** Private offscreen creation flags and internal constructor declarations.
- **Important symbols/config:** `CoglOffscreenFlags`, `CoglOffscreenAllocateFlags`, `_cogl_offscreen_new_with_texture_full`, `cogl_offscreen_get_texture_level`.
- **Dependencies:** public offscreen API.
- **Integration role:** Extends public offscreen creation with internal flags and mip-level targeting.
- **Risks:** Internal flags must stay aligned with framebuffer allocation behavior.
- **Study notes:** Private constructor can disable depth/stencil allocation.

### `sources/desktop/mutter/cogl/cogl/cogl-offscreen.c`
- **Purpose:** `CoglOffscreen` GObject/Framebuffer implementation for texture-backed rendering targets.
- **Important symbols/config:** `_cogl_offscreen_new_with_texture_full`, `cogl_offscreen_new_from_formats`, `cogl_offscreen_allocate`, `is_y_flipped=TRUE`.
- **Dependencies:** framebuffer internals, texture allocation/query APIs, context/driver config.
- **Integration role:** Creates FBO-backed framebuffers attached to textures, including format fallback probing.
- **Risks:** Rejects sliced textures; allocation failures bubble via `GError`; ownership/lazy allocation semantics must be respected.
- **Study notes:** Constructor associates framebuffer with texture before size known; actual texture allocation occurs later.

### `sources/desktop/mutter/cogl/cogl/cogl-offscreen.h`
- **Purpose:** Public API for texture-backed offscreen framebuffers.
- **Important symbols/config:** `CoglOffscreen` type, `cogl_offscreen_new_with_texture`, `cogl_offscreen_new_from_formats`, `cogl_offscreen_get_texture`.
- **Dependencies:** framebuffer, texture, context/pixelformat types.
- **Integration role:** External entrypoint for render-to-texture workflows.
- **Risks:** Caller must handle lazy allocation/runtime failures through explicit `cogl_framebuffer_allocate` if needed.
- **Study notes:** Documentation emphasizes low-level texture requirement (not meta/sliced textures).

### `sources/desktop/mutter/cogl/cogl/cogl-onscreen-private.h`
- **Purpose:** Private structures for onscreen queued events/dirty notifications and internal hooks.
- **Important symbols/config:** `CoglOnscreenEvent`, `CoglOnscreenQueuedDirty`, `_cogl_onscreen_notify_*`, frame-info queue helpers.
- **Dependencies:** framebuffer, closure list, intrusive list, `MtkRectangle`.
- **Integration role:** Internal plumbing between winsys callbacks, event queues, and public frame callback API.
- **Risks:** Queue ordering and lifetime management are manual.
- **Study notes:** Dirty and frame events are queued separately via context-owned lists.

### `sources/desktop/mutter/cogl/cogl/cogl-onscreen.c`
- **Purpose:** Onscreen framebuffer implementation: swap paths, frame event tracking, dirty dispatch, callbacks.
- **Important symbols/config:** `CoglOnscreenPrivate`, `cogl_onscreen_swap_*`, `cogl_onscreen_direct_scanout`, `_cogl_dispatch_onscreen_cb`, frame callback add/remove.
- **Dependencies:** framebuffer/context/renderer internals, closure list, `GQueue`, winsys feature checks.
- **Integration role:** Core frame lifecycle manager for presentation and compositor synchronization.
- **Risks:** Feature-dependent behavior (synthetic sync/complete events when winsys lacks support); strict queue/ref handling required.
- **Study notes:** Swap paths flush journal and discard depth/stencil each frame; frame counter increments on successful presentation flow.

### `sources/desktop/mutter/cogl/cogl/cogl-onscreen.h`
- **Purpose:** Public onscreen framebuffer and frame-event API.
- **Important symbols/config:** `CoglOnscreenClass` virtuals, swap/damage/buffer-age/direct-scanout APIs, `CoglFrameEvent`, frame callback registration.
- **Dependencies:** context/framebuffer/frame-info and `MtkRegion`.
- **Integration role:** Application-facing presentation control and frame timing/synchronization hooks.
- **Risks:** Correct use depends on winsys capabilities; buffer age can be 0 (undefined contents).
- **Study notes:** Documentation strongly promotes damage + buffer-age incremental rendering strategy.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-cache-private.h`
- **Purpose:** Test-visible/private accessors to internals of `CoglPipelineCache`.
- **Important symbols/config:** `cogl_pipeline_cache_get_fragment_hash`, `cogl_pipeline_cache_get_combined_hash` (`COGL_EXPORT_TEST`).
- **Dependencies:** macros, pipeline hash table types.
- **Integration role:** Enables inspection/testing of cache internals without exposing them in primary public API.
- **Risks:** Tight coupling to cache layout.
- **Study notes:** No mutators here, only hash table accessors.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-cache.c`
- **Purpose:** Creates and manages pipeline template caches for vertex, fragment, and combined codegen state.
- **Important symbols/config:** `_cogl_pipeline_cache_new/free`, `_get_*_template`, three `CoglPipelineHashTable` members.
- **Dependencies:** context/pipeline internals, hash table module.
- **Integration role:** Central dedup layer to reduce shader/program template proliferation.
- **Risks:** Correctness depends on accurate state masks from codegen-state selectors.
- **Study notes:** Combined cache hashes union of vertex+fragment relevant state bits.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-cache.h`
- **Purpose:** Internal-facing cache API and `CoglPipelineCacheEntry` contract.
- **Important symbols/config:** `CoglPipelineCacheEntry { pipeline, usage_count }`, template getter declarations.
- **Dependencies:** `cogl-pipeline.h`, `CoglContext` (via declarations).
- **Integration role:** Shared abstraction used by pipeline compilation/codegen paths.
- **Risks:** `usage_count` drives pruning eligibility; consumers must maintain it correctly.
- **Study notes:** Entry stores canonicalized deep-copied pipeline template.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-debug.c`
- **Purpose:** Debug-only graph dumping of pipeline/layer trees to DOT format.
- **Important symbols/config:** `_cogl_debug_dump_pipelines_dot_file`, recursive `dump_layer_cb`/`dump_pipeline_cb`.
- **Dependencies:** pipeline/layer internals, debug flags, GLib string/file helpers.
- **Integration role:** Diagnostic aid for ancestry/differences/refcount analysis during development or GDB sessions.
- **Risks:** Traversal assumes internal tree consistency; intended for debugging, not production paths.
- **Study notes:** Includes conditional breadcrumb info under `COGL_ENABLE_DEBUG`.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-hash-table.c`
- **Purpose:** Hash-table backend for pipeline template deduplication with aging/pruning.
- **Important symbols/config:** `CoglPipelineHashTableEntry`, `_cogl_pipeline_hash_table_init/get/destroy`, `prune_old_pipelines`.
- **Dependencies:** pipeline hash/equality/deep-copy internals, GLib `GHashTable`/queues/lists.
- **Integration role:** Core cache lookup/insert path used by pipeline cache module.
- **Risks:** Hash/equality must stay consistent with selected state masks; pruning heuristics can affect hit rate/perf.
- **Study notes:** Warns when unique pipeline count gets unusually high (50); prunes half of unused oldest entries when table outgrows expected minimum.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-hash-table.h`
- **Purpose:** Struct/API definition for hash tables keyed by selected pipeline state subsets.
- **Important symbols/config:** `CoglPipelineHashTable` fields (`n_unique_pipelines`, `expected_min_size`, `main_state`, `layer_state`, `table`), init/get/destroy APIs.
- **Dependencies:** `cogl-pipeline-cache.h`.
- **Integration role:** Shared substrate under `CoglPipelineCache`.
- **Risks:** Public struct fields are mutable internally; misuse can desync pruning/accounting.
- **Study notes:** State masks at init time define both hash and equality dimensions.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-layer-private.h`
- **Purpose:** Internal layer object model, state bit taxonomy, and layer-management helpers.
- **Important symbols/config:** `CoglPipelineLayer` struct, state enums/masks, `CoglPipelineLayerBigState`, authority/compare/copy/prune APIs.
- **Dependencies:** pipeline/texture/snippet/sampler internals, Graphene, GLib.
- **Integration role:** Defines copy-on-write layered state graph used by pipeline system.
- **Risks:** Complex ancestry and sparse-state authority model can regress if differences masks are mishandled.
- **Study notes:** Splits frequent small state from infrequent `big_state` to reduce memory overhead.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-layer-state-private.h`
- **Purpose:** Private declarations for layer-state setters/comparators/hashers.
- **Important symbols/config:** `_cogl_pipeline_set_layer_unit`, `*_equal` comparators, `*_hash_*_state` functions per state group.
- **Dependencies:** public layer-state enums and pipeline-private types.
- **Integration role:** Contract used by pipeline state management and hash computation machinery.
- **Risks:** Function set must stay synchronized with state enum additions/removals.
- **Study notes:** Provides per-state granularity needed for selective hashing and authority resolution.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-layer-state.c`
- **Purpose:** Implementation of layer-level pipeline state mutation/query/equality/hash behavior.
- **Important symbols/config:** texture/sampler/wrap/filter/combine/matrix/point-sprite/snippet setters; authority fallback optimization; hash/equal helpers.
- **Dependencies:** blend-string compiler, sampler cache, snippet utils, texture internals, pipeline internals.
- **Integration role:** Main write-path for per-layer pipeline state with copy-on-write and ancestry pruning semantics.
- **Risks:** Getter functions may instantiate layers (`FIXME` comments); many paths depend on correct pre-change notification and differences mask maintenance.
- **Study notes:** Uses authority comparison to avoid redundant overrides and collapse back to parent authority when new value matches ancestor.

### `sources/desktop/mutter/cogl/cogl/cogl-pipeline-layer-state.h`
- **Purpose:** Public API/docs for configuring per-layer texture behavior in `CoglPipeline`.
- **Important symbols/config:** `CoglPipelineFilter`, `CoglPipelineWrapMode`, APIs for texture assignment, combine, constants, matrix, filters, wrap, point sprites, snippets.
- **Dependencies:** pipeline/color/texture public headers.
- **Integration role:** External control surface for texturing and layer compositing state.
- **Risks:** Some settings are constrained by backend support and can fail (`GError` paths); wrap/filter choices affect sampling artifacts/perf.
- **Study notes:** Rich docs map high-level blend-string syntax to internal combine behavior and usage patterns.

