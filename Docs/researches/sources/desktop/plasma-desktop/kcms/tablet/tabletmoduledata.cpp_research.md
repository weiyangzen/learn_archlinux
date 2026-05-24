# Research: sources/desktop/plasma-desktop/kcms/tablet/tabletmoduledata.cpp

Source group: `group-011915-44f50782837b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/tablet/CMakeLists.txt`
- **Purpose:** Build and package the tablet KCM (`kcm_tablet`) as a QML-based System Settings module.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_tablet"`, `kcmutils_add_qml_kcm(... INSTALL_NAMESPACE "plasma/kcms/systemsettings")`, generated Wayland client bindings from `tablet-v2.xml`, logging category export `KCM_TABLET`.
- **Dependencies:** Qt Quick/DBus/WaylandClient, KF6 KCM/Config/I18n modules, `kwindevices`, `libcanberra`, `libwacom`.
- **Integration role:** Defines the module’s compilation unit list and runtime protocol/client deps used by calibration + tablet event capture.
- **Risks:** Hard dependency on Wayland tablet protocol generation and external libs; packaging/build failures if `WaylandProtocols_DATADIR`, `libwacom`, or canberra are missing.

### `sources/desktop/plasma-desktop/kcms/tablet/Messages.sh`
- **Purpose:** Extract translatable strings for UI/resources and produce `kcm_tablet.pot`.
- **Important symbols/config:** `$EXTRACTRC` for `.ui`, `$XGETTEXT` across `.cpp`/`.qml`.
- **Dependencies:** KDE i18n extraction tooling and shell utilities (`find`).
- **Integration role:** Translation pipeline hook for this KCM.
- **Risks:** Uses backticks/word-splitting patterns; unusual filenames could break extraction.

### `sources/desktop/plasma-desktop/kcms/tablet/calibrationtool.cpp`
- **Purpose:** Implements touchscreen/tablet calibration workflow and matrix computation.
- **Important symbols/config:** state machine (`Calibrating` → `Confirming` → `Testing`), `actionResetSeconds=15`, `calibrationCreated(QMatrix4x4)`, `resetFromSaved`, custom `invert(QMatrix3x3)`, sound events via canberra.
- **Dependencies:** Qt math/types/timer/signals, `KSharedConfig`/`KConfigGroup` (`kdeglobals` sound theme), `KWinDevices::InputDevice`, `libcanberra`.
- **Integration role:** Core calibration logic used from QML/`kcmtablet`, applies matrices to KWin input devices.
- **Risks:** No determinant-zero guard in matrix inverse (possible NaN/inf on degenerate samples); canberra play call does not guard null context before use; lifecycle does not show context destruction (possible resource leak).

### `sources/desktop/plasma-desktop/kcms/tablet/calibrationtool.h`
- **Purpose:** Public QObject API for calibration tool exposed to QML.
- **Important symbols/config:** Q_PROPERTYs for `state/currentTarget/width/height/resetSecondsLeft`; slots for `calibrate`, `setCalibrationMatrix`, `restoreDefaults`, `reset`; signals driving UI flow.
- **Dependencies:** `QObject`, `QTimer`, `QMatrix4x4`, `KWinDevices::InputDevice` wrapper include.
- **Integration role:** Contract between QML calibration UI and backend calibration engine.
- **Risks:** Heavy reliance on runtime `Q_ASSERT` preconditions; invalid call ordering in release builds may still mutate wrong variant/state paths.

### `sources/desktop/plasma-desktop/kcms/tablet/inputsequence.cpp`
- **Purpose:** Parse/serialize/format tablet button mappings between UI objects and `kcminputrc` string-list format.
- **Important symbols/config:** Mapping types (`Disabled`, `Key`, `AxisKey`, `MouseButton`, `TabletToolButton`, `Scroll`, `ApplicationDefined`); Linux evdev constants (`BTN_LEFT`, `BTN_STYLUS*`); `toConfigFormat()` and localized `toString()`.
- **Dependencies:** Qt (`QKeySequence`, `QStringList`), `KLocalizedString`, logging category.
- **Integration role:** Shared value object used by `Tablet` assignment/getter methods and QML editors.
- **Risks:** Multiple `Q_UNREACHABLE` branches assume sanitized data; malformed config can still trigger undefined behavior paths if state/type drift occurs.

