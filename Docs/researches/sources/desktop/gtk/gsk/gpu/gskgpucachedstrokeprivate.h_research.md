# Research: sources/desktop/gtk/gsk/gpu/gskgpucachedstrokeprivate.h

Source group: `group-010500-561b7bf3b41c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gsk/gpu/gskatlasallocator.c`
- **Purpose:** In-memory rectangle atlas allocator used by GPU caches; manages split/merge of atlas regions and tracks per-slot user data.
- **Key symbols/config:** `GskAtlasSlotType` state machine (`FREE/FREELIST/EMPTY/CONTAINER/USED`), `GskAtlasSlot`, `N_EMPTYLISTS=8`, size-bucketed empty lists via `get_emptylist_for_size()`.
- **Dependencies:** GLib (`gsize`, asserts, alloc), Cairo rects, generated array helper (`gdkarrayimpl.c`).
- **Integration role:** Backing allocator for `GskGpuCachedAtlas`; allocation returns slot index, deallocation merges neighbors/parents, iterators expose live (`USED`) slots.
- **Risks/study notes:** Complex merge invariants (`prev/next/first_child`) are correctness-critical; debug dump is compiled out (`#if 0`), so corruption is harder to diagnose at runtime.

### `sources/desktop/gtk/gsk/gpu/gskatlasallocatorprivate.h`
- **Purpose:** Private API for atlas allocator lifecycle, allocate/free, area lookup, per-slot user data, and iteration.
- **Key symbols:** Opaque `GskAtlasAllocator`, iterator alias `GskAtlasAllocatorIter`, `gsk_atlas_allocator_*` API.
- **Integration role:** Consumed by atlas cache layer (`gskgpucachedatlas.c`).
- **Risk/study note:** Contract is slot-index based; callers must only pass `USED` slots for area/user-data operations.

### `sources/desktop/gtk/gsk/gpu/gskglbuffer.c`
- **Purpose:** OpenGL implementations of generic GPU buffers: persistent mapped and CPU-copied upload modes.
- **Key symbols/config:** Base `GskGLBuffer` (`target`, `buffer_id`, `data`); subclasses `GskGLMappedBuffer` (uses `glBufferStorage + glMapBufferRange`) and `GskGLCopiedBuffer` (CPU memory + `glBufferSubData` on unmap).
- **Dependencies:** OpenGL buffer APIs, GObject type system, `GskGpuBuffer` virtual map/unmap interface.
- **Integration role:** Frame code chooses mapped vs copied based on GL feature support.
- **Risks/study notes:** No explicit GL error handling/map failure checks; mapped finalize unmaps blindly.

### `sources/desktop/gtk/gsk/gpu/gskglbufferprivate.h`
- **Purpose:** Private type declarations and constructors for GL buffer variants.
- **Key symbols:** `GSK_TYPE_GL_BUFFER`, `GSK_TYPE_GL_MAPPED_BUFFER`, `GSK_TYPE_GL_COPIED_BUFFER`, bind helpers.
- **Integration role:** Used by GL frame submission and buffer creation paths.

### `sources/desktop/gtk/gsk/gpu/gskgldevice.c`
- **Purpose:** GL backend implementation of `GskGpuDevice`: image factory, GL context currenting, sampler setup, format capability resolution.
- **Key symbols/config:** `sampler_ids[]` for `GskGpuSampler`; `gsk_gl_device_get_for_display()` validates GL/GLES 3.0+, reads `GL_MAX_TEXTURE_SIZE`, `GL_UNIFORM_BUFFER_OFFSET_ALIGNMENT`.
- **Dependencies:** GDK GL context/display internals, GL APIs, memory-format helpers/swizzle/shader-op metadata.
- **Integration role:** Central GL capability broker for renderer/frame/image/pipeline layers.
- **Risks/study notes:** Uses display object data key `"-gsk-gl-device"` as singleton cache; format fallback logic is robust but assumes fallback set always resolves (`g_assert_not_reached` otherwise).

