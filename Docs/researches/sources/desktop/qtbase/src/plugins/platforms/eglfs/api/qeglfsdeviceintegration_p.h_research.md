# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsdeviceintegration_p.h

Source group: `group-014563-ed4d8525f427`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfscontext.cpp`
- **Purpose:** EGLFS-specific `QEGLPlatformContext` behavior for mapping Qt platform surfaces to EGL surfaces, offscreen fallback handling, GL sanity warning, and swap path hooks.
- **Important symbols/configuration:** `QEglFSContext`, `eglSurfaceForPlatformSurface()`, `createTemporaryOffscreenSurface()`, `destroyTemporaryOffscreenSurface()`, `runGLChecks()`, `swapBuffers()`. Uses device-integration capability flags `supportsSurfacelessContexts()` / `supportsPBuffers()`.
- **Dependencies:** `QEglFSWindow`, `QEGLPbuffer`, `qt_egl_device_integration()`, EGL (`eglCreateWindowSurface`, `eglDestroySurface`), GL (`glGetString`), cursor class.
- **Integration role:** Sits between Qt’s generic EGL context layer and backend-specific device integration, ensuring correct surface acquisition and pre/post swap hooks (`waitForVSync`, `presentBuffer`).
- **Risks:** Temporary offscreen window path relies on backend `createNativeOffscreenWindow()`; failure returns `EGL_NO_SURFACE`. `llvmpipe` warning is informational only, not a hard failure.
- **Study notes:** Cursor paint is injected before buffer swap, so cursor rendering depends on current GL context/state discipline.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfscontext_p.h`
- **Purpose:** Private declaration of EGLFS context class.
- **Important symbols/configuration:** `QEglFSContext` inherits `QEGLPlatformContext`; holds `QEglFSCursorData cursorData` and `EGLNativeWindowType m_tempWindow`.
- **Dependencies:** Private EGLFS and QtGui EGL platform internals.
- **Integration role:** Exposes EGLFS overrides used by platform integration when creating OpenGL contexts.
- **Risks:** Private header contract may change between Qt versions.
- **Study notes:** Constructor workaround for INTEGRITY compiler indicates portability considerations.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfscursor.cpp`
- **Purpose:** Software-managed cursor rendering for EGLFS via OpenGL, including atlas/custom cursor handling and cursor-driven expose updates.
- **Important symbols/configuration:** `QEglFSCursor`, `QEglFSCursorDeviceListener`, `StateSaver`, `draw()`, `paintOnScreen()`, `setCurrentCursor()`. Env vars: `QT_QPA_EGLFS_HIDECURSOR`, `QT_QPA_EGLFS_ROTATION`, `QT_QPA_EGLFS_CURSOR`.
- **Dependencies:** `QOpenGLContext/Functions`, `QOpenGLShaderProgram`, `QOpenGLVertexArrayObjectHelper`, `QWindowSystemInterface`, `QInputDeviceManager`, `QEglFSContext` (`cursorData` storage), `QEglFSScreen`.
- **Integration role:** Called from context swap path to draw cursor overlay; posts internal events to trigger expose/redraw safely without input-event reentrancy.
- **Risks:** Heavy GL state save/restore per draw; static one-time `shouldSave` decision based on first window type may be brittle in mixed app lifecycles. Atlas JSON assumptions are `Q_ASSERT`-based (debug-time checks).
- **Study notes:** Cursor textures/shader program are cached per GL context handle (`QEglFSContext::cursorData`), minimizing repeated setup after first draw.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfscursor_p.h`
- **Purpose:** Private cursor declarations and GL-side cursor resource struct.
- **Important symbols/configuration:** `QEglFSCursorData` (program/uniform/texture IDs), `QEglFSCursor` fields for current cursor and atlas metadata, `QEglFSCursorDeviceListener`.
- **Dependencies:** Qt platform cursor/screen abstractions, OpenGL shader program, input device manager.
- **Integration role:** Defines state model consumed by cursor rendering and by `QEglFSContext` for per-context resource persistence.
- **Risks:** Compiled only under `QT_CONFIG(opengl)`; behavior diverges in non-OpenGL builds.
- **Study notes:** Cursor class owns both event-driven input position tracking and render-time texture selection.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsdeviceintegration.cpp`
- **Purpose:** Base implementation and plugin factory logic for EGLFS device integrations (platform-specific display/window/screen hooks).
- **Important symbols/configuration:** `QEglFSDeviceIntegrationFactory::keys/create`, `QEglFSDeviceIntegration` default methods, static `framebuffer` FD. Env vars: `QT_QPA_EGLFS_FB`, `QT_QPA_EGLFS_DEFAULT_DISPLAY`, `QT_QPA_EGLFS_FORCE888`, `QT_QPA_EGLFS_FORCEVSYNC`.
- **Dependencies:** `QFactoryLoader`, `qLoadPlugin`, framebuffer ioctl helpers (`q_screenSizeFromFb` etc.), OS-specific headers, `QEglFSWindow`, `QEglFSCursor`.
- **Integration role:** Provides default behavior and extension points overridden by backend plugins (KMS, X11, etc.) for native window creation, screen metrics, vsync, native resources.
- **Risks:** Global static framebuffer FD and process-wide state; hard-fails (`qFatal`) if framebuffer open/egl init prerequisites fail in upstream flow.
- **Study notes:** Defaults are intentionally minimal (`createNativeWindow` returns 0, no extra capabilities), expecting specialization in plugins.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsdeviceintegration_p.h`
- **Purpose:** Private interface contract for EGLFS device integration backends and plugin factory.
- **Important symbols/configuration:** Virtual API surface (`platformInit`, window creation, screen metrics, capability checks, native resource hooks), `QEglFSDeviceIntegrationPlugin`, factory IID constant.
- **Dependencies:** QPA integration/screen abstractions, EGL/Qt GUI types.
- **Integration role:** Central polymorphic seam used everywhere via `qt_egl_device_integration()`.
- **Risks:** Backends must implement coherent combinations (e.g., offscreen/native window/surface type) or runtime failures occur in context/window paths.
- **Study notes:** `chooseConfig()` static helper delegates filtering back into active device integration.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsglobal_p.h`
- **Purpose:** Private global EGLFS export macro and EGL include wiring.
- **Important symbols/configuration:** `Q_EGLFS_EXPORT`, `QT_BUILD_EGL_DEVICE_LIB`.
- **Dependencies:** `qglobal.h`, private `qt_egl_p.h`.
- **Integration role:** Shared visibility/ABI macro across EGLFS private classes.
- **Risks:** None beyond standard private-header volatility.
- **Study notes:** Lightweight but foundational include in all EGLFS private headers.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfshooks.cpp`
- **Purpose:** Resolves active `QEglFSDeviceIntegration` instance, either via platform hooks build path or plugin-selection fallback.
- **Important symbols/configuration:** `qt_egl_device_integration()`, `DeviceIntegration` singleton, plugin ordering logic. Env/config: `DISPLAY`, `QT_QPA_EGLFS_INTEGRATION`, optional compile-time `EGLFS_PREFERRED_PLUGIN`, special value `"none"`.
- **Dependencies:** Device integration factory and logging category.
- **Integration role:** Global indirection point used throughout EGLFS to call backend-specific behavior.
- **Risks:** Plugin selection order affects runtime semantics significantly; fallback to base integration may be functional but limited.
- **Study notes:** Built-in preference heuristics: X11 when `DISPLAY` set, otherwise KMS first.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfshooks_p.h`
- **Purpose:** Private hook declarations for obtaining EGLFS device integration.
- **Important symbols/configuration:** `QEglFSHooks` (empty subclass of `QEglFSDeviceIntegration`), exported `qt_egl_device_integration()`.
- **Dependencies:** Global/private device integration headers.
- **Integration role:** Common include for components needing backend hook access.
- **Risks:** None specific; thin abstraction layer.
- **Study notes:** `QEglFSHooks` type mainly supports alternative build mode (`EGLFS_PLATFORM_HOOKS`).

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsintegration.cpp`
- **Purpose:** Main EGLFS platform integration implementation (lifecycle, screens, windows, GL contexts, offscreen surfaces, native resource bridge, input handlers).
- **Important symbols/configuration:** `QEglFSIntegration::initialize/destroy`, `createPlatformWindow`, `createPlatformOpenGLContext`, `createPlatformOffscreenSurface`, `hasCapability`, native resource lookup. Env vars: `QT_QPA_EGLFS_DISABLE_INPUT`, `QT_QPA_EGLFS_NO_LIBINPUT`, `QT_QPA_EGLFS_TSLIB`.
- **Dependencies:** Qt QPA stack, EGL helpers, `QEglFSScreen/Window/Context`, `QEglFSOffscreenWindow`, input subsystems (`libinput`, `evdev`, `tslib`, etc.), compositor backing store.
- **Integration role:** Core glue between Qt GUI platform abstraction and EGLFS-specific device integration/plugin behavior.
- **Risks:** Uses `qFatal` for key initialization failures; offscreen strategy bifurcates by `supportsPBuffers()`, so backend inconsistencies can break context usage.
- **Study notes:** Native resource names are string-mapped and case-insensitive fallback is supported via `toLower()` retry.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsintegration_p.h`
- **Purpose:** Private class declaration for EGLFS platform integration.
- **Important symbols/configuration:** Inherits `QPlatformIntegration` + `QPlatformNativeInterface` (+ key mapper / EGL native interface conditionally). Members include display, input context, VT handler, pointer tracking window, optional keyboard manager.
- **Dependencies:** QPA APIs, Qt key mapper private API, EGL types.
- **Integration role:** Declares all platform entry points used by Qt GUI runtime.
- **Risks:** Multiple conditional inheritance paths mean feature matrix differs by build config.
- **Study notes:** `m_bs` mutable backing-store pointer implies shared state used during window creation/compositing setup.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsoffscreenwindow.cpp`
- **Purpose:** Offscreen surface fallback using a native window when pbuffers are unavailable.
- **Important symbols/configuration:** `QEglFSOffscreenWindow` ctor/dtor; requires backend `createNativeOffscreenWindow()` and `destroyNativeWindow()`.
- **Dependencies:** `qt_egl_device_integration()`, EGL config/format helpers, `QOffscreenSurface`.
- **Integration role:** Alternative to `QEGLPbuffer` selected by `QEglFSIntegration::createPlatformOffscreenSurface()`.
- **Risks:** If backend does not implement offscreen native window creation, object stays invalid and warns.
- **Study notes:** Format is updated from chosen EGL config only when surface creation succeeds.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsoffscreenwindow_p.h`
- **Purpose:** Private declaration of offscreen-window fallback class.
- **Important symbols/configuration:** `format()`, `isValid()`, stored `EGLDisplay/EGLSurface/EGLNativeWindowType`.
- **Dependencies:** `QPlatformOffscreenSurface` and EGL types.
- **Integration role:** Carries offscreen EGL window state to be consumed by EGL context operations.
- **Risks:** Validity is binary (`m_surface != EGL_NO_SURFACE`); caller must check.
- **Study notes:** Minimal wrapper; all policy lives in integration and backend hooks.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsscreen.cpp`
- **Purpose:** EGLFS screen abstraction: geometry/orientation, screen metrics delegation, cursor ownership, pointer enter/leave synthesis, and grab logic.
- **Important symbols/configuration:** `QEglFSScreen`, `geometry()` with `QT_QPA_EGLFS_ROTATION`, `handleCursorMove()`, `grabWindow()`, `topLevelAt()`.
- **Dependencies:** Device integration hooks, `QOpenGLCompositor`, window system interface events, EGLFS integration pointer window tracking.
- **Integration role:** Runtime screen object added to QPA; connects cursor movement to Qt window enter/leave semantics in compositor-managed environment.
- **Risks:** `grabWindow()` warns/returns empty for non-composited OpenGL path; behavior depends on compositor window list assumptions (first window fullscreen).
- **Study notes:** Rotation affects reported geometry dimensions (90/-90 swap width/height).

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfsscreen_p.h`
- **Purpose:** Private screen declaration for EGLFS.
- **Important symbols/configuration:** Primary surface tracking (`m_surface`, `setPrimarySurface`), `display()`, cursor accessor, overridden QPlatformScreen methods.
- **Dependencies:** QPA screen base class, EGL types.
- **Integration role:** Shared state hub between windows and context paths (especially primary EGL surface ownership).
- **Risks:** `setPrimarySurface` is private/friend-coupled to `QEglFSWindow`, tightening lifecycle coupling.
- **Study notes:** `rawGeometry()` is virtual, enabling backend-specific screen subclasses to override physical layout.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfswindow.cpp`
- **Purpose:** EGLFS platform window implementation handling native EGL window/surface lifecycle, fullscreen behavior, compositor interaction, and stacking/focus events.
- **Important symbols/configuration:** `create()`, `destroy()`, `resetSurface()`, `invalidateSurface()`, `setVisible()`, `requestActivateWindow()`, `surface()`. Fatal mixing rule: single OpenGL window vs multiple raster windows.
- **Dependencies:** `QEglFSScreen`, `QEglFSDeviceIntegration`, EGL calls, `QOpenGLCompositor`, compositor backing store/context sharing, cursor reset on target window teardown.
- **Integration role:** Core per-window runtime object bridging Qt windows and backend native surfaces.
- **Risks:** Uses `qFatal` on invalid unsupported composition modes and surface creation failure. Surface invalidation includes safety `eglMakeCurrent(..., NO_...)` when destroying current surface; failures can cascade.
- **Study notes:** Non-primary windows can share primary surface via `surface()` fallback, enabling compositor-managed multiwindow behavior without multiple native EGL surfaces.

## `sources/desktop/qtbase/src/plugins/platforms/eglfs/api/qeglfswindow_p.h`
- **Purpose:** Private declaration for EGLFS window class.
- **Important symbols/configuration:** `Flags` (`Created`, `HasNativeWindow`), native handles (`m_surface`, `m_window`, `m_config`), optional compositor interfaces in OpenGL builds.
- **Dependencies:** EGLFS integration/screen headers, QPA window API, optional OpenGL compositor API.
- **Integration role:** Defines the contract used by integration, context, and screen code for EGL window operations.
- **Risks:** Feature behavior changes materially with `QT_NO_OPENGL` compile flag.
- **Study notes:** Class conditionally implements `QOpenGLCompositorWindow`, reflecting EGLFS’s dual role as native window backend and compositor participant.

