# Research: sources/desktop/kwin/src/kcms/xwayland/kwinxwaylandsettings.kcfgc

Source group: `group-011281-dab40b65a96c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/kcms/xwayland/CMakeLists.txt`
- **Purpose:** Builds the `kcm_kwinxwayland` KDE Control Module (QML KCM) and wires generated config/data sources.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_kwinxwayland"`, `kcmutils_generate_module_data(...)` for `KWinXwaylandData`, `kconfig_add_kcfg_files(...)` for `KWinXwaylandSettings`, `kcmutils_add_qml_kcm(...)` to produce the plugin target.
- **Dependencies:** `KF6::I18n`, `KF6::KCMUtils`, `KF6::KCMUtilsQuick`, `Qt::DBus`, `Wayland::Client`.
- **Integration role:** Connects handwritten module code (`kcmkwinxwayland.cpp`) with generated settings/data classes and links runtime libraries needed by System Settings + DBus/Wayland interactions.
- **Risks:** Build/runtime breakage if generated headers/classes (`kwinxwaylanddata.h`, `kwinxwaylandsettings.h`) drift from source metadata/kcfg files; plugin JSON name must stay aligned with factory macro usage.
- **Study notes:** This file defines the module composition contract; generated artifacts are central to understanding the rest of the directory.

### `sources/desktop/kwin/src/kcms/xwayland/Messages.sh`
- **Purpose:** Extracts translatable strings from `.cpp`, `.h`, and `.qml` into `kcm_kwinxwayland.pot`.
- **Important symbols/config:** Uses `$XGETTEXT` and `find . -name \*.cpp -o -name \*.h -o -name \*.qml`.
- **Dependencies:** KDE translation tooling/environment (`$XGETTEXT`, `$podir`).
- **Integration role:** Feeds localization pipeline for this KCM.
- **Risks:** Script relies on shell env vars; missing/incorrect env silently disrupts catalog generation.
- **Study notes:** Confirms translatable UI text may live in both C++ and QML layers.

### `sources/desktop/kwin/src/kcms/xwayland/kcm_kwinxwayland.json`
- **Purpose:** KPlugin metadata for discoverability, UI naming/description, categorization, and search keywords in System Settings.
- **Important symbols/config:** `KPlugin` block (`Name`, `Description`, `Icon`, `BugReportUrl`), `X-KDE-Keywords*`, `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`, parent category `applications-permissions`, weight `20`.
- **Dependencies:** KDE plugin metadata loader; translations embedded directly in JSON locale keys.
- **Integration role:** Governs how/where this KCM appears and under which platform conditions (Wayland only).
- **Risks:** Metadata mismatch with code target/factory JSON filename would prevent loading; very large localized keyword surface can create maintenance drift.
- **Study notes:** Functional scope is clearly “legacy X11 app key availability/global forwarding,” matching settings schema naming (`xwaylandEavesdrops*`).

### `sources/desktop/kwin/src/kcms/xwayland/kcmkwinxwayland.cpp`
- **Purpose:** Implements the KCM class and plugin factory, registers settings for QML, and exposes logout prompt action via DBus.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON(...)`, `KcmXwayland`, `KWinXwaylandData`, `KWinXwaylandSettings`, `registerSettings(...)`, `qmlRegisterAnonymousType<...>()`, `logout()` sending async DBus method call to `org.kde.LogoutPrompt`.
- **Dependencies:** KDE plugin/config module APIs, generated `kwinxwaylanddata.h`, Qt DBus.
- **Integration role:** Runtime entrypoint tying metadata + generated settings + QML-facing module API.
- **Risks:** `logout()` is fire-and-forget (`asyncCall`) with no error handling; DBus service/path/interface contract is hardcoded; behavior depends on session bus service availability.
- **Study notes:** Factory registers both module and data class, indicating generated data class is expected as plugin-provided component.

### `sources/desktop/kwin/src/kcms/xwayland/kcmkwinxwayland.h`
- **Purpose:** Declares the KCM interface exposed to QML/System Settings.
- **Important symbols/config:** Inherits `KQuickManagedConfigModule`; `Q_PROPERTY(KWinXwaylandSettings *settings ...)`; `Q_INVOKABLE void logout() const`; signal `showLogoutMessage()`.
- **Dependencies:** `kwinxwaylandsettings.h` generated class, KDE quick config module base.
- **Integration role:** Defines public surface for UI binding (`settings`) and user-triggered session action (`logout`).
- **Risks:** Declared `refresh()` is private but not shown implemented in provided source; potential dead/unfinished API surface. `showLogoutMessage()` signal presence suggests UI flow hooks that may be unused.
- **Study notes:** The module is intentionally thin; most behavior likely lives in generated settings + QML logic.

### `sources/desktop/kwin/src/kcms/xwayland/kwinxwaylandsettings.kcfg`
- **Purpose:** Canonical schema for KWin Xwayland-related settings in `kwinrc`.
- **Important symbols/config:** Group `Xwayland`; enum entry `xwaylandEavesdrops` with choices `None/Modifiers/Combinations/All` default `Combinations`; bool `xwaylandEavesdropsMouse` default `false`; bool `XwaylandEisNoPrompt` default `false`; string list `XwaylandEisNoPromptApps`.
- **Dependencies:** KDE KConfigXT generator and `kwinrc` persistence.
- **Integration role:** Defines persisted policy knobs consumed through generated `KWinXwaylandSettings`.
- **Risks:** Mixed capitalization between entry names (`xwayland...` vs `Xwayland...`) can be confusing for consumers/migrations; enum default choice encodes security/compatibility tradeoff.
- **Study notes:** This is the most direct source of actual configurable behavior in this work item.

### `sources/desktop/kwin/src/kcms/xwayland/kwinxwaylandsettings.kcfgc`
- **Purpose:** KConfigXT codegen directives for `kwinxwaylandsettings.kcfg`.
- **Important symbols/config:** `ClassName=KWinXwaylandSettings`, `GenerateProperties=true`, `Notifiers=true`, `Mutators=true`, `ItemAccessors=true`, `GlobalEnums=true`, `ParentInConstructor=true`.
- **Dependencies:** KDE `kconfig_add_kcfg_files` codegen pipeline.
- **Integration role:** Shapes generated API used by C++/QML (properties, signals, enums, setters/getters).
- **Risks:** Changing generator flags can silently alter ABI/API shape used by UI bindings.
- **Study notes:** Explains why the module can expose settings directly as QML properties with notifier support.

