# Research: sources/desktop/kwin/src/plugins/zoom/textcarettracker.cpp

Source group: `group-011432-e24f64dff448`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/zoom/CMakeLists.txt`
- **Purpose:** Builds the built-in KWin `zoom` effect plugin and wires sources/config generation.
- **Important symbols/configuration:** `kwin_add_builtin_effect(zoom)`, `kconfig_add_kcfg_files(zoom zoomconfig.kcfgc)`, conditional `KWIN_BUILD_QACCESSIBILITYCLIENT` link.
- **Dependencies:** Core `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`, optional `QAccessibilityClient6`.
- **Integration role:** Declares all effect compilation units (`zoom.cpp`, trackers, resources) and generated config class.
- **Risks:** Feature drift if compile-time flag differs across builds (focus/caret legacy tracking code may compile out).
- **Study notes:** Confirm generated `ZoomConfig` API is used consistently with `zoom.kcfg`.

### `sources/desktop/kwin/src/plugins/zoom/focustracker.cpp`
- **Purpose:** Implements DBus accessibility focus tracking bridge.
- **Important symbols/configuration:** `FocusTracker`, `QAccessibleClient::Registry`, signal relay `focusChanged -> moved(object.focusPoint())`.
- **Dependencies:** `libqaccessibilityclient`, gated by `KWIN_BUILD_QACCESSIBILITYCLIENT`.
- **Integration role:** Emits focus center points consumed by `ZoomEffect::moveFocus()`.
- **Risks:** Uses accessibility DBus path; comments elsewhere indicate blocking-call lockup risk on Wayland.
- **Study notes:** Active only when constructed by `ZoomEffect::trackFocus()` and env-gated there.

### `sources/desktop/kwin/src/plugins/zoom/focustracker.h`
- **Purpose:** Declares helper object for focused accessible-object center tracking.
- **Important symbols/configuration:** `moved(const QPointF&)` signal; private `QAccessibleClient::Registry *`.
- **Dependencies:** `config-kwin.h` macro gate; Qt object model.
- **Integration role:** Optional runtime component for zoom-follow-focus behavior.
- **Risks:** Entire class disappears at compile time without accessibility client support.
- **Study notes:** Header comment clarifies semantic trigger: keyboard focus changes (e.g., Tab navigation).

### `sources/desktop/kwin/src/plugins/zoom/main.cpp`
- **Purpose:** Registers effect factory entry point.
- **Important symbols/configuration:** `KWIN_EFFECT_FACTORY(ZoomEffect, "metadata.json.stripped")`.
- **Dependencies:** KWin effect plugin infrastructure.
- **Integration role:** Connects metadata + class for plugin loading.
- **Risks:** Metadata filename mismatch would break plugin registration.
- **Study notes:** Minimal bootstrap; behavior lives in `zoom.cpp`.

### `sources/desktop/kwin/src/plugins/zoom/metadata.json`
- **Purpose:** KPlugin metadata (name/description/localizations/default enablement) and KWin effect metadata.
- **Important symbols/configuration:** `Category: Accessibility`, `EnabledByDefault: true`, `exclusiveGroup: "magnifiers"`, `internal: true`.
- **Dependencies:** KPlugin metadata parser in KDE/KWin.
- **Integration role:** Controls discoverability, localization, and mutual exclusivity with other magnifier-class effects.
- **Risks:** Exclusive-group settings can cause user-visible enable/disable interactions with other magnifier effects.
- **Study notes:** Large translation payload; operationally key fields are `EnabledByDefault` and `org.kde.kwin.effect`.

### `sources/desktop/kwin/src/plugins/zoom/textcarettracker.cpp`
- **Purpose:** Tracks text caret position in active window, preferring InputMethod-native cursor rectangles.
- **Important symbols/configuration:** `tryUpdate()`, `supportsOnlyLegacyTextCaretMoved()`, env flag `KWIN_WAYLAND_ZOOM_FORCE_LEGACY_TEXT_CARET_TRACKING`.
- **Dependencies:** `InputMethod`, `Window`, optional X11 type check, optional `QAccessibleClient`.
- **Integration role:** Emits `moved(center)` for `ZoomEffect` focus point updates.
- **Risks:** Legacy DBus caret tracking intentionally disabled unless forced due to potential Wayland lockups; behavior differs on X11 vs non-X11.
- **Study notes:** Avoids updates during interactive move/resize to reduce jumpy zoom-follow behavior.

### `sources/desktop/kwin/src/plugins/zoom/textcarettracker.h`
- **Purpose:** Declares caret-tracking helper and optional legacy accessibility registry.
- **Important symbols/configuration:** `moved(const QPointF&)`, `std::optional<RectF> m_cursorRectangle`, subscribe/unsubscribe legacy helpers.
- **Dependencies:** `core/rect.h`, Qt core types, optional `qaccessibilityclient`.
- **Integration role:** Encapsulates caret-source switching and state deduplication.
- **Risks:** Optional registry exists only with compile flag; callers must tolerate feature absence.
- **Study notes:** `m_cursorRectangle` caching prevents redundant moved emissions.

### `sources/desktop/kwin/src/plugins/zoom/zoom.cpp`
- **Purpose:** Full zoom effect implementation: input actions, animation, tracking, offscreen rendering, shader upscaling.
- **Important symbols/configuration:**
  - Resource bootstrap: `Q_INIT_RESOURCE(zoom)`.
  - Input actions: global shortcuts (`Meta +/-/0`, movement, mouse-to-focus/center), touchpad pinch handlers, axis shortcuts from config.
  - Rendering path: `ensureOffscreenData()`, `paintScreen()` offscreen pass + transformed composite, `shaderForZoom()` pixel grid/upscaler fallback.
  - State transitions: `setTargetZoom()`, `realtimeZoom()`, `prePaintScreen()` tracking modes and translations.
  - Tracking hooks: `trackTextCaret()`, `trackFocus()` with env flags `KWIN_WAYLAND_ZOOM_FORCE_LEGACY_FOCUS_TRACKING`.
- **Dependencies:** KWin Effects API, OpenGL abstractions (`GLTexture`, `GLFramebuffer`, `ShaderManager`), KF6 global accel/i18n/config, tracker helpers.
- **Integration role:** Core plugin runtime; mediates config, compositor repaint loop, and user interaction.
- **Risks:**
  - Wayland lockup risk for forced legacy accessibility tracking (explicitly documented).
  - Offscreen per-screen cache lifecycle tied to `screenRemoved`; incorrect cleanup would leak GL resources.
  - Shader load failures alter runtime behavior (`m_usePatternUpscaler` auto-disabled).
  - Multiple tracking modes + focus delay logic can produce subtle UX edge cases.
- **Study notes:** Good hotspot map for deeper audit: `prePaintScreen()` (motion math), `paintScreen()` (multi-output transform), `setTargetZoom()` (activation/deactivation side effects).

### `sources/desktop/kwin/src/plugins/zoom/zoom.h`
- **Purpose:** Declares `ZoomEffect` API, properties, slots, runtime state, and rendering support structs.
- **Important symbols/configuration:** Q_PROPERTY surface (`zoomFactor`, `mouseTracking`, `focusDelay`, `moveFactor`, `targetZoom`); `MouseTrackingType` enum; `OffscreenData`.
- **Dependencies:** KWin effect base classes, colorspace/render types, Qt timing/action classes.
- **Integration role:** Contract between KWin effect framework and implementation; defines configurable/runtime-observable properties.
- **Risks:** Raw enum values are config-coupled (`MouseTracking` UInt); mismatches with config/UI mapping could regress behavior.
- **Study notes:** Conditional `FocusTracker` member mirrors compile-time gating in focus-tracker files.

### `sources/desktop/kwin/src/plugins/zoom/zoom.kcfg`
- **Purpose:** Defines persistent config schema for the effect.
- **Important symbols/configuration:** `ZoomFactor`, `MouseTracking`, `EnableFocusTracking`, `EnableTextCaretTracking`, `FocusDelay`, `MoveFactor`, `InitialZoom`, `PixelGridZoom`, `PointerAxisGestureModifiers`, `UsePatternUpscaler`.
- **Dependencies:** KDE KConfigXT schema system.
- **Integration role:** Source of generated `ZoomConfig` used by `ZoomEffect::reconfigure()` and persisted `InitialZoom`.
- **Risks:** Shared keys with magnifier (`ZoomFactor`, `InitialZoom`) imply cross-effect coupling.
- **Study notes:** Defaults indicate conservative behavior (tracking off by default, pattern upscaler on, pixel grid at high zoom).

### `sources/desktop/kwin/src/plugins/zoom/zoom.qrc`
- **Purpose:** Registers shader resources in Qt resource system.
- **Important symbols/configuration:** Prefix `/effects/zoom/`, files `shaders/pixelgrid.frag`, `shaders/upscaler.frag`.
- **Dependencies:** Qt resource compiler/runtime.
- **Integration role:** Required by `shaderForZoom()` resource paths.
- **Risks:** Missing/renamed files cause shader load failure and fallback behavior.
- **Study notes:** Explicit `ensureResources()` call in `zoom.cpp` is required because effect is built as static lib.

### `sources/desktop/kwin/src/plugins/zoom/zoomconfig.kcfgc`
- **Purpose:** KConfigXT codegen directive for `ZoomConfig`.
- **Important symbols/configuration:** `ClassName=ZoomConfig`, `NameSpace=KWin`, `Singleton=true`, `Mutators=true`.
- **Dependencies:** KConfigXT generator.
- **Integration role:** Produces singleton config accessor/mutator class used throughout `zoom.cpp`.
- **Risks:** Singleton mutable config can hide write timing issues; mitigated partly by delayed save timer in effect.
- **Study notes:** Pair this with `zoom.kcfg` for full config contract understanding.

