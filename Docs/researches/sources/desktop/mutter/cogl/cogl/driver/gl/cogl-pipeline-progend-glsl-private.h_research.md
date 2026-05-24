# Research: sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-progend-glsl-private.h

Source group: `group-011551-844eae93ca55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-attribute-gl-private.h`
- **Purpose:** Private GL-side entry point for flushing vertex attribute state before draw calls.
- **Important symbols/config:** `_cogl_gl_flush_attributes_state(...)` takes driver/framebuffer/pipeline/layer overrides/draw flags and attribute array.
- **Dependencies:** `CoglDriver`, `CoglFramebuffer`, `CoglPipeline`, `CoglAttribute`, draw/layer state types.
- **Integration role:** Registered by the GL driver vtable and invoked from framebuffer draw paths.
- **Risks:** Contract-heavy API; callers must provide coherent attribute metadata and counts.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-attribute-gl.c`
- **Purpose:** Implements GL vertex attribute binding/enabling and ties it to pipeline flush.
- **Important symbols/config:**  
  - `setup_generic_buffered_attribute()` resolves GLSL attribute location then calls `glVertexAttribPointer`.  
  - `apply_attribute_enable_updates()` + bitmask diff toggles `glEnableVertexAttribArray`/`glDisableVertexAttribArray`.  
  - `_cogl_gl_flush_attributes_state()` handles color-attribute blending implications, optional layer overrides, pipeline flush, buffer bind/unbind.
- **Dependencies:** Bitmask helpers, GLSL progend attribute lookup, buffer GL bind API, pipeline flush API.
- **Integration role:** Called by draw paths before `glDrawArrays/glDrawElements`; ensures attribute pointers match active GLSL program.
- **Risks:**  
  - Attribute location `-1` is silently skipped (expected for optimized-out attrs).  
  - Relies on strict bind/unbind pairing and valid attribute buffer setup.  
  - Temporary pipeline copy for overrides adds lifetime complexity.
- **Study notes:** Good reference for Cogl’s “diff-and-apply” state management pattern via bitmasks.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-bitmap-gl-private.h`
- **Purpose:** Declares GL-oriented bitmap bind/unbind API distinct from plain map/unmap.
- **Important symbols/config:** `_cogl_bitmap_gl_bind(...)`, `_cogl_bitmap_gl_unbind(...)`; comments clarify READ=unpack, WRITE=pack, not both.
- **Dependencies:** Bitmap/buffer access enums and error reporting.
- **Integration role:** Used by texture upload/download and readback code.
- **Risks:** Caller must use correct access mode semantics for GL pixel transfer direction.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-bitmap-gl.c`
- **Purpose:** Implements bitmap binding for GL pixel transfer, including bitmap-backed-buffer cases.
- **Important symbols/config:**  
  - Shared bitmap forwarding (`bitmap->shared_bmp`).  
  - Buffer-backed bitmap uses `_cogl_buffer_gl_bind` with `PIXEL_UNPACK` (read) or `PIXEL_PACK` (write).  
  - Returns pointer offset via `bitmap->data` when data is an offset.
- **Dependencies:** Bitmap map/unmap APIs, GL buffer bind layer, GError propagation.
- **Integration role:** Bridges abstract bitmap storage to GL’s expectations for `glTexImage*`/`glReadPixels`.
- **Risks:**  
  - `_cogl_buffer_gl_bind` may return NULL without error; code handles via explicit error checks.  
  - Bound-state assertions mean misuse can crash in debug/assert builds.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-buffer-impl-gl-private.h`
