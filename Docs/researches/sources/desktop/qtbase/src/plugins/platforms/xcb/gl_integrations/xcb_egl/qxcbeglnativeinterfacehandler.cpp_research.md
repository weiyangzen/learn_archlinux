# Research: sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglnativeinterfacehandler.cpp

Source group: `group-014640-dabd64b6f62e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/CMakeLists.txt`
- Purpose: Builds the `QXcbEglIntegrationPlugin` (`qxcb-egl-integration`) for XCB GL integration via EGL.
- Important symbols/config: `qt_find_package(EGL MODULE)`, `PLUGIN_TYPE xcbglintegrations`, `NO_UNITY_BUILD` due to X11 macro conflicts, `QT_NO_FOREACH`.
- Dependencies: `Qt::Core`, `Qt::Gui`, private Qt QPA/XCB libs, `EGL::EGL`.
- Integration role: Declares plugin sources and links into Qt’s XCB platform plugin ecosystem.
- Risks: Private Qt libs (`*Private`) are internal-API-coupled; `NO_UNITY_BUILD` hints fragile include/macro interactions.
- Study notes: This file defines build-time contract; runtime selection comes from plugin metadata (`xcb_egl.json`).

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglcontext.h`
- Purpose: EGL-backed OpenGL context adapter for XCB surfaces (`QXcbEglContext`).
- Important symbols/config: Inherits `QEGLPlatformContext`; overrides `swapBuffers`, `makeCurrent`, `doneCurrent`, `eglSurfaceForPlatformSurface`.
- Dependencies: `QXcbEglWindow`, `QEGLPlatformContext`, `QEGLPbuffer`, Qt surface abstractions.
- Integration role: Bridges Qt platform surfaces to EGL surfaces; after swap, triggers deferred window sync if needed.
- Risks: Uses `static_cast` based on `surfaceClass()` assumptions; incorrect surface typing would be unsafe. Thread-crossing sync is subtle.
- Study notes: `swapBuffers` includes non-GUI-thread handling via `postSyncWindowRequest()`, key for threaded GL correctness.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglinclude.h`
- Purpose: Central include aggregator for EGL/XCB integration headers.
- Important symbols/config: Pulls `qt_egl_p.h` and several Qt private headers.
- Dependencies: QtGui/QtCore private APIs.
- Integration role: Shared include point used by EGL window/integration headers.
- Risks: Heavy/private includes increase rebuild coupling and internal ABI/API fragility.
- Study notes: No declarations inside; purely dependency plumbing.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglintegration.cpp`
- Purpose: Core EGL integration implementation for XCB (`QXcbEglIntegration`).
- Important symbols/config: `initialize`, `createWindow`, `createPlatformOpenGLContext`, `createOpenGLContext`, `createPlatformOffscreenSurface`, `getCompatibleVisualId`; helper `getVisualInfo`.
- Dependencies: EGL APIs, XCB screen/visual structs, Qt EGL convenience helpers, `QXcbEglNativeInterfaceHandler`.
- Integration role: Initializes EGL display (platform X11/XCB paths), creates EGL contexts/windows/pbuffers, and selects X visual IDs compatible with EGL configs.
- Risks: Extension/vendor-specific branches (`EGL_EXT_platform_*`, `EGL_NV_post_convert_rounding`, Vivante special-case) may diverge across drivers; visual matching logic is critical for correctness.
- Study notes: Visual selection is the most nuanced part; fallback path matches by effective bit depth when `EGL_NATIVE_VISUAL_ID` is missing/incompatible.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglintegration.h`
- Purpose: Public class definition for XCB EGL integration object.
- Important symbols/config: `QXcbEglIntegration` inherits `QXcbGlIntegration` and `QNativeInterface::Private::QEGLIntegration`; exposes `eglDisplay`, `usingPlatformDisplay`, `getCompatibleVisualId`.
- Dependencies: XCB integration/screen/window types, Qt OpenGL/QPA abstractions.
- Integration role: Interface boundary used by plugin factory and window/context implementations.
- Risks: Owns raw `QXcbConnection*` (lifetime assumptions external); relies on private native interface contract.
- Study notes: `supportsThreadedOpenGL() == true` aligns with context swap-thread sync behavior in `QXcbEglContext`.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglmain.cpp`
- Purpose: Qt plugin entrypoint for registering the XCB EGL GL integration.
- Important symbols/config: `Q_PLUGIN_METADATA(... FILE "xcb_egl.json")`, factory `create()` returning `new QXcbEglIntegration`.
- Dependencies: Qt plugin system, `QXcbGlIntegrationPlugin`.
- Integration role: Runtime discovery/instantiation hook for key `xcb_egl`.
- Risks: Plugin metadata key mismatch would break loading.
- Study notes: Very thin file; mostly Qt plugin boilerplate.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglnativeinterfacehandler.cpp`
- Purpose: Exposes EGL native resources through Qt’s native interface layer.
- Important symbols/config: `resourceType`, `nativeResourceFunctionForIntegration/Context/Window`, static providers `eglDisplay`, `eglDisplayForWindow`, `eglContextForContext`, `eglConfigForContext`.
- Dependencies: `QXcbIntegration`, `QXcbEglIntegration`, `QXcbEglWindow`, `QXcbEglContext`, QPA native interface APIs.
- Integration role: Enables external/native consumers to query EGL display/context/config handles.
- Risks: String-based resource dispatch is brittle (`"egldisplay"`, `"eglcontext"`, `"eglconfig"`, legacy `"get_egl_context"` alias); static casts assume EGL-backed handles.
- Study notes: Includes compatibility alias support, suggesting older API consumers still expected.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglnativeinterfacehandler.h`
- Purpose: Declaration of EGL native resource handler for XCB.
- Important symbols/config: `ResourceType` enum, overrides for integration/context/window resource function lookup.
- Dependencies: `QXcbNativeInterfaceHandler`, Qt native interface function typedefs.
- Integration role: Header contract paired with `.cpp` dispatch logic.
- Risks: Enum ordering must stay aligned with string table in `resourceType`.
- Study notes: Static helper functions isolate resource extraction paths.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglwindow.cpp`
- Purpose: EGL-capable XCB window implementation (`QXcbEglWindow`).
- Important symbols/config: `resolveFormat`, `createVisual`, `create`, destructor `eglDestroySurface`.
- Dependencies: `QXcbWindow`, `QXcbEglIntegration`, EGL surface creation APIs, Qt EGL config helpers.
- Integration role: Chooses EGL config/Qt format, picks compatible X visual, creates EGL window surface via platform extension or X11 fallback.
- Risks: No explicit null-check before calling `eglCreatePlatformWindowSurfaceEXT` proc pointer; destructor assumes surface/display lifecycle validity.
- Study notes: Platform-display path is preferred; `egl_x11` fallback compiled conditionally.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/qxcbeglwindow.h`
- Purpose: Class declaration for EGL-backed XCB window.
- Important symbols/config: Stores `QXcbEglIntegration*`, `EGLConfig`, `EGLSurface`; overrides `create`, `resolveFormat`, `createVisual`.
- Dependencies: `QXcbWindow`, EGL types from shared include.
- Integration role: Window-side counterpart to context/integration classes.
- Risks: Raw pointer ownership/lifetime is external; surface validity depends on creation success paths.
- Study notes: Minimal API surface; mostly lifecycle hooks.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_egl/xcb_egl.json`
- Purpose: Plugin key metadata for Qt plugin loader.
- Important symbols/config: `"Keys": ["xcb_egl"]`.
- Dependencies: Consumed by `Q_PLUGIN_METADATA` in `qxcbeglmain.cpp`.
- Integration role: Selects this GL integration backend by key at runtime.
- Risks: Key changes can silently break backend resolution.
- Study notes: Single-key manifest, no extra capabilities declared.

