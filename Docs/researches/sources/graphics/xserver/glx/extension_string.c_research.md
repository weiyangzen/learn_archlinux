# Research: sources/graphics/xserver/glx/extension_string.c

Source group: `group-022357-cc427b8cefbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/glx/clientinfo.c`
- **Purpose:** Handles `GLX_ARB_create_context` client capability packets (`SetClientInfoARB`/`SetClientInfo2ARB`) and stores client GL extension string in `cl->GLClientextensions`.
- **Important symbols/config:** `set_client_info`, `__glXDisp_SetClientInfoARB`, `__glXDisp_SetClientInfo2ARB`, swapped variants; strict request sizing via `safe_add/safe_mul/safe_pad`; NUL check with `memchr`.
- **Dependencies:** `glxserver.h` client state, protocol structs from GLX headers, byte-swap helpers, `REQUEST_*` macros.
- **Integration role:** Feeds per-client extension metadata used by server-side GLX dispatch / compatibility decisions.
- **Risks:** Length-validation bugs would be parser attack surface; current code is defensive but only persists GL extension string (GLX string parsed/validated but not stored here), which could surprise maintainers.
- **Study notes:** Compare with legacy `__glXDisp_ClientInfo` in `glxcmds.c`; understand why `bytes_per_version` differs (8 vs 12) between ARB versions.

## `sources/graphics/xserver/glx/createcontext.c`
- **Purpose:** Implements `glXCreateContextAttribsARB` request validation and context creation policy.
- **Important symbols/config:** `validate_GL_version`, `validate_render_type`, `ALL_VALID_FLAGS`, attribute parsing loop, profile/reset/flush defaults, `enableIndirectGLX` gate.
- **Dependencies:** `validGlxScreen/FBConfig/Context` from `glxcmds.c`, `__glXdirectContextCreate`, screen `createContext` hook, GLX tokens and error mapping (`GLXBadFBConfig`, `GLXBadProfileARB`).
- **Integration role:** Central policy layer bridging GLX protocol attributes to backend context creation and global context registry (`__glXAddContext`).
- **Risks:** Policy is intentionally conservative for indirect contexts (GL 1.4 max); unknown attributes allowed only for direct contexts (driver-handled), which shifts validation burden to drivers.
- **Study notes:** Read alongside `glxdri2.c:dri2_convert_glx_attribs` to see how high-level GLX rules map to DRI context APIs.

## `sources/graphics/xserver/glx/extension_string.c`
- **Purpose:** Builds and manages GLX extension enable bitset and serialized extension string per screen.
- **Important symbols/config:** `known_glx_extensions[]`, `__glXGetExtensionString`, `__glXEnableExtension`, `__glXInitExtensionEnableBits`, `driver_support` flags.
- **Dependencies:** Bit indices from `extension_string.h`; global `enableIndirectGLX`.
- **Integration role:** Shared utility used by providers (`glxdri2.c`, `glxdriswrast.c`) and screen init (`glxscreens.c`) to advertise correct GLX extension set.
- **Risks:** Extension list/order and enum-bit alignment must stay synchronized with header; mismatch silently corrupts advertised capabilities.
- **Study notes:** Confirm one-bit aliasing (`EXT_framebuffer_sRGB_bit`) behavior when adding new extensions.

## `sources/graphics/xserver/glx/extension_string.h`
- **Purpose:** Declares canonical GLX extension bit indices and API for extension-bit management.
- **Important symbols/config:** enum `*_bit` values, `__NUM_GLX_EXTS`, `__GLX_EXT_BYTES`, alias `EXT_framebuffer_sRGB_bit`.
- **Dependencies:** Consumed by all GLX screen/provider code that toggles advertised extensions.
- **Integration role:** ABI-like internal contract between extension registry and feature-enablement callsites.
- **Risks:** Reordering enum values is breaking internally; must append carefully.
- **Study notes:** Keep enum and `known_glx_extensions[]` in lockstep.

## `sources/graphics/xserver/glx/glxcmds.c`
- **Purpose:** Main unswapped GLX protocol implementation: context/drawable lifecycle, make-current flow, query/reply paths, render/renderlarge dispatch, vendor-private routing.
- **Important symbols/config:** validators (`validGlx*`), `DoCreateContext`, `xorgGlxMakeCurrent`, `__glXDisp_Render`, `__glXDisp_RenderLarge`, `DoGetFBConfigs`, `DoGetDrawableAttributes`.
- **Dependencies:** X resource manager (`dixLookup*`, `AddResource`, `FreeResource*`), GL dispatch tables, GL calls (`glFlush/glFinish`), screen/provider hooks, GLX protocol structs.
- **Integration role:** Core execution engine for GLX requests; enforces object validity, sequencing, and protocol compatibility quirks (Mesa historical length workarounds).
- **Risks:** Very large attack surface (complex request parsing, variable-size command decoding); legacy compatibility exceptions can hide malformed input; context/drawable ghosting logic is subtle.
- **Study notes:** Trace with `glxext.c::__glXDispatch` and `glxcmdsswap.c`; focus on renderlarge state machine and implicit window-to-GLXDrawable creation path.

