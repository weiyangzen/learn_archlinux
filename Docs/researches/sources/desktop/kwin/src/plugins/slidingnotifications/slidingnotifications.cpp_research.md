# Research: sources/desktop/kwin/src/plugins/slidingnotifications/slidingnotifications.cpp

Source group: `group-011393-fa6d4e04a899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/slidingnotifications/CMakeLists.txt`
- **Purpose**: Builds `slidingnotifications` as a built-in KWin effect plugin.
- **Important symbols/config**:
  - `kwin_add_builtin_effect(slidingnotifications)` registers the effect target in KWin’s build system.
  - `target_sources(...)` includes `main.cpp` and `slidingnotifications.cpp`.
  - `target_link_libraries(... kwin)` ties the plugin to KWin core effect APIs.
- **Dependencies**: KWin CMake macros and `kwin` target.
- **Integration role**: Declares compile/link wiring so runtime factory + effect implementation are available inside KWin.
- **Risks**:
  - Missing source registration here would silently drop behavior at build time.
  - Tight coupling to KWin target naming/macros can break with upstream build-system refactors.
- **Study notes**: Good entry point for understanding whether this is a loadable plugin vs built-in effect (it is built-in).

### FILE: `sources/desktop/kwin/src/plugins/slidingnotifications/main.cpp`
- **Purpose**: Registers the effect factory and support gate.
- **Important symbols/config**:
  - `KWIN_EFFECT_FACTORY_SUPPORTED(SlidingNotificationsEffect, "metadata.json.stripped", return SlidingNotificationsEffect::supported();)`.
  - Uses `metadata.json.stripped` for plugin metadata lookup.
- **Dependencies**: `slidingnotifications.h`, KWin effect factory macro system, MOC include (`main.moc`).
- **Integration role**: Connects class implementation to KWin plugin/effect loader and runtime capability check.
- **Risks**:
  - If `supported()` becomes too strict/loose, effect may incorrectly disappear or run on unsupported paths.
- **Study notes**: Factory macro is the key bridge between metadata + C++ effect class.

### FILE: `sources/desktop/kwin/src/plugins/slidingnotifications/metadata.json`
- **Purpose**: Declares user-facing plugin metadata (name, description, category, default enablement, license, translations).
- **Important symbols/config**:
  - `Category: "Appearance"`.
  - `EnabledByDefault: true`.
  - `Name` / `Description` localized into many languages.
  - `License: "GPL"`.
- **Dependencies**: KPlugin metadata schema consumed by KDE/KWin plugin infrastructure.
- **Integration role**: Drives effect discovery, UI presentation, and default activation behavior.
- **Risks**:
  - Metadata/license drift from source headers can create compliance confusion.
  - `EnabledByDefault: true` means regressions have broad user impact.
- **Study notes**: Check corresponding `metadata.json.stripped` generation in build pipeline when tracing runtime loading.

### FILE: `sources/desktop/kwin/src/plugins/slidingnotifications/slidingnotifications.cpp`
- **Purpose**: Implements notification enter/exit slide animations and in-place displacement animations when notifications reflow.
- **Important symbols/config**:
  - Geometry helpers: `panelGeometry()`, obstacle detectors (`obstacleToLeft/Right`, `obstacleAbove/Below`), `slideOffset()`.
  - Animation primitives:
    - `SlideNotificationAnimation` with intro/outro timelines (200ms, custom bezier, opacity + offset).
    - `DisplaceNotificationAnimation` with path hops (150ms per hop, linear).
  - Aggregator: `NotificationAnimation` holds slide/displace state, `ItemEffect`, blur role lifecycle.
  - Effect lifecycle hooks:
    - `prePaintWindow`, `paintWindow`, `postPaintScreen`.
    - Event handlers: `onWindowAdded`, `onWindowClosed`, `onWindowFrameGeometryChanged`.
  - Gating:
    - Fullscreen effect suppression (`hasActiveFullScreenEffect()`).
    - Capability check in `supported()` via `effects->animationsSupported()`.
- **Dependencies**:
  - KWin effect pipeline (`EffectsHandler`, `EffectWindow`, paint data, repaint scheduling).
  - Scene/window abstractions (`windowitem`, `surface`, `window`).
  - Qt types (`QEasingCurve`, `QPointF`, `QList`, `QVariant`) and C++ std (`optional`, `variant`, `unordered_map`, chrono).
- **Integration role**:
  - Hooks into KWin’s window-added/closed/geometry-changed events for notification-class windows.
  - Applies transforms/opacity during paint and requests repaints over computed dirty regions.
  - Attempts obstacle-aware slide direction to avoid panel overlap and account for neighboring notifications.
- **Risks**:
  - `m_animations` keyed by raw `EffectWindow*`; correctness depends on KWin object lifetime and cleanup timing.
  - Obstacle scans iterate full stacking order on events; could become hot with many windows.
  - Multi-hop displacement math assumes valid `path` length; current constructors enforce it, but future edits could violate invariant.
  - Geometry heuristics (deadzones, half-width thresholds) may produce edge-case motion on unusual multi-screen or layer-shell setups.
  - Fullscreen-effect short-circuit can skip transitions and create state discontinuities if not carefully synchronized.
- **Study notes**:
  - Read alongside effect pipeline docs (`prePaintWindow`/`paintWindow`/`postPaintScreen`) to understand frame advancement timing.
  - Validate behavior for layer-shell panels, stacked notifications, and simultaneous resize+move scenarios (explicitly special-cased).

### FILE: `sources/desktop/kwin/src/plugins/slidingnotifications/slidingnotifications.h`
- **Purpose**: Declares animation structs/classes and main `SlidingNotificationsEffect` interface.
- **Important symbols/config**:
  - `SlideNotificationAnimation`: offset/opacity timeline, intro/outro factories.
  - `DisplaceNotificationAnimation`: path-based movement timeline.
  - `NotificationAnimation`: per-window composite state, finish/advance/dirty API.
  - `SlidingNotificationsEffect` overrides: `isActive`, `requestedEffectChainPosition`, `prePaintWindow`, `paintWindow`, `postPaintScreen`.
  - Internal store: `std::unordered_map<EffectWindow*, std::unique_ptr<NotificationAnimation>> m_animations`.
- **Dependencies**:
  - KWin effect headers (`effect.h`, `effecthandler.h`, `timeline.h`) and scene item API.
- **Integration role**:
  - Defines contract used by factory (`main.cpp`) and implementation (`slidingnotifications.cpp`) for KWin effect chain participation.
- **Risks**:
  - Public member fields in animation classes rely on caller discipline; less encapsulation increases mutation risk.
  - Pointer-keyed map is efficient but sensitive to lifecycle assumptions.
- **Study notes**:
  - Header cleanly exposes the effect architecture: per-window animation state + paint pipeline hooks + event-driven updates.