### `sources/desktop/gtk/gsk/gpu/gskgldeviceprivate.h`
- **Purpose:** Private GL-device API surface.
- **Key symbols:** device getter per display, feature queries, sampler ID retrieval, `gsk_gl_device_find_gl_format()`.
- **Integration role:** Consumed by GL image/pipeline/frame code.

### `sources/desktop/gtk/gsk/gpu/gskglframe.c`
- **Purpose:** GL execution frame: resource creation, texture upload interop, command submission, sync/fence management, VAO reuse per shader op class.
- **Key symbols/config:** `GskGLFrame` (`sync`, `next_texture_slot`, `vaos`), `gsk_gl_frame_submit()` loop over op chain with `GskGLCommandState`.
- **Dependencies:** GL sync/fbo/vao APIs, GDK texture interop (GL texture, dmabuf, D3D12 paths), pipeline/buffer/image modules.
- **Integration role:** Per-frame execution engine for GL renderer.
- **Risks/study notes:** `gsk_gl_frame_write_texture_vertex_data()` is empty stub; `create_storage_buffer()` currently uses `GL_UNIFORM_BUFFER` target (naming/intent worth verifying).

### `sources/desktop/gtk/gsk/gpu/gskglframeprivate.h`
- **Purpose:** Private GL frame type and program/VAO binding helper declaration.
- **Key symbol:** `gsk_gl_frame_use_program()`.

### `sources/desktop/gtk/gsk/gpu/gskglimage.c`
- **Purpose:** GL-backed `GskGpuImage` creation/binding/lifetime, including backbuffer wrapper, owned textures, and imported external textures/memory/semaphores.
- **Key symbols/config:** `texture_id[3]` multi-plane support, optional `memory_id[3]`/`semaphore_id`, lazy `framebuffer_id`, `owns_texture` bit.
- **Dependencies:** GL texture/fbo/memory-object/semaphore APIs, memory-format/shader-plane/swizzle helpers, GL device format finder.
- **Integration role:** Core image abstraction for uploads/offscreen/backbuffer and cross-API imports.
- **Risks/study notes:** FBO completeness errors only logged (render may continue broken); conversion/flag handling differs for imported textures vs newly created textures.

### `sources/desktop/gtk/gsk/gpu/gskglimageprivate.h`
- **Purpose:** Private constructors and GL-image utility API.
- **Key symbols:** `gsk_gl_image_new*`, framebuffer/texture bind helpers, GL format/introspection getters, ownership-steal API.

### `sources/desktop/gtk/gsk/gpu/gskglpipeline.c`
- **Purpose:** GL shader program compilation/linking and cache keyed by op class + shader flags + color states + variation.
- **Key symbols/config:** `GskGLPipeline` cached object, preamble generation (`#define GSK_FLAGS`, `GSK_COLOR_STATES`, extension defines), `pipeline_cache` hash/equal.
- **Dependencies:** GL shader/program APIs, GResource shader source lookup, GPU cache/cached framework, profiler/debug helpers.
- **Integration role:** Used by frame program binding to avoid recompilation and set fixed sampler uniforms.
- **Risks/study notes:** On fragment compile failure, already-compiled vertex shader is not deleted in this function path (resource leak risk); heavy use of `g_assert_not_reached` for impossible states.

### `sources/desktop/gtk/gsk/gpu/gskglpipelineprivate.h`
- **Purpose:** Private cache lifecycle and `use` entrypoint for GL pipelines.
- **Integration role:** Called from cache init/dispose and frame draw paths.

### `sources/desktop/gtk/gsk/gpu/gskglrenderer.c`
- **Purpose:** Public GL renderer implementation over generic GPU renderer; creates GL context/device/frame pipeline.
- **Key symbols/config:** `gsk_gl_renderer_create_context()` requires GL 3.3 (desktop), feature-based optimization mask (`DUAL_BLEND` disable when unsupported).
- **Dependencies:** GDK draw/gl context APIs, GL device/frame/image modules.
- **Integration role:** Top-level renderer used by GTK scene graph (`GskRenderer`).
- **Risks/study notes:** Includes deprecated `GskNglRenderer` shim that intentionally fails realize with guidance message.

