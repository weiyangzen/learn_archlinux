# Research: sources/desktop/kwin/src/effect/offscreenquickview.cpp

Source group: `group-011252-148a18d5df2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/effect/effectwindow.cpp`
- **Purpose:** Implements `EffectWindow` as a thin, effect-facing wrapper around internal `Window`/`WindowItem`, plus `EffectWindowGroup`.
- **Important symbols/config:**
  - `EffectWindow::Private` stores `m_window`, `m_windowItem`, per-effect `dataMap`, cached `managed`, cached protocol flags (`m_waylandWindow`, `m_x11Window`).
  - Heavy signal bridge: forwards many `Window` and `WindowItem` changes to effect API signals.
  - `WINDOW_HELPER` macro generates dozens of delegating getters.
  - `KWIN_BUILD_X11` gates X11-only behavior (`group()`, `windowId()`, `EffectWindowGroup::members()`).
- **Dependencies & integration role:** Central adapter between compositor core (`Window`, `WindowItem`, `LogicalOutput`, desktops/activities) and effect plugins/scripts.
- **Risks / study notes:**
  - `managed` is snapshotted at construction to preserve semantics after window deletion transitions.
  - `setData()` emits global `effects->windowDataChanged`; role namespace collisions are possible across effects.
  - `windowId()` returns `0` on non-X11; use `internalId()` for cross-backend identity.

## `sources/desktop/kwin/src/effect/effectwindow.h`
- **Purpose:** Public effect API surface for window introspection/control, with Qt properties/signals and scriptable methods.
- **Important symbols/config:**
  - Large `Q_PROPERTY` set exposes geometry, type, state, protocol/backend flags, activity/desktop membership, etc.
  - RAII helpers: `EffectWindowDeletedRef` (lifetime pin via `refWindow/unrefWindow`), `EffectWindowVisibleRef` (visibility pinning by reason code).
  - Paint-disable flag enum (`PAINT_DISABLED*`) and `setData/data` extension channel.
- **Dependencies & integration role:** Contract used by effects, QML, and scripts; decouples effects from internal window classes.
- **Risks / study notes:**
  - API is broad and legacy-heavy; behavior differs across X11/Wayland for some properties.
  - `EffectWindowVisibleRef` semantics depend on `WindowItem` visibility reasons; mismatched refs can leak forced visibility.

## `sources/desktop/kwin/src/effect/globals.h`
- **Purpose:** Shared enums/types/utilities for effects/compositor domain (compositing modes, window types, layers, tiling flags, presentation policies, helpers).
- **Important symbols/config:**
  - Core enums: `CompositingType`, `MaximizeMode`, `Layer`, `WindowType`, `QuickTileFlag`, `PresentationMode`, `VrrPolicy`.
  - Qt meta-object exports via `Q_NAMESPACE`, `Q_ENUM_NS`, `Q_FLAG_NS`, `Q_DECLARE_FLAGS`.
  - Utility helpers: `roundVector()`, `flooredPoint()`, `PlatformCursorImage`.
  - Singleton macros (`KWIN_SINGLETON*`) for class factory boilerplate.
- **Dependencies & integration role:** Foundational header imported across KWin; keeps effect-facing ABI/shared constants aligned.
- **Risks / study notes:**
  - Comments note persistence/compat constraints (e.g., `MaximizeMode` order in session files).
  - `WindowType`/mask mapping must stay synchronized with external NETWM expectations.

