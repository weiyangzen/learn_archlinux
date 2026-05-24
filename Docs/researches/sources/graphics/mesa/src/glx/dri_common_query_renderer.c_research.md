# Research: sources/graphics/mesa/src/glx/dri_common_query_renderer.c

Source group: `group-021412-29c0e012961a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/glx/applegl_glx.c`
- **Purpose:** Apple-specific GLX backend (`GLX_USE_APPLEGL`) for context/screen/display creation and context bind/unbind/wait hooks.
- **Important symbols/configuration:** `applegl_context_vtable`, `applegl_screen_vtable`, `applegl_create_context`, `applegl_create_screen`, `applegl_create_display`, `applegl_get_proc_address`; uses sentinel `gc->xid = 1` and sets `isDirect = GL_TRUE`.
- **Dependencies:** Apple GLX/CGL shims (`apple_glx_*`, `apple_cgl_get_dl_handle`), core GLX client structs/vtables, `__glXSendError`.
- **Integration role:** Selected by compile-time guard; plugs into generic GLX flow via `glx_screen`/`glx_context` vtables and delegates real work to Apple bridge.
- **Risks:** Returns `1` in some failure paths due to GLX error-code overlap comments; manual fake XID logic is fragile; TODOs indicate incomplete integration with indirect path and struct layering.
- **Study notes:** Compare with DRI path to understand which invariants are emulated vs truly implemented on Apple.

## `sources/graphics/mesa/src/glx/clientattrib.c`
- **Purpose:** Client-side implementation of `glEnableClientState`, `glDisableClientState`, `glPushClientAttrib`, `glPopClientAttrib` for indirect/Apple-enabled builds.
- **Important symbols/configuration:** `do_enable_disable`, `__indirect_glPushClientAttrib`, `__indirect_glPopClientAttrib`; stack depth uses `__GL_CLIENT_ATTRIB_STACK_DEPTH`.
- **Dependencies:** Current context from `__glXGetCurrentContext`, array-state helpers (`__glXSetArrayEnable`, `__glXPushArrayState`, `__glXPopArrayState`), GL error reporting via `__glXSetError`.
- **Integration role:** Maintains client-side GL attribute shadow state that indirect protocol packing relies on.
- **Risks:** Manual stack memory allocation/reuse; stack overflow/underflow handled but still easy to misuse in callers; texture unit index logic depends on external active-unit correctness.
- **Study notes:** Pair with `indirect_vertex_array` and context init code that sets up `client_state_private`.

## `sources/graphics/mesa/src/glx/clientinfo.c`
- **Purpose:** Sends client capability/version information to server using best GLX protocol flavor supported.
- **Important symbols/configuration:** `glxSendClientInfo`; static tables `gl_versions`, `gl_versions_profiles`, `glx_extensions`; server extension scan for `GLX_ARB_create_context(_profile)`.
- **Dependencies:** XCB GLX requests (`xcb_glx_client_info`, `_set_client_info_arb`, `_set_client_info_2arb`), `XGetXCBConnection`, per-screen `serverGLXexts`.
- **Integration role:** Early handshake after display init so server knows client-supported GL versions/profiles/extensions.
- **Risks:** Extension string parsing is substring-based with manual boundary checks; hardcoded version/profile matrix may lag future APIs.
- **Study notes:** The comments explain compatibility behavior modeled after NVIDIA; useful for protocol-interoperability rationale.

## `sources/graphics/mesa/src/glx/compsize.c`
- **Purpose:** Computes pixel/data sizing for protocol packing and image transfer.
- **Important symbols/configuration:** `__glElementsPerGroup`, `__glBytesPerElement`, `__glImageSize`; special handling for packed pixel types and proxy targets.
- **Dependencies:** GL enums/types, used by higher-level pack/unpack helpers.
- **Integration role:** Core utility used whenever GLX must compute payload sizes for image commands.
- **Risks:** Returns `0` for invalid/unsupported combinations, which callers must treat as error; integer multiplications can overflow for very large dimensions (no explicit overflow guards).
- **Study notes:** Proxy targets intentionally return zero; behavior aligns with “no storage” semantics.

## `sources/graphics/mesa/src/glx/create_context.c`
- **Purpose:** Implements `glXCreateContextAttribsARB` with attribute processing, backend selection, and server-side context creation request.
- **Important symbols/configuration:** `glXCreateContextAttribsARB`; compatibility macro for `X_GLXCreateContextAttribsARB` typo; optional clearing of `__DRI_CTX_FLAG_RESET_ISOLATION` via Gallium config.
- **Dependencies:** GLX screen/config/context internals, DRI/indirect creators, XCB request `xcb_glx_create_context_attribs_arb_checked`, `__glXSendError`.
- **Integration role:** Main modern context-creation entry point; bridges API-level attrib list to backend context objects and protocol XID binding.
- **Risks:** Screen inference when `config == NULL` relies on `GLX_SCREEN` attr; mixed Xlib/XCB error handling is subtle; forced-direct override can change app-requested behavior.
- **Study notes:** Error path intentionally issues `XNoOp` to ensure unique serial before synthetic error delivery.

