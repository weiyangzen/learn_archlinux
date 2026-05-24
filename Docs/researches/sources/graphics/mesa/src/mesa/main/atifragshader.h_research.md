# Research: sources/graphics/mesa/src/mesa/main/atifragshader.h

Source group: `group-021604-ae35cb2d8bbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/main/accum.c`
- **Purpose:** Software implementation of legacy `glAccum` pipeline (`GL_ADD`, `GL_MULT`, `GL_ACCUM`, `GL_LOAD`, `GL_RETURN`) plus accumulation clear handling.
- **Important symbols/config:** `_mesa_ClearAccum`, `_mesa_clear_accum_buffer`, `accum_scale_or_bias`, `accum_or_load`, `accum_return`, `_mesa_Accum`; hard-coded fast path for `MESA_FORMAT_RGBA_SNORM16`.
- **Dependencies:** `gl_context` draw/read buffers, renderbuffer map/unmap APIs, `_mesa_unpack_rgba_row` / `_mesa_pack_float_rgba_row`, conditional render checks, framebuffer completeness/state update paths.
- **Integration role:** Called from API dispatch (`_mesa_Accum`) and clear path (`_mesa_clear_accum_buffer`), with correct GL error generation and `PopAttribState` tracking for accum clear color.
- **Risks:** Only one accum format handled (others warn/do nothing), arithmetic on `GLshort` can overflow/wrap, per-call heap allocations in hot loops, multiple map failures route through OOM paths.
- **Study notes:** Verify read/draw buffer identity and raster-discard gating in `_mesa_Accum`; this is legacy/compatibility behavior, not modern render path.

### `sources/graphics/mesa/src/mesa/main/accum.h`
- **Purpose:** Public declarations for accumulation init/clear helpers used by main state code.
- **Important symbols/config:** `_mesa_clear_accum_buffer`, `_mesa_init_accum`.
- **Dependencies:** `struct gl_context` forward declaration and GL core header.
- **Integration role:** Thin interface layer used by context init and clear machinery.
- **Risks:** None in header itself; behavior risk sits in `accum.c`.
- **Study notes:** Header intentionally minimal; API entrypoints remain in `.c`.

### `sources/graphics/mesa/src/mesa/main/api_arrayelt.c`
- **Purpose:** Implements `glArrayElement` by decoding enabled arrays and issuing matching `VertexAttrib*` dispatch calls.
- **Important symbols/config:** `TYPE_IDX`, `vertex_format_to_index`, large function-pointer tables `AttribFuncsNV` / `AttribFuncsARB`, `attrib_src`, `_mesa_array_element`, `_mesa_ArrayElement`.
- **Dependencies:** VAO/array metadata (`arrayobj.h`), buffer mappings (`MAP_INTERNAL`), dispatch table call macros (`CALL_VertexAttrib*`), bit scanning (`u_bit_scan`), pointer math helpers.
- **Integration role:** Compatibility/immediate-style bridge that turns array element index into per-attribute API emissions; used by `glArrayElement` and paths that emulate element submission.
- **Risks:** Huge manual conversion matrix is maintenance-heavy; relies on token-layout shortcut in `TYPE_IDX`; null function slots for unsupported combinations require caller-side format correctness.
- **Study notes:** Key control flow is “fixed-function attrs, generic attrs, then position alias (generic0 vs pos)”; mapping/unmapping VAO buffers wraps the whole emission.

### `sources/graphics/mesa/src/mesa/main/api_arrayelt.h`
- **Purpose:** Declaration surface for array-element emission helper.
- **Important symbols/config:** `_mesa_array_element(struct gl_context*, GLint)`.
- **Dependencies:** `dd.h` types and GL context.
- **Integration role:** Used by drawing/dispatch code needing direct element emission.
- **Risks:** None in header; correctness depends on caller ensuring mapped/valid array state.
- **Study notes:** Header exposes internal helper, not full public GL API.

