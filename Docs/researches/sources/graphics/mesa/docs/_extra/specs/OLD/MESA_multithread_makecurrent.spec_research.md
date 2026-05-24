# Research: sources/graphics/mesa/docs/_extra/specs/OLD/MESA_multithread_makecurrent.spec

Source group: `group-020584-0b731705d26e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/EGL_MESA_screen_surface.txt`
- **Purpose:** Adds a fourth EGL surface type (`screen surface`) for direct scanout to monitors, plus screen/mode enumeration and mode switching.
- **Important symbols/configuration:** `EGLModeMESA`, `EGLScreenMESA`; creation/show/query APIs like `eglCreateScreenSurfaceMESA`, `eglShowSurfaceMESA`, `eglGetScreensMESA`, `eglChooseModeMESA`; tokens such as `EGL_SCREEN_POSITION_MESA`, `EGL_REFRESH_RATE_MESA`, `EGL_NO_MODE_MESA`.
- **Dependencies:** EGL 1.0+.
- **Integration role:** Early Mesa EGL path for display-mode control and panning semantics at EGL level (pre-modern KMS/DRM-style approaches).
- **Risks/limitations:** Marked obsolete; many unresolved/deferred issues (hotplug, interlace, blanking, mode-string semantics, rename discussions); draft language admits it “has to be rewritten.”
- **Study notes:** Useful as historical context for how mode objects were modeled parallel to `EGLConfig`, and for understanding why later APIs split display management into layered extensions/platform APIs.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_agp_offset.spec`
- **Purpose:** Exposes AGP-aperture byte offset for a pointer allocated via NV vertex-array-range memory APIs.
- **Important symbols/configuration:** `glXGetAGPOffsetMESA(const void *pointer)` returns unsigned offset, or `~0` on invalid pointer.
- **Dependencies:** OpenGL 1.0+, `GLX_NV_vertex_array_range` (and implicitly `GL_NV_vertex_array_range` ecosystem).
- **Integration role:** Client-side helper for legacy AGP memory workflows in GLX apps.
- **Risks/limitations:** Obsolete and superseded by VBO (`ARB_vertex_buffer_object`); depends on poorly formalized NV/GLX AGP extension ecosystem.
- **Study notes:** Good artifact for transition from pointer-based GPU memory access to object/buffer abstractions.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_multithread_makecurrent.spec`
- **Purpose:** Relaxes GLX rule so a **direct** rendering context may be current in multiple threads simultaneously.
- **Important symbols/configuration:** No new API/tokens; spec text modifies `glXMakeContextCurrent` / `glXMakeCurrent` BadAccess conditions to apply only to indirect contexts.
- **Dependencies:** OpenGL 1.0+, GLX 1.3+.
- **Integration role:** Behavioral extension for multi-threaded apps that prefer one shared context with app-managed mutexing.
- **Risks/limitations:** Application must synchronize GL access; drawable rebinding affects all threads sharing the context; only direct contexts covered.
- **Study notes:** Critical historical note on Mesa’s threading contract: reference counting required thread-safe, but GL command synchronization stays app responsibility.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_packed_depth_stencil.spec`
- **Purpose:** Adds packed depth+stencil pixel transfer formats for `ReadPixels` / `DrawPixels`.
- **Important symbols/configuration:** `GL_DEPTH_STENCIL_MESA`; types like `GL_UNSIGNED_INT_24_8_MESA`, `GL_UNSIGNED_INT_8_24_REV_MESA`, `GL_UNSIGNED_SHORT_15_1_MESA`, `GL_UNSIGNED_SHORT_1_15_REV_MESA`.
- **Dependencies:** Interacts with `EXT_abgr`, `SGIS_texture4D`, `EXT_cmyka`, `ARB_packed_pixels`.
- **Integration role:** Early Mesa-specific precursor to standardized packed depth-stencil handling.
- **Risks/limitations:** Obsolete; internal inconsistencies/typos in token tables (e.g., mixed `_INT_24_8` vs `_SHORT_24_8` lines) indicate draft-era instability.
- **Study notes:** Useful for mapping old Mesa token lineage to later ARB/EXT packed depth-stencil standards.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_program_debug.spec`
- **Purpose:** Provides low-level hooks for stepping/inspecting ARB/NV vertex/fragment programs via callbacks.
- **Important symbols/configuration:** `ProgramCallbackMESA`, `GetProgramRegisterfvMESA`; enable bits `FRAGMENT_PROGRAM_CALLBACK_MESA`, `VERTEX_PROGRAM_CALLBACK_MESA`; position queries `*_PROGRAM_POSITION_MESA`.
- **Dependencies:** OpenGL 1.4 + one of `ARB_vertex_program` / `ARB_fragment_program` / NV variants.
- **Integration role:** External debugger tooling hook; GL invokes callback before each program instruction.
- **Risks/limitations:** Callback may only safely issue limited `glGet*`-style queries; other GL calls are undefined behavior; potentially large performance fallback.
- **Study notes:** Shows Mesa’s “minimal hook, debugger out-of-GL” philosophy and early shader/program introspection constraints.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_resize_buffers.spec`
- **Purpose:** Lets apps explicitly notify Mesa that window size changed when normal viewport/event integration is absent.
- **Important symbols/configuration:** `glResizeBuffersMESA(void)`.
- **Dependencies:** Mesa 2.2+.
- **Integration role:** Utility for standalone/client-library deployments where Mesa cannot receive window-system resize callbacks.
- **Risks/limitations:** Obsolete; manual call required; invalid between `Begin/End`.
- **Study notes:** Historically important for older embedding models where GL library and window system were loosely coupled.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_set_3dfx_mode.spec`
- **Purpose:** Switches Mesa Glide driver between windowed and fullscreen rendering modes.
- **Important symbols/configuration:** `glXSet3DfxModeMESA(GLint mode)`; mode tokens `GLX_3DFX_WINDOW_MODE_MESA`, `GLX_3DFX_FULLSCREEN_MODE_MESA`.
- **Dependencies:** OpenGL 1.0+, GLX 1.0+.
- **Integration role:** Driver-specific runtime mode toggle for legacy 3dfx/Glide backend.
- **Risks/limitations:** Obsolete hardware path; only one drawable/context at a time in Glide driver; client-side only.
- **Study notes:** Purely historical; useful only when reading very old Mesa Glide codepaths.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_shader_debug.spec`
- **Purpose:** Proposes shader debug objects and GLSL debug intrinsics (`printMESA`, `assertMESA`) to capture runtime diagnostics.
- **Important symbols/configuration:** `CreateDebugObjectMESA`, `ClearDebugLogMESA`, `GetDebugLogMESA`, `GetDebugLogLengthMESA`; tokens `DEBUG_OBJECT_MESA`, `DEBUG_PRINT_MESA`, `DEBUG_ASSERT_MESA`.
- **Dependencies:** OpenGL 1.0 + `ARB_shader_objects` + `ARB_shading_language_100`; written vs GL 1.5 / GLSL 1.10.
- **Integration role:** Runtime logging channel attached to program objects, with per-shader-type logs.
- **Risks/limitations:** Obsolete and incomplete (`Errors/New State/TBD`, formatting unresolved, sample code TBD); speculative design quality.
- **Study notes:** Valuable as a failed/partial design ancestor to modern debug/instrumentation ideas, not as implementable normative spec.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_sprite_point.spec`
- **Purpose:** Renders points as textured screen-aligned quads (“sprite points”) for particle-style workloads.
- **Important symbols/configuration:** `SPRITE_POINT_MESA` enable; proposed `MAX_SPRITE_POINT_SIZE_MESA` query; fixed corner texcoord mapping (0..1) with inherited `r/q`.
- **Dependencies:** Affected by `GL_EXT_point_parameters` and `GL_ARB_multitexture`.
- **Integration role:** Mesa-specific precursor concept to `GL_ARB_point_sprite`.
- **Risks/limitations:** Obsolete; draft has unresolved items (`TBD`, unknown enum values `0x????`), and behavior caveats (ignores `POINT_SMOOTH`, polygon-mode/cull ambiguities).
- **Study notes:** Good for historical semantics of point-sprite generation and fixed-function texture-coordinate rules.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_swap_frame_usage.spec`
- **Purpose:** Provides frame-swap timing utilization and missed-frame tracking for GLX direct contexts.
- **Important symbols/configuration:** `glXGetFrameUsageMESA`, `glXBeginFrameTrackingMESA`, `glXEndFrameTrackingMESA`, `glXQueryFrameTrackingMESA`; usage metric based on swap completion-to-completion timing.
- **Dependencies:** Interacts with `GLX_SGI_swap_control`, `GLX_MESA_swap_control`, `GLX_OML_sync_control`; based on `WGL_I3D_swap_frame_usage`.
- **Integration role:** Performance telemetry for swap pacing / frame budget adherence.
- **Risks/limitations:** Obsolete; direct-context only (`GLX_BAD_CONTEXT` otherwise); semantics vary with active swap-control extension.
- **Study notes:** Helpful for understanding old GLX timing instrumentation before broader compositor-era frame pacing tools.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_texture_array.spec`
- **Purpose:** Mesa extension aligning array textures with `EXT_texture_array`, including ARB_fragment_program grammar and FBO layer attachment behavior.
- **Important symbols/configuration:** `TEXTURE_1D_ARRAY_EXT`, `TEXTURE_2D_ARRAY_EXT`, proxy/binding/max-layer tokens, `FramebufferTextureLayerEXT`, fragment-program targets (`ARRAY1D/ARRAY2D`, shadow variants).
- **Dependencies:** OpenGL 1.2 or `EXT_texture3D`; optional interactions with `ARB_fragment_program(_shadow)`, `EXT_framebuffer_object`, S3TC-related extensions.
- **Integration role:** Bridge/compat layer evolving earlier Mesa-specific “texture stack” ideas toward EXT-style array textures.
- **Risks/limitations:** Deprecated and removed in Mesa 10.1; long spec with many copied/adapted edits and some textual typos; superseded by core/EXT/ARB standardized paths.
- **Study notes:** High-value historical map of how Mesa converged extension-specific behavior onto EXT/OpenGL 2.x language and FBO/FP interactions.

### FILE: `sources/graphics/mesa/docs/_extra/specs/OLD/MESA_trace.spec`
- **Purpose:** Adds in-driver GL call tracing controls producing readable (potentially compilable) C-style logs with selectable verbosity/data capture.
- **Important symbols/configuration:** Lifecycle/control APIs `NewTraceMESA`, `EndTraceMESA`, `EnableTraceMESA`, `DisableTraceMESA`; annotation/assert APIs (`TraceCommentMESA`, `TraceTextureMESA`, `TracePointerRangeMESA`, `TraceAssertAttribMESA`); mask bits like `TRACE_OPERATIONS_BIT_MESA`, `TRACE_ERRORS_BIT_MESA`.
- **Dependencies:** OpenGL 1.2.
- **Integration role:** Client-side dispatch-chain tracing facility integrated with Mesa namespace/dispatch model, not a wrapper-DLL requirement.
- **Risks/limitations:** Obsolete; may alter timing and inject extra `GetError` / state queries when error/assert tracing enabled; most trace commands illegal inside `Begin/End`.
- **Study notes:** Captures an early structured tracing design (categories, annotations, replay-oriented logs) that predates modern GPU debugging/profiling stacks.