## `sources/graphics/mesa/src/glx/dri3_glx.c`
- **Purpose:** DRI3 direct-rendering backend: screen init, drawable lifecycle, swap/timing hooks, flush/wait integration.
- **Important symbols/configuration:** `dri3_create_screen`, `dri3_create_drawable`, `dri3_swap_buffers`, `dri3_wait_for_msc/sbc`, `dri3_set_swap_interval`, `dri3_deinit_screen`; loader vtable `glx_dri3_vtable`.
- **Dependencies:** X11/XCB DRI3 + Present, loader_dri3 helper APIs, DRI context/screen APIs, GLX core structs.
- **Integration role:** Provides GLX_DRIVER_DRI3 path and wires `glx_screen->driScreen` callbacks consumed by generic GLX operations.
- **Risks:** Multi-GPU/offload path is complex (render/display fd split, optional secondary screen); many resource ownership branches; zink detection short-circuits normal path.
- **Study notes:** Watch interplay between `driScreenDisplayGPU`, `prefer_back_buffer_reuse`, and texture-from-pixmap capability.

## `sources/graphics/mesa/src/glx/dri3_priv.h`
- **Purpose:** Private structs for DRI3 backend screen/drawable state.
- **Important symbols/configuration:** `struct dri3_screen` (GPU FDs, display-GPU screen, back-buffer reuse flag), `struct dri3_drawable` (base + `loader_dri3_drawable`, FPS counters).
- **Dependencies:** `loader_dri3_helper.h`, `mesa_interface.h`, GLX base structs.
- **Integration role:** Shared state contract between `dri3_glx.c` and loader callbacks.
- **Risks:** Lifetime correctness for dual FDs and optional `driScreenDisplayGPU` is critical.
- **Study notes:** Comments document PRIME/offload rationale and compatibility constraints.

## `sources/graphics/mesa/src/glx/dri_common.c`
- **Purpose:** Shared direct-rendering utilities across DRI2/DRI3/swrast-like paths: config matching, drawable fetch/release, attrib conversion, context lifecycle, driver info APIs.
- **Important symbols/configuration:** `driConvertConfigs`, `driFetchDrawable`, `driReleaseDrawables`, `dri_convert_glx_attribs`, `dri_create_context_attribs`, `dri_screen_init`, `glXGetScreenDriver`, `glXGetDriverConfig`.
- **Dependencies:** GLX internals, DRI interfaces, Xlib/XCB, loader utilities, set/hash utilities, pthread mutex.
- **Integration role:** Central glue layer translating GLX abstractions to DRI backend expectations.
- **Risks:** Complex drawable “zombie” handling for native windows can leak or prematurely destroy if state tracking breaks; many protocol/semantic validation branches in attrib conversion.
- **Study notes:** `glXGetDriverConfig` includes static-lifetime cache plus `atexit` cleanup to avoid keeping drivers loaded.

## `sources/graphics/mesa/src/glx/dri_common.h`
- **Purpose:** Public internal header for shared DRI GLX interfaces and data structures.
- **Important symbols/configuration:** `__GLXDRIconfigPrivate`, `struct dri_ctx_attribs`, prototypes for context/bind/query/screen-init helpers, exported `dri_screen_vtable`.
- **Dependencies:** `mesa_interface.h`, `loader.h`, GLX types.
- **Integration role:** Contract layer consumed by DRI backends and generic GLX code.
- **Risks:** API drift risk if implementations change without updating shared declarations.
- **Study notes:** Guarded by `GLX_DIRECT_RENDERING`; non-DRI builds exclude this surface.

## `sources/graphics/mesa/src/glx/dri_common_query_renderer.c`
- **Purpose:** Implements GLX_MESA_query_renderer bridge from GLX attributes to DRI renderer queries.
- **Important symbols/configuration:** mapping table `query_renderer_map`, `glx_dri_query_renderer_integer`, `glx_dri_query_renderer_string`, profile-bit conversion helper.
- **Dependencies:** DRI query functions, GLX/DRI enum definitions, shared `dri_common.h`.
- **Integration role:** Backing implementation for renderer metadata extension queries.
- **Risks:** Assumes higher-level filtering of invalid attributes; low-level functions trust callers.
- **Study notes:** Preferred-profile conversion only rewrites specific bitmasks; other combinations pass through.

