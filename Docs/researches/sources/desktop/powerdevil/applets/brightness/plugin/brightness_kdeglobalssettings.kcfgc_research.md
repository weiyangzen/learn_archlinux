# Research: sources/desktop/powerdevil/applets/brightness/plugin/brightness_kdeglobalssettings.kcfgc

Source group: `group-013213-a87bf4018fab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/applets/brightness/plugin/CMakeLists.txt`
- Purpose: Builds the brightness QML plugin module and wires generated config/logging artifacts.
- Important symbols/configuration: `ecm_add_qml_module(... URI org.kde.plasma.private.brightnesscontrolplugin ...)`, `kconfig_add_kcfg_files(... brightness_kdeglobalssettings.kcfgc ...)`, `ecm_qt_declare_logging_category(... org.kde.applets.brightness ...)`.
- Dependencies: `Qt::Core`, `Qt::DBus`, `Qt::Qml`, `KF6::ConfigGui`, `KF6::Package`, `QCoro::Coro`, `QCoro::DBus`.
- Integration role: Central composition point for all control classes exposed to QML (screen, keyboard brightness/color, dark mode, night light).
- Risks: Build/runtime coupling to D-Bus and QCoro; missing DBus services won’t fail compile but can degrade functionality at runtime.
- Study notes: Logging category export (`APPLETS::BRIGHTNESS`) is shared across plugin sources for unified diagnostics.

## `sources/desktop/powerdevil/applets/brightness/plugin/brightness_kdeglobalssettings.kcfg`
- Purpose: Defines KConfig schema entries read/written in `kdeglobals` under group `KDE`.
- Important symbols/configuration: `LookAndFeelPackage`, `DefaultLightLookAndFeel`, `DefaultDarkLookAndFeel` with Breeze/BreezeDark defaults.
- Dependencies: KDE KConfig XT schema tooling.
- Integration role: Data source for dark mode/theme switching logic.
- Risks: Hardcoded defaults assume installed package IDs; invalid/missing package IDs can reduce UX quality.
- Study notes: This file is declarative; behavior comes from generated class and consumers.

## `sources/desktop/powerdevil/applets/brightness/plugin/brightness_kdeglobalssettings.kcfgc`
- Purpose: Configures code generation for the KConfig XT class.
- Important symbols/configuration: `ClassName=BrightnessGlobalsSettings`, `Mutators=true`, `GenerateProperties=true`, `Notifiers=defaultLightLookAndFeel,defaultDarkLookAndFeel`.
- Dependencies: `kconfig_add_kcfg_files` in CMake.
- Integration role: Produces QObject-style settings API with signals/properties consumed by `DarkModeControl`.
- Risks: If notifier list misses relevant keys, reactive UI updates can become stale.
- Study notes: `ParentInConstructor=true` enables QObject ownership semantics in plugin objects.

## `sources/desktop/powerdevil/applets/brightness/plugin/darkmodecontrol.cpp`
- Purpose: Implements dark-mode toggle by switching Look-and-Feel package and exposing current/alternate theme names.
- Important symbols/configuration: `DarkModeControl`, `lookAndFeelName()`, `setDarkMode()`, `updateDarkMode()/updateCurrentTheme()/updateOtherTheme()`, `QProcess::startDetached("plasma-apply-lookandfeel", ...)`.
- Dependencies: `BrightnessGlobalsSettings`, `KConfigWatcher`, `KPackage::PackageLoader`, Qt process/logging.
- Integration role: Bridge between config state and actual theme application command; emits QML-observable property changes.
- Risks: `startDetached` is fire-and-forget (no success verification); config and applied state can diverge on command failure.
- Study notes: Uses watcher reload on `KDE` group changes, then recomputes derived properties.

## `sources/desktop/powerdevil/applets/brightness/plugin/darkmodecontrol.h`
- Purpose: Declares QML singleton control for dark mode and theme labels.
- Important symbols/configuration: `QML_ELEMENT`, `QML_SINGLETON`, properties `darkMode`, `currentTheme`, `otherTheme`.
- Dependencies: QObject/QML registration, `KConfigWatcher`, generated `BrightnessGlobalsSettings`.
- Integration role: QML-facing API surface for dark mode switch UI.
- Risks: Public setter toggles global look-and-feel; caller should treat as system-wide action.
- Study notes: Internal state cached in `m_darkMode`, `m_currentTheme`, `m_otherTheme` and updated via dedicated refresh methods.