## `sources/desktop/kwin/src/effect/logging.cpp`
- **Purpose:** Defines effect logging category instance.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(LIBKWINEFFECTS, "effect", QtWarningMsg)`.
- **Dependencies & integration role:** Enables categorized logs for effect subsystem with warning-level default.
- **Risks / study notes:** Minimal logic; mainly build/link anchor for category declaration.

## `sources/desktop/kwin/src/effect/logging_p.h`
- **Purpose:** Private logging declaration header.
- **Important symbols/config:** `Q_DECLARE_LOGGING_CATEGORY(LIBKWINEFFECTS)`.
- **Dependencies & integration role:** Included by effect implementation files to use `qCDebug/qCWarning` with common category.
- **Risks / study notes:** Internal header (`_p`), not intended as stable public API.

## `sources/desktop/kwin/src/effect/offscreeneffect.cpp`
- **Purpose:** Implements `OffscreenEffect` and `CrossFadeEffect` base classes for texture-redirection-based window effects.
- **Important symbols/config:**
  - `OffscreenData`: owns redirected texture/FBO, dirtiness flag, optional custom shader, vertex snapping mode.
  - `OffscreenEffect::redirect/unredirect`: manage per-window offscreen state and lifecycle connections.
  - `OffscreenData::maybeRender()`: captures live window into FBO when dirty.
  - `OffscreenData::paint()`: draws cached texture with color-space uniforms and optional clipping/scissor.
  - `CrossFadeEffect`: snapshots old content and overlays with `crossFadeProgress()`.
- **Dependencies & integration role:** Sits between effect code and render pipeline (`EffectsHandler`, GL abstractions, `RenderTarget/Viewport`, `WindowItem`).
- **Risks / study notes:**
  - GL context must be current before resource destruction (`unredirect` handles this explicitly).
  - Capture path temporarily clears blur/contrast window roles in crossfade; state restore correctness is important.
  - Geometry-ratio math in crossfade assumes valid non-degenerate frame sizes.

## `sources/desktop/kwin/src/effect/offscreeneffect.h`
- **Purpose:** Declares reusable base APIs for offscreen deformation effects and crossfade effects.
- **Important symbols/config:**
  - `OffscreenEffect`: `redirect()`, `unredirect()`, overridable `apply(...)`, per-window `setShader()`, `setVertexSnappingMode()`.
  - `CrossFadeEffect`: snapshot-based crossfading API with `redirect/unredirect/setShader`.
  - Both report `blocksDirectScanout() == false`.
- **Dependencies & integration role:** Extension point for effect authors to avoid reimplementing offscreen capture plumbing.
- **Risks / study notes:** Correct usage requires strict redirect lifecycle handling by subclasses.

## `sources/desktop/kwin/src/effect/offscreenquickview.cpp`
- **Purpose:** Implements offscreen QtQuick rendering bridge (`OffscreenQuickView` + `OffscreenQuickScene`) into KWin scene graph.
- **Important symbols/config:**
  - Dual backend path: OpenGL (`QQuickRenderControl` + EGL swapchain slots) or software fallback (`grabWindow()` to `ImageItem`).
  - `QuickViewItem` (`SurfaceItem`) propagates scanout format hints and triggers reallocation.
  - Input forwarding: key, pointer motion/button/wheel, touch with per-point tracking and acceptance filtering.
  - Touch ID workaround (`idOffset = 111`) for Qt5 pointer-handler quirk.
- **Dependencies & integration role:** Core bridge for QML-based effects/UI surfaces composited by KWin.
- **Risks / study notes:**
  - Frequent GL context switching and resource ownership transitions are delicate.
  - Repaint policy (`automaticRepaint` + timer) affects latency/perf tradeoffs.
  - Software path (`m_useBlit`) can be expensive due to image readback.

## `sources/desktop/kwin/src/effect/offscreenquickview.h`
- **Purpose:** Public interface for offscreen QtQuick views and QML scene wrapper.
- **Important symbols/config:**
  - `OffscreenQuickView::ExportMode` (`Texture` vs `Image`).
  - Geometry/visibility/update/input-forwarding controls.
  - `OffscreenQuickScene` adds `setSource()` / `loadFromModule()` and `rootItem()`.
- **Dependencies & integration role:** Reusable utility used by higher-level effects (`QuickSceneEffect` and others).
- **Risks / study notes:** API warns that `update()`/destruction may change current GL context.

## `sources/desktop/kwin/src/effect/quickeffect.cpp`
- **Purpose:** Implements fullscreen multi-screen QML effect framework (`QuickSceneEffect`) and per-screen view wrapper (`QuickSceneView`).
- **Important symbols/config:**
  - Async incubation via `QuickSceneViewIncubator` (`QQmlIncubator::Asynchronous`).
  - Per-screen maps for `contexts`, `incubators`, `views`; optional view caching.
  - Start/stop orchestration: keyboard grab, mouse interception, active fullscreen effect registration, cursor event filter.
  - Input routing with implicit mouse grab and screen-based touch dispatch.
- **Dependencies & integration role:** High-level runtime for interactive QML effects spanning outputs/desktops.
- **Risks / study notes:**
  - `loadFromModule()` change check uses `&&`; if only one of URI/type changes, reload may be skipped unexpectedly.
  - Activation/focus behavior depends on `QWindowSystemInterface::handleFocusWindowChanged`.
  - Caching mode keeps views alive; state persistence across activations must be considered.

## `sources/desktop/kwin/src/effect/quickeffect.h`
- **Purpose:** Declares QML-facing API for `QuickSceneView` and `QuickSceneEffect`.
- **Important symbols/config:**
  - Rich `Q_PROPERTY`/`Q_INVOKABLE` surface for screen view lookup, activation, directional navigation, drag/drop cross-screen checks.
  - Lifecycle/events: `activated`, `deactivated`, `activeViewChanged`, delegate/source management.
  - Overridable `initialProperties(LogicalOutput*)` for per-screen bootstrapping.
- **Dependencies & integration role:** Main authoring interface for fullscreen QtQuick effects.
- **Risks / study notes:** Source/delegate cannot be mutated while running; callers must manage start/stop boundaries.

## `sources/desktop/kwin/src/effect/timeline.cpp`
- **Purpose:** Implements animation timing primitives: `AnimationClock` and `TimeLine`.
- **Important symbols/config:**
  - `AnimationClock::tick()` computes frame delta and clamps large deltas using refresh-rate-derived max.
  - `TimeLine` stores shared state (`QSharedData`) with elapsed, duration, direction, easing, done-state, redirect modes.
  - Direction switching logic honors `sourceRedirectMode`/`targetRedirectMode`.
- **Dependencies & integration role:** Generic animation utility for effects needing deterministic progress/easing.
- **Risks / study notes:**
  - Copying `TimeLine` shares underlying state (implicit sharing), which may surprise if independent timelines are expected.
  - Delta clamp behavior intentionally prioritizes smoothness over strict wall-clock catch-up.

## `sources/desktop/kwin/src/effect/timeline.h`
- **Purpose:** Public declarations/documentation for timeline and animation clock utilities.
- **Important symbols/config:**
  - `TimeLine::Direction`, `RedirectMode`, easing API, progress/running/done semantics.
  - Overloads integrating with `RenderView` timestamps/refresh rate.
- **Dependencies & integration role:** Reusable effect-side API for time-based transitions.
- **Risks / study notes:** Docs include legacy caveat around `setElapsed()`; recommend normal `advance()`-driven updates.

## `sources/desktop/kwin/src/effect/xcb.h`
- **Purpose:** X11-only helper accessors and RAII grab helper for effects/core.
- **Important symbols/config:**
  - Compile guard: hard error when `!KWIN_BUILD_X11`.
  - Inline accessors: `connection()` and `rootWindow()` via `QGuiApplication` properties.
  - `grabXServer()/ungrabXServer()` and `XServerGrabber` RAII wrapper.
- **Dependencies & integration role:** Thin bridge to xcb/X11 globals used in X11 effect paths.
- **Risks / study notes:** Correct pairing of server grab/ungrab is critical; RAII wrapper is the safe path.

