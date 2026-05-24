# Research: sources/graphics/mesa/src/mesa/main/shader_query.cpp

Source group: `group-021617-5dc3b5e9360a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/main/readpix.c`
- **Purpose:** Core `glReadPixels` / `glReadnPixelsARB` implementation: validation, clipping, PBO bounds/mapping checks, and format-specific readback (color, depth, stencil, depth-stencil).
- **Important symbols/config:**
  - Fast/slow path selectors: `_mesa_readpixels_needs_slow_path`, `readpixels_can_use_memcpy`, `readpixels_memcpy`.
  - Transfer/clamp policy: `_mesa_get_readpixels_transfer_ops`, with ES + `EXT_render_snorm` handling and `uses_blit` differences.
  - Format conversion helpers: `_mesa_need_rgb_to_luminance_conversion`, `_mesa_need_luminance_to_rgb_conversion`, `read_rgba_pixels`.
  - API entry points: `_mesa_ReadPixels*`, `_mesa_ReadnPixelsARB*`, shared `read_pixels(...)`.
- **Dependencies:** Renderbuffer mapping (`_mesa_map_renderbuffer`), pixel pack/unpack (`pack.h`, `image.h`, `format_convert`), PBO helpers (`_mesa_map_pbo_dest`, `_mesa_validate_pbo_access`), state tracker handoff (`st_ReadPixels`).
- **Integration role:** Sits between GL API and driver/state tracker; enforces spec errors, then routes readback either through optimized CPU copies/conversions or `st_ReadPixels`.
- **Risks:** Complex conditional behavior across format/type/API profile/extensions; clamping and SNORM paths are easy regression points. Several OOM/map-failure branches intentionally short-circuit fallback behavior.
- **Study notes:** Trace from `read_pixels` → validation/clipping/PBO checks → `st_ReadPixels` (or `_mesa_readpixels` software path) to understand where driver overrides vs Mesa fallback happen.

## FILE: `sources/graphics/mesa/src/mesa/main/readpix.h`
- **Purpose:** Public interface for readpixels helpers used across Mesa.
- **Important symbols/config:** Declares slow-path predicate, luminance/RGB conversion checks, transfer-op computation, and `_mesa_readpixels` software fallback entry.
- **Dependencies:** `gl_context`, `gl_pixelstore_attrib`, `mesa_format`.
- **Integration role:** Contract layer allowing other modules (including state tracker paths) to reuse readpixels decision logic.
- **Risks:** Header/API drift if logic in `readpix.c` changes without prototype alignment.
- **Study notes:** Use as a map of reusable readback decision helpers.

## FILE: `sources/graphics/mesa/src/mesa/main/renderbuffer.c`
- **Purpose:** Renderbuffer lifecycle and storage backend management (format choice, allocation, attachment/refcount, map/unmap, surface metadata updates).
- **Important symbols/config:**
  - Allocation: `renderbuffer_alloc_storage`, `renderbuffer_alloc_sw_storage`, `choose_renderbuffer_format`.
  - Ownership/reference: `_mesa_attach_and_own_rb`, `_mesa_attach_and_reference_rb`, `_mesa_reference_renderbuffer_`.
  - CPU/GPU access: `_mesa_map_renderbuffer`, `_mesa_unmap_renderbuffer`.
  - Surface/view metadata: `_mesa_renderbuffer_get_format`, `_mesa_update_renderbuffer_surface`.
- **Dependencies:** Gallium (`pipe_resource`, `pipe_texture_map/unmap`, `st_choose_format`), framebuffer objects, extension flags (sRGB, multisample variants).
- **Integration role:** Backbone for FBO/renderbuffer storage used by rendering and readback code; `readpix.c` directly depends on mapping behavior and `FlipY` handling.
- **Risks:** Multisample/sample-count negotiation is intricate; `PIPE_FORMAT_NONE` paths intentionally defer to framebuffer completeness checks, which can hide allocation failure origin.
- **Study notes:** Pay attention to Y inversion semantics and layered/texture-view layer computations in `_mesa_update_renderbuffer_surface`.

