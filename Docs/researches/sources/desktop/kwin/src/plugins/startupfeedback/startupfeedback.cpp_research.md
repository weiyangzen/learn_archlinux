# Research: sources/desktop/kwin/src/plugins/startupfeedback/startupfeedback.cpp

Source group: `group-011399-aed3c08137c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/startupfeedback/CMakeLists.txt`
- **Purpose**: Builds the `startupfeedback` KWin builtin effect plugin from `main.cpp` and `startupfeedback.cpp`.
- **Important symbols/config**:
  - `kwin_add_builtin_effect(startupfeedback ...)` registers it as a builtin effect target.
  - `target_link_libraries(... kwin Qt::DBus Qt::Widgets)` defines runtime/build dependencies.
- **Dependencies**: KWin core/effect framework, Qt DBus, Qt Widgets.
- **Integration role**: Connects source files to KWin’s effect build system; no logic here, but required for plugin availability.
- **Risks**: Missing/incorrect Qt component linkage would break DBus splash watching or icon/style sizing usage.
- **Study notes**: Confirm whether all includes in implementation actually require `Qt::Widgets` (currently used for `QApplication::style()` / `QStyle`).

### `sources/desktop/kwin/src/plugins/startupfeedback/main.cpp`
- **Purpose**: Declares the effect factory entrypoint for KWin.
- **Important symbols/config**:
  - `KWIN_EFFECT_FACTORY_SUPPORTED(StartupFeedbackEffect, "metadata.json.stripped", return StartupFeedbackEffect::supported();)` binds metadata + runtime support gate.
- **Dependencies**: `startupfeedback.h` and KWin effect factory macros.
- **Integration role**: This is the plugin registration bridge KWin uses to instantiate the effect.
- **Risks**: If `supported()` logic becomes too strict/incorrect, effect won’t load even if built.
- **Study notes**: Track how `metadata.json.stripped` is generated in KWin build tooling.

### `sources/desktop/kwin/src/plugins/startupfeedback/metadata.json`
- **Purpose**: Plugin metadata (name/description/localization/default enablement/internal flag).
- **Important symbols/config**:
  - `EnabledByDefault: true`
  - `Category: "Appearance"`
  - `org.kde.kwin.effect.internal: true` (internal effect, not typical user-facing external plugin behavior).
- **Dependencies**: KPlugin metadata schema and KWin effect metadata consumption.
- **Integration role**: Controls discoverability/classification and default activation semantics.
- **Risks**: Metadata mismatch (name/category/internal flags) can affect UI exposure or loading policy.
- **Study notes**: Large i18n surface; changes should preserve translation keys/structure.

### `sources/desktop/kwin/src/plugins/startupfeedback/startupfeedback.cpp`
- **Purpose**: Implements startup feedback animation near cursor for app launch events; handles bouncing/blinking/passive modes and lifecycle.
- **Important symbols/config**:
  - Animation constants: `BOUNCE_*`, `BLINKING_*`, frame lookup tables.
  - `s_startupDefaultTimeout = 5` seconds fallback.
  - Runtime state: `m_startups`, `m_currentStartup`, `m_active`, `m_type`, `m_splashVisible`.
  - Key methods: `reconfigure`, `gotNewStartup`, `gotRemoveStartup`, `gotStartupChange`, `start`, `stop`, `feedbackOffset`, paint hooks.
  - Config source: `klaunchrc` groups `FeedbackStyle` and `BusyCursorSettings` (`BusyCursor`, `Blinking`, `Bouncing`, `Timeout`).
- **Dependencies**:
  - KWin effect/rendering stack (`EffectsHandler`, `ImageItem`, scene cursor item, output scale).
  - Qt DBus (`org.kde.KSplash` watcher), Qt timers/images/transforms.
  - KDE config + windowing (`KConfigWatcher`, `KSharedConfig`, `KWindowSystem` include present).
  - Optional X11 path: `KStartupInfo` bridging into `effects->startup*` signals.
- **Integration role**:
  - Subscribes to startup add/change/remove signals.
  - Creates cursor-attached `ImageItem` overlays and animates per frame in `prePaintScreen`.
  - Suppresses feedback when splash is visible or cursor is hidden/blank.
- **Risks**:
  - `m_blinkItem` is not explicitly reset in `stop()` (relies on parent-child destruction via `m_item`).
  - Startup ordering on removal uses first `QMap` key, not recency/priority.
  - Behavior depends on live config and DBus service state; racey startup/splash transitions are possible.
  - Some includes may be stale (maintenance drift risk).
- **Study notes**:
  - Verify exact startup signal producers on Wayland vs X11 (X11 has explicit `KStartupInfo`; non-X11 depends on external emitters).
  - Check animation math around `qRound(...) % FRAMES` for frame jitter at boundary times.

### `sources/desktop/kwin/src/plugins/startupfeedback/startupfeedback.h`
- **Purpose**: Declares `StartupFeedbackEffect` API/state for KWin effect framework.
- **Important symbols/config**:
  - Inherits `Effect`; overrides `reconfigure`, paint hooks, `isActive`.
  - `Q_PROPERTY(int type READ type)` exposes feedback mode to Qt meta-object/QML/introspection paths.
  - `requestedEffectChainPosition() = 90` controls placement in effect chain.
  - `FeedbackType` enum: `NoFeedback`, `BouncingFeedback`, `BlinkingFeedback`, `PassiveFeedback`.
  - `Startup` struct: `QIcon` + per-startup expiration timer.
- **Dependencies**: KWin `effect/effect.h`, `effect/timeline.h`, `KConfigWatcher`, Qt object/icon/timer types, optional `KStartupInfo`.
- **Integration role**: Defines slots connected to startup lifecycle events and internal rendering helpers.
- **Risks**:
  - Shared ownership choice (`std::shared_ptr<QTimer>`) is unusual given map-owned lifecycle; worth validating necessity.
  - `m_timeout` declared but only set via config path; defaults depend on constructor/reconfigure ordering (constructor does call `reconfigure`).
- **Study notes**:
  - Compare with other KWin effects’ chain positions to confirm compositing order intent.
  - Review whether `feedbackIconSize()` is still needed (currently used only internally with limited references).