## `sources/desktop/powerdevil/applets/brightness/plugin/keyboardbrightnesscontrol.cpp`
- Purpose: Manages keyboard backlight brightness over D-Bus via Solid PowerManagement.
- Important symbols/configuration: service `org.kde.Solid.PowerManagement`, action `KeyboardBrightnessControl`, methods `setKeyboardBrightness(Silent)`, async coroutines `onSupportedActionsChanged()`, `onActionSupported()`.
- Dependencies: Qt D-Bus, `QDBusServiceWatcher`, QCoro (`Task`, async DBus await), plugin logging category.
- Integration role: Detects capability, fetches initial/max values, subscribes to change signals, exposes bindable properties to QML.
- Risks: Runtime service churn/races; class mitigates with `QPointer` alive checks and initialization flags but still depends on correct remote behavior.
- Study notes: Supports “silent” mode flag to suppress feedback behavior when setting brightness.

## `sources/desktop/powerdevil/applets/brightness/plugin/keyboardbrightnesscontrol.h`
- Purpose: QML-exposed class definition for keyboard brightness control state and commands.
- Important symbols/configuration: bindable properties `brightness`, `brightnessMax`, `isBrightnessAvailable`, write-only `isSilent`; async/private slots for support re-check.
- Dependencies: Qt bindable property macros, QCoro task type, D-Bus watcher forward declarations.
- Integration role: Defines reactive contract consumed by applet QML.
- Risks: Write-only `isSilent` means state is externally settable but not directly queryable in QML.
- Study notes: Uses `Q_OBJECT_BINDABLE_PROPERTY_WITH_ARGS` so property change notifications are automatic on assignment.

## `sources/desktop/powerdevil/applets/brightness/plugin/keyboardcolorcontrol.cpp`
- Purpose: Controls keyboard color feature enablement via KDED “kameleon” module over D-Bus.
- Important symbols/configuration: service/path/interface `org.kde.kded6` `/modules/kameleon` `org.kde.kameleon`; methods `isSupported`, `isEnabled`, `setEnabled`.
- Dependencies: Qt D-Bus sync/async calls, pending call watcher, plugin logging category.
- Integration role: Provides a minimal on/off surface for keyboard color functionality in the brightness applet domain.
- Risks: Constructor uses blocking D-Bus calls; if service is slow/unresponsive it may delay object init. No service watcher for later availability changes.
- Study notes: Optimistically updates `m_enabled` and rolls back if async `setEnabled` call fails.

## `sources/desktop/powerdevil/applets/brightness/plugin/keyboardcolorcontrol.h`
- Purpose: Declares QML element for keyboard color support and enabled state.
- Important symbols/configuration: `supported` is `CONSTANT FINAL`; `enabled` is mutable with notifier; bindable backing for `enabled`.
- Dependencies: QObject/QML registration, Qt bindable property support.
- Integration role: Lightweight UI-facing wrapper around kameleon enable state.
- Risks: `supported` fixed at construction; runtime support changes are not modeled.
- Study notes: API surface is intentionally narrow (`isSupported`, `enabled`, `setEnabled`).

## `sources/desktop/powerdevil/applets/brightness/plugin/nightlightinhibitor.cpp`
- Purpose: Provides temporary inhibit/uninhibit control for KWin Night Light via D-Bus cookie protocol.
- Important symbols/configuration: service/path/interface `org.kde.KWin.NightLight`; methods `inhibit`, `uninhibit`, `toggleInhibition`; state machine fields `m_state`, `m_cookie`, `m_pendingUninhibit`.
- Dependencies: Qt D-Bus async pending replies/watchers, QML engine factory pattern.
- Integration role: QML singleton backend for “pause night light” UI behavior.
- Risks: Asynchronous state transitions can race with user toggles; implementation handles one key race via `m_pendingUninhibit`.
- Study notes: Destructor calls `uninhibit()` to avoid leaking an inhibition lock when object is destroyed.

