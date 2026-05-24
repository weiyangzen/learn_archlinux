# Research: sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenedgeeffectsettings.kcfgc

Source group: `group-011272-1f2b91e764b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/CMakeLists.txt`
- **Purpose:** Builds two KCModules from shared screen-edge UI logic: `kcm_kwinscreenedges` (mouse/corners) and `kcm_kwintouchscreen` (touch swipes).
- **Important symbols/config:** `kcmutils_generate_module_data` generates typed settings/module-data wrappers; `qt_add_dbus_interface` generates DBus stubs for Effects and InputDeviceManager; translation domain is `kcmkwinscreenedges`.
- **Dependencies/integration:** Links Qt DBus plus KF6 ConfigCore/KCMUtils/I18n/Package/Svg; installs plugins into `plasma/kcms/systemsettings_qwidgets`.
- **Risks/study notes:** Shared source list (`kcm_screenedges_SRCS`) means UI/base changes affect both modules; DBus XML path correctness is build-critical.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/Messages.sh`
- **Purpose:** Extracts translatable strings for this KCM.
- **Important symbols/config:** Uses `$EXTRACTRC` for `.ui`, `$XGETTEXT` for `.cpp`, outputs `kcmkwinscreenedges.pot`.
- **Dependencies/integration:** Standard KDE i18n extraction flow.
- **Risks/study notes:** Any user-visible string moved to non-`.cpp`/`.ui` assets may be missed unless extraction script is updated.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kcm_kwinscreenedges.json`
- **Purpose:** Plugin metadata for the Screen Edges KCM.
- **Important symbols/config:** `KPlugin` name/description/icon, `X-DocPath`, extensive localized `X-KDE-Keywords`, Wayland-only visibility, category `display`.
- **Dependencies/integration:** Consumed by System Settings/KPlugin loader for discovery and search.
- **Risks/study notes:** Metadata drift (keywords/docs/category) can hurt discoverability without breaking build/runtime.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kcm_kwintouchscreen.json`
- **Purpose:** Plugin metadata for Touchscreen Gestures KCM.
- **Important symbols/config:** Wayland-only, parent category `hardware-input-touchscreen`, `X-KDE-System-Settings-Uses-ModuleData: true`.
- **Dependencies/integration:** Works with module-data relevance gating (`KWinTouchScreenModuleData`) to hide when no touch devices.
- **Risks/study notes:** Correct category/keywords are important for settings search UX; mismatch with module behavior can confuse users.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedge.cpp`
- **Purpose:** Abstract widget logic for edge-selection state, defaults/reference tracking, and monitor synchronization.
- **Important symbols/config:** `monitorChangeEdge`, `monitorCheckEffectHasEdge`, `reload`, `setDefaults`, border mapping helpers, `saveNeededChanged/defaultChanged`.
- **Dependencies/integration:** Depends on `Monitor` edge indices and `ElectricBorder` enums from `effect/globals.h`.
- **Risks/study notes:** Strong coupling to 8-edge ordering; base `isSaveNeeded()`/`isDefault()` are placeholders and must be overridden for extra form fields.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedge.h`
- **Purpose:** Defines abstract `KWinScreenEdge` API used by mouse and touch forms.
- **Important symbols/config:** Pure virtual `monitor()`, overridable `isSaveNeeded()/isDefault()`, reference/default hash maps keyed by `ElectricBorder`.
- **Dependencies/integration:** Contract layer between concrete forms and `Monitor`.
- **Risks/study notes:** Border/int conversions are internal-static; any enum expansion in `ElectricBorder` requires revisiting mappings.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgeconfigform.cpp`
- **Purpose:** Concrete screen-edge configuration form behavior for mouse/corner settings.
- **Important symbols/config:** Handles corner ratio defaults/reference, fullscreen behavior toggle, cooldown sanitization (`cooldown >= delay + 50`), conflict visualization via `groupChanged`.
- **Dependencies/integration:** Uses generated UI (`ui_main.h`) and inherited monitor/state logic.
- **Risks/study notes:** `setDefaults()` hardcodes fullscreen default `false`; if kcfg default changes, this can drift unless aligned.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgeconfigform.h`
- **Purpose:** Declares screen-edge form-specific state and overrides.
- **Important symbols/config:** `m_referenceCornerRatio`, `m_defaultCornerRatio`, `m_remainActiveOnFullscreen`, default indicator toggling.
- **Dependencies/integration:** Extends `KWinScreenEdge` and binds to `KWinScreenEdgesConfigUI`.
- **Risks/study notes:** Save/default correctness depends on keeping member state synchronized with actual settings load/save flow.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgeeffectsettings.kcfg`
- **Purpose:** Defines per-effect edge activation config schema in `kwinrc`.
- **Important symbols/config:** Parameterized group `Effect-$(EffectName)`, key `BorderActivate` as `IntList`, default `ElectricNone`.
- **Dependencies/integration:** Backing store for dynamically discovered effect bindings.
- **Risks/study notes:** Relies on effect IDs matching group parameter values exactly.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgeeffectsettings.kcfgc`
- **Purpose:** Codegen config for `KWinScreenEdgeEffectSettings`.
- **Important symbols/config:** Namespace `KWin`, includes `effect/globals.h`, mutators/default getters enabled.
- **Dependencies/integration:** Used by `kconfig_add_kcfg_files` in CMake.
- **Risks/study notes:** Class/namespace renames require regenerating and updating includes/usages.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgescriptsettings.kcfg`
- **Purpose:** Schema for per-script border activation.
- **Important symbols/config:** Parameterized `Script-$(ScriptName)` group, `BorderActivate` `IntList`.
- **Dependencies/integration:** Mirrors effect schema for scripts.
- **Risks/study notes:** Same plugin-ID/group-name coupling risk as effects.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgescriptsettings.kcfgc`
- **Purpose:** Codegen config for `KWinScreenEdgeScriptSettings`.
- **Important symbols/config:** Same generator flags as effect settings.
- **Dependencies/integration:** Enables typed accessors used in `main.cpp`.
- **Risks/study notes:** Mostly mechanical; failures surface as missing generated symbols.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgesettings.kcfg`
- **Purpose:** Core schema for screen-edge behavior, static actions, built-in effect hooks, and barriers.
- **Important symbols/config:** `Windows` group (delay/cooldown/maximize/tiling/corner ratio), `ElectricBorders` per-edge action strings, groups for `windowview`, `overview`, `TabBox`, `ScreenEdges`, `EdgeBarrier`.
- **Dependencies/integration:** Main KCM reads/writes these keys; defaults drive reset state.
- **Risks/study notes:** Mixed key styles (`key` vs `name+key`) and many groups increase regression risk when refactoring setting names.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwinscreenedgesettings.kcfgc`
- **Purpose:** Codegen config for `KWinScreenEdgeSettings`.
- **Important symbols/config:** `DefaultValueGetters=true` is heavily used for defaults UI logic.
- **Dependencies/integration:** Central typed settings object in `main.cpp`.
- **Risks/study notes:** If kcfg keys change, all generated accessors/default getter names shift.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenedgeconfigform.cpp`
- **Purpose:** Minimal concrete form for touch gestures, delegating shared edge logic to base class.
- **Important symbols/config:** Only `monitor()` override.
- **Dependencies/integration:** Uses `ui_touch.h` and inherited `KWinScreenEdge` change/default machinery.
- **Risks/study notes:** Touch-specific save/default extra fields currently absent; future additions must override `isSaveNeeded()`/`isDefault()` as needed.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenedgeconfigform.h`
- **Purpose:** Declaration for touch form wrapper.
- **Important symbols/config:** Owns `Ui::KWinTouchScreenConfigUi`.
- **Dependencies/integration:** Bridge from touch KCM to shared monitor widget.
- **Risks/study notes:** Very thin abstraction; behavior differences are mostly in `touch.cpp`.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenedgeeffectsettings.kcfg`
- **Purpose:** Per-effect touch gesture binding schema.
- **Important symbols/config:** `TouchBorderActivate` `IntList` under `Effect-$(EffectName)`.
- **Dependencies/integration:** Parallel to mouse `BorderActivate` but touch-prefixed.
- **Risks/study notes:** Requires effect support and KCM logic to stay in sync on key naming.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenedgeeffectsettings.kcfgc`
- **Purpose:** Codegen config for touch per-effect settings class.
- **Important symbols/config:** `ClassName=KWinTouchScreenEdgeEffectSettings`.
- **Dependencies/integration:** Used in `touch.cpp` dynamic effect loop.
- **Risks/study notes:** Mechanical config; breakage appears as compile-time missing methods.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenmoduledata.cpp`
- **Purpose:** Runtime relevance gating for touchscreen KCM based on device availability.
- **Important symbols/config:** DBus interface `OrgKdeKWinInputDeviceManagerInterface`, `ListTouch()`, `setRelevant(!empty)`, reacts to `deviceAdded/Removed`.
- **Dependencies/integration:** Depends on KWin DBus service `org.kde.KWin` path `/org/kde/KWin/InputDevice`.
- **Risks/study notes:** No explicit DBus error handling shown; transient bus/service issues may misreport relevance.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenmoduledata.h`
- **Purpose:** Declares `KCModuleData` subclass for touch relevance.
- **Important symbols/config:** `m_deviceManager`, `m_touchDevices`, slots for device changes.
- **Dependencies/integration:** Referenced by plugin factory registration in `touch.cpp`.
- **Risks/study notes:** Lifetime is parent-managed; raw pointer is safe here but still requires successful construction path.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenscriptsettings.kcfg`
- **Purpose:** Schema for per-script touch edge activation.
- **Important symbols/config:** `TouchBorderActivate` in `Script-$(ScriptName)`.
- **Dependencies/integration:** Dynamic script bindings in touch KCM.
- **Risks/study notes:** Same name-coupling risks as other parameterized kcfg schemas.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreenscriptsettings.kcfgc`
- **Purpose:** Codegen config for `KWinTouchScreenScriptSettings`.
- **Important symbols/config:** Namespace/class metadata for generated code.
- **Dependencies/integration:** Used by `touch.cpp` loops.
- **Risks/study notes:** Straightforward generator input; fragile only to schema renames.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreensettings.kcfg`
- **Purpose:** Core touch-edge schema in `kwinrc`.
- **Important symbols/config:** `TouchEdges` (Top/Right/Bottom/Left string actions), touch-prefixed activation lists for `windowview`, `overview`, and `TabBox`.
- **Dependencies/integration:** Loaded/saved by touch KCM and corresponding generated settings class.
- **Risks/study notes:** Touch model intentionally lacks corner keys; UI/code must keep those hidden to avoid invalid mappings.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/kwintouchscreensettings.kcfgc`
- **Purpose:** Codegen config for `KWinTouchScreenSettings`.
- **Important symbols/config:** Enables mutators + default getters.
- **Dependencies/integration:** Primary typed settings for touch module.
- **Risks/study notes:** Accessor naming is generated from schema; downstream code is tightly coupled to exact key names.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/main.cpp`
- **Purpose:** Implements mouse/corner Screen Edges KCModule lifecycle, UI setup, settings IO, and KWin/effect reconfiguration.
- **Important symbols/config:** Plugin factory registers `KWinScreenEdgesConfig` + `KWinScreenEdgeData`; dynamic discovery of built-in/scripted effects; monitor item index model (`EffectActions` offset after built-ins); DBus `reloadConfig` and `reconfigureEffect`.
- **Dependencies/integration:** Integrates generated settings classes, KPackage metadata, KConfig plugin enable flags, and DBus interface `kwin_effects_interface`.
- **Risks/study notes:** Heavy index-based mapping between menu entries and persisted actions is brittle; duplicated mapping logic with `touch.cpp` invites divergence.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/main.h`
- **Purpose:** Declares `KWinScreenEdgesConfig` for mouse module.
- **Important symbols/config:** Holds effects/scripts lists and settings hashes; `EffectActions` enum defines stable UI index contract.
- **Dependencies/integration:** Central orchestration type for `main.cpp`.
- **Risks/study notes:** Any reorder of action insertion must track enum/index assumptions across load/save/default paths.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/main.ui`
- **Purpose:** Qt Designer UI for mouse screen-edge settings.
- **Important symbols/config:** Custom `KWin::Monitor` widget; controls for maximize/tiling/fullscreen behavior/corner ratio/switch-edge/delays/barriers; signal-slot connections enabling ratio controls when tiling is enabled.
- **Dependencies/integration:** `kcfg_` naming binds widgets to generated settings via `addConfig`.
- **Risks/study notes:** UX/business logic split between UI auto-connections and C++ slots can hide constraints; keep both aligned when changing behavior.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/monitor.cpp`
- **Purpose:** Interactive visual edge/corner selector widget using `QGraphicsScene` and per-edge popup menus.
- **Important symbols/config:** `m_items[8]` corner/edge rectangles, `m_popups`/`m_actionGroups`, `selectEdgeItem`, `popup`, `changed` signal, hover/active painting with `KSvg::FrameSvg`.
- **Dependencies/integration:** Used by both mouse and touch forms; relies on consistent edge index ordering.
- **Risks/study notes:** Uses fixed size `20x20` markers and direct index access without bounds checks; invalid indices from callers would be unsafe.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/monitor.h`
- **Purpose:** Declaration of `Monitor` and nested `Corner` graphics item.
- **Important symbols/config:** `Edges` enum order, APIs to hide/enable/select edge items, `edgeSelectionChanged`.
- **Dependencies/integration:** Inherits `ScreenPreviewWidget`; acts as low-level UI primitive for KCM forms.
- **Risks/study notes:** Enum order is part of implicit ABI within module code; changes require coordinated mapping updates.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/screenpreviewwidget.cpp`
- **Purpose:** Reusable monitor-frame preview widget with theme SVG rendering and aspect-ratio-aware content area.
- **Important symbols/config:** Private state tracks ratio/min width/monitorRect/previewRect; paints monitor stand/frame/glass layers; computes content bounds from `KSvg::FrameSvg` margins.
- **Dependencies/integration:** Base class for `Monitor`; uses Plasma theme assets (`plasma/desktoptheme`, `widgets/monitor`).
- **Risks/study notes:** Geometry calculation depends on theme element/margin availability; unusual themes could produce odd sizing.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/screenpreviewwidget.h`
- **Purpose:** API surface for preview widget used by `Monitor`.
- **Important symbols/config:** `setRatio`, `setMinimumContentWidth`, `previewRect`, `svgImageSet`.
- **Dependencies/integration:** Encapsulates rendering logic via PIMPL.
- **Risks/study notes:** `updateRect` private declaration in header is not used in visible implementation path; worth checking for dead API/history.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/touch.cpp`
- **Purpose:** Implements touchscreen-gesture KCModule analogous to `main.cpp`, with edge-only model and touch-prefixed settings.
- **Important symbols/config:** Registers `KWinScreenEdgesConfig` + `KWinTouchScreenModuleData`; hides corner edges; dynamic effect/script discovery; DBus reload + effect reconfigure.
- **Dependencies/integration:** Uses `KWinTouchScreenData`, touch settings/effect/script classes, and plugin enable flags in `kwinrc`.
- **Risks/study notes:** Discovery path uses `listPackages("KWin/Script", "...builtin-effects/...")` for effects, which is unusual and should be validated against actual package metadata type usage.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/touch.h`
- **Purpose:** Declares touch KCModule class and internal state containers.
- **Important symbols/config:** Same `EffectActions` index strategy as mouse module.
- **Dependencies/integration:** Paired with `touch.cpp` orchestration.
- **Risks/study notes:** Same index-coupling fragility; parallel maintenance with `main.h` is error-prone.

### FILE: `sources/desktop/kwin/src/kcms/screenedges/touch.ui`
- **Purpose:** Minimal UI for touch gestures with instructional text and monitor widget.
- **Important symbols/config:** Contains only label + `KWin::Monitor`.
- **Dependencies/integration:** Logic and settings behavior live almost entirely in C++ (`touch.cpp` + base classes).
- **Risks/study notes:** Sparse UI means fewer kcfg-bound controls; feature expansion likely requires corresponding `.ui` and save/default overrides.

