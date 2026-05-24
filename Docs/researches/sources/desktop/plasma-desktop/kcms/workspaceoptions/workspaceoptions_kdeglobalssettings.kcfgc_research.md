# Research: sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions_kdeglobalssettings.kcfgc

Source group: `group-011928-a6d64d8a2c2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/CMakeLists.txt`
- **Purpose:** Build/install the `kcm_workspace` QML KCM plugin and generate config-backed data classes.
- **Important symbols/configuration:** `kcmutils_add_qml_kcm(kcm_workspace ...)`, `kcmutils_generate_module_data(... WorkspaceOptionsData ...)`, three `kconfig_add_kcfg_files(...)`, translation domain `kcm_workspace`.
- **Dependencies:** `KF6::KCMUtilsQuick`, `KF6::I18n`, `KF6::ConfigGui`, `Qt::DBus`.
- **Integration role:** Connects C++ module code with generated KConfig classes from `.kcfg/.kcfgc`; installs `.kcfg` schemas into `${KDE_INSTALL_KCFGDIR}` for runtime/tooling visibility.
- **Risks:** Build fragility if `.kcfgc` class names diverge from C++ usage; module-data generation requires header/class names to stay aligned.
- **Study notes:** This file defines the generation pipeline; read it first when tracing where `WorkspaceOptions*Settings` and `WorkspaceOptionsData` come from.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/Messages.sh`
- **Purpose:** Extract translatable strings for this KCM.
- **Important symbols/configuration:** `$EXTRACTRC` over `*.kcfg` to `rc.cpp`; `$XGETTEXT` over `*.cpp` and `*.qml` to `kcm_workspace.pot`.
- **Dependencies:** KDE translation tooling environment (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Ensures labels/tooltips in config XML and UI/source strings appear in translation catalogs.
- **Risks:** Shell quoting/`find` expression precedence can be brittle; missing tools/env vars breaks extraction silently in some setups.
- **Study notes:** Confirms translation domain/file naming (`kcm_workspace`) matches CMake/plugin identity.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/kcm_workspace.json`
- **Purpose:** Plugin metadata for System Settings registration, discoverability, and localization.
- **Important symbols/configuration:** `KPlugin` block (`Name`, `Description`, `Icon`, `BugReportUrl`), `X-DocPath`, `X-KDE-Keywords`, parent category `workspace`, weight `10`.
- **Dependencies:** KPlugin metadata loader and System Settings categorization/search.
- **Integration role:** Declares UI-facing identity and placement of the KCM in settings navigation and keyword search.
- **Risks:** Metadata drift (name/description/keywords) can hurt discoverability; parent-category/weight mistakes affect ordering/location.
- **Study notes:** Very translation-heavy; functional behavior is not here, but UX integration is.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions.cpp`
- **Purpose:** Main KCM implementation: plugin factory, QML type registration, save/apply behavior, and DBus notifications.
- **Important symbols/configuration:**  
  - `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_workspace.json" ...)`  
  - `qmlRegisterAnonymousType<WorkspaceOptionsPlasmaSettings/...KwinSettings>`  
  - `qmlRegisterUncreatableType<WorkspaceOptionsGlobalsSettings>(... enum access only)`  
  - `save()` computes `isSaveNeeded()` for `primarySelection` and `smoothScroll`, calls base save, sends multiple DBus signals, emits `primarySelectionOptionSaved()`.
  - `requestReboot()` async DBus call to `org.kde.LogoutPrompt.promptReboot`.
