# Research: sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxnativeinterfacehandler.cpp

Source group: `group-014641-9482db51a490`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/CMakeLists.txt`
- **Purpose:** Defines the `QXcbGlxIntegrationPlugin` build target (`qxcb-glx-integration`) for XCB GLX backend.
- **Important symbols/config:** `qt_internal_add_plugin`, plugin type `xcbglintegrations`, `QT_NO_FOREACH`, `NO_UNITY_BUILD` (avoids X11 macro clashes), conditional links on `QT_FEATURE_xcb_glx`, `QT_FEATURE_dlopen`, `QT_BUILD_SHARED_LIBS`.
- **Dependencies:** Qt Core/Gui private APIs, `Qt::XcbQpaPrivate`, `XCB::GLX`, optional `${CMAKE_DL_LIBS}`.
- **Integration role:** Registers the GLX-specific OpenGL integration plugin in Qt’s XCB platform layer.
- **Risks:** Uses private Qt modules (ABI churn risk); conditional feature gates can silently exclude GLX path.
- **Study notes:** Track how this target aligns with sibling integrations (`egl`, `xcb_egl`) for backend fallback behavior.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qglxintegration.cpp`
- **Purpose:** Implements GLX context creation/lifecycle (`QGLXContext`) and GLX pbuffer offscreen surface (`QGLXPbuffer`).
- **Important symbols/config:**
  - Context creation path: `glXCreateContextAttribsARB` (preferred) then `glXCreateNewContext`/`glXCreateContext` fallback.
  - Format derivation: `updateFormatFromContext`, `qglx_surfaceFormatFromGLXFBConfig`, `qglx_surfaceFormatFromVisualInfo`.
  - Robustness/reset handling: `GLX_ARB_create_context_robustness`, `glGetGraphicsResetStatusARB`, `m_lost`.
  - Threaded-GL sanity gate: `queryDummyContext`, blacklist arrays, env vars `QT_OPENGL_NO_SANITY_CHECK`, `QT_XCB_NO_THREADED_OPENGL`.
- **Dependencies:** Xlib/GLX (`X11/Xlib.h`, `GL/glx.h`), Qt QPA (`QPlatformOpenGLContext`, `QPlatformSurface`), XCB screen/window abstractions.
- **Integration role:** Core engine used by GLX integration for real/adopted contexts, makeCurrent/swap, offscreen pbuffers, and threaded-OpenGL policy.
- **Risks:**
  - Driver/vendor-specific branching is fragile and can age badly.
  - Global/static capability caches are process-wide and lightly synchronized.
  - Some early-return paths in adopted-context constructor can leave temp resources/state restoration incomplete.
- **Study notes:** Read with `qglxconvenience_p.h` helpers; compare requested vs actual `QSurfaceFormat` mutation points.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qglxintegration.h`
- **Purpose:** Declares `QGLXContext` and `QGLXPbuffer`.
- **Important symbols/config:** Native interface exposure via `QNativeInterface::QGLXContext`; context validity/share methods; static threading capability query state.
- **Dependencies:** Qt QPA OpenGL/offscreen interfaces, GLX types, XCB window/screen headers.
- **Integration role:** Public internal contract used by integration layer and native-resource handler.
- **Risks:** Raw GLX/X11 handles and ownership flags (`m_ownsContext`) require strict lifecycle correctness.
- **Study notes:** Map each method to cpp implementation to understand which state members are authoritative (`m_context`, `m_config`, `m_lost`).

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxintegration.cpp`
- **Purpose:** Implements XCB-side GLX integration adapter (`QXcbGlxIntegration`).
- **Important symbols/config:**
  - Initialization gate on GLX extension/version (`>=1.3`).
  - Event bridge in `handleXcbEvent` with `XESetWireToEvent` and synthesized `xcb_glx_buffer_swap_complete_event_t`.
  - Factory methods for GLX window/context/offscreen objects.
  - Vendor checks in `canCreatePlatformOffscreenSurface` and `supportsSwitchableWidgetComposition`.
- **Dependencies:** XCB GLX extension, Xlib internals (`Xlibint.h`), Qt event dispatcher/native interface, `QGLXContext`/`QGLXPbuffer`.
- **Integration role:** Connects Qt XCB platform plugin to GLX backend object creation and GLX-specific event handling.
- **Risks:**
  - Complex Xlib/XCB interop and display locking; easy deadlock/regression surface.
  - Static vendor decisions can misclassify newer drivers.
