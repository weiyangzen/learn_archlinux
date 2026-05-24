# Research: sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_extensionsstring.c

Source group: `group-021213-5e982a0c9b99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/gldrv.h`
- Purpose: Defines the Windows OpenGL ICD-facing ABI for this frontend: GL dispatch table shape, callback table shape, driver entrypoint prototypes, and escape/present structs.
- Important symbols/config: `OPENGL_VERSION_100_ENTRIES`, `OPENGL_VERSION_110_ENTRIES`, `GLDISPATCHTABLE`, `GLCLTPROCTABLE`, `WGLCALLBACKS`, `Drv*` prototypes, `WINVER`-gated callback/present structs.
- Dependencies: Win32/GDI/WGL types (`HDC`, `HGLRC`, `PIXELFORMATDESCRIPTOR`, etc.), SAL annotations, OpenGL types.
- Integration role: Contract between opengl32/GDI and Mesa WGL code; `stw_context.c` populates `GLCLTPROCTABLE` in exactly this order.
- Risks: Any ordering/count mismatch in dispatch/callback tables is ABI-breaking; `WINVER` conditionals can desync expected callback layout across targets.
- Study notes: Treat this as canonical interface spec; cross-check table lengths and `DrvSetCallbackProcs` ordering when debugging load/make-current failures.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/meson.build`
- Purpose: Builds WGL frontend static lib (`libwgl`) and wires feature/platform sources.
- Important symbols/config: `_wgl_deps`, `with_gallium_zink` conditional dependency, Xbox conditional `stw_gdishim.c`, `-D_GDI32_`.
- Dependencies: Gallium/state-tracker deps (`driver_zink`, mesautil format, xmlconfig, optional Vulkan WSI defines).
- Integration role: Aggregates all `stw_*` units into one frontend used by higher-level Mesa Windows integration.
- Risks: Missing conditional deps/source gating can break zink or Xbox builds; `_GDI32_` define is required to avoid wrong import decorations.
- Study notes: Good map of module boundaries and optional features.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_context.c`
- Purpose: Implements WGL context lifecycle, make-current logic, context sharing, and ICD dispatch table return.
- Important symbols/config: `DrvCreateContext`, `DrvCreateLayerContext`, `stw_create_context_attribs`, `stw_make_current`, `stw_make_current_by_handles`, static `cpt` (`GLCLTPROCTABLE`), `DrvSetContext`.
- Dependencies: Mesa state tracker (`st_api_*`, `st_context_flush`), framebuffer/pixelformat modules, HUD, Win32 errors.
- Integration role: Central glue between Win32 handles (`HDC/HGLRC`) and Mesa `st_context` + drawables.
- Risks: `DrvCopyContext` is unimplemented (`assert(0)`); complex flush/reference ordering in `stw_make_current`; recursive unbind-on-failure paths need careful reasoning.
- Study notes: Focus first on `stw_make_current` and refcount interactions; it is the highest-impact correctness path.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_context.h`
- Purpose: Declares `stw_context` data model and context APIs.
- Important symbols/config: `struct stw_context` fields (`st`, `dhglrc`, `pfi`, draw/read DCs, framebuffer refs, `shared`, `hud`), context/make-current APIs.
- Dependencies: Win32, GL, `gldrv.h`, framebuffer and pipe frontend types.
- Integration role: Shared contract used by context/ext/framebuffer/interop modules.
- Risks: Field invariants (current framebuffer refs, `shared` semantics) are implicit and enforced in `.c`.
- Study notes: Use as quick index for context state ownership.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_device.c`
- Purpose: Owns global device singleton init/shutdown, screen init, options parsing, callback registration.
- Important symbols/config: global `stw_dev`, `stw_init`, `stw_init_screen`, `stw_cleanup`, `DrvSetCallbackProcs`, `DrvValidateVersion`, driconf options (`wgl_frame_latency`, `wgl_swap_interval`, `wgl_require_gdi_compat`).
- Dependencies: winsys interface, TLS, pixelformat/framebuffer, dri config parser, debug/env helpers.
- Integration role: Bootstraps all subsystems and exposes global state used by nearly every module.
- Risks: Cleanup aborts if contexts still alive (intentional leak/skip); singleton/stateful design is sensitive to init order and multi-thread teardown timing.
- Study notes: Understand `screen_initialized` and mutex scopes before tracing format/context creation issues.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_device.h`
- Purpose: Declares global device struct, locking helpers, context lookup helpers.
- Important symbols/config: `struct stw_device` (winsys, screen, mutexes, ctx table, fb list, options, callbacks, zink flag), `stw_lock_*`, `stw_lookup_context*`.
- Dependencies: util handle table/dynarray/xmlconfig, GL/WGL shim types, pixelformat metadata.
- Integration role: Central shared state and synchronization policy definition.
- Risks: Lock-order discipline is critical (`ctx_mutex`, `fb_mutex`, per-fb mutex); helpers do not guard against all lifecycle races.
- Study notes: Keep this open when auditing deadlocks/races.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_context.c`
- Purpose: Implements WGL context-related extensions (`wglCreateContextAttribsARB`, `wglMakeContextCurrentARB`, `wglGetCurrentReadDCARB`).
- Important symbols/config: attribute parsing/validation, profile/version checks, `stw_override_opengl32_entry_points`, HGLRC↔DHGLRC conversion via callback.
- Dependencies: `stw_context`, `stw_device`, pixelformat, Win32 module/proc lookup.
- Integration role: Extension path that wraps/overrides default context creation semantics and injects attribute-aware Mesa contexts.
- Risks: Drop-in vs ICD mode branching is subtle; attr parsing uses manual pointer increments; if `pfnGetDhglrc` assumptions break, handle mapping fails.
- Study notes: Key file for compatibility with apps requesting core/debug/ES profiles on Windows.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_context.h`
- Purpose: Declares helper typedefs and override hook for opengl32 entrypoints.
- Important symbols/config: `wglCreateContext_t`, `wglDeleteContext_t`, `stw_override_opengl32_entry_points`.
- Dependencies: Win32/GL types.
- Integration role: Enables alternate deployment mode where this library is not literally named `opengl32.dll`.
- Risks: Caller must provide valid create/delete pointers in drop-in mode.
- Study notes: Small but important for loader packaging scenarios.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_extensionsstring.c`
- Purpose: Implements WGL extension-string queries.
- Important symbols/config: static `stw_extension_string`, `wglGetExtensionsStringARB`, `wglGetExtensionsStringEXT`.
- Dependencies: Win32 + `wglext.h`.
- Integration role: Advertises supported WGL extensions to apps/toolkits.
- Risks: Static string can drift from actual implemented behavior.
- Study notes: Cross-check when adding/removing extension entrypoints.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_interop.c`
- Purpose: Implements Mesa-specific WGL interop entrypoints forwarding to state tracker interop APIs.
- Important symbols/config: `wglMesaGLInteropQueryDeviceInfo`, `wglMesaGLInteropExportObject`, `wglMesaGLInteropFlushObjects`, plus internal `stw_interop_*`.
- Dependencies: `state_tracker/st_interop.h`, context lookup, callback-based HGLRC conversion.
- Integration role: Bridge for external sharing/export workflows.
- Risks: Minimal validation beyond context existence; correctness depends on caller-provided structs and ST interop behavior.
- Study notes: Mostly thin wrappers; debug failures by checking context resolution first.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_interop.h`
- Purpose: Declares internal interop helper functions for `stw_context`-based calls.
- Important symbols/config: `stw_interop_query_device_info`, `stw_interop_export_object`, `stw_interop_flush_objects`.
- Dependencies: `mesa_glinterop` structs, `stw_context`.
- Integration role: Internal API boundary between WGL wrappers and ST interop calls.
- Risks: None beyond API drift with interop struct definitions.
- Study notes: Header is intentionally narrow; external WGL symbols live in `.c`.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_pbuffer.c`
- Purpose: Implements `WGL_ARB_pbuffer` and part of `WGL_ARB_render_texture` attribute handling.
- Important symbols/config: hidden window-based pbuffers, `wglCreatePbufferARB`, `wglGet/ReleasePbufferDCARB`, `wglDestroyPbufferARB`, `wglQueryPbufferARB`, `LARGE_WINDOW_SIZE`.
- Dependencies: framebuffer/pixelformat/device modules, Win32 windowing/GDI.
- Integration role: Emulates pbuffers via offscreen windows and maps pbuffer handle to `stw_framebuffer`.
- Risks: Win32 window/DC lifecycle complexity; relies on `SetPixelFormat` behavior; very large window workaround can be platform-sensitive.
- Study notes: Useful for understanding render-to-texture interoperability flow.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_pixelformat.c`
- Purpose: Implements `WGL_ARB_pixel_format` querying and choosing.
- Important symbols/config: `stw_query_attrib`, scoring table `attrib_match`, `wglChoosePixelFormatARB`, `wglGetPixelFormatAttrib*ARB`.
- Dependencies: pixelformat/device metadata, `util_format_is_float`.
- Integration role: User-facing attribute API on top of internal pixel format catalog.
- Risks: Bubble sort and scoring heuristics are simple/legacy; unsupported attributes return false, which can impact strict apps.
- Study notes: Important for app compatibility when requested format selection seems “wrong.”

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_rendertexture.c`
- Purpose: Implements `WGL_ARB_render_texture` pbuffer-texture operations.
- Important symbols/config: `wglBindTexImageARB`, `wglReleaseTexImageARB`, `wglSetPbufferAttribARB`, translation helpers for buffer/target/format.
- Dependencies: current context/framebuffer modules, `st_copy_framebuffer_to_texture`.
- Integration role: Copy-based binding from pbuffer drawable into current GL texture.
- Risks: Not true zero-copy binding; temporary pixel-format override during make-current is fragile; extra copies can cost performance.
- Study notes: Key limitation: top-to-bottom vs bottom-to-top orientation drives design.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_ext_swapinterval.c`
- Purpose: Implements `WGL_EXT_swap_control` getter/setter.
- Important symbols/config: `wglSwapIntervalEXT`, `wglGetSwapIntervalEXT`, env override `WGL_SWAP_INTERVAL`.
- Dependencies: global `stw_dev`, util debug option helpers.
- Integration role: Controls swap pacing parameter consumed by framebuffer present/swap logic.
- Risks: No real vblank sync here; actual wait is software-timed in framebuffer path.
- Study notes: Behavior is “best effort” timing, not guaranteed compositor/vsync lock.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_framebuffer.c`
- Purpose: Implements framebuffer object lifecycle, window hook reactions, present/swap paths, and pixel-format binding side-effects.
- Important symbols/config: `stw_framebuffer_create/release/update/from_*`, `DrvSetPixelFormat`, `DrvSwapBuffers`, `DrvPresentBuffers`, `wait_swap_interval`, hook proc `stw_call_window_proc`.
- Dependencies: state tracker flush/swap helpers (`stw_st_*`), winsys present/compose/shared-surface APIs, device mutexes/TLS hooks.
- Integration role: Core drawable manager bridging Win32 windows/DCs to Gallium drawables/resources.
- Risks: Complex lock/refcount ownership across global and per-fb locks; hook-thread timing; minimized/resize/present race handling.
- Study notes: Second highest-priority file after `stw_context.c` for debugging rendering/present correctness.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_framebuffer.h`
- Purpose: Declares framebuffer structure, ownership categories, and APIs.
- Important symbols/config: `enum stw_framebuffer_owner`, `struct stw_framebuffer` fields (mutex/refcnt/size/textures/swap/shared surface), lock-order documentation.
- Dependencies: Win32/GL, `stw_st.h`, pixelformat/pipe types.
- Integration role: Shared contract for all drawable and present operations.
- Risks: Comments call out strict lock ordering and destruction rules; violating them risks deadlocks/UAF.
- Study notes: Read comments here before touching refcount or lock code.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_gdishim.c`
- Purpose: Provides minimal GDI-like functions for platforms without GDI (Xbox path).
- Important symbols/config: shim `GetPixelFormat`, `DescribePixelFormat`, stub `SetPixelFormat` (currently false), stub `StretchDIBits`.
- Dependencies: pixelformat/framebuffer modules.
- Integration role: Allows WGL frontend code to compile/run in non-GDI environments with substituted behavior.
- Risks: `SetPixelFormat` and `StretchDIBits` are effectively unimplemented; callers depending on full GDI semantics may fail.
- Study notes: Platform bring-up area; likely extension point for fuller Xbox compatibility.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_gdishim.h`
- Purpose: Declares Xbox-specific Win32/GDI/WGL compatibility typedefs/macros/stubs.
- Important symbols/config: fake handle helpers (`WindowFromDC`, `GetDC`, `ReleaseDC`), PFD/LPD structs, `WGLSWAP`, `WGL_SWAP_MAIN_PLANE`.
- Dependencies: `windows.h` and `_GAMING_XBOX` guard.
- Integration role: Header-level ABI shim so shared WGL code can compile with absent system GDI headers/APIs.
- Risks: Divergence from real Win32 struct/layout semantics can cause subtle ABI bugs.
- Study notes: Treat as compatibility ABI surface, not behavior-complete implementation.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_getprocaddress.c`
- Purpose: Implements `DrvGetProcAddress` for WGL extension and GL symbol lookup.
- Important symbols/config: static `stw_extension_entries`, GL dispatch via `_mesa_glapi_get_proc_address`, no-op fallback via `stw_get_nop_function`.
- Dependencies: extension implementations, glapi, device init state.
- Integration role: Symbol resolver used by applications querying extension entrypoints.
- Risks: Returning no-op functions can hide missing-feature bugs (compatibility tradeoff); static table must match advertised extensions.
- Study notes: First place to inspect when app reports null/invalid function pointers.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_image.c`
- Purpose: Creates/destroys/translates `stw_image` wrappers for texture/renderbuffer sharing workflows.
- Important symbols/config: `stw_create_image_from_texture`, `stw_create_image_from_renderbuffer`, `stw_translate_image`, `stw_image_error`.
- Dependencies: Mesa core object lookup/completeness checks, state-tracker texture resource extraction.
- Integration role: Bridge from GL object names to `pipe_resource` + `st_egl_image` representation.
- Risks: Strict validation (target/level/depth/completeness) can reject borderline app usage; ownership is manual refcounting.
- Study notes: Useful for external image sharing paths and EGL-style interop inside WGL stack.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_image.h`
- Purpose: Declares `stw_image` object and image helper APIs.
- Important symbols/config: `struct stw_image` (`pres`, `level`, `layer`, `format`), `enum stw_image_error`.
- Dependencies: `pipe/p_state.h`, GL enums, `stw_context`.
- Integration role: Small internal API for image export/import related code.
- Risks: None notable; simple data container API.
- Study notes: Keeps image path decoupled from larger context/framebuffer code.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_nopfuncs.c`
- Purpose: Defines no-op stubs for selected unsupported GL extension calls to avoid app crashes on NULL calls.
- Important symbols/config: many `nop_*` functions and lookup table in `stw_get_nop_function`.
- Dependencies: GL types, debug logging.
- Integration role: Compatibility safety net used by `DrvGetProcAddress`.
- Risks: Silent functional degradation; apps may continue with incorrect rendering instead of failing fast.
- Study notes: Additions here should be conservative and well-logged.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_nopfuncs.h`
- Purpose: Declares `stw_get_nop_function`.
- Important symbols/config: single function returning `PROC`.
- Dependencies: `PROC` type availability from Windows headers included upstream.
- Integration role: Header glue for getprocaddress fallback.
- Risks: Minimal.
- Study notes: Tiny API surface by design.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_pixelformat.c`
- Purpose: Builds and queries internal pixel format catalog; implements driver-side pixel format APIs and heuristic chooser.
- Important symbols/config: static color/depth/sample/flag tables, `stw_pixelformat_init`, `stw_pixelformat_get_*`, `DrvDescribePixelFormat`, `stw_pixelformat_choose`, env `WGL_FORCE_MSAA`, option `wgl_require_gdi_compat`.
- Dependencies: pipe screen format support queries, device options, GDI/driver entrypoints.
- Integration role: Source of truth for what visual formats are exposed to WGL and how they map to Gallium `st_visual`.
- Risks: Large combinatorial format generation; heuristics may not match app expectations; zink-specific depth/stencil handling differs.
- Study notes: Critical for format mismatch bugs and pbuffer/window format compatibility issues.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_pixelformat.h`
- Purpose: Declares pixel format metadata struct and query APIs.
- Important symbols/config: `struct stw_pixelformat_info` (`PIXELFORMATDESCRIPTOR`, `st_visual`, bind-to-texture flags, ID).
- Dependencies: Win32 PFD, `frontend/api.h`, util formats.
- Integration role: Shared metadata contract consumed by context/framebuffer/ext modules.
- Risks: Any structural/semantic drift impacts many call paths.
- Study notes: Good anchor when tracing pixel-format-dependent failures.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_st.c`
- Purpose: Implements state-tracker drawable backend: attachment allocation/validation, front flush, swap/present, MSAA resolve, zink drawable path.
- Important symbols/config: `stw_st_framebuffer_validate*`, `stw_st_flush`, `stw_st_swap_framebuffer_locked`, `stw_pipe_blit`, fake-front handling, `stwfb_ID`.
- Dependencies: Gallium `pipe_resource`/blit/flush APIs, state tracker context API, winsys framebuffer/present interface, optional zink/kopper Vulkan surface setup.
- Integration role: Core rendering backend glue between Mesa ST and WGL framebuffer objects.
- Risks: Attachment bookkeeping and swap/front aliasing are subtle; zink path uses loader-private data and has additional failure modes.
- Study notes: Pair with `stw_framebuffer.c` to understand full render-to-present pipeline.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_st.h`
- Purpose: Declares ST framebuffer helper APIs used by higher-level WGL modules.
- Important symbols/config: creation/destruction, flush, swap, attachment resource getter, `stw_own_mutex`.
- Dependencies: Win32 + frontend attachment types.
- Integration role: Interface boundary for ST-specific drawable operations.
- Risks: None major; correctness mostly in implementation.
- Study notes: Use as quick symbol map during call-chain tracing.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_tls.c`
- Purpose: Manages per-thread TLS data and Win32 hooks for window message monitoring across threads.
- Important symbols/config: `tlsIndex`, `g_pendingTlsData`, `stw_tls_init/init_thread/cleanup*`, `stw_tls_get_data`, hook setup via `SetWindowsHookEx`.
- Dependencies: Win32 TLS and ToolHelp thread enumeration APIs, framebuffer hook callback declaration.
- Integration role: Ensures resize/destroy window notifications are observed even for threads existing before DLL load.
- Risks: Global pending-list synchronization complexity; hook install failures can reduce framebuffer update/destruction tracking.
- Study notes: Key for multi-threaded app behavior and DLL lifecycle edge cases.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_tls.h`
- Purpose: Declares TLS data structure and TLS/hook lifecycle APIs.
- Important symbols/config: `struct stw_tls_data` (`dwThreadId`, hook handle, linked-list pointer), `stw_call_window_proc` prototype.
- Dependencies: Win32 types.
- Integration role: Shared contract between TLS and framebuffer hook logic.
- Risks: None beyond implementation dependencies in `.c`.
- Study notes: Small but central to cross-thread window event handling.

### FILE: `sources/graphics/mesa/src/gallium/frontends/wgl/stw_winsys.h`
- Purpose: Defines abstract winsys interface used by WGL frontend for screen creation, present/compose, shared surfaces, and optional per-window framebuffer objects.
- Important symbols/config: `struct stw_winsys`, `struct stw_winsys_framebuffer`, methods `create_screen`, `present`, `compose`, `create_framebuffer`, `set_latency`, etc.
- Dependencies: Gallium frontend attachment/resource/context types, Win32 HDC/HWND.
- Integration role: Platform/backend abstraction seam; concrete winsys implementations plug driver-specific presentation logic.
- Risks: Optional callbacks require robust null-checking (done in callers); contract mismatches can break present/swap paths.
- Study notes: Use this to map frontend code paths to backend-specific implementations (e.g., d3d12/zink winsys).