### `sources/graphics/mesa/src/mesa/main/arbprogram.c`
- **Purpose:** Lifecycle/state management for `ARB_vertex_program` and `ARB_fragment_program` objects, strings, params, and queries.
- **Important symbols/config:** `lookup_or_create_program`, `_mesa_Bind/Delete/Gen/IsProgramARB`, `set_program_string`, env/local parameter setters/getters, `get_program_iv`; optional `ENABLE_SHADER_CACHE` path; per-stage constant flushing via `flush_vertices_for_program_constants`.
- **Dependencies:** shared program hash with locking, ARB program parsers, state tracker callback `st_program_string_notify`, shader dump/capture utilities, GL state update/flush machinery.
- **Integration role:** Front-end API glue between legacy ARB program extensions and Mesa/st state-tracker program representation.
- **Risks:** Some `count <= 0` validations emit error but do not early-return in bulk param setters, which can permit unsafe follow-on behavior; creation-on-lookup semantics can allocate objects during named calls; many extension-dependent branches.
- **Study notes:** Track distinction between env params (context-global per stage) and local params (per-program, lazily allocated).

### `sources/graphics/mesa/src/mesa/main/arrayobj.c`
- **Purpose:** VAO object management plus derived binding optimization and mapping utilities.
- **Important symbols/config:** `_mesa_vao_attribute_map`, `_mesa_lookup_vao(_err)`, `_mesa_reference_vao_`, `_mesa_update_vao_derived_arrays`, `_mesa_vao_map/_unmap(_arrays)`, bind/gen/create/delete/is APIs, `VertexArrayElementBuffer`.
- **Dependencies:** object hash tables, buffer object refcount/map APIs, bit utilities, draw validation/state update helpers.
- **Integration role:** Core VAO state authority; computes effective binding/offset grouping consumed by draw backends and VBO paths.
- **Risks:** Derived-array folding logic is complex and invariant-heavy (debug asserts only); behavior differs across core/compat and DSA flavors; cached `LastLookedUpVAO` requires careful lifetime/ref handling.
- **Study notes:** `_EffBufferBindingIndex`, `_EffRelativeOffset`, `_EffBoundArrays`, `_EffOffset` are key derived fields; POS/GENERIC0 alias map is central to input remapping.

### `sources/graphics/mesa/src/mesa/main/arrayobj.h`
- **Purpose:** VAO public-in-main-module interface and inline helpers for draw-time attribute/binding queries.
- **Important symbols/config:** inline remap/query helpers (`_mesa_vao_enable_to_vp_inputs`, `_mesa_get_enabled_vertex_arrays`, `_mesa_get_derived_vao_masks`, `_mesa_draw_*` accessors), plus VAO management prototypes.
- **Dependencies:** `mtypes.h`, `vbo.h`, GL type headers.
- **Integration role:** Shared contract for VAO consumers (main + draw/VBO code) to interpret remapped attribute/binding state consistently.
- **Risks:** Inline remap logic must stay synchronized with `_AttributeMapMode` semantics from `arrayobj.c`.
- **Study notes:** Treat helpers as requiring “VAO fully updated for draw” precondition.

### `sources/graphics/mesa/src/mesa/main/atifragshader.c`
- **Purpose:** Implements legacy `ATI_fragment_shader` object creation, compile-like recording, validation, and translation hookup.
- **Important symbols/config:** `_mesa_Gen/Bind/DeleteFragmentShaderATI`, `_mesa_Begin/EndFragmentShaderATI`, `_mesa_PassTexCoordATI`, `_mesa_SampleMapATI`, `_mesa_FragmentOpXATI`, `_mesa_SetFragmentShaderConstantATI`; debug gate `MESA_DEBUG_ATI_FS`.
- **Dependencies:** shared ATI shader hash, `gl_program` allocation/init, state tracker notify `st_program_string_notify`, ATI-specific instruction structs/constants.
- **Integration role:** Captures ATI extension commands into `ati_fragment_shader` IR-like structs and exposes as fragment program to downstream translation.
- **Risks:** Manual refcount/hash interactions are fragile; compile-time allocation failures for instruction arrays are not robustly handled; complex spec-validation branches are bug-prone.
- **Study notes:** Pass/state machine uses `cur_pass`/`last_optype` pairing rules; end step populates sampler usage and constants before driver notify.