## FILE: `sources/graphics/mesa/src/mesa/main/renderbuffer.h`
- **Purpose:** Renderbuffer API surface for init/attach/reference/map/unmap/update operations.
- **Important symbols/config:** Inline `_mesa_reference_renderbuffer` guard and declarations for mapping/surface update.
- **Dependencies:** `gl_context`, `gl_framebuffer`, Gallium `pipe_format`.
- **Integration role:** Shared contract consumed by framebuffer, readpixels, and driver-facing state code.
- **Risks:** Minimal; correctness depends on callers honoring ownership/reference semantics.
- **Study notes:** Pair with `renderbuffer.c` to understand when ownership transfer vs reference increment is expected.

## FILE: `sources/graphics/mesa/src/mesa/main/robustness.c`
- **Purpose:** ARB_robustness context-loss behavior: switch dispatch table to context-lost handlers and implement `glGetGraphicsResetStatusARB`.
- **Important symbols/config:**
  - Lost-context handlers: `_context_lost_GetSynciv`, `_context_lost_GetQueryObjectuiv`, `context_lost_nop_handler`.
  - Dispatch switch: `_mesa_set_context_lost_dispatch`.
  - Status query: `_mesa_GetGraphicsResetStatusARB`.
- **Dependencies:** GL dispatch table setup (`SET_*` macros, `_mesa_glapi_set_dispatch`), context constants (`ResetStrategy`), optional driver callback `GetGraphicsResetStatus`.
- **Integration role:** Ensures post-reset API behavior matches robustness spec (non-blocking polling APIs report completion values while emitting `GL_CONTEXT_LOST`).
- **Risks:** Partial dispatch-table initialization/allocation failure leaves prior dispatch; behavior then depends on caller paths.
- **Study notes:** Spec comments embedded in code are authoritative for intended semantics.

## FILE: `sources/graphics/mesa/src/mesa/main/samplerobj.c`
- **Purpose:** Full sampler object API implementation: create/delete/lookup/bind, per-parameter mutation/validation, and query paths.
- **Important symbols/config:**
  - Object lifecycle: `_mesa_GenSamplers*`, `_mesa_CreateSamplers*`, `_mesa_DeleteSamplers*`, refcount helpers.
  - Binding: `_mesa_BindSampler*`, `_mesa_BindSamplers*`, multi-bind per-element error semantics.
  - Parameter setters: `set_sampler_*` family (wrap/filter/lod/compare/aniso/sRGB decode/reduction/cubemap seamless/border color).
  - Validation gate: `sampler_parameter_error_check` (including bindless immutability via `HandleAllocated`).
- **Dependencies:** Shared hash table with lock, texture unit state, extension flags, helper conversions from `samplerobj.h`, bindless texture support.
- **Integration role:** Converts GL sampler state to Gallium sampler state (`Attrib.state`) and marks texture state dirty for driver rebind/recompile paths.
- **Risks:** Extension-conditional pname acceptance is subtle; multi-bind allows partial success with errors (easy to mishandle in callers/tests).
- **Study notes:** Track both GL-facing fields (`Attrib.*`) and Gallium-facing packed state (`Attrib.state.*`) to understand runtime behavior.

## FILE: `sources/graphics/mesa/src/mesa/main/samplerobj.h`
- **Purpose:** Sampler helper API + inline conversion utilities from GL enums to Gallium sampler tokens.
- **Important symbols/config:**
  - Access/reference helpers: `_mesa_get_samplerobj`, `_mesa_reference_sampler_object`.
  - Enum mapping: `wrap_to_gallium_table`, `wrap_to_gallium`, `filter_to_gallium`, `mipfilter_to_gallium`, `func_to_gallium`, `reduction_to_gallium`.
  - GL_CLAMP lowering path: `_mesa_lower_gl_clamp`, `update_sampler_gl_clamp`.
- **Dependencies:** `mtypes.h`, driver flags/state bitsets.
- **Integration role:** Centralizes low-level mapping logic used heavily by `samplerobj.c`.
- **Risks:** Relies on enum layout assumptions (`& 0x1f`, biased compare funcs); guarded by static asserts in some paths.
- **Study notes:** The GL_CLAMP lowering logic is key for compatibility behavior on drivers with special clamp handling flags.