## `sources/desktop/powerdevil/applets/brightness/plugin/nightlightinhibitor.h`
- Purpose: Declares Night Light inhibitor singleton API and state semantics.
- Important symbols/configuration: enum `State` (`Inhibiting/Inhibited/Uninhibiting/Uninhibited`), property `inhibited`, invokable `toggleInhibition()`, static `create(...)`.
- Dependencies: QObject/QML singleton registration.
- Integration role: Public contract for UI to reflect and toggle Night Light inhibition.
- Risks: Property compresses multiple internal states into one boolean, so UI cannot distinguish “in progress” from “done”.
- Study notes: Comments describe expected state transitions and intended call behavior.

## `sources/desktop/powerdevil/applets/brightness/plugin/screenbrightnesscontrol.cpp`
- Purpose: Controls per-display and global screen brightness via `org.kde.ScreenBrightness` D-Bus service.
- Important symbols/configuration: D-Bus constants for global/display interfaces; methods `adjustBrightnessRatio`, `adjustBrightnessStep`, `setBrightness`, `queryAndUpdateDisplays`, `queryAndInsertDisplayData`; self-change context `m_alreadyChangedContext`.
- Dependencies: Qt D-Bus, `QDBusServiceWatcher`, QCoro async tasks, `QScopeGuard`, `ScreenBrightnessDisplayModel`.
- Integration role: Core orchestration layer between service events/properties and QML model data.
- Risks: High async complexity; service disconnects and re-entrant updates are handled with flags (`m_displaysUpdating`, `m_shouldRecheckDisplays`, `m_serviceRegistered`) but remain a maintenance hotspot.
- Study notes: Uses optimistic local model updates on set, with rollback on D-Bus error; ignores loopback updates by matching source client/context.

## `sources/desktop/powerdevil/applets/brightness/plugin/screenbrightnesscontrol.h`
- Purpose: Declares QML API for screen brightness operations and exposes display list model.
- Important symbols/configuration: property `displays` (`QAbstractListModel*`), `isBrightnessAvailable` bindable property, enum `StepAction`, invokables for ratio/step adjustment, slot `setBrightness(displayName, value)`.
- Dependencies: Qt model/bindable/QML types, QCoro task declarations, display model type.
- Integration role: Typed interface boundary for applet UI to interact with multi-display brightness backend.
- Risks: Display identity uses D-Bus display name strings; caller must pass exact identifiers for `setBrightness`.
- Study notes: Async internals are private, keeping QML API synchronous-looking.

## `sources/desktop/powerdevil/applets/brightness/plugin/screenbrightnessdisplaymodel.cpp`
- Purpose: Implements list model of displays with label/internal/brightness/max roles.
- Important symbols/configuration: roles (`displayName`, `label`, `isInternal`, `brightness`, `maxBrightness`), methods `setKnownDisplayNames`, `setDisplayData`, `updateRows`, `knownDisplayNamesWithMissingData`.
- Dependencies: `QAbstractListModel`, `QMap`, C++ ranges utilities.
- Integration role: Normalizes backend discovery/data readiness into stable QML-consumable rows and role updates.
- Risks: Row-maintenance logic is non-trivial; ordering/duplication edge cases are handled manually and should be regression-tested.
- Study notes: Separates “known” names from “shown” rows so incomplete displays are hidden until full data arrives.

## `sources/desktop/powerdevil/applets/brightness/plugin/screenbrightnessdisplaymodel.h`
- Purpose: Declares display model API and role contract for the screen brightness UI.
- Important symbols/configuration: role enum offsets (`DisplayNameRole = Qt::UserRole`, etc.), mutation/update methods for names/data/brightness changes.
- Dependencies: Qt model base classes and containers.
- Integration role: Data contract shared with `ScreenBrightnessControl` and QML delegates.
- Risks: Role integer stability matters for QML bindings; incompatible changes can silently break UI role lookups.
- Study notes: `Data` struct keeps per-display state compact and keyed by D-Bus display name.