- **Study notes:** Follow `initialize()` and `handleXcbEvent()` first; they define whether GLX path is active and how swap-complete reaches app filters.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxintegration.h`
- **Purpose:** Interface declaration for GLX integration plugin class.
- **Important symbols/config:** Overrides for init/event handling/context/window/offscreen creation; native adopted-context creation API.
- **Dependencies:** Base `QXcbGlIntegration`, native private interface.
- **Integration role:** Contract consumed by plugin factory (`qxcbglxmain.cpp`).
- **Risks:** Holds raw `QXcbConnection*`; assumes connection lifetime outlives integration object.
- **Study notes:** Use as map of extension points from generic XCB GL integration to GLX-specific behavior.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxmain.cpp`
- **Purpose:** Plugin entrypoint and factory registration.
- **Important symbols/config:** `Q_PLUGIN_METADATA(... FILE "xcb_glx.json")`, `create()` returns `QXcbGlxIntegration`.
- **Dependencies:** Qt plugin system and `QXcbGlIntegrationPlugin`.
- **Integration role:** Makes backend discoverable by key and loadable at runtime.
- **Risks:** Metadata/key mismatch would break loading.
- **Study notes:** Cross-check with `xcb_glx.json` and plugin loader logic in parent xcb GL integration factory.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxnativeinterfacehandler.cpp`
- **Purpose:** Exposes native GLX resources (`GLXContext`, `GLXFBConfig`) through Qt native interface.
- **Important symbols/config:** `resourceType()` string dispatch for `"glxconfig"`/`"glxcontext"`; function pointer returns via `nativeResourceFunctionForContext`.
- **Dependencies:** `QXcbNativeInterfaceHandler`, `QGLXContext`, `QOpenGLContext`.
- **Integration role:** Enables consumers (internal/external) to fetch GLX-native handles from Qt contexts.
- **Risks:** Assumes `context->handle()` is `QGLXContext`; unsafe if mixed backend context passed.
- **Study notes:** String keys must match caller expectations exactly; no normalization/fallback.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxnativeinterfacehandler.h`
- **Purpose:** Declaration of GLX native interface handler.
- **Important symbols/config:** `ResourceType` enum (`GLXConfig`, `GLXContext`), override for context-resource resolver.
- **Dependencies:** Base native interface handler.
- **Integration role:** Type-safe extension point binding GLX resource names to extractor functions.
- **Risks:** Enum/string table coupling is manual.
- **Study notes:** Keep enum order aligned with `resourceType()` name table in cpp.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxwindow.cpp`
- **Purpose:** GLX-specialized `QXcbWindow` visual selection.
- **Important symbols/config:** Overrides `createVisual()`, probes GLX extension string for sRGB capability flags, calls `qglx_findVisualInfo`.
- **Dependencies:** XCB screen/window abstractions, GLX convenience helpers, Xlib display.
- **Integration role:** Chooses compatible X visual for GL window surfaces and updates effective format.
- **Risks:** Extension-string parsing and fallback behavior can diverge across drivers; visual mismatch can cause context/surface failures.
- **Study notes:** Observe format backup/restore logic around failed visual selection.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/qxcbglxwindow.h`
- **Purpose:** Declares GLX window subclass with custom visual creation.
- **Important symbols/config:** `createVisual()` override only.
- **Dependencies:** `QXcbWindow`, GLX integration header.
- **Integration role:** Narrow override point for GLX visual negotiation.
- **Risks:** Minimal; behavior risk concentrated in cpp implementation.
- **Study notes:** Small file; useful for tracing class hierarchy quickly.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/gl_integrations/xcb_glx/xcb_glx.json`
- **Purpose:** Plugin key metadata.
- **Important symbols/config:** `"Keys": ["xcb_glx"]`.
- **Dependencies:** Consumed by Qt plugin loader metadata system.
- **Integration role:** Runtime selector token for this GL integration backend.
- **Risks:** Key changes affect discoverability and backend selection.
- **Study notes:** Verify same key is requested by xcb GL integration factory logic.

