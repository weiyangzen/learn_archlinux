# Research: sources/desktop/kwin/src/plugins/showfps/showfpseffect.cpp

Source group: `group-011388-f90ec5ff55ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/showfps/CMakeLists.txt`
- Purpose: Defines build wiring for the internal `showfps` KWin built-in effect and its QML module.
- Important symbols/config: `showfps_SOURCES`, `kwin_add_builtin_effect(showfps ...)`, `ecm_add_qml_module(... URI "org.kde.kwin.showfps" ... QT_NO_PLUGIN)`, `target_link_libraries(showfps PRIVATE kwin KF6::I18n Qt::Quick)`.
- Dependencies: KWin effect build macros, KDE ECM QML module tooling, `Qt::Quick`, KDE i18n.
- Integration role: Produces an in-process built-in effect plus embedded QML resources (`Main.qml`, `Fallback.qml`) resolved via the module URI at runtime.
- Risks: If QML files/module URI drift from runtime loader strings, overlay UI won’t load; Quick/i18n linkage issues will fail build or runtime initialization.
- Study notes: `QT_NO_PLUGIN` indicates this is not a standalone Qt plugin; it is packaged into KWin’s built-in effect system.

## `sources/desktop/kwin/src/plugins/showfps/main.cpp`
- Purpose: Registers the effect factory entry point with KWin.
- Important symbols/config: `KWIN_EFFECT_FACTORY_SUPPORTED(ShowFpsEffect, "metadata.json.stripped", return ShowFpsEffect::supported();)` binds metadata and support gate.
- Dependencies: `showfpseffect.h`, KWin effect factory macro machinery, generated `main.moc`.
- Integration role: Bridges metadata + class construction so KWin can discover/load the effect only when `supported()` passes.
- Risks: Mismatch between metadata filename and generated/installed metadata asset would break registration/discovery.
- Study notes: Support logic is delegated entirely to `ShowFpsEffect::supported()` (OpenGL compositing check).

## `sources/desktop/kwin/src/plugins/showfps/metadata.json`
- Purpose: Declares user-visible plugin metadata (name/description/translations), defaults, license, and internal-effect marker.
- Important symbols/config: `KPlugin` block (`Name`, `Description`, `EnabledByDefault: false`, `License: GPL`), `org.kde.kwin.effect.internal: true`.
- Dependencies: KPlugin metadata consumption in KWin/KDE plugin infrastructure.
- Integration role: Controls how the effect appears in tooling/UI and whether it is treated as an internal effect.
- Risks: Translation staleness/inconsistency; metadata/license mismatch with source headers can create packaging/compliance confusion.
- Study notes: Large localization surface; default-off suggests debugging/diagnostic intent rather than general UX feature.

## `sources/desktop/kwin/src/plugins/showfps/showfpseffect.cpp`
- Purpose: Implements per-view FPS/paint metrics collection and rendering of an on-screen QML overlay.
- Important symbols/config: `ShowFpsEffect::{prePaintScreen, paintScreen, postPaintScreen, supported}`, `ShowFpsScreen` property getters, `m_data` keyed by `RenderView*`, `OffscreenQuickScene::loadFromModule("org.kde.kwin.showfps", "Main"/"Fallback")`, fixed overlay geometry `300x150` at top-right.
- Dependencies: KWin scene/effect pipeline (`Effect`, `WorkspaceScene`, `RenderView`, `RenderViewport`), Qt/QML (`QQmlContext`, `QElapsedTimer`, `QColor`), C++ chrono.
- Integration role: Hooks compositing lifecycle:
  - `prePaintScreen`: frame counting, refresh-rate update, scene init, FPS update each second, overlay placement.
  - `paintScreen`: computes repainted area excluding overlay region.
  - `postPaintScreen`: records paint duration and emits change notifications for QML binding updates.
- Risks: `m_currentView` shared across callbacks assumes expected call ordering; wrong ordering could attribute metrics to wrong view. Raw `RenderView*` keys require reliable `viewRemoved` cleanup (implemented). Fixed-size/position overlay may not adapt to all DPI/layouts.
- Study notes: `paintColor()` maps duration to HSV gradient (green→red-ish with higher duration). `supported()` hard-requires OpenGL compositing.

## `sources/desktop/kwin/src/plugins/showfps/showfpseffect.h`
- Purpose: Declares data model (`ShowFpsScreen`) exposed to QML and effect class (`ShowFpsEffect`) integrated with KWin compositor hooks.
- Important symbols/config: `Q_PROPERTY` set (`fps`, `maximumFps`, `paintDuration`, `paintAmount`, `paintColor`), signals (`fpsChanged`, `maximumFpsChanged`, `paintChanged`), `std::unordered_map<RenderView*, std::unique_ptr<ShowFpsScreen>> m_data`.
- Dependencies: KWin `effect/effect.h`, `effect/offscreenquickview.h`, Qt meta-object system (`QObject`, properties/signals), timing (`QElapsedTimer`).
- Integration role: Defines the contract between compositor-side metric updates and QML-side display bindings.
- Risks: Public mutable fields inside `ShowFpsScreen` reduce encapsulation and can make future invariants harder to enforce; pointer-keyed map requires strict lifecycle discipline.
- Study notes: Architecture is per-render-view state + one lightweight QObject model per view, suitable for multi-output compositing.