- **Purpose:** Declares GL buffer implementation type and common bind/unbind helpers.
- **Important symbols/config:** `CoglBufferImplGL` final type; `_cogl_buffer_gl_bind/unbind`.
- **Dependencies:** Core buffer abstraction (`CoglBufferImpl`, `CoglBuffer`).
- **Integration role:** Backend implementation behind generic buffer APIs.
- **Risks:** Private helper contract assumes caller obeys target/bind discipline.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-buffer-impl-gl.c`
- **Purpose:** Full GL backend for buffer objects: create/destroy, map/unmap, subdata upload, lazy store creation.
- **Important symbols/config:**  
  - `CoglBufferImplGL::gl_handle`.  
  - `recreate_store()` uses `glBufferData(NULL, usage)` based on update hints.  
  - `cogl_buffer_impl_gl_map_range()` handles feature-gated map paths (`glMapBufferRange` vs `glMapBuffer`) and discard hints.
- **Dependencies:** Driver feature flags, GL error/OOM helpers, context `current_buffer[]` tracking.
- **Integration role:** Central data-path for attribute/index/pixel buffers and bitmap GL binding.
- **Risks:**  
  - Strict anti-nesting bind assertions.  
  - Potential typo in compatibility define (`#define GL_ARRAY_BUFFER 0x8893` under `GL_ELEMENT_ARRAY_BUFFER` guard) is suspicious and worth audit.  
  - Map flags/discard behavior differs by GL capability; correctness depends on feature probing.
- **Study notes:** Shows Cogl’s lazy allocation strategy and explicit OOM translation to `GError`.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-clip-stack-gl-private.h`
- **Purpose:** Declares GL clip-stack flush function.
- **Important symbols/config:** `_cogl_clip_stack_gl_flush(driver, stack, framebuffer)`.
- **Dependencies:** Clip stack and framebuffer abstractions.
- **Integration role:** Hooked from framebuffer state flush when clip state changes.
- **Risks:** Clip correctness depends on stencil/scissor coordination done in implementation.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-clip-stack-gl.c`
- **Purpose:** Applies clip stack using scissor first, then stencil for non-scissor-representable clips.
- **Important symbols/config:**  
  - `add_stencil_clip_rectangle()` and `add_stencil_clip_region()` manipulate stencil while minimizing collateral GL state changes.  
  - `_cogl_clip_stack_gl_flush()` computes bounds, handles y-flip conversion, iterates stack entries.
- **Dependencies:** Matrix/projection state, immediate primitive helpers, `MtkRegion`.
- **Integration role:** Ensures clip stack semantics at GL level before draw execution.
- **Risks:**  
  - Stencil path is stateful and sensitive to restore order.  
  - Region path allocates stack memory proportional to rect count (`g_alloca`), risky for very large regions.  
  - Debug forcing (`COGL_DEBUG_STENCILLING`) can alter performance/behavior.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-driver-gl-private.h`
- **Purpose:** Core GL driver private ABI: proc table, class virtuals, utility APIs, GL error macros.
- **Important symbols/config:**  
  - `CoglDriverGLPrivate` stores GLSL version, texture unit cache, fake sampler id counter, function pointers generated from `cogl-all-functions.h`.  
  - `GE`, `GE_RET`, `GE_HAS` macros centralize indirect GL calls + debug error checks.  
  - Many GL compatibility `#ifndef` constants.
- **Dependencies:** `CoglDriver` base class and renderer/pixel format types.
- **Integration role:** Foundational header used across all GL backend modules.
- **Risks:**  
  - Large duplicated compatibility-define block appears repeated; maintainability risk.  
  - Macro-heavy call indirection can obscure control flow during debugging.
