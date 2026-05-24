# Research: sources/desktop/kwin/src/plugins/overview/overviewconfig.kcfgc

Source group: `group-011366-c82db391591e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/overview/CMakeLists.txt`

- **Purpose**: Build wiring for the KWin built-in `overview` effect, its generated config class, and embedded QML module.
- **Important symbols/config**
  - `if (KWIN_BUILD_KCMS) add_subdirectory(kcm)`: optional settings module build.
  - `overview_SOURCES`: `main.cpp`, `overvieweffect.cpp`.
  - `kconfig_add_kcfg_files(... overviewconfig.kcfgc)`: generates `OverviewConfig` from KConfig schema.
  - `kwin_add_builtin_effect(overview ...)`: registers as built-in effect target.
  - `qt6_add_qml_module(... URI org.kde.kwin.overview ...)`: compiles QML files into module used at runtime.
  - `target_link_libraries`: ties to `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`, `Qt::Quick`.
- **Dependencies**: KWin CMake macros, KDE Frameworks 6 (Config/GlobalAccel/I18n), Qt Quick/QML.
- **Integration role**: Connects C++ effect logic + generated config + QML scene into one loadable built-in KWin effect.
- **Risks**: URI/name mismatch with runtime `loadFromModule()` would break UI load; optional KCM gate can hide config UI while effect still builds.
- **Study notes**: Track CMake macro definitions (`kwin_add_builtin_effect`, kcfg generation) to understand plugin packaging expectations.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/main.cpp`

- **Purpose**: Minimal plugin factory entrypoint.
- **Important symbols/config**
  - `KWIN_EFFECT_FACTORY_SUPPORTED(OverviewEffect, "metadata.json.stripped", return OverviewEffect::supported();)`.
- **Dependencies**: `overvieweffect.h`, KWin effect factory macro infrastructure, generated stripped metadata.
- **Integration role**: Registers `OverviewEffect` with KWin and gates availability through `supported()`.
- **Risks**: If `supported()` logic (in base/other code) diverges from actual runtime requirements, effect may be incorrectly enabled/disabled.
- **Study notes**: Confirm where `supported()` is implemented/resolved (likely inherited/static utility) when auditing platform capability checks.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/metadata.json`

- **Purpose**: KPlugin metadata and localization for the Overview effect.
- **Important symbols/config**
  - `KPlugin.Category = "Window Management"`.
  - `Description` and `Name` localized into many languages.
  - `EnabledByDefault: true`.
  - `License: GPL`.
  - `X-KDE-ConfigModule: "kwin_overview_config"` links to config UI module.
- **Dependencies**: KDE plugin metadata loader; config module ID must match built KCM target/module.
- **Integration role**: Drives discoverability, default enablement, translated UX text, and settings-module lookup.
- **Risks**: Metadata/KCM ID drift breaks settings entry; `EnabledByDefault` means regressions affect broad user base.
- **Study notes**: Compare with other KWin effect metadata for required keys and consistency constraints.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/overviewconfig.kcfg`

- **Purpose**: Declarative config schema for Overview effect settings.
- **Important symbols/config**
  - Group: `Effect-overview`.
  - Booleans: `IgnoreMinimized` (default `false`), `FilterWindows` (`true`), `OrganizedGrid` (`true`).
  - Border activation lists:
    - `BorderActivate` default `ElectricTopLeft`.
    - `GridBorderActivate`, `TouchBorderActivate`, `GridTouchBorderActivate` default empty.
  - `<kcfgfile arg="true"/>`: config file path supplied at runtime.
- **Dependencies**: KConfigXT schema tooling; `Electric*` enum values rely on included globals in kcfgc.
- **Integration role**: Source of truth for generated `OverviewConfig` APIs consumed by effect runtime and KCM.
- **Risks**: Enum/int list mismatches can silently produce invalid border bindings; default hot-corner behavior may surprise users if undocumented.
- **Study notes**: Validate how `IntList` entries map to `ElectricBorder` in generated code and runtime parsing behavior.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/overviewconfig.kcfgc`