### `sources/desktop/gtk/gsk/gpu/gskglrenderer.h`
- **Purpose:** Public API for GL renderer type and constructors.
- **Key symbols:** `gsk_gl_renderer_new()`, deprecated `gsk_ngl_renderer_new()`.
- **Integration role:** External entrypoint for GL renderer creation.

### `sources/desktop/gtk/gsk/gpu/gskgpublendop.c`
- **Purpose:** GPU command op that sets blend mode in command stream (GL and optional Vulkan state).
- **Key symbols:** `GskGpuBlendOp`, enum mapping to GL blend state/function.
- **Dependencies:** GPU op/frame infra; GL blend APIs.
- **Integration role:** Inserted in op chains before draw ops to configure blending.
- **Risks/study notes:** Some modes rely on dual-source blend factors (`GL_SRC1_ALPHA`) and therefore backend capability constraints upstream.

### `sources/desktop/gtk/gsk/gpu/gskgpublendopprivate.h`
- **Purpose:** Private declaration for blend op emission.
- **Key symbol:** `gsk_gpu_blend_op()`.

### `sources/desktop/gtk/gsk/gpu/gskgpublitop.c`
- **Purpose:** GPU blit op between source/destination images with linear/nearest filtering.
- **Key symbols/config:** `GskGpuBlitOp`, GL path uses `glBlitFramebuffer`, handles Y-flip via `state->flip_y`.
- **Dependencies:** GPU op/frame infra; GL image framebuffer binding; Vulkan path when enabled.
- **Integration role:** Used for copies/scales between render targets.
- **Risks/study notes:** Requires source `GSK_GPU_IMAGE_BLIT` and destination renderable; scissor temporarily disabled during blit.

### `sources/desktop/gtk/gsk/gpu/gskgpublitopprivate.h`
- **Purpose:** Private blit filter enum and op API.
- **Key symbols:** `GskGpuBlitFilter` (`NEAREST/LINEAR`), `gsk_gpu_blit_op()`.

### `sources/desktop/gtk/gsk/gpu/gskgpubuffer.c`
- **Purpose:** Backend-agnostic `GskGpuBuffer` base class with size bookkeeping and map/unmap virtual dispatch.
- **Key symbols/config:** private `size`; profiler counter `buffer-uploads` increments by `used` bytes on unmap.
- **Dependencies:** GObject, GDK profiler.
- **Integration role:** Base class for GL/Vulkan buffer implementations.

### `sources/desktop/gtk/gsk/gpu/gskgpubufferprivate.h`
- **Purpose:** Private type/class declaration for GPU buffers.
- **Key symbols:** virtuals `map/unmap`, setup/get_size/map/unmap APIs.

### `sources/desktop/gtk/gsk/gpu/gskgpucache.c`
- **Purpose:** Central GPU cache manager for textures, atlases, glyph/fill/stroke/tile entries, and backend-specific caches (GL pipeline/Vulkan caches).
- **Key symbols/config:** linked list of `GskGpuCached`, per-class GC via `should_collect`, atlas policy (`ATLAS_SIZE=1024`, `MAX_ATLAS_ITEM_SIZE=256`), dead-texture atomics.
- **Dependencies:** many cache subclasses, device/frame/image modules, GDK texture/color/profiler helpers.
- **Integration role:** Shared cache object owned by device; queried/updated during render and periodic GC.
- **Risks/study notes:** Threading model relies on atomic-only access in weak-ref callbacks; non-default color states bypass texture hash caching in some paths.