### `sources/graphics/mesa/src/mesa/main/atifragshader.h`
- **Purpose:** Definitions for ATI fragment shader instruction model and limits.
- **Important symbols/config:** fixed maxima (`MAX_NUM_*_ATI`), `atifs_instruction`, `atifs_setupinst`, opcode role constants (`*_COLOR_OP`, `*_ALPHA_OP`, etc.), create/delete prototypes.
- **Dependencies:** GL basic types; `struct gl_context` forward usage.
- **Integration role:** Shared data layout between ATI API recording code and program translation paths.
- **Risks:** Hard-coded low limits reflect extension spec but constrain implementation behavior.
- **Study notes:** Distinguish setup instructions (pass/sample) from arithmetic instruction arrays.

### `sources/graphics/mesa/src/mesa/main/attrib.c`
- **Purpose:** Implements legacy `glPushAttrib/glPopAttrib`, `glPushClientAttrib/glPopClientAttrib`, and default client-state reset helpers.
- **Important symbols/config:** `_mesa_PushAttrib`, `_mesa_PopAttrib`, `pop_enable_group`, `pop_texture_group`, client-array save/restore helpers, `PopAttribState` differential-restore tracking.
- **Dependencies:** Broad cross-module state APIs (blend/depth/stencil/texture/VAO/buffer/etc.), state tracker texture/sampler hooks, context texture locking, VBO current-state utilities.
- **Integration role:** Central compatibility-profile state snapshot/restore mechanism spanning server and client state.
- **Risks:** Very high complexity and wide side effects; pop can trigger GL errors when restored state is illegal in current context/FBO profile; correctness depends on precise `PopAttribState` bookkeeping.
- **Study notes:** Separate stacks for server attribs vs client attribs; client VAO restore intentionally avoids recreating deleted objects and carefully rebinds by names.

### `sources/graphics/mesa/src/mesa/main/attrib.h`
- **Purpose:** Minimal interface for attrib subsystem init/cleanup.
- **Important symbols/config:** `_mesa_init_attrib`, `_mesa_free_attrib_data`.
- **Dependencies:** GL/context forward declarations.
- **Integration role:** Called during context lifecycle.
- **Risks:** None in header.
- **Study notes:** Runtime behavior concentrated in `attrib.c`.

### `sources/graphics/mesa/src/mesa/main/barrier.c`
- **Purpose:** Implements GL barrier entrypoints by translating GL barrier bits to Gallium `PIPE_BARRIER_*` and `texture_barrier` calls.
- **Important symbols/config:** `memory_barrier` mapper, `_mesa_MemoryBarrier`, `_mesa_MemoryBarrierByRegion(_no_error)`, `_mesa_TextureBarrierNV`, `_mesa_BlendBarrier`, `_mesa_FramebufferFetchBarrierEXT`.
- **Dependencies:** `gl_context->pipe` callbacks (`memory_barrier`, `texture_barrier`) and extension flags.
- **Integration role:** Synchronization bridge from GL API semantics to driver/backend cache/ordering controls.
- **Risks:** If backend lacks `memory_barrier` callback, requested barriers may be effectively no-op; by-region path validates subset only in checked variant.
- **Study notes:** `GL_ALL_BARRIER_BITS` handling in by-region is intentionally restricted to ES-allowed subset, matching spec note in comments.

### `sources/graphics/mesa/src/mesa/main/bbox.c`
- **Purpose:** Stores `glPrimitiveBoundingBox` state and initializes defaults.
- **Important symbols/config:** `_mesa_PrimitiveBoundingBox`, `_mesa_init_bbox`; state array `ctx->PrimitiveBoundingBox[8]`.
- **Dependencies:** context state only.
- **Integration role:** Lightweight API state setter used by later pipeline stages that consume primitive bounding box.
- **Risks:** No parameter validation in setter; assumes later validation/consumption paths enforce semantics.
- **Study notes:** Default init sets min xyz = `-1`, min w = `1?` actually minW is set via shared assignment with max values in this code path (`[3..7] = 1.0f`), so verify intended spec mapping when auditing.

### `sources/graphics/mesa/src/mesa/main/bbox.h`
- **Purpose:** Header for primitive bounding-box state init.
- **Important symbols/config:** `_mesa_init_bbox`.
- **Dependencies:** GL header types and `gl_context` forward declaration.
- **Integration role:** Included by context initialization code.
- **Risks:** None in header.
- **Study notes:** API entrypoint declaration is in implementation file set; header only exposes init helper.