### `sources/desktop/plasma-desktop/kcms/tablet/inputsequence.h`
- **Purpose:** Declares Q_GADGET value type representing configurable input actions.
- **Important symbols/config:** enum `Type`, Q_INVOKABLE accessors/mutators, internal `std::variant` payload (`KeyData`, `RelativeKeyData`, `MouseData`, `PenData`, `NoData`).
- **Dependencies:** Qt Core/QML metatype exposure.
- **Integration role:** Type bridge for QML + config persistence.
- **Risks:** Accessors assert on type mismatch; callers must strictly keep `type` and payload usage aligned.

### `sources/desktop/plasma-desktop/kcms/tablet/kcm_tablet.json`
- **Purpose:** KPlugin metadata for System Settings registration/discovery/localization.
- **Important symbols/config:** plugin name/description/icon, bug URL, keywords, parent category (`input-devices`), `X-KDE-System-Settings-Uses-ModuleData=true`, `OnlyShowOnQtPlatforms=["wayland"]`.
- **Dependencies:** KDE plugin metadata loader and System Settings indexing.
- **Integration role:** Controls module visibility/searchability and platform gating.
- **Risks:** Metadata inconsistencies affect discoverability; strict Wayland-only flag hides module on X11 even if parts might otherwise run.

### `sources/desktop/plasma-desktop/kcms/tablet/kcmtablet.cpp`
- **Purpose:** Main KCM controller: registers QML types/models, orchestrates load/save/defaults, and manages unsaved button mappings.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`, helper models (`OrientationsModel`, `OutputsModel`, `OutputsFittingModel`, `StylusButtonsModel`), config groups in `kcminputrc` (`ButtonRebinds/*`, `Tablet/SyncWithMouse`), serialization helpers for curve control points.
- **Dependencies:** KF6 KCM stack, QML type registration, `KSharedConfig`, `libwacom`, `TabletsModel`, `CalibrationTool`, `TabletEvents`, `InputSequence`.
- **Integration role:** Central glue between QML UI, runtime device model, and persisted KWin input config.
- **Risks:** `OutputsModel::reset()` assumes at least one screen (`screens[0]`); stylus count path may leak libwacom device object; saving logic depends on exact group naming conventions shared with KWin.

### `sources/desktop/plasma-desktop/kcms/tablet/kcmtablet.h`
- **Purpose:** Declares `Tablet` KQuickManagedConfigModule API exposed to QML and System Settings.
- **Important symbols/config:** properties (`tabletsModel`, `db`, `syncWithMouse`), mapping assignment/query scriptable methods, lifecycle overrides (`load/save/defaults/isSaveNeeded/isDefaults`).
- **Dependencies:** `KQuickManagedConfigModule`, `KSharedConfig`, `libwacom`, `InputSequence`, `TabletsModel`.
- **Integration role:** External interface surface for module logic and QML bindings.
- **Risks:** Deep nested hash (`m_unsavedMappings`) complexity can mask key-shape errors (`device/button/mode`) without compile-time guarantees.

### `sources/desktop/plasma-desktop/kcms/tablet/tabletevents.cpp`
- **Purpose:** Wayland client-side event bridge from `zwp_tablet_*_v2` protocol objects to Qt signals.
- **Important symbols/config:** wrapper classes (`TabletPadDial`, `TabletPadGroup`, `TabletPad`, `Tool`, `TabletManager`, `TabletSeat`), signals for pad buttons/dials and tool motion/pressure/tilt/down/up.
- **Dependencies:** Qt Wayland client extension API, generated `qwayland-tablet-v2.h`, `QNativeInterface::QWaylandApplication`.
- **Integration role:** Supplies live tablet input events to QML for binding/capture UX.
- **Risks:** Constructor asserts manager initialization; non-Wayland path silently no-ops (expected) but consumers must handle absent events gracefully.

### `sources/desktop/plasma-desktop/kcms/tablet/tabletevents.h`
- **Purpose:** Declares `TabletEvents` QQuickItem and its event signal interface.
- **Important symbols/config:** event signals include hardware serial hi/lo and motion payload.
- **Dependencies:** Qt Quick item base.
- **Integration role:** Minimal QML-consumable facade over Wayland protocol listener implementation.
- **Risks:** No explicit properties/state, so all behavior is signal-driven; consumers must connect correctly to avoid dropped configuration input.

### `sources/desktop/plasma-desktop/kcms/tablet/tabletmoduledata.cpp`
- **Purpose:** Implements `KCModuleData` relevance gating based on whether any tablet devices exist.
- **Important symbols/config:** initializes `libwacom` DB + `TabletsModel`, monitors model row changes, calls `setRelevant(bool)`.
- **Dependencies:** `KCModuleData`, `TabletsModel`, `libwacom`.
- **Integration role:** Lets System Settings hide/de-prioritize this KCM when no devices are present.
- **Risks:** If DB init fails, module is marked irrelevant permanently in this session.

### `sources/desktop/plasma-desktop/kcms/tablet/tabletmoduledata.h`
- **Purpose:** Header for module relevance helper object.
- **Important symbols/config:** owns `WacomDeviceDatabase*` and `TabletsModel*`; private `updateRelevance()`.
- **Dependencies:** `KCModuleData`, `libwacom`.
- **Integration role:** Metadata-backed companion object referenced by `X-KDE-System-Settings-Uses-ModuleData`.
- **Risks:** Raw pointer ownership requires strict ctor/dtor symmetry (implemented in cpp).

### `sources/desktop/plasma-desktop/kcms/tablet/tabletsmodel.cpp`
- **Purpose:** Dynamic list model of tablet devices (grouping pen+pad by device group), synchronized with KWin DBus device manager.
- **Important symbols/config:** DBus methods/signals (`devicesSysNames`, `deviceAdded`, `deviceRemoved`), `TabletDevice{deviceGroup,padDevice,penDevice}`, `penAt/padAt`, save/default propagation to per-device objects.
- **Dependencies:** Qt model + DBus, `KWinDevices::InputDevice`, `libwacom` name lookup, logging.
- **Integration role:** Primary runtime data source for tablet list and per-device settings UI.
- **Risks:**  
  - `loadReply()` calls `beginResetModel()` then early-returns on DBus error without `endResetModel()` (model reset imbalance).  
  - `isDefaults()` uses `std::any_of` (likely semantic bug; “all default” usually needs `all_of`).  
  - `onDeviceRemoved()` erases entire grouped entry even if only pen or pad side disappeared.  
  - `data()` appears to create libwacom device per read without visible destroy call (possible leak/perf issue).

### `sources/desktop/plasma-desktop/kcms/tablet/tabletsmodel.h`
- **Purpose:** Declares `TabletsModel` list model and DBus/device-management API.
- **Important symbols/config:** slots for add/remove/reply handling; signals `needsSaveChanged`, `deviceChanged`, `deviceRemoved`; `addDevice/resetModel` internals.
- **Dependencies:** `QAbstractListModel`, `QDBusMessage` (via implementation), `KWinDevices::InputDevice`, `libwacom`.
- **Integration role:** Contract consumed by `Tablet` KCM and module-data relevance logic.
- **Risks:** Public model surface is minimal (`display` role only), so downstream code often needs `penAt/padAt` imperative access, increasing coupling.