### `sources/desktop/gtk/gsk/gpu/gskgpucached.c`
- **Purpose:** Shared helpers for cached entries: age check, stale propagation, no-op stats printer.
- **Key symbol:** `gsk_gpu_cached_is_old()`.
- **Risk/study note:** `cache_timeout < 0` returns `-1` (truthy), which can mark items “old”; behavior should be reviewed against “disable GC” semantics.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedatlas.c`
- **Purpose:** Cache object representing one atlas texture + allocator; owns atlas occupancy/stale accounting and per-item lifecycle.
- **Key symbols/config:** `used_pixels/stale_pixels`, queue membership in `atlas_queue`, purge-stale-on-allocation-failure strategy.
- **Dependencies:** atlas allocator, cache/cached base, device image creation.
- **Integration role:** Allocation backend for atlas-eligible cached artifacts (glyph/fill/stroke/tile-like small assets).
- **Risks/study notes:** Finalization recursively frees child cached items by iterating allocator; relies on consistent deallocation bookkeeping.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedatlasprivate.h`
- **Purpose:** Private atlas cache API.
- **Key symbols:** init/finish cache, atlas creation, item create/deallocate, stale accounting hook.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedfill.c`
- **Purpose:** Cached rasterized fill masks keyed by path, fill rule, scale, and subpixel phase.
- **Key symbols/config:** `GskGpuCachedFill`; subpixel quantization via `mod_subpixel()` and transform-category-based grid choice; atlas-first then standalone upload-image fallback.
- **Dependencies:** path/transform/rect helpers, cairo upload op, color-state conversion helpers.
- **Integration role:** Avoids rerasterizing repeated fill geometry.
- **Risks/study notes:** Hash uses quantized floats; collisions handled by equality but key stability depends on exact float values for `sx/sy`.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedfillprivate.h`
- **Purpose:** Private lookup/cache lifecycle API for fill masks.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedglyph.c`
- **Purpose:** Cached glyph mask rasterization keyed by font/glyph/subpixel flags/scale.
- **Key symbols/config:** `GskGpuGlyphLookupFlags` encodes quarter-pixel x/y offsets; atlas allocation with 1px padding and cairo/pango draw callback.
- **Dependencies:** Pango/Cairo, upload op, cache/device/image modules.
- **Integration role:** Core text rendering acceleration through glyph reuse.
- **Risks/study notes:** Cache-hit path returns `cache->image` without extra ref (unlike fill/stroke lookup patterns); ownership contract should be verified by callers.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedglyphprivate.h`
- **Purpose:** Private glyph lookup flags and API declarations.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedprivate.h`
- **Purpose:** Internal base types for all cached objects and per-cache private tables/queues.
- **Key symbols:** `GskGpuCachedClass`, `GskGpuCached` fields (`atlas`, list links, `timestamp`, `stale`, `pixels`), `GskGpuCachePrivate`.
- **Integration role:** Structural backbone enabling shared GC, stats, and cache-specific registries.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedstroke.c`
- **Purpose:** Cached stroke mask rasterization (path + full stroke style + scale/subpixel phase).
- **Key symbols/config:** `GskGpuCachedStroke`, stroke-specific hash/equality, same atlas-first strategy as fill.
- **Dependencies:** stroke/path/transform helpers, cairo upload op, cache/device/image modules.
- **Integration role:** Reuses expensive stroke rasterization across frames.
- **Risks/study notes:** Hash intentionally ignores dash pattern comment-wise, but equality uses full `gsk_stroke_equal`; may increase hash collisions under many dashed variants.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedstrokeprivate.h`
- **Purpose:** Private stroke cache init/finish/lookup API.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedtile.c`
- **Purpose:** Cache for tiled texture LOD images keyed by source texture + LOD/filter/tile ID.
- **Key symbols/config:** atomic `use_count` invalidation heuristic (`<2` means original texture gone), weak-ref destroy callback tracks dead pixels.
- **Dependencies:** cache base/image APIs, GDK color state.
- **Integration role:** Supports tiled rendering/mip workflows with reuse and GC aging.
- **Risks/study notes:** Lifetime correctness depends on weak-ref callback timing and atomic counters.

### `sources/desktop/gtk/gsk/gpu/gskgpucachedtileprivate.h`
- **Purpose:** Private API for tile cache lookup/store and lifecycle hooks.

### `sources/desktop/gtk/gsk/gpu/gskgpucacheprivate.h`
- **Purpose:** Private `GskGpuCache` type API: creation, GC control, dead-texture stats, texture image cache access, private accessor.
- **Integration role:** Used by device and rendering subsystems to drive cache behavior.