- **Dependencies:** KF6 KCM framework, generated settings/data classes, Qt DBus.
- **Integration role:** Bridges config writes to runtime components via DBus (`org.kde.KGlobalSettings`, `org.kde.kconfig.notify`, `org.kde.SmoothScroll`), so changes propagate without full restart when possible.
- **Risks:** Hard-coded DBus paths/interfaces/categories are coupling points; wrong keys in `findItem()` or change maps can silently break propagation; reboot prompt service may be unavailable.
- **Study notes:** Core behavior lives here; focus on `save()` ordering and conditional notifications when debugging “setting changed but not applied”.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions.h`
- **Purpose:** Public interface for `KCMWorkspaceOptions`.
- **Important symbols/configuration:** Inherits `KQuickManagedConfigModule`; exposes `globalsSettings`, `plasmaSettings`, `kwinSettings` as `Q_PROPERTY`; overrides `save()`; slot `requestReboot()`; signal `primarySelectionOptionSaved()`.
- **Dependencies:** KDE KCM base class and forward-declared generated settings/data classes.
- **Integration role:** Defines what QML can access from the module and what signals external UI logic can react to.
- **Risks:** Property API stability matters for QML bindings; signal/slot contract changes can break QML behavior.
- **Study notes:** Minimal but important for mapping C++ objects into QML.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions_kdeglobalssettings.kcfg`
- **Purpose:** Schema for `kdeglobals` entries under group `KDE`.
- **Important symbols/configuration:** `singleClick`, `dndBehavior` enum (`AlwaysAsk`, `MoveIfSameDevice`), `smoothScroll`, `scrollbarLeftClickNavigatesByPage`, `doubleClickInterval` with min/max `100..2000` default `400`.
- **Dependencies:** KConfigXT schema parser/codegen; runtime `kdeglobals`.
- **Integration role:** Supplies typed settings used by generated `WorkspaceOptionsGlobalsSettings`.
- **Risks:** Value bounds/default changes alter UX baseline; enum naming/order affects serialized values and compatibility.
- **Study notes:** This file governs several UX-critical input behaviors and smooth-scroll signaling logic in `save()`.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions_kdeglobalssettings.kcfgc`
- **Purpose:** Codegen config for the globals settings wrapper class.
- **Important symbols/configuration:** `ClassName=WorkspaceOptionsGlobalsSettings`, `GenerateProperties=true`, `Mutators=true`, `DefaultValueGetters=true`, `ParentInConstructor=true`, selective `Notifiers=scrollbarLeftClickNavigatesByPage,doubleClickInterval`.
- **Dependencies:** `kconfig_add_kcfg_files(... GENERATE_MOC)` in CMake.
- **Integration role:** Produces QObject/property API consumed by KCM/QML.
- **Risks:** Selective notifiers mean not all properties emit change signals; QML reactivity may depend on this choice.
- **Study notes:** Compare notifier strategy across other `.kcfgc` files (they use `Notifiers=true`).

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions_kwinsettings.kcfg`
- **Purpose:** Schema for `kwinrc` workspace-related input settings.
- **Important symbols/configuration:** Group `Input`: `tabletMode` (string, default `auto`); group `Wayland`: `primarySelection` (`EnablePrimarySelection`, bool default `true`).
- **Dependencies:** KConfigXT and KWin config file semantics.
- **Integration role:** Provides values that the KCM saves and then broadcasts via `org.kde.kconfig.notify` for `Wayland/EnablePrimarySelection`.
- **Risks:** `tabletMode` as free-form string can allow invalid states unless constrained elsewhere; Wayland-specific key may not apply uniformly on non-Wayland contexts.
- **Study notes:** `primarySelection` is explicitly tracked in `save()` for post-save signal emission.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions_kwinsettings.kcfgc`
- **Purpose:** Codegen config for KWin settings wrapper.
- **Important symbols/configuration:** `ClassName=WorkspaceOptionsKwinSettings`, `GenerateProperties=true`, `Mutators=true`, `DefaultValueGetters=true`, `ParentInConstructor=true`, `Notifiers=true`.
- **Dependencies:** KConfigXT codegen + MOC integration.
- **Integration role:** Exposes KWin-related settings as QML-bindable QObject properties with notifier support.
- **Risks:** Broad notifier generation can trigger more UI updates; class name mismatch with C++/QML registration would break runtime.
- **Study notes:** Symmetric with plasma settings `.kcfgc`, unlike globals’ selective notifier configuration.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions_plasmasettings.kcfg`
- **Purpose:** Schema for `plasmarc` behavior toggles/tooltips/OSD.
- **Important symbols/configuration:**  
  - `PlasmaToolTips/delay` (double, default `0.7`)  
  - `OSD/osdEnabled` (bool, default `true`)  
  - `OSD/osdKbdLayoutChangedEnabled` (bool, default `true`)
- **Dependencies:** KConfigXT and Plasma runtime reading `plasmarc`.
- **Integration role:** Config source for panel/widget tooltip delay and OSD status popup behavior exposed through generated class.
- **Risks:** `delay` semantics rely on consumer interpretation; UI copy suggests behavior coupling that is not validated in schema.
- **Study notes:** Includes labels/tooltips that feed translation extraction via `Messages.sh`.

## `sources/desktop/plasma-desktop/kcms/workspaceoptions/workspaceoptions_plasmasettings.kcfgc`
- **Purpose:** Codegen config for Plasma settings wrapper.
- **Important symbols/configuration:** `ClassName=WorkspaceOptionsPlasmaSettings`, `GenerateProperties=true`, `Mutators=true`, `DefaultValueGetters=true`, `ParentInConstructor=true`, `Notifiers=true`.
- **Dependencies:** KConfigXT codegen pipeline from CMake.
- **Integration role:** Turns `plasmarc` schema entries into QObject properties for KCM/QML bindings.
- **Risks:** Standard codegen risks (name drift with QML registration/type usage).
- **Study notes:** Straightforward counterpart to `.kcfg`; no special notifier filtering.

