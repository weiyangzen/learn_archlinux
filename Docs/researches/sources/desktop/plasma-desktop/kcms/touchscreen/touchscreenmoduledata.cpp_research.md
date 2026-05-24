# Research: sources/desktop/plasma-desktop/kcms/touchscreen/touchscreenmoduledata.cpp

Source group: `group-011926-91ad2bf382c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/touchscreen/CMakeLists.txt`
- **Purpose**: Builds and links the Touchscreen KCM (`kcm_touchscreen`) and wires logging-category export/install.
- **Important symbols/configuration**:
  - `add_definitions(-DTRANSLATION_DOMAIN=\"kcm_touchscreen\")` sets i18n domain.
  - `kcmutils_add_qml_kcm(...)` defines the QML KCM target from `kcmtouchscreen.cpp` and `touchscreenmoduledata.cpp`.
  - `ecm_qt_declare_logging_category(...)` declares `KCM_TOUCHSCREEN` / category `kcm_touchscreen`.
  - `ecm_qt_install_logging_categories(...)` installs category metadata.
- **Dependencies**:
  - KDE: `KF6::CoreAddons`, `KF6::ConfigCore`, `KF6::I18n`, `KF6::KCMUtilsQuick`
  - Qt: `Qt::Gui`, `Qt::DBus`
  - Device stack: `kwindevices`
- **Integration role**: Central build glue between plugin code, QML KCM framework, logging, and runtime device backend.
- **Risks**:
  - Tight coupling to `kwindevices` and Wayland-centric stack; build/runtime breakage if API/ABI changes.
  - Missing/incorrect logging category install path could reduce diagnosability.
- **Study notes**:
  - Confirm where `devicesmodel.h`/`inputdevice.h` are exported from (`kwindevices` target interface).
  - Verify if `Qt::DBus` is still needed by transitive usage or directly.

---

### `sources/desktop/plasma-desktop/kcms/touchscreen/Messages.sh`
- **Purpose**: Extracts translatable strings from `*.cpp` and `*.qml` into `kcm_touchscreen.pot`.
- **Important symbols/configuration**:
  - Uses `$XGETTEXT` and `find` over current tree.
  - Output: `$podir/kcm_touchscreen.pot`.
- **Dependencies**:
  - Build/i18n tooling environment must provide `XGETTEXT` and `podir`.
- **Integration role**: Localization pipeline hook for this module.
- **Risks**:
  - Relies on shell env vars; missing vars cause silent failures or wrong output location.
  - Backtick command substitution is legacy style and harder to maintain/debug.
- **Study notes**:
  - Check consistency with other Plasma KCM extraction scripts (modern `$()` style, exclusion rules).

---

### `sources/desktop/plasma-desktop/kcms/touchscreen/kcm_touchscreen.json`
- **Purpose**: Plugin metadata for System Settings discovery, naming, search keywords, platform gating, and category placement.
- **Important symbols/configuration**:
  - `KPlugin` block: user-visible name/icon/license/form factors, bug URL.
  - Extensive localized `Name[...]` and `X-KDE-Keywords[...]`.
  - `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`.
  - `X-KDE-System-Settings-Parent-Category: "hardware-input-touchscreen"`.
  - `X-KDE-System-Settings-Uses-ModuleData: true`.
  - `X-KDE-Weight: 10`.
- **Dependencies**:
  - KDE plugin metadata loader and System Settings categorization/search machinery.
- **Integration role**: Controls whether/where/how KCM appears and is searchable.
- **Risks**:
  - Metadata drift (keywords/translations) affects discoverability.
  - Wayland-only flag prevents visibility on non-Wayland sessions by design.
- **Study notes**:
  - Correlate `Uses-ModuleData` with `TouchscreenModuleData::setRelevant()` behavior to confirm hide/show semantics.

---

