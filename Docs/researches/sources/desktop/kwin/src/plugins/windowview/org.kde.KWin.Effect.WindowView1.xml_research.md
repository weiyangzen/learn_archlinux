# Research: sources/desktop/kwin/src/plugins/windowview/org.kde.KWin.Effect.WindowView1.xml

Source group: `group-011428-d2701106c149`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/windowview/CMakeLists.txt`
- **Purpose:** Build and register the WindowView KWin built-in effect, its generated config class, DBus adaptor, and QML module.
- **Important symbols/config:** `windowview_SOURCES`, `kconfig_add_kcfg_files(...)`, `qt_add_dbus_adaptor(...)`, `kwin_add_builtin_effect(windowview ...)`, `ecm_add_qml_module(... URI "org.kde.kwin.windowview" ... QT_NO_PLUGIN)`, optional `add_subdirectory(kcm)` under `KWIN_BUILD_KCMS`.
- **Dependencies:** `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`, `Qt::Quick`; also relies on generated files from `.kcfgc` and DBus XML.
- **Integration role:** Defines the full plugin assembly path from source + generated code to runtime effect/QML availability.
- **Risks/study notes:** Build failures here can be caused by missing generated artifacts (`windowviewconfig`, `windowview1adaptor`) or mismatched QML URI/module names versus runtime `loadFromModule()`.

### `sources/desktop/kwin/src/plugins/windowview/main.cpp`
- **Purpose:** Effect factory entry point for KWin to instantiate `WindowViewEffect`.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY_SUPPORTED(WindowViewEffect, "metadata.json.stripped", return WindowViewEffect::supported();)`
- **Dependencies:** `windowvieweffect.h`, KWin effect factory macro machinery, generated `main.moc`.
- **Integration role:** Wires metadata + runtime support check into KWin plugin loading.
- **Risks/study notes:** If `supported()` conditions fail, plugin won’t activate even if built.

### `sources/desktop/kwin/src/plugins/windowview/metadata.json`
- **Purpose:** KPlugin metadata for discovery, naming, translation, defaults, and config module linkage.
- **Important symbols/config:** `EnabledByDefault: true`, `Name`/`Description` i18n tables, `Category: "Window Management"`, `X-KDE-ConfigModule: "kwin_windowview_config"`, `org.kde.kwin.effect.internal: true`, `License: "GPL"`.
- **Dependencies:** KPlugin/KWin metadata consumers; KCM module id must match built config module.
- **Integration role:** Controls user-facing identity and config entry mapping.
- **Risks/study notes:** Metadata/KCM id drift breaks settings UI linkage; translation updates are high-churn and easy to conflict in merges.

### `sources/desktop/kwin/src/plugins/windowview/org.kde.KWin.Effect.WindowView1.xml`
- **Purpose:** DBus introspection contract for external activation of WindowView.
- **Important symbols/config:** Object path `/org/kde/KWin/Effect/WindowView1`, interface `org.kde.KWin.Effect.WindowView1`, method `activate(handles: as)`.
- **Dependencies:** `qt_add_dbus_adaptor` generates adaptor consumed by `windowvieweffect.cpp`.
- **Integration role:** Provides programmatic entrypoint for task managers/other clients to trigger window selection.
- **Risks/study notes:** Input type is string list; runtime must normalize UUID vs legacy X11 ids (handled in effect code). Interface stability matters for external callers.

### `sources/desktop/kwin/src/plugins/windowview/windowviewconfig.kcfg`
- **Purpose:** Declarative config schema for effect behavior and edge/touch border triggers.
- **Important symbols/config:** Group `Effect-windowview`; `IgnoreMinimized` default `false`; `BorderActivate*` and `TouchBorderActivate*` `IntList` entries.
- **Dependencies:** Parsed by KConfigXT generator (`windowviewconfig.kcfgc`).
- **Integration role:** Source of persisted user configuration consumed during `reconfigure()`.
- **Risks/study notes:** Border values are raw ints cast to `ElectricBorder`; invalid/stale values can cause odd activation behavior if not sanitized upstream.

### `sources/desktop/kwin/src/plugins/windowview/windowviewconfig.kcfgc`
- **Purpose:** KConfigXT codegen instructions for `WindowViewConfig`.
- **Important symbols/config:** `File=windowviewconfig.kcfg`, `ClassName=WindowViewConfig`, `NameSpace=KWin`, `Singleton=true`, `Mutators=true`, `IncludeFiles="effect/globals.h"`.
- **Dependencies:** KConfigXT generator and include path correctness.
- **Integration role:** Produces typed static accessors used in effect logic (`WindowViewConfig::...`).
- **Risks/study notes:** Singleton+mutators centralizes state; changes here ripple into generated API and all config call sites.

### `sources/desktop/kwin/src/plugins/windowview/windowvieweffect.cpp`
- **Purpose:** Core runtime logic for activation/deactivation, mode switching, shortcuts, edge/touch gestures, DBus exposure, and QML scene control.
- **Important symbols/config:**  
  - DBus constants `s_dbusServiceName`, `s_dbusObjectPath`  
  - Modes: current desktop / all / class / class+desktop / explicit window group  
  - Lifecycle: `activate()`, `deactivate(timeout)`, `partialActivate()`, `partialDeactivate()`, `realDeactivate()`  
  - Config reload path: `reconfigure()` reserving electric borders and touch callbacks  
  - UI/runtime bridging: `loadFromModule("org.kde.kwin.windowview","Main")`, QML type registration, `setRunning(...)`
- **Dependencies:** KWin `EffectsHandler`, generated `windowview1adaptor.h` and `windowviewconfig.h`, Qt DBus/Quick/Timers/Actions, `KGlobalAccel`, i18n.
- **Integration role:** Main orchestrator connecting config + input (shortcuts/borders/DBus) to effect state and QML presentation.
- **Risks/study notes:**  
  - Potential logic defect: `borderActivated()` checks `m_touchBorderActivateClassCurrentDesktop` instead of `m_borderActivateClassCurrentDesktop` for non-touch edge activation.  
  - `reconfigure()` clears some border lists but not all touch lists before appending; verify whether registration API deduplicates or old state persists.  
  - DBus service/object registration return values are not checked; failures would be silent.  
  - Gesture threshold uses fixed `maxDelta=500`, noted as arbitrary.

### `sources/desktop/kwin/src/plugins/windowview/windowvieweffect.h`
- **Purpose:** Public class/interface definition for WindowView effect state, properties, modes, and slots/signals.
- **Important symbols/config:** `WindowViewEffect : QuickSceneEffect`; Q_PROPERTY set for animation, minimized policy, mode, gesture/partial activation, search text, selected IDs; enums `PresentWindowsMode` and `Status`.
- **Dependencies:** `effect/quickeffect.h`, Qt meta-object system, `QAction`, `QKeySequence`, `QTimer`, `QUuid` containers.
- **Integration role:** Contract consumed by QML and KWin effect framework; defines callable slots including DBus-exposed `activate(const QStringList&)`.
- **Risks/study notes:** `m_mode` has no explicit initializer in header; correctness depends on constructor flow before read access. Signal `ignoreMinimizedChanged()` exists but no setter path in shown code (likely config-driven, not dynamic).