- **Purpose**: Codegen instructions for turning `overviewconfig.kcfg` into C++ accessors.
- **Important symbols/config**
  - `File=overviewconfig.kcfg`
  - `ClassName=OverviewConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
  - `Mutators=true`
  - `IncludeFiles="effect/globals.h"` (needed for border enum-related types/constants).
- **Dependencies**: KConfigXT generator in build system.
- **Integration role**: Produces singleton config API used in `overvieweffect.cpp` (`OverviewConfig::self()/instance()`).
- **Risks**: Singleton config simplifies access but can hide lifecycle/order issues in tests or dynamic reload contexts.
- **Study notes**: Inspect generated header/source to confirm signal behavior and type conversion for `IntList`.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/overvieweffect.cpp`

- **Purpose**: Core runtime logic for Overview/Grid effect state machine, gesture/border triggers, shortcuts, config reload, and QML scene loading.
- **Important symbols/config**
  - Three `EffectTogglableState`s:
    - `m_overviewState` (inactive ↔ overview),
    - `m_transitionState` (overview ↔ grid transition),
    - `m_gridState` (inactive ↔ grid).
  - Gesture bindings:
    - Up swipe (touchpad 4 fingers / touchscreen 3) for overview + transition.
    - Down swipe for grid.
  - Global actions via `KGlobalAccel`:
    - `"Overview"` default `Meta+W`,
    - `"Grid View"` default `Meta+G`,
    - cycle/reverse cycle actions default unbound.
  - Config application in `reconfigure()`:
    - animation duration (`animationTime(300ms)`),
    - `filterWindows`,
    - electric border reserve/unreserve from config lists,
    - touch border lists.
  - QML delegate load:
    - `QQmlComponent` from module `org.kde.kwin.overview`, component `Main`, async load.
  - Desktop transition tracking:
    - listens to `desktopChanging`, `desktopChanged`, `desktopChangingCancelled`, `screenRemoved`;
    - stores per-output offsets in `m_screenDesktopOffsets`.
  - Shutdown behavior:
    - delayed `setRunning(false)` via `m_shutdownTimer` after animation unless reactivated.
- **Dependencies**: KWin effects API (`EffectsHandler`, `QuickSceneEffect`, togglable state/border/gesture classes), KGlobalAccel, KLocalizedString, Qt Quick/QML/Timer/Actions.
- **Integration role**: Bridge between compositor events/input, persistent config, and QML presentation state exposed as properties/signals.
- **Risks**
  - Complex coupled state transitions (`overview`/`transition`/`grid`) can regress with small logic changes.
  - Border reservation correctness depends on reconfigure ordering and config validity.
  - Async QML load errors only warn; effect may remain logically active with missing UI.
  - Screen lock handling only guards activation/deactivate path; race behavior during lock transitions merits testing.
- **Study notes**
  - Draw a transition table from connected lambdas before modifying behavior.
  - Verify gesture conflict/precedence with other effects using same swipe patterns.
  - Test hotplug + virtual desktop animation path for stale `LogicalOutput*` keys.

---

### FILE: `sources/desktop/kwin/src/plugins/overview/overvieweffect.h`

- **Purpose**: Public class contract for the Overview effect, especially QML-facing properties/signals and effect overrides.
- **Important symbols/config**
  - Class: `OverviewEffect : public QuickSceneEffect`.
  - QML-facing `Q_PROPERTY` set includes:
    - config-ish state (`animationDuration`, `ignoreMinimized`, `filterWindows`, `organizedGrid`),
    - gesture progress/factors for overview/transition/grid,
    - mutable `searchText`.
  - `Q_INVOKABLE QPointF desktopOffsetForScreen(LogicalOutput *screen) const`.
  - Effect integration overrides:
    - `requestedEffectChainPosition()`,
    - `borderActivated(ElectricBorder)`,
    - `reconfigure(ReconfigureFlags)`.
  - Slots: `activate()`, `deactivate()`.
  - Core members: 3 togglable states, 2 touch-border helpers, shutdown timer, border config caches, per-screen desktop offsets.
- **Dependencies**: `effect/effecttogglablestate.h`, `effect/quickeffect.h`, Qt meta-object system.
- **Integration role**: Defines data/behavior surface consumed by QML delegate and KWin effect framework.
- **Risks**
  - Signal/property consistency is critical for QML bindings; missing emits can cause stale UI.
  - Raw pointer keys in `QHash<LogicalOutput*, QPointF>` require robust cleanup on output removal (handled in cpp but fragile if signals change).
- **Study notes**
  - `QPointF desktopOffset() const;` is declared but not shown implemented in this snippet; verify whether removed/implemented elsewhere to avoid API drift.