## `sources/graphics/xserver/glx/glxcmdsswap.c`
- **Purpose:** Byte-swapped entrypoints for GLX requests from opposite-endian clients.
- **Important symbols/config:** `__glXDispSwap_*` wrappers, array swapping for attribute vectors, size checks mirroring unswapped code.
- **Dependencies:** Unswapped handlers in `glxcmds.c`, swap macros from `unpack.h`.
- **Integration role:** Protocol interoperability layer; normalizes wire data then delegates to canonical handlers.
- **Risks:** Divergence from unswapped validation can introduce endian-only bugs/security issues; maintain paired changes when request formats evolve.
- **Study notes:** Audit parity for each opcode pair, especially vendor-private payload swapping and fixed-size exceptions.

## `sources/graphics/xserver/glx/glxcontext.h`
- **Purpose:** Defines server-side GLX context object layout and core context helper declarations.
- **Important symbols/config:** `struct __GLXcontext` function pointers, lifecycle/current-state fields, large-command assembly buffers, reset/release policy fields.
- **Dependencies:** Uses types from `glxserver.h`/X server internals.
- **Integration role:** Shared in-memory contract across protocol layer (`glxcmds.c`), extension core (`glxext.c`), and providers (DRI2/swrast).
- **Risks:** Function-pointer contract is loosely enforced; missing initialization in provider backends can fail at runtime.
- **Study notes:** Map which backends fill which hooks (`wait`, `bindTexImage`, etc.) to understand feature availability.

## `sources/graphics/xserver/glx/glxdrawable.h`
- **Purpose:** Defines GLX drawable abstraction and type tags (`WINDOW/PIXMAP/PBUFFER`).
- **Important symbols/config:** `struct __GLXdrawable` hooks (`swapBuffers`, `copySubBuffer`, `waitX`, `waitGL`), `target/format`, `eventMask`.
- **Dependencies:** X drawable types and GLX config object.
- **Integration role:** Common drawable interface used by core protocol code and backend providers.
- **Risks:** Type confusion between X drawables and GLX drawables is a recurring complexity; strict validation (`validGlxDrawable`) is critical.
- **Study notes:** Follow how implicit drawable creation in `__glXGetDrawable` interacts with this struct’s invariants.

## `sources/graphics/xserver/glx/glxdri2.c`
- **Purpose:** Hardware-accelerated AIGLX provider using DRI2 backend.
- **Important symbols/config:** `__GLXDRIscreen/context/drawable`, loader extensions, `initializeExtensions`, `create_driver_context`, DRI2 swap/event integration, VT enter/leave wrappers.
- **Dependencies:** DRI2 API, DRI core/render extensions, Xorg VT hooks, extension-bit utilities, config conversion from `glxdricommon.c`.
- **Integration role:** Implements `__GLXscreen` backend hooks (`createContext`, `createDrawable`, `swapInterval`) and advertises capabilities based on driver/DRI versions.
- **Risks:** Context switching side effects around DRI2 calls (`lastGLContext` repair) are subtle; wrong DRI extension-version checks can mis-advertise features.
- **Study notes:** Compare attribute conversion with `createcontext.c`; inspect reset-strategy check (`dri2->base.version >= 4` branch) for intended semantics.

## `sources/graphics/xserver/glx/glxdricommon.c`
- **Purpose:** Shared DRI helper logic: translate DRI configs to GLX configs and load DRI drivers dynamically.
- **Important symbols/config:** `attribMap`, `createModeFromConfig`, `glxConvertConfigs`, `glxProbeDriver`, `render_type_is_pbuffer_only`, `server_has_depth`.
- **Dependencies:** DRI core extension attribute indexing, X screen visual/depth metadata, dynamic loader (`dlopen/dlsym`), env `LIBGL_DRIVERS_PATH`.
- **Integration role:** Common foundation consumed by DRI2 and swrast providers for capability discovery and FBConfig generation.
- **Risks:** Driver loading path/symbol handling is security-sensitive; config conversion policy determines visible GLX capabilities and can cause client incompatibility if wrong.
- **Study notes:** Review compositing duplication rules and depth gating; these strongly influence visual/fbconfig exposure in `glxscreens.c`.

## `sources/graphics/xserver/glx/glxdricommon.h`
- **Purpose:** Public internal header for DRI-common helpers and `__GLXDRIconfig` wrapper.
- **Important symbols/config:** `struct __GLXDRIconfig`, `glxConvertConfigs`, `glxProbeDriver`.
- **Dependencies:** Requires GLX and DRI type definitions.
- **Integration role:** Narrow interface used by both provider implementations.
- **Risks:** Minimal, but structural coupling means field changes ripple across both backends.
- **Study notes:** Treat as boundary API; keep it small to reduce backend coupling.