## FILE: `sources/graphics/mesa/src/mesa/main/scissor.c`
- **Purpose:** Scissor and window-rectangle state management (`glScissor*`, `glWindowRectanglesEXT`) including viewport-array variants.
- **Important symbols/config:**
  - Core setter: `set_scissor_no_notify` (state write + dirty/flush signaling).
  - API wrappers: `_mesa_Scissor*`, `_mesa_ScissorArrayv*`, `_mesa_ScissorIndexed*`.
  - EXT path: `_mesa_WindowRectanglesEXT`.
  - Init: `_mesa_init_scissor`.
- **Dependencies:** Context state (`Scissor.*`), driver dirty bits (`ST_NEW_SCISSOR`, `ST_NEW_WINDOW_RECTANGLES`), bitmap cache flush (`st_flush_bitmap_cache`).
- **Integration role:** Updates rasterization clip state consumed downstream by Gallium/state tracker.
- **Risks:** Multi-viewport range/size validation is strict; array APIs can partially resemble bulk updates but fail entirely on first invalid rect.
- **Study notes:** `glScissor` intentionally broadcasts one rectangle to all viewports per `ARB_viewport_array`.

## FILE: `sources/graphics/mesa/src/mesa/main/scissor.h`
- **Purpose:** Minimal public declarations for scissor initialization and indexed setter.
- **Important symbols/config:** `_mesa_set_scissor`, `_mesa_init_scissor`.
- **Dependencies:** `gl_context`.
- **Integration role:** Lightweight interface used by initialization/state code outside `scissor.c`.
- **Risks:** None beyond caller correctness.
- **Study notes:** Implementation details (flush/dirty) are in `scissor.c`.

## FILE: `sources/graphics/mesa/src/mesa/main/shader_query.cpp`
- **Purpose:** C/C++ bridge for program/shader resource reflection and location queries (attributes, frag outputs, uniforms, blocks, subroutines, interface properties) plus separable pipeline IO validation.
- **Important symbols/config:**
  - Resource access helpers: `RESOURCE_*` macros/functions, `_mesa_program_resource_*` family.
  - Name/index lookup: `_mesa_program_resource_find_name`, `_mesa_program_resource_find_index`, resource hash create/destroy.
  - Location resolution: `program_resource_location`, `_mesa_program_resource_location`, `_mesa_program_resource_location_index`.
  - Property query core: `_mesa_program_resource_prop`, `_mesa_get_program_resourceiv`, `_mesa_get_program_interfaceiv`.
  - Pipeline validation: `validate_io`, `_mesa_validate_pipeline_io`.
- **Dependencies:** GLSL IR/linker types (`gl_shader_variable`, `gl_uniform_storage`, blocks, XFB), hash utilities, shader stage enums, GLthread-safe error helpers.
- **Integration role:** Implements GL introspection APIs and enforces reflection semantics across classic GLSL and SPIR-V (including missing-name fallback via binding+offset).
- **Risks:** Name matching and array/index parsing are complex; SPIR-V no-name cases and interface matching rules are high-risk regression areas.
- **Study notes:** Good entry point is `_mesa_program_resource_find_name` + `_mesa_program_resource_prop`; they drive most query behavior.

## FILE: `sources/graphics/mesa/src/mesa/main/shader_types.h`
- **Purpose:** Central type definitions for shader/program objects, linked resources, uniforms/blocks, transform feedback, and reflection metadata.
- **Important symbols/config:**
  - Core objects: `gl_shader`, `gl_linked_shader`, `gl_shader_program`, `gl_program`.
  - Shared link data: `gl_shader_program_data` with `ProgramResourceList` and `ProgramResourceHash`.
  - Reflection/resource structs: `gl_program_resource`, `gl_shader_variable`, `gl_uniform_storage`, `gl_uniform_block`, `gl_active_atomic_buffer`, XFB structs.
  - Utility macros/enums: `GET_PROGRAM_RESOURCE_TYPE_FROM_GLENUM`, compile/link status enums.
- **Dependencies:** Compiler IR/NIR headers, Gallium pipe state, GL config constants.
- **Integration role:** Schema backbone for linking, runtime binding, uniform updates, and all shader resource query code.
- **Risks:** Very high coupling; field semantics (e.g., `location`, `array_elements`, block indices, stage masks) must stay consistent across linker, API query, and driver backends.
- **Study notes:** Use this file as canonical data-model reference when reading `shader_query.cpp`, linker code, and uniform APIs.