- **Study notes:** Read this first when tracing any GL call path in Cogl.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-driver-gl.c`
- **Purpose:** Implements GL driver class behaviors: context init, framebuffer driver creation, state flush orchestration, sampler/uniform ops, extension/version/error utilities.
- **Important symbols/config:**  
  - Class vfunc wiring in `cogl_driver_gl_class_init()`.  
  - `cogl_driver_gl_flush_framebuffer_state()` computes state diffs and binds draw/read FBOs.  
  - `cogl_driver_gl_sampler_init_init()` supports real sampler objects or fake IDs fallback.  
  - `cogl_parse_gl_version()` parser utility.
- **Dependencies:** Framebuffer back/fbo drivers, pipeline/attribute/clip hooks, feature flags.
- **Integration role:** Main GL backend object plugged into renderer context.
- **Risks:**  
  - Extension filtering via `COGL_DISABLE_GL_EXTENSIONS` can produce atypical runtime behavior.  
  - Software renderer detection is string-based heuristic.  
  - OOM/error handling relies on repeated `glGetError` drains.
- **Study notes:** Good map of how CoglDriver virtual interface is concretized for GL.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-framebuffer-gl-private.h`
- **Purpose:** Declares abstract GL framebuffer driver type and bind/flush helpers.
- **Important symbols/config:** `CoglGlFramebufferClass::bind`, `cogl_gl_framebuffer_flush_state_differences(...)`.
- **Dependencies:** Base framebuffer driver API.
- **Integration role:** Shared superclass for onscreen-backbuffer and offscreen-FBO implementations.
- **Risks:** State-difference contract must match context tracking bits exactly.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-framebuffer-gl.c`
- **Purpose:** Implements common GL framebuffer driver logic: state flushing, clear/finish/flush, draw paths, readback.
- **Important symbols/config:**  
  - Per-state flush functions for viewport/clip/dither/modelview/projection/front-face winding.  
  - Draw methods call `_cogl_flush_attributes_state` then issue GL draw calls.  
  - `cogl_gl_framebuffer_read_pixels_into_bitmap()` handles format/stride mismatch, pack-invert extension, premult conversion, fallback vertical flip.
- **Dependencies:** Clip stack flush, pipeline flush, buffer/bitmap GL helpers, texture driver format logic.
- **Integration role:** Core execution layer between high-level framebuffer API and GL calls.
- **Risks:**  
  - Readback path is complex; many format/premult/flip branches.  
  - Reliance on extension-specific pack invert behavior requires careful fallback correctness.
- **Study notes:** Key file for understanding state invalidation and pixel read semantics.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-gl-framebuffer-back.c`
- **Purpose:** Onscreen/default-framebuffer implementation of `CoglGlFramebuffer`.
- **Important symbols/config:**  
  - `ensure_bits_initialized()` queries attachment bit depths for back buffer.  
  - `discard_buffers()` uses `glDiscardFramebuffer` when available.  
  - `bind()` binds FBO 0 and initializes draw buffer state once (`GL_BACK` path variants).
- **Dependencies:** Onscreen binding, context framebuffer-state flush, GL feature checks.
- **Integration role:** Handles default framebuffer specifics distinct from offscreen FBOs.
- **Risks:** Assumes compatibility of attachment queries and draw-buffer setup across GL/GLES variants.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-gl-framebuffer-back.h`
- **Purpose:** Type declaration and constructor for onscreen GL framebuffer driver.
- **Important symbols/config:** `cogl_gl_framebuffer_back_new(...)`.
- **Dependencies:** `CoglGlFramebuffer`, framebuffer driver config.
- **Integration role:** Instantiated by GL driver for `COGL_FRAMEBUFFER_DRIVER_TYPE_BACK`.
- **Risks:** Constructor rejects non-onscreen framebuffers.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-gl-framebuffer-fbo.c`
- **Purpose:** Offscreen FBO implementation: creation, attachment strategy, bit queries, discard, bind, cleanup.
- **Important symbols/config:**  
  - `CoglGlFbo` stores FBO handle and owned renderbuffers list.  
  - `try_creating_fbo()` + `try_creating_renderbuffers()` probe multiple depth/stencil allocation combinations.  
  - Records `last_offscreen_allocate_flags` for future fast-path allocation attempts.
- **Dependencies:** Offscreen texture API, GL texture handles/targets, framebuffer feature flags.
- **Integration role:** Backend for offscreen rendering targets.
- **Risks:**  
  - FBO completeness can vary by driver; many fallback attempts reflect portability concerns.  
  - Temporary GL state disturbance (`current_draw_buffer_changes |= BIND`) must stay in sync with context tracking.