## `sources/graphics/xserver/glx/glxdriswrast.c`
- **Purpose:** Software-rendering GLX provider (indirect/swrast path) when hardware DRI2 path is unavailable.
- **Important symbols/config:** swrast loader callbacks (`swrastGetDrawableInfo/PutImage/GetImage`), provider probe `__glXDRIscreenProbe`, extension enabling.
- **Dependencies:** DRI swrast extension, X GC/image paths, shared DRI helper utilities.
- **Integration role:** Fallback `__GLXprovider` in provider stack; still exposes modern context creation extensions when supported by swrast ABI version.
- **Risks:** CPU path performance; image upload/download correctness and synchronization with `lastGLContext`; fewer validation paths for attrib contexts (ignored by design).
- **Study notes:** Contrast lifecycle and feature matrix with DRI2 backend to understand graceful fallback behavior.

## `sources/graphics/xserver/glx/glxext.c`
- **Purpose:** GLX extension core bootstrap and dispatch integration with Xorg + GLVND vendor routing.
- **Important symbols/config:** resource types (`__glXContextRes`, `__glXDrawableRes`), `__glXDispatch`, `__glXForceCurrent`, provider stack (`GlxPushProvider`), vendor thunking (`xorgGlxThunkRequest`), client suspend/resume.
- **Dependencies:** X extension framework, resource manager, GLVND ABI hooks (`glxServer.*`), protocol decode tables.
- **Integration role:** Central control plane connecting protocol entry, vendor selection, resource lifetime, and provider initialization.
- **Risks:** Complex ownership/state transitions (ghost contexts, pending destroys, client blocking during VT); bugs here affect all GLX ops.
- **Study notes:** Start debugging from `xorgGlxServerInit` and `__glXDispatch`; then follow request path to `glxcmds.c`.

## `sources/graphics/xserver/glx/glxext.h`
- **Purpose:** Internal GLX extension declarations and compatibility token defines.
- **Important symbols/config:** fallback GLX token defines, `xorgGlxMakeCurrent` prototype, context/error helper declarations.
- **Dependencies:** Shared by command/dispatch modules.
- **Integration role:** Lightweight glue header exposing cross-module APIs.
- **Risks:** Token fallback mismatches with external headers can cause subtle behavioral divergence at compile time.
- **Study notes:** Keep fallback defines synchronized with upstream GL headers during updates.

## `sources/graphics/xserver/glx/glxscreens.c`
- **Purpose:** Screen-level GLX initialization/destruction, FBConfig-to-visual mapping, GL/GLX extension string setup.
- **Important symbols/config:** `__glXScreenInit`, `pickFBConfig`, `initGlxVisual`, `glxCloseScreen`, static `GLServerExtensions`.
- **Dependencies:** X screen/visual internals, composite extension hooks, extension-string utilities.
- **Integration role:** Bridges provider-supplied FBConfigs into X visuals and publishes per-screen GLX/GL extension identity.
- **Risks:** Visual selection heuristics directly affect app compatibility; mis-pairing visuals/fbconfigs can break context creation or compositor behavior.
- **Study notes:** Examine compositing-specific duplication and sRGB exclusion logic for 32-bit visuals.

## `sources/graphics/xserver/glx/glxscreens.h`
- **Purpose:** Declares `__GLXconfig` and `__GLXscreen` structures (capability model + provider hook interface).
- **Important symbols/config:** full config attribute set, function pointers (`createContext`, `createDrawable`, `swapInterval`), extension bit array storage.
- **Dependencies:** Used everywhere in GLX subsystem and backend providers.
- **Integration role:** Core ABI between generic GLX logic and backend implementations.
- **Risks:** Struct evolution is high-impact; many modules assume fields are consistently initialized.
- **Study notes:** Read with `glxdricommon.c` (population) and `glxcmds.c` (consumption).

## `sources/graphics/xserver/glx/glxserver.h`
- **Purpose:** Primary internal umbrella header for GLX server subsystem types, helpers, and shared utilities.
- **Important symbols/config:** client state struct, dispatch proc typedefs, resource externs, safe arithmetic (`safe_add/safe_mul/safe_pad`), `__glXForceCurrent`.
- **Dependencies:** Pulls X server core headers, GL/GLX protocol headers, and internal GLX headers.
- **Integration role:** Common contract for command handlers, dispatch, and providers; central place for cross-cutting helpers.
- **Risks:** Broad include surface can hide coupling; inline overflow-safe math is security-critical for request parsing.
- **Study notes:** `safe_*` helpers underpin many protocol length checks; verify all variable-size paths use them.

## `sources/graphics/xserver/glx/glxutil.h`
- **Purpose:** Declares utility helpers used by command/backend code.
- **Important symbols/config:** `__glXDrawableInit`, `__glXDrawableRelease`, `__glXLookupContextByTag`, DDX info helpers.
- **Dependencies:** Implementations primarily in `glxcmds.c` and related modules.
- **Integration role:** Small shared helper interface to avoid cyclic includes.
- **Risks:** Minimal; correctness depends on callers respecting initialization/lifetime conventions.
- **Study notes:** Use as map to locate foundational helper implementations quickly.