### `sources/desktop/gtk/gsk/gpu/gskgpuclearop.c`
- **Purpose:** GPU op for rectangular color clear.
- **Key symbols/config:** stores rect + RGBA; GL path temporarily overrides scissor, performs `glClear`, restores previous scissor.
- **Dependencies:** GPU op/frame infra; GL clear/scissor APIs; optional Vulkan path.
- **Integration role:** Command-stage operation in render passes.
- **Risks/study notes:** Assumes color buffer clear only (no depth/stencil handling here).

### `sources/desktop/gtk/gsk/gpu/gskgpuclearopprivate.h`
- **Purpose:** Private declaration for clear op emission.

### `sources/desktop/gtk/gsk/gpu/gskgpuclip.c`
- **Purpose:** Clip state model and transformations/intersections for GPU rendering.
- **Key symbols/config:** clip complexity enum (`ALL_CLIPPED/NONE/CONTAINED/RECT/ROUNDED`), operations for intersect/transform/scale/containment/shader-clip selection.
- **Dependencies:** rounded-rect/rect math helpers, transforms, dihedral mapping.
- **Integration role:** Decides whether clipping is trivial, scissorable, or shader-based.
- **Risks/study notes:** `transform()` only supports identity/translate/affine categories; returns `FALSE` for general 2D/3D/unknown transforms, so callers need fallback paths.

### `sources/desktop/gtk/gsk/gpu/gskgpuclipprivate.h`
- **Purpose:** Private clip struct and API declarations used by render ops/state setup.

### `sources/desktop/gtk/gsk/gpu/gskgpucolorstatesprivate.h`
- **Purpose:** Inline packing/unpacking and selection helpers for dual color-state shader parameters.
- **Key symbols/config:** bit layout constants (`OUTPUT_SHIFT`, `ALT_SHIFT`, premultiplied bits), create/get helpers.
- **Dependencies:** GDK default color state arrays and equality checks.
- **Integration role:** Compact key used by shader pipeline cache and shader preprocessor macros.
- **Risks/study notes:** Assumes default color-state IDs fit bit mask; comments note ID `0` special-case assumptions.

### `sources/desktop/gtk/gsk/gpu/gskgpudevice.c`
- **Purpose:** Backend-agnostic GPU device base: cache ownership/GC policy, display and limits setup, virtual dispatch for image creation/context currenting.
- **Key symbols/config:** `CACHE_TIMEOUT` default 15s, env override `GSK_CACHE_TIMEOUT`, GC triggers using dead-texture counts and periodic timeout source.
- **Dependencies:** GPU cache module, profiler/debug utilities, GObject.
- **Integration role:** Shared device services for GL/Vulkan subclasses and renderer frames.
- **Risks/study notes:** GC semantics depend on cache aging logic; explicit `make_current` before GC is important to avoid backend resource deletion without active context.

### `sources/desktop/gtk/gsk/gpu/gskgpudeviceprivate.h`
- **Purpose:** Private base device class/vtable and helpers.
- **Key symbols:** virtual creators for offscreen/atlas/upload/download images, `make_current`, getters for max image/tile/globals aligned sizes.

### `sources/desktop/gtk/gsk/gpu/gskgpudownloadop.c`
- **Purpose:** Download ops from GPU image to `GdkTexture` or caller-provided memory buffer; backend-specific GL/Vulkan execution.
- **Key symbols/config:** `GskGpuDownloadOp` and `GskGpuDownloadIntoOp`; optional dmabuf fast paths, semaphore/sync handling, fallback readback via buffer or `gdk_gl_context_download`.
- **Dependencies:** GPU op/frame/image/buffer/cache modules, GDK GL/dmabuf/texture builders, optional Vulkan/dmabuf Linux APIs.
- **Integration role:** Bridge from GPU render targets back to CPU-visible textures/data for presentation/export/readback.
- **Risks/study notes:** Multiple ownership transitions (texture IDs, sync objects, dmabuf FDs) are delicate; correct cleanup callbacks are critical for avoiding leaks/use-after-free.

### `sources/desktop/gtk/gsk/gpu/gskgpudownloadopprivate.h`
- **Purpose:** Private API declarations for texture download and raw buffer download-into ops.
- **Integration role:** Invoked by higher-level frame/render paths when readback is required.