## `sources/graphics/mesa/src/glx/drisw_glx.c`
- **Purpose:** Software-rendering GLX backend (swrast) with optional XSHM transport and optional kopper/zink path.
- **Important symbols/configuration:** XSHM error trap (`handle_xerror`), loader extensions (`swrastLoaderExtension[_shm]`, `kopperLoaderExtension`), `driswCreateScreen`, `driswCreateDrawable`, swap/copy/sync functions.
- **Dependencies:** Xlib/XCB/XShm, DRI common helpers, Vulkan XCB structs for kopper, Mesa dispatch macros (`CALL_Flush`, `CALL_Finish`).
- **Integration role:** Fallback and/or zink-over-software path when hardware DRI3 isn’t used.
- **Risks:** Many mutable XImage/XShm state transitions; remote-display XSHM fallback handling is delicate; stride/depth conversions (24bpp->32bpp) are compatibility hacks.
- **Study notes:** Driver selection logic uses `GLX_DRIVER_ZINK_*` flags and `LIBGL_KOPPER_DISABLE`.

## `sources/graphics/mesa/src/glx/drisw_priv.h`
- **Purpose:** Private state structs for drisw backend.
- **Important symbols/configuration:** `struct drisw_screen` (`kopper` flag), `struct drisw_drawable` (GC, XImage, XShm info, depth, swap interval).
- **Dependencies:** XShm headers, kopper interface, GLX base types.
- **Integration role:** Shared mutable state for `drisw_glx.c` loader callbacks and drawable management.
- **Risks:** X11 resources (GC/XImage/XShm attachment) require strict destruction ordering.
- **Study notes:** `drisw_display` currently empty placeholder.

## `sources/graphics/mesa/src/glx/driwindows_glx.c`
- **Purpose:** Windows-DRI GLX backend mapping GLX constructs onto WGL/windows-specific contexts and drawables.
- **Important symbols/configuration:** wrapper structs (`driwindows_context/config/screen/drawable`), context/drawable create/destroy, `driwindowsBindExtensions`, config mapping via `XWindowsDRIFBConfigToPixelFormat`.
- **Dependencies:** `windows/xwindowsdri.h`, `windows/windowsgl.h`, GLX core + DRI common helpers.
- **Integration role:** Platform-specific direct backend for X-on-Windows environments.
- **Risks:** Extension equivalence mapping between WGL and GLX is partially heuristic; mandatory extension checks can reject drivers; some cleanup paths appear minimal (rely on outer lifecycle).
- **Study notes:** `copySubBuffer` enablement depends on `GL_WIN_swap_hint` discovered from GL extensions.

## `sources/graphics/mesa/src/glx/eval.c`
- **Purpose:** Packs evaluator map control-point data (1D/2D, float/double) into contiguous protocol buffers.
- **Important symbols/configuration:** `__glFillMap1f`, `__glFillMap1d`, `__glFillMap2f`, `__glFillMap2d`; fast path when strides match packed layout.
- **Dependencies:** `packrender.h` macros for memory writes/copies and alignment handling.
- **Integration role:** Utility used by evaluator-related GLX command marshaling for indirect rendering.
- **Risks:** Caller must provide valid dimensions/strides; no explicit bounds checks in these helpers.
- **Study notes:** `__GLX_ALIGN64` path optimizes double copies with bulk memcopy.

## `sources/graphics/mesa/src/glx/g_glxglvnddispatchfuncs.c`
- **Purpose:** Generated-ish GLVND dispatch trampoline layer for GLX entrypoints not fully handled by libglvnd core.
- **Important symbols/configuration:** `__glXDispatchTableStrings`, `__glXDispatchFunctions`, `__glXDispatchTableIndices`, `__FETCH_FUNCTION_PTR`; many `dispatch_*` wrappers route by drawable/context/screen vendor mapping.
- **Dependencies:** GLVND vendor API exports (`__VND` usage), mapping helpers (`AddContextMapping`, `GetDispatchFrom*`), GLX extension proc typedefs.
- **Integration role:** Multiplexes calls to correct vendor implementation at runtime and maintains object-to-vendor mapping tables.
- **Risks:** Mapping failures can leak created objects if destroy fallback unavailable; many wrappers silently return on missing dispatch entry.
- **Study notes:** Some core GLX APIs are explicitly “implemented by libglvnd” and intentionally omitted from this table.

## `sources/graphics/mesa/src/glx/g_glxglvnddispatchindices.h`
- **Purpose:** Auto-generated enum of GLVND dispatch indices.
- **Important symbols/configuration:** `__GLXdispatchIndex` values `DI_*` through `DI_LAST_INDEX`.
- **Dependencies:** Consumed by dispatch function table implementation.
- **Integration role:** Stable index contract between generated dispatch metadata and runtime lookup.
- **Risks:** Manual edits forbidden; regen required when extension/function set changes.
- **Study notes:** Comments indicate which functions are delegated to libglvnd instead of Mesa stubs.