### `sources/desktop/plasma-desktop/kcms/touchscreen/kcmtouchscreen.cpp`
- **Purpose**: Main KCM implementation; registers plugin types, exposes touchscreen device model to QML, and provides output-selection helper model.
- **Important symbols/configuration**:
  - `K_PLUGIN_FACTORY_WITH_JSON(...)` registers `Touchscreen` and `TouchscreenModuleData`.
  - `OutputsModel` (`QStandardItemModel`):
    - Role names: `display` (`Qt::DisplayRole`), `name` (`Qt::UserRole`).
    - Populates first row as localized `"Automatic"`, then per-screen entries with geometry text.
    - Reacts to `QGuiApplication::screenAdded/screenRemoved`.
    - Utility methods: `outputNameAt(int)`, `rowForOutputName(const QString&)`.
  - `Touchscreen`:
    - Inherits `KQuickManagedConfigModule`.
    - Owns `KWinDevices::DevicesModel` with `Kind::Touch`.
    - Registers QML types under URI `org.kde.plasma.touchscreen.kcm`.
    - Forwards lifecycle (`load/save/defaults`) and state checks to devices model.
    - `refreshNeedsSave()` bridges model state to module `setNeedsSave(...)`.
- **Dependencies**:
  - Qt GUI/screen APIs, item model classes.
  - KDE KCM framework and plugin factory.
  - `KWinDevices::DevicesModel` and `KWinDevices::InputDevice`.
- **Integration role**: Runtime bridge between System Settings shell, QML UI, and lower-level touch device configuration backend.
- **Risks**:
  - `outputNameAt(int)` uses `item(row)` without bounds guard; invalid row from QML could crash/null-deref.
  - `rowForOutputName` fallback `0` assumes row 0 exists (`Automatic`), which depends on reset/population invariants.
  - Dynamic screen changes rely on model reset timing; possible transient UI inconsistency.
- **Study notes**:
  - Validate QML-side row index discipline.
  - Inspect how `DevicesModel::isSaveNeeded/isDefaults` are computed to understand dirty/default semantics.

---

### `sources/desktop/plasma-desktop/kcms/touchscreen/kcmtouchscreen.h`
- **Purpose**: Public class interface for Touchscreen KCM module.
- **Important symbols/configuration**:
  - `Q_PROPERTY(KWinDevices::DevicesModel *touchscreensModel READ touchscreensModel CONSTANT)` exposes device model to QML.
  - Overrides: `load`, `save`, `defaults`, `isSaveNeeded`, `isDefaults`.
  - Private helper: `refreshNeedsSave()`.
- **Dependencies**:
  - `KQuickManagedConfigModule`.
  - `devicesmodel.h` (`KWinDevices::DevicesModel`).
- **Integration role**: Contract layer between KCM framework and implementation; defines QML-accessible API surface.
- **Risks**:
  - Includes `KSharedConfig` and `QKeySequence` though not used in shown header, suggesting possible stale includes.
- **Study notes**:
  - Check include hygiene and whether forward declarations could reduce compile coupling.

---

### `sources/desktop/plasma-desktop/kcms/touchscreen/touchscreenmoduledata.cpp`
- **Purpose**: Module-data companion that computes KCM relevance (show/hide) based on presence of touch devices.
- **Important symbols/configuration**:
  - Inherits `KCModuleData`.
  - Owns `KWinDevices::DevicesModel(Kind::Touch, ...)`.
  - Connects `rowsInserted`, `rowsRemoved`, `modelReset` to `updateRelevance()`.
  - `updateRelevance()` sets relevant if `rowCount() > 0`.
- **Dependencies**:
  - `KCModuleData`, `QAbstractItemModel` signals.
  - `KWinDevices::DevicesModel`.
- **Integration role**: Feeds System Settings relevance gating, matching JSON flag `Uses-ModuleData`.
- **Risks**:
  - Relevance is strictly count-based; does not distinguish inaccessible/misconfigured devices.
  - Correctness depends on model initialization/reset behavior timing.
- **Study notes**:
  - Confirm whether device model auto-loads immediately or needs explicit load for accurate startup relevance.

---

### `sources/desktop/plasma-desktop/kcms/touchscreen/touchscreenmoduledata.h`
- **Purpose**: Declares `TouchscreenModuleData` class and relevance update hook.
- **Important symbols/configuration**:
  - `TouchscreenModuleData(QObject *parent = nullptr)`.
  - Private `updateRelevance()` and `KWinDevices::DevicesModel *m_devices`.
- **Dependencies**:
  - `KCModuleData`.
  - Forward declaration of `KWinDevices::DevicesModel`.
- **Integration role**: Lightweight declaration enabling plugin factory registration and module metadata functionality.
- **Risks**:
  - Raw pointer ownership is safe only if QObject parent relationship is preserved (it is set in ctor in `.cpp`).
- **Study notes**:
  - No virtual overrides declared here; behavior is signal-driven from constructor wiring.

