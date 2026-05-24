# Research: sources/graphics/mesa/src/mesa/glapi/glapi/gen/OVR_multiview_multisampled_render_to_texture.xml

Source group: `group-021599-5b4f3cb63165`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_direct_state_access.xml`
- **Purpose:** Declares `GL_EXT_direct_state_access` API surface (many DSA-style object-manipulation entry points).
- **Important symbols/config:** Huge set of `*EXT` functions for matrix, texture, buffer, framebuffer, VAO, program state; many marked `deprecated="3.1"`, with `exec="dlist"`, `marshal="async/custom"`, and `marshal_call_after/before` hooks.
- **Dependencies:** Relies on generator/runtime helpers (`_mesa_glthread_*`, `_mesa_tex_param_enum_to_count`, `_mesa_texgen_enum_to_count`, etc.) and aliasing to core names in other XML files.
- **Integration role:** Major compatibility bridge mapping legacy/EXT DSA to Mesa dispatch + threaded marshalling behavior.
- **Risks / study notes:** Very high complexity and legacy overlap; easy to break dispatch/marshal correctness, especially around async pack/unpack buffer conditions and compatibility-only behavior with selective core exposure.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_draw_buffers2.xml`
- **Purpose:** Defines `GL_EXT_draw_buffers2` indexed state control/query functions.
- **Important symbols/config:** `ColorMaskIndexedEXT`, `GetBooleanIndexedvEXT`, `GetIntegerIndexedvEXT`, `Enable/Disable/IsEnabledIndexedEXT` all aliased to core `*i` functions.
- **Dependencies:** Depends on core equivalents existing in later GL profiles.
- **Integration role:** Extension naming compatibility layer, minimal new semantics.
- **Risks / study notes:** Low risk; mostly alias correctness and API-version gating.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_external_objects.xml`
- **Purpose:** Declares EXT external memory/semaphore interop API.
- **Important symbols/config:** Memory object creation/params, `TexStorageMem*`, `BufferStorageMemEXT`, semaphore wait/signal, many `es2="3.2"` gates, enum-driven marshal counts.
- **Dependencies:** Helper counters (`_mesa_memobj_enum_to_count`, `_mesa_semaphore_enum_to_count`), plus platform-specific import extensions (`*_fd`, `*_win32`).
- **Integration role:** Cross-API resource sharing interface (Vulkan/OS handles into GL objects).
- **Risks / study notes:** Synchronization/layout correctness critical; handle lifetime and layout enums are easy failure points.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_external_objects_fd.xml`
- **Purpose:** Linux/FD handle import for external objects.
- **Important symbols/config:** `HANDLE_TYPE_OPAQUE_FD_EXT`, `ImportMemoryFdEXT`, `ImportSemaphoreFdEXT`.
- **Dependencies:** Base EXT external objects memory/semaphore model.
- **Integration role:** POSIX handle bridge into GL memory/semaphore objects.
- **Risks / study notes:** FD ownership/dup/close semantics must match implementation expectations.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_external_objects_win32.xml`
- **Purpose:** Win32/D3D handle import path for external objects.
- **Important symbols/config:** Win32 + D3D handle enums, `ImportMemoryWin32Handle/NameEXT`, `ImportSemaphoreWin32Handle/NameEXT`.
- **Dependencies:** Base external objects extension; Windows handle semantics.
- **Integration role:** Windows interop parity for external memory/sync.
- **Risks / study notes:** Handle type mismatches and security/ownership semantics are main risk.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_framebuffer_object.xml`
- **Purpose:** Defines EXT FBO core + related blit/multisample categories.
- **Important symbols/config:** FBO/RBO enums and status codes, attachment/query enums with `<size>` metadata; core FBO functions largely aliased; some marshalling hook (`BindFramebufferEXT`).
- **Dependencies:** Shared by other extensions/core versions (layered attachments, multisample).
- **Integration role:** Foundational render-target abstraction in dispatch XML.
- **Risks / study notes:** Status/attachment compatibility rules are nuanced; aliasing must stay consistent across EXT/ARB/core names.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_gpu_shader4.xml`
- **Purpose:** Adds integer vertex attrib/uniform/sampler-era shader APIs.
- **Important symbols/config:** Integer sampler/vector enums; `VertexAttribI*EXT`, `Uniform*ui*EXT`, `GetUniformuivEXT`, frag-data location APIs.
- **Dependencies:** Many functions aliased into GL3 core paths.
- **Integration role:** Extension-to-core migration point for integer shader data.
- **Risks / study notes:** Attribute type/normalization semantics and alias coverage are key correctness areas.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_mesh_shader.xml`
- **Purpose:** Declares `GL_EXT_mesh_shader` enums and draw entry points.
- **Important symbols/config:** Large capability enum block; `DrawMeshTasksEXT`, indirect and multi-draw variants.
- **Dependencies:** ES gate on some functions (`es2="3.2"`), ties to modern shader/pipeline support.
- **Integration role:** Adds mesh/task stage dispatch surface.
- **Risks / study notes:** Capability querying and indirect command layout handling are high-value validation targets.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_multisampled_render_to_texture.xml`
- **Purpose:** Declares multisampled-render-to-texture extension API.
- **Important symbols/config:** Shared multisample enums; `FramebufferTexture2DMultisampleEXT`; comments note overlap with existing `RenderbufferStorageMultisampleEXT`.
- **Dependencies:** Interacts with EXT framebuffer object definitions.
- **Integration role:** ES-oriented multisample attachment path without explicit resolve buffer.
- **Risks / study notes:** Duplicate enum/function overlap with other XML files can cause confusion in generation logic.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_packed_depth_stencil.xml`
- **Purpose:** Defines packed depth/stencil enums.
- **Important symbols/config:** `DEPTH_STENCIL_EXT`, `UNSIGNED_INT_24_8_EXT`, `DEPTH24_STENCIL8_EXT`, `TEXTURE_STENCIL_SIZE_EXT`.
- **Dependencies:** Shared with NV counterpart.
- **Integration role:** Token definitions used by texture/FBO/storage codepaths.
- **Risks / study notes:** Mostly low-risk constants; verify shared-token dedup behavior.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_provoking_vertex.xml`
- **Purpose:** Defines EXT and ARB provoking-vertex enums/functions.
- **Important symbols/config:** Dual categories (`GL_EXT_*`, `GL_ARB_*`), `ProvokingVertexEXT` alias + core `ProvokingVertex`.
- **Dependencies:** Compatibility/profile behavior differences.
- **Integration role:** Ensures both suffixed and unsuffixed entry points are generated.
- **Risks / study notes:** Keep EXT/ARB token duplication consistent and non-conflicting.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_separate_shader_objects.xml`
- **Purpose:** Declares EXT SSO/program pipeline APIs.
- **Important symbols/config:** Pipeline enums and full `ProgramUniform*`, `UseProgramStages`, pipeline lifecycle/query APIs; heavy aliasing to core.
- **Dependencies:** Shader program/pipeline infrastructure, ES version gates.
- **Integration role:** Central uniform-update-without-binding-program interface.
- **Risks / study notes:** Very broad API matrix; count/value pointer handling and ES gate coverage are common failure points.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_shader_image_load_store.xml`
- **Purpose:** Adds image load/store + memory barrier tokens/APIs.
- **Important symbols/config:** Barrier bits, image binding/format enums, `BindImageTextureEXT`, `MemoryBarrierEXT` alias.
- **Dependencies:** Later core memory model semantics.
- **Integration role:** Synchronization and image-unit dispatch definitions.
- **Risks / study notes:** Note suspicious token spelling `MAX_IMAGE_UNITS_EXT_EXT` (double `_EXT`), worth targeted validation.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_shader_pixel_local_storage.xml`
- **Purpose:** Defines limits for pixel local storage extension.
- **Important symbols/config:** `MAX_SHADER_PIXEL_LOCAL_STORAGE_*` enums with `GetIntegerv/GetInteger64v` sizing.
- **Dependencies:** No functions here; token-only extension.
- **Integration role:** Capability reporting constants.
- **Risks / study notes:** Low-risk; ensure extension exposure matches backend support.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_texture_array.xml`
- **Purpose:** Texture array extension tokens + layered FBO attach function.
- **Important symbols/config:** Array texture target/binding/max-layer enums; `FramebufferTextureLayerEXT` alias.
- **Dependencies:** Overlaps GL3 core enum/function set.
- **Integration role:** Historical extension path to array textures before core adoption.
- **Risks / study notes:** Duplicate token names across core/EXT must be harmonized.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_texture_integer.xml`
- **Purpose:** Integer texture formats + integer tex-parameter functions.
- **Important symbols/config:** Large format enum block (`RGBA32UI_EXT`, etc.), `ClearColorIi/IuiEXT`, `TexParameterI*EXT` and getters.
- **Dependencies:** Aliases to core functions with ES gates.
- **Integration role:** Enables unnormalized integer texture pipeline definitions.
- **Risks / study notes:** Format/token coverage is large; check parameter-count logic and signed/unsigned path correctness.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_texture_storage.xml`
- **Purpose:** Immutable texture storage extension definitions.
- **Important symbols/config:** `TEXTURE_IMMUTABLE_FORMAT_EXT`, legacy luminance/alpha enums, `TexStorage*EXT` + DSA `TextureStorage*EXT`.
- **Dependencies:** Aliasing to core storage functions.
- **Integration role:** Immutable allocation API entrypoint definitions for EXT and DSA style.
- **Risks / study notes:** Ensure DSA vs bind-to-edit signatures are not mixed in consumers.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_texture_storage_compression.xml`
- **Purpose:** Texture-storage attributes for fixed-rate surface compression.
- **Important symbols/config:** Compression-rate enums; `TexStorageAttribs2D/3DEXT` (`no_error="true"`, ES3 gate).
- **Dependencies:** Internalformat query paths and attrib-list parsing.
- **Integration role:** Adds compression-policy metadata during immutable storage allocation.
- **Risks / study notes:** `attrib_list` parsing is implementation-sensitive; malformed list handling is a likely bug class.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_transform_feedback.xml`
- **Purpose:** EXT transform feedback plus ARB_transform_feedback2 declarations.
- **Important symbols/config:** TF enums, varyings APIs, bind range/base/offset, begin/end; ARB2 objectized TF lifecycle APIs.
- **Dependencies:** Cross-reference with EXT_draw_buffers2 for indexed query functions.
- **Integration role:** Defines stream-out capture API lineage from EXT to core-like object model.
- **Risks / study notes:** State machine (active/paused/buffer binding) correctness is the major risk area.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_vertex_attrib_64bit.xml`
- **Purpose:** 64-bit vertex attribute API declarations.
- **Important symbols/config:** `VertexAttribL*EXT`, pointer setup, getters; all aliased to core equivalents.
- **Dependencies:** Requires double-precision attribute support in backend.
- **Integration role:** Extension naming layer for core ARB_vertex_attrib_64bit behavior.
- **Risks / study notes:** Stride/type validation and alignment handling should be verified in implementation.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/EXT_window_rectangles.xml`
- **Purpose:** Window-rectangle clipping/scissoring extension.
- **Important symbols/config:** inclusive/exclusive mode enums and `WindowRectanglesEXT` (`exec="dlist"`).
- **Dependencies:** `Get` sizing metadata for query enums.
- **Integration role:** Adds pipeline clip-region control entrypoint.
- **Risks / study notes:** Count/array-size (`4*count`) handling is key for marshalling safety.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/GL3x.xml`
- **Purpose:** Core OpenGL 3.0–3.3 enums/functions and many extension aliases into core.
- **Important symbols/config:** Large token sets per version; function entries include `no_error`, `exec`, marshalling hooks, and alias relationships (draw buffers2, transform feedback, gpu_shader4, texture_integer, etc.).
- **Dependencies:** Strongly tied to extension XMLs and `apiexec` version conditions.
- **Integration role:** Central core-profile API definition for GL3 generation.
- **Risks / study notes:** This is a high-coupling file; alias drift or wrong ES/core gating can break generated dispatch tables broadly.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/GL4x.xml`
- **Purpose:** Core OpenGL 4.x incremental tokens and selected function aliases.
- **Important symbols/config:** 4.0 blend/min-sample APIs, 4.3 SSBO tokens, 4.5 `MemoryBarrierByRegion`, 4.6 SPIR-V and indirect-count aliases.
- **Dependencies:** References extension-defined implementations (`PolygonOffsetClampEXT`, `SpecializeShaderARB`, ARB indirect parameters).
- **Integration role:** Adds later-core declarations while reusing extension backends.
- **Risks / study notes:** Alias-only core promotion requires tight sync with extension function availability.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/GREMEDY_string_marker.xml`
- **Purpose:** Debug marker extension function declaration.
- **Important symbols/config:** Single `StringMarkerGREMEDY`.
- **Dependencies:** None beyond generic dispatch generation.
- **Integration role:** Optional vendor debug hook.
- **Risks / study notes:** Low risk; mostly extension exposure bookkeeping.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/INTEL_performance_query.xml`
- **Purpose:** Intel performance query API + enums.
- **Important symbols/config:** Query discovery/introspection/create/begin/end/data retrieval functions and counter metadata enums.
- **Dependencies:** Driver-side performance backend and query object management.
- **Integration role:** Vendor performance telemetry interface wiring.
- **Risks / study notes:** Struct/layout compatibility of returned counter data is critical; query lifecycle misuse can cause hard-to-debug failures.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/KHR_context_flush_control.xml`
- **Purpose:** Defines context release behavior enums.
- **Important symbols/config:** `CONTEXT_RELEASE_BEHAVIOR`, `*_FLUSH`.
- **Dependencies:** Context creation/attribute plumbing (outside this XML).
- **Integration role:** Token definitions only; no functions.
- **Risks / study notes:** Low risk in generator; runtime semantics are elsewhere.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/KHR_debug.xml`
- **Purpose:** Full KHR_debug API and enums, plus KHR-suffixed ES entry aliases.
- **Important symbols/config:** Debug message control/callback/log APIs, object labels, debug groups, extensive source/type/severity enums and query limits.
- **Dependencies:** Requires callback plumbing and message ring/logging subsystem in runtime.
- **Integration role:** Cross-API debug/introspection surface standardization.
- **Risks / study notes:** Pointer callback ABI and length/count parameters are high-risk areas; dual unsuffixed/suffixed entry management must remain consistent.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/KHR_robustness.xml`
- **Purpose:** GL-side robustness/reset notification and safe-read APIs.
- **Important symbols/config:** reset status/strategy enums; `GetGraphicsResetStatus`, `ReadnPixels`, `GetnUniform*` aliased to ARB.
- **Dependencies:** Robust context support and bounded read implementations.
- **Integration role:** GL robustness entry definitions for secure bounded readback.
- **Risks / study notes:** `bufSize` enforcement correctness is critical for memory safety claims.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/KHR_robustness_es.xml`
- **Purpose:** ES-side KHR robustness + EXT_robustness entry declarations.
- **Important symbols/config:** KHR-suffixed and EXT-suffixed robustness functions, mostly aliasing ARB names.
- **Dependencies:** Same robustness backend as GL variant.
- **Integration role:** API-suffix compatibility across ES extension variants.
- **Risks / study notes:** Multiple suffix families for same backend call increase dispatch mapping surface for regressions.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/KHR_shader_subgroup.xml`
- **Purpose:** Shader subgroup capability enums.
- **Important symbols/config:** subgroup size/stages/features/feature-bit enums with `Get*` sizing metadata.
- **Dependencies:** No functions here; backend capability reporting.
- **Integration role:** Token exposure for subgroup feature queries.
- **Risks / study notes:** Low generator risk; ensure reported feature bits match real hardware support.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/KHR_texture_compression_astc.xml`
- **Purpose:** KHR ASTC LDR compressed texture format tokens.
- **Important symbols/config:** 2D ASTC RGBA and sRGB format enums.
- **Dependencies:** Texture format tables in driver/runtime.
- **Integration role:** Adds standardized ASTC tokens for apps/shaders.
- **Risks / study notes:** Token-only here; runtime decode/support matrix is external.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/MESA_tile_raster_order.xml`
- **Purpose:** Mesa-specific tile rasterization order enums.
- **Important symbols/config:** Fixed/increasing-X/increasing-Y enums.
- **Dependencies:** Vendor-specific rendering behavior support.
- **Integration role:** Token exposure without functions.
- **Risks / study notes:** Low generation risk; behavior definition likely implementation-specific and subtle.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_alpha_to_coverage_dither_control.xml`
- **Purpose:** NV alpha-to-coverage dithering control API.
- **Important symbols/config:** mode enums + `AlphaToCoverageDitherControlNV` (`no_error`).
- **Dependencies:** Multisample pipeline state machinery.
- **Integration role:** Vendor state-control entrypoint.
- **Risks / study notes:** Small surface; no-error path correctness still needed.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_conditional_render.xml`
- **Purpose:** NV conditional rendering extension declarations.
- **Important symbols/config:** query wait mode enums; `BeginConditionalRenderNV`/`EndConditionalRenderNV` alias core.
- **Dependencies:** Query object subsystem.
- **Integration role:** Vendor-name compatibility for conditional rendering.
- **Risks / study notes:** Category name typo (`condtitional`) is notable; generator must key off XML semantics, not spelling assumptions.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_copy_image.xml`
- **Purpose:** Declares image subresource copy API.
- **Important symbols/config:** `CopyImageSubDataNV` with full src/dst region parameters (`no_error`).
- **Dependencies:** Texture/renderbuffer/image compatibility checks in runtime.
- **Integration role:** Vendor form of copy-image functionality.
- **Risks / study notes:** Large parameter set makes bounds/format compatibility bugs likely in implementation.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_half_float.xml`
- **Purpose:** Legacy NV half-float fixed-function + attrib APIs.
- **Important symbols/config:** Extensive `*hNV/*hvNV` commands, mostly `exec="beginend"` and `deprecated="3.1"`.
- **Dependencies:** Compatibility profile and immediate-mode execution paths.
- **Integration role:** Backward compatibility for old half-float interfaces.
- **Risks / study notes:** Large deprecated surface; high maintenance cost and limited modern test coverage risk.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_primitive_restart.xml`
- **Purpose:** NV primitive restart extension declarations.
- **Important symbols/config:** restart enums, `PrimitiveRestartNV`, `PrimitiveRestartIndexNV` alias core.
- **Dependencies:** Indexed draw primitive assembly behavior.
- **Integration role:** Vendor alias path to primitive restart controls.
- **Risks / study notes:** Compatibility/deprecation gating should be checked (`PrimitiveRestartNV` deprecated).

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_texture_barrier.xml`
- **Purpose:** Declares texture barrier API.
- **Important symbols/config:** `TextureBarrierNV` (`exec="dlist"`, `es2="2.0"`).
- **Dependencies:** Hazard/synchronization semantics in pipeline.
- **Integration role:** Vendor path for read-after-write texture hazard control.
- **Risks / study notes:** Runtime memory-order semantics are critical; XML surface is small.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_timeline_semaphore.xml`
- **Purpose:** NV timeline semaphore API/enums.
- **Important symbols/config:** semaphore create/parameter/get APIs; timeline type/value enums; max-difference query enum with many `Get*` size tags.
- **Dependencies:** External semaphore infrastructure and synchronization backend.
- **Integration role:** Adds timeline semantics on top of semaphore model.
- **Risks / study notes:** Parameter direction annotations look inconsistent (`const GLint *` with `output="true"`), worth auditing generator/runtime handling.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/NV_viewport_swizzle.xml`
- **Purpose:** NV viewport component swizzle control.
- **Important symbols/config:** `ViewportSwizzleNV` (`no_error`, ES3.1 gate) and positive/negative axis swizzle enums.
- **Dependencies:** Viewport-array/state handling.
- **Integration role:** Vendor extension for clip-space remapping per viewport.
- **Risks / study notes:** Validate per-index bounds and swizzle enum acceptance paths.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/OES_EGL_image.xml`
- **Purpose:** OES EGLImage target binding APIs.
- **Important symbols/config:** `EGLImageTargetTexture2DOES`, `EGLImageTargetRenderbufferStorageOES`.
- **Dependencies:** EGLImage interop plumbing.
- **Integration role:** ES image-sharing bridge entrypoints.
- **Risks / study notes:** Parameter name `writeOffset` appears non-standard for EGLImage pointer (likely naming artifact); semantics depend on runtime mapping.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/OES_fixed_point.xml`
- **Purpose:** OES fixed-point API surface (ES1 era).
- **Important symbols/config:** Defines `fixed/clampx` types and large set of `*xOES` functions aliased to fixed-point equivalents; includes texgen and point/clip/lighting APIs.
- **Dependencies:** ES1 compatibility stack and fixed-point conversion logic.
- **Integration role:** Legacy ES fixed-point dispatch coverage.
- **Risks / study notes:** Marked “extension is incomplete” in comment; legacy path likely under-tested.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/OES_single_precision.xml`
- **Purpose:** OES single-precision alternatives for ES1 APIs.
- **Important symbols/config:** `ClearDepthfOES`, `ClipPlanefOES`, `DepthRangefOES`, `FrustumfOES`, `OrthofOES`.
- **Dependencies:** ES1 matrix/clip state functions.
- **Integration role:** Float-based convenience/compatibility layer.
- **Risks / study notes:** Low complexity; ensure desktop=false gates for getter variants stay consistent.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/OES_texture_compression_astc.xml`
- **Purpose:** OES ASTC tokens including 2D and 3D ASTC formats.
- **Important symbols/config:** Reuses KHR 2D tokens + OES 3D ASTC format enums.
- **Dependencies:** Texture format registry and extension advertisement logic.
- **Integration role:** ES token exposure for ASTC superset.
- **Risks / study notes:** Token overlap with KHR file requires dedup-safe generation.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/OVR_multiview.xml`
- **Purpose:** OVR multiview framebuffer attach APIs.
- **Important symbols/config:** `FramebufferTextureMultiviewOVR`, `NamedFramebufferTextureMultiviewOVR`, `MAX_VIEWS_OVR`; `desktop="true"`, `es2="3.0"`, `no_error`.
- **Dependencies:** Multiview render path + FBO support.
- **Integration role:** VR-oriented multiview attachment control in GL/EGL ecosystems.
- **Risks / study notes:** `desktop="true"` with ES gating is unusual; verify intended API-map behavior.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/OVR_multiview_multisampled_render_to_texture.xml`
- **Purpose:** Multisampled multiview framebuffer attach API.
- **Important symbols/config:** Single function `FramebufferTextureMultisampleMultiviewOVR` (`desktop="true"`, ES3 gate, `no_error`).
- **Dependencies:** Builds on OVR multiview + multisample render-to-texture behavior.
- **Integration role:** VR render optimization path declaration.
- **Risks / study notes:** Complex semantic combination (MSAA + multiview) likely fragile in backend validation/state transitions.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/api_beginend_init_h.py`
- **Purpose:** Generates `api_beginend_init.h` mapping begin/end dispatch slots.
- **Important symbols/config:** Scans `exec_flavor == 'beginend'`; groups `SET_*` by `apiexec.get_api_condition`; special-case `VertexAttrib[1-4].*ARB` desktop vs GLES2 naming.
- **Dependencies:** `gl_XML`, `apiexec`, regex, license template.
- **Integration role:** Produces conditional dispatch init code for immediate-mode table.
- **Risks / study notes:** Regex/special-case logic is fragile; wrong NAME vs NAME_ES mapping can miswire GLES callbacks.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/api_exec_decl_h.py`
- **Purpose:** Generates `api_exec_decl.h` declarations for `_mesa_*` entrypoints.
- **Important symbols/config:** Emits prototypes for all non-`skip` functions and optional `_no_error` variants.
- **Dependencies:** `gl_XML`, `apiexec`, `textwrap`.
- **Integration role:** Shared declaration header consumed by exec init and implementation C files.
- **Risks / study notes:** Must stay in lockstep with generated/implemented function sets to avoid missing/duplicate prototypes.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/api_exec_init.py`
- **Purpose:** Generates `api_exec_init.c` for `OutsideBeginEnd` dispatch initialization.
- **Important symbols/config:** `exec_flavor_map`, condition grouping by `apiexec.get_api_condition`, explicit no-error dispatch bifurcation.
- **Dependencies:** `gl_XML`, `apiexec`, context helpers (`_mesa_is_no_error_enabled` etc. in generated output assumptions).
- **Integration role:** Core runtime dispatch-table population for non-begin/end calls.
- **Risks / study notes:** Central correctness point; any condition bug causes wrong function exposure or no-error misdispatch.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/api_hw_select_init_h.py`
- **Purpose:** Generates init snippet for hardware-select variants.
- **Important symbols/config:** Emits `SET_*` for functions with `has_hw_select_variant`.
- **Dependencies:** `gl_XML`, `apiexec`.
- **Integration role:** Hooks alternate dispatch paths for hardware selection mode.
- **Risks / study notes:** Small but sensitive to metadata correctness in XML function objects.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/api_save_h.py`
- **Purpose:** Generates `api_save.h` prototypes for display-list save wrappers.
- **Important symbols/config:** Includes only `exec_flavor == 'dlist'` functions as `save_*`.
- **Dependencies:** `gl_XML`, `apiexec`.
- **Integration role:** Declaration side of display-list recording layer.
- **Risks / study notes:** If `exec_flavor` metadata is wrong, display-list recording coverage breaks silently.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/api_save_init_h.py`
- **Purpose:** Generates init mapping of dispatch entries to `save_*` functions.
- **Important symbols/config:** Emits `SET_func(table, save_func)` for all dlist-flavor functions.
- **Dependencies:** `gl_XML`, `apiexec`.
- **Integration role:** Enables display-list mode dispatch redirection.
- **Risks / study notes:** Must match `api_save_h.py`/implementation exactly; mismatches surface as unresolved symbols or wrong dispatch.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/gen/apiexec.py`
- **Purpose:** Shared policy module for API availability conditions in generated dispatch files.
- **Important symbols/config:** `exec_info` class validates version ranges; large `functions` override map for exceptional availability; `get_api_condition()` builds context predicates; `print_glapi_file()` driver.
- **Dependencies:** `gl_XML`, argparse; consumed by multiple generator scripts.
- **Integration role:** Canonical source for conditional exposure across desktop/core/ES1/ES2 in generated code.
- **Risks / study notes:** High leverage: wrong mapping causes widespread API exposure bugs. Override table contains nuanced historical exceptions; changes need careful spec/version audit.

