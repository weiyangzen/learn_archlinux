# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandwindowmanagerintegration_p.h

Source group: `group-014604-2c1261a3d6aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandwindow.cpp`
- Purpose: Core Wayland-side `QPlatformWindow` implementation (`QWaylandWindow`) handling lifecycle of `wl_surface`, shell/subsurface roles, geometry/exposure, input dispatch, frame pacing, scaling, decorations, and compositor protocol interactions.
- Important symbols/configuration:
  - Static globals: `mMouseGrab`, `mTopPopup`, `fixedToplevelPositions`.
  - Env vars: `QT_WAYLAND_FRAME_CALLBACK_TIMEOUT`, `QT_WAYLAND_USE_BYPASSWINDOWMANAGERHINT`, `QT_WAYLAND_DECORATION`, `QT_QTESTLIB_RUNNING`.
  - Lifecycle pivots: `initializeWlSurface()`, `initWindow()`, `reset()`, `resetSurfaceRole()`, `setVisible()`.
  - Rendering sync: `handleUpdate()`, `waitForFrameSync()`, `handleFrameCallback()`, timer-based timeout fallback.
  - DPI/transform/color: `updateScale()`, `setScale()`, `updateBufferTransform()`, `initializeColorSpace()`, viewport + fractional scale handling.
- Dependencies:
  - Heavy coupling to Wayland client objects (`QWaylandSurface`, `QWaylandShellSurface`, `QWaylandSubSurface`, `QWaylandDisplay`, protocol wrappers).
  - Qt event ingress/egress via `QWindowSystemInterface` and `QNativeInterface::Private::QWaylandWindow`.
  - Decoration plugin factory and desktop-environment heuristics (`QWaylandDecorationFactory`, `QDesktopUnixServices`).
- Integration role: Central bridge between Qt window semantics and Wayland protocol constraints (single immutable role per `wl_surface`, configure/ack cycle, buffer attach/damage/commit, screen/scale changes, transient popup parenting, activation tokens).
- Risks:
  - Concurrency complexity (`QReadWriteLock`, `QMutex`, atomics) across GUI/render threads; regressions likely around callback/reset races.
  - Role transitions force surface recreation; edge cases around visibility, parent changes, popup chains.
  - Exposure/frame-timeout fallback can mark windows inexposed; timing-sensitive behavior differs by compositor.
  - Decoration/plugin/environment-dependent branches can create inconsistent UX across desktops/compositors.
- Study notes:
  - Trace call flow: `setVisible(true) -> initWindow() -> create role -> geometry/exposure -> first commit`.
  - Understand protocol-version branches (`wl_surface` v2/v3/v4/v6 paths).
  - Pay attention to coordinate-space conversions (content vs decoration vs `wl_surface`).

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandwindow_p.h`
- Purpose: Private class contract/state layout for `QWaylandWindow`; defines API surface used by platform integration, shell surfaces, input pipeline, and rendering/backing store paths.
- Important symbols/configuration:
  - Public platform hooks: geometry/visibility/state/mask/exposure/update methods overriding `QPlatformWindow`.
  - Role/state members: `mShellSurface`, `mSubSurfaceWindow`, `mTransientParent`, popup tracking.
  - Sync members: `mSurfaceLock`, `mFrameSyncMutex`, `mFrameCallback`, `mWaitingToApplyConfigure`, `mInFrameRender`.
  - Rendering/scaling members: `mScale`, `mViewport`, `mFractionalScale`, `mOffset`.
  - Native extras: activation token methods, extended popup type/parent control geometry, session restore ID.
- Dependencies:
  - Inherits both `QNativeInterface::Private::QWaylandWindow` and `QPlatformWindow`.
  - Relies on many forward-declared Wayland/QtWayland internals and protocol wrapper types.
- Integration role: Defines the stable internal seam between Qt GUI platform abstraction and Wayland backend implementation; `.cpp` fills protocol behavior around this state machine.
- Risks:
  - Private header warns no ABI/API stability; downstream internal users must track Qt version changes.
  - Large mutable shared state increases maintenance risk; misuse of lock/atomic invariants can cause subtle bugs.
- Study notes:
  - Read this first to map ownership and threading expectations before diving into `.cpp`.
  - Focus on comments around exposure and gesture behavior; they encode non-obvious protocol/UX constraints.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandwindowmanagerintegration.cpp`
- Purpose: Implements client side of Qt-specific Wayland `qt_windowmanager` protocol extension (hints, quit signal, URL forwarding).
- Important symbols/configuration:
  - `windowmanager_hints(int32_t)` updates `m_showIsFullScreen`.
  - `windowmanager_quit()` directly calls `QGuiApplication::quit()`.
  - `openUrl(const QUrl&)` chunks serialized URL into 128-char segments and preserves UTF-16 surrogate pairs before sending `open_url(...)`.
- Dependencies:
  - Generated protocol base `QtWayland::qt_windowmanager`.
  - Uses `QWaylandDisplay` for binding context and Qt GUI application lifecycle.
- Integration role: Optional compositor-extension bridge for system UI policy interactions and out-of-band URL requests.
- Risks:
  - Protocol-specific behavior: only meaningful when compositor supports this Qt extension.
  - URL chunking correctness depends on receiver reassembly; code guards surrogate splitting but still assumes protocol consumer correctness.
- Study notes:
  - Verify where `open_url` is consumed server-side to understand end-to-end behavior.
  - Destructor explicitly destroys protocol object; check lifecycle ordering with display shutdown.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandwindowmanagerintegration_p.h`
- Purpose: Private declaration of `QWaylandWindowManagerIntegration`; minimal API for constructing extension binding, querying fullscreen hint, and sending URLs.
- Important symbols/configuration:
  - Inherits generated `QtWayland::qt_windowmanager`.
  - Overrides protocol callbacks: `windowmanager_hints`, `windowmanager_quit`.
  - Local state: `bool m_showIsFullScreen`.
- Dependencies:
  - Depends on generated header `qwayland-qt-windowmanager.h` and QtWayland client globals.
- Integration role: Thin type boundary exposing protocol extension support to the rest of the Wayland platform plugin.
- Risks:
  - As private header, subject to internal refactors without compatibility guarantees.
  - No explicit thread-safety contract; assumed GUI/main-thread usage consistent with surrounding platform code.
- Study notes:
  - Pair with `.cpp` for full behavior; header alone intentionally sparse.
  - Useful entry point when tracing compositor-driven quit/fullscreen-hint flows.