- **Study notes:** Important portability hotspot for depth/stencil attachment behavior across GL stacks.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-gl-framebuffer-fbo.h`
- **Purpose:** Type declaration and constructor for offscreen FBO framebuffer driver.
- **Important symbols/config:** `cogl_gl_framebuffer_fbo_new(...)`.
- **Dependencies:** `CoglGlFramebuffer`, framebuffer config.
- **Integration role:** Instantiated by GL driver for `COGL_FRAMEBUFFER_DRIVER_TYPE_FBO`.
- **Risks:** Constructor requires framebuffer to be `CoglOffscreen`.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-fragend-glsl-private.h`
- **Purpose:** Private interface for GLSL fragment backend.
- **Important symbols/config:** `_cogl_pipeline_glsl_fragend`, `_cogl_pipeline_fragend_glsl_get_shader`.
- **Dependencies:** Pipeline core.
- **Integration role:** Consumed by pipeline program-end orchestration.
- **Risks:** None in header; implementation carries shader cache/lifetime complexity.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-fragend-glsl.c`
- **Purpose:** Generates/caches GLSL fragment shader code from pipeline layers, combine modes, and snippets.
- **Important symbols/config:**  
  - `CoglPipelineFragendShaderState` caches generated shader + codegen buffers + per-unit usage.  
  - QData cache key (`shader-state-key`) with ref-counted shared shader state across equivalent pipelines/cache templates.  
  - Layer codegen pipeline: declarations, texture lookups, combine expression emission, snippet hook wrapping, alpha-test injection.
- **Dependencies:** Pipeline/layer authorities, snippet system, pipeline cache, deprecated user program/shader APIs, GL shader compile APIs.
- **Integration role:** Fragment-stage backend used by pipeline flush when GLSL progend is active.
- **Risks:**  
  - Complex shared ownership and usage-count accounting; easy place for lifetime bugs.  
  - Dynamic shader generation sensitive to layer/snippet edge cases.  
  - Compile failures only warn; downstream behavior depends on later linkage handling.
- **Study notes:** Central file for understanding Cogl’s programmable pipeline emulation over legacy combine semantics.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-gl-private.h`
- **Purpose:** Declares GL pipeline helper APIs and `CoglTextureUnit` cache structure.
- **Important symbols/config:**  
  - `CoglTextureUnit` tracks bound texture object/target, transient dirtiness, matrix stack, last layer and diff flags.  
  - APIs for active unit selection, transient binds, pipeline state flush, shader source boilerplate.
- **Dependencies:** Pipeline internals, context, matrix stack.
- **Integration role:** Shared private contract for pipeline state synchronization with GL.
- **Risks:** Design assumes transient texture binds mostly on unit 1; correctness relies on that convention.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-gl.c`
- **Purpose:** Main GL pipeline-state flush engine: diffs pipeline/layers, applies common GL state, drives vertend/fragend/progend backends, maintains context caches.
- **Important symbols/config:**  
  - Texture unit allocation/init (`_cogl_get_texture_unit`) and active unit tracking.  
  - `_cogl_pipeline_flush_gl_state(...)` orchestrates full pipeline synchronization and backend codegen passes.  
  - Handles blend/depth/cull state, texture binds, sampler objects fallback behavior, transient unit-1 rebind, per-draw color attribute fallback.
- **Dependencies:** Driver private APIs/macros, pipeline backend interfaces, framebuffer flags, texture internals.
- **Integration role:** Core performance-critical bridge from abstract pipeline objects to concrete GL state for every draw.
- **Risks:**  
  - High complexity/statefulness; subtle cache invalidation bugs can cause incorrect rendering.  
  - Legacy non-sampler-object path can’t fully isolate per-layer sampler state when textures are shared.  
  - `g_alloca` for layer diff array depends on layer count.
- **Study notes:** Best file to trace when investigating “state leak” or redundant GL-call performance issues.

## `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-progend-glsl-private.h`
- **Purpose:** Declares GLSL program-end backend entry and attribute-location query helper.
- **Important symbols/config:** `_cogl_pipeline_glsl_progend`, `_cogl_pipeline_progend_glsl_get_attrib_location(...)`.
- **Dependencies:** Pipeline core + attribute naming/indexing.
- **Integration role:** Used by attribute flush and pipeline backend coordination to map logical attributes to GLSL locations.
- **Risks:** Attribute location stability depends on linked program state; callers must handle `-1` gracefully.