## `sources/graphics/mesa/src/glx/glvnd-symbols.txt`
- **Purpose:** Symbol export list relevant to GLVND-facing entrypoints.
- **Important symbols/configuration:** `__glx_Main`, `MesaGLInteropGLXExportObject`, `MesaGLInteropGLXFlushObjects`, `MesaGLInteropGLXQueryDeviceInfo`.
- **Dependencies:** Build/link scripts that consume symbol lists.
- **Integration role:** Controls externally visible ABI surface for this GLX component.
- **Risks:** Missing/extra symbol entries can break dynamic loading or API availability.
- **Study notes:** Very small list suggests tightly scoped exported interface.

## `sources/graphics/mesa/src/glx/glx_error.c`
- **Purpose:** Helpers to synthesize/report GLX or X errors through Xlib machinery.
- **Important symbols/configuration:** `__glXSendError`, `__glXSendErrorForXcb`; chooses extension-relative vs core error codes.
- **Dependencies:** Xlib internals (`_XError`, display lock APIs), GLX display init.
- **Integration role:** Central error reporting used across context/drawable creation and query paths.
- **Risks:** Correct lock/unlock and sequence/resource fields are essential; wrong `coreX11error` flag can misencode error domain.
- **Study notes:** `__glXSendErrorForXcb` bridges checked XCB errors into Xlib-style callbacks.

## `sources/graphics/mesa/src/glx/glx_error.h`
- **Purpose:** Declarations for GLX error helper functions.
- **Important symbols/configuration:** Prototypes for `__glXSendError` and `__glXSendErrorForXcb`; C++ extern guards.
- **Dependencies:** Xlib/XCB type headers, stdint/bool.
- **Integration role:** Shared interface imported by many GLX source files.
- **Risks:** Signature mismatch with implementation would affect broad error paths.
- **Study notes:** Simple API surface; behavior details are in `glx_error.c`.

## `sources/graphics/mesa/src/glx/glx_pbuffer.c`
- **Purpose:** Implements GLX drawable/pbuffer/pixmap/window create/destroy/query/event APIs, including direct-rendering drawable coupling and Apple-specific branches.
- **Important symbols/configuration:** `CreateDrawable`, `CreatePbuffer`, `DestroyDrawable`, `DestroyPbuffer`, `__glXGetDrawableAttribute`, `ChangeDrawableAttribute`, public `glXCreate*`/`glXDestroy*`/`glXQueryDrawable`/event APIs.
- **Dependencies:** GLX protocol request packing via Xlib macros, DRI drawable hash (`CreateDRIDrawable`/`DestroyDRIDrawable`), XCB fallback queries, Apple helpers when enabled.
- **Integration role:** Core user-facing drawable lifecycle implementation tying protocol objects to local tracking and backend drawables.
- **Risks:** Many platform/driver conditional paths; attribute parsing assumes sentinel-terminated arrays; synchronization and error-handler workarounds (invalid destroy window) indicate fragile real-world interop.
- **Study notes:** `GLX_BACK_BUFFER_AGE_EXT` path enforces current-context binding before returning age.

## `sources/graphics/mesa/src/glx/glx_query.c`
- **Purpose:** XCB-based helpers for `glXQueryServerString` and GL `GetString` over GLX protocol.
- **Important symbols/configuration:** `__glXQueryServerString`, `__glXGetString`.
- **Dependencies:** Xlib-XCB connection bridge and XCB GLX requests/replies.
- **Integration role:** Reusable low-level query functions used by higher-level GLX string APIs.
- **Risks:** Assumes server reply strings are NUL-terminated and allocates exact reported length; caller owns returned buffer.
- **Study notes:** Explicit comment notes behavior observed in Xorg, not guaranteed by spec text.

## `sources/graphics/mesa/src/glx/glxclient.h`
- **Purpose:** Central internal GLX client header defining core structs, enums, interfaces, and utility macros for the entire GLX client library.
- **Important symbols/configuration:** `enum glx_driver`, `struct glx_context`, `struct glx_screen`, `struct glx_display`, DRI interfaces (`__GLXDRIscreen`, `__GLXDRIdrawable`), vtables, TLS current-context hooks, many API prototypes.
- **Dependencies:** X11/GLX headers, Mesa utility modules, loader interfaces, threading and hash/set utilities.
- **Integration role:** Primary architectural contract binding all GLX modules (context creation, drawable management, protocol marshalling, direct backends).
- **Risks:** High coupling and compile-time feature branching (`GLX_DIRECT_RENDERING`, `GLX_USE_APPLEGL`, `GLX_USE_WINDOWSGL`) increase maintenance complexity; ABI-sensitive struct layouts are critical.
- **Study notes:** Start here when tracing control flow: context/drawable structs + vtables define most cross-file interactions.

