# Research: sources/desktop/powerdevil/kcm_mobile/statisticsprovider.cpp

Source group: `group-013228-c2c1921ae897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/kcm_mobile/CMakeLists.txt`
- **Purpose:** Builds the mobile PowerDevil KCM plugin target `kcm_mobile_power` and wires its sources/libraries.
- **Important symbols/configuration:** `TRANSLATION_DOMAIN="kcm_mobile_power"`; `kcmutils_add_qml_kcm(...)`; explicit `target_sources(...)` list.
- **Dependencies:** Qt (`DBus`, `Core`), KDE Frameworks (`CoreAddons`, `I18n`, `Kirigami`, `KCMUtilsQuick`, `ConfigCore`, `Solid`), and internal `powerdevilcore`.
- **Integration role:** Defines the module boundary between QML KCM UI and backend C++ sources (`mobilepower`, battery/profile/history models).
- **Risks:** Missing/renamed source files or link libs will break plugin build; translation domain mismatch would break i18n extraction/runtime lookup.
- **Study notes:** Good entry point for understanding runtime capabilities is the linked libraries and source list.

## `sources/desktop/powerdevil/kcm_mobile/Messages.sh`
- **Purpose:** Extracts translatable strings into `kcm_mobile_power.pot`.
- **Important symbols/configuration:** Uses `$XGETTEXT` over `*.cpp`, `*.h`, `*.qml`; output `$podir/kcm_mobile_power.pot`.
- **Dependencies:** KDE translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role:** Keeps i18n catalogs in sync with this module’s source/QML strings.
- **Risks:** `find` expression may include unintended paths if run from wrong directory; missing tooling/env vars causes silent CI/local localization gaps.
- **Study notes:** Verify translation domain in CMake matches POT filename prefix.

## `sources/desktop/powerdevil/kcm_mobile/PowerProfileModel.cpp`
- **Purpose:** Async DBus-backed list model of available power profiles for UI selection.
- **Important symbols/configuration:** DBus call to `org.kde.Solid.PowerManagement` action `PowerProfile.profileChoices`; roles `Name/IconName/Value`; hardcoded known profiles (`power-saver`, `balanced`, `performance`) with i18n labels/icons.
- **Dependencies:** Qt DBus (`QDBusPendingCallWatcher`, replies), Qt model APIs, KDE i18n.
- **Integration role:** Supplies filtered profile choices to `MobilePower` and QML, and signals availability via `modelReset`.
- **Risks:** DBus failure yields empty model (feature appears unsupported); relies on exact profile string IDs; no retry/backoff.
- **Study notes:** Behavior is capability-driven: only profiles returned by daemon are exposed.

## `sources/desktop/powerdevil/kcm_mobile/PowerProfileModel.h`
- **Purpose:** Declares `QAbstractListModel` for power profiles.
- **Important symbols/configuration:** Role enum maps to Qt standard roles (`DisplayRole`, `DecorationRole`, `UserRole`); private `Data{name,iconName,value}`.
- **Dependencies:** Qt Core/model types.
- **Integration role:** Strongly typed interface consumed by `MobilePower` and QML role lookup.
- **Risks:** Role IDs tied to QML expectations; changing names/IDs is a UI contract break.
- **Study notes:** Simple read-only model populated once at construction-time async callback.

## `sources/desktop/powerdevil/kcm_mobile/batterymodel.cpp`
- **Purpose:** Tracks system battery devices and exposes them as a list model for QML.
- **Important symbols/configuration:** Registers `Solid::Battery` as uncreatable QML type; listens to `Solid::DeviceNotifier` add/remove; roles for battery object/vendor/product/UDI.
- **Dependencies:** KDE Solid hardware stack, Qt model/QML engine ownership APIs.
- **Integration role:** Live device inventory feeding mobile KCM battery views/charts.
- **Risks:** Device churn correctness depends on UDI uniqueness and notifier reliability; ownership handling is critical (`CppOwnership`) to avoid deletion issues (explicitly referenced bug).
- **Study notes:** Initial list snapshot + incremental updates pattern; emits `countChanged` on model size changes.

## `sources/desktop/powerdevil/kcm_mobile/batterymodel.h`
- **Purpose:** Declares battery list model API and QML-facing `count` property.
- **Important symbols/configuration:** `Q_PROPERTY(int count ...)`; `Roles` enum (`BatteryRole`, `UdiRole`, `VendorRole`, `ProductRole`).
- **Dependencies:** Qt model classes, Solid `Battery`/`Device`.
- **Integration role:** Stable contract for QML to iterate batteries and bind metadata.
- **Risks:** Role ordering/values are part of UI contract; accidental changes can silently break role bindings.
- **Study notes:** Destructor defaulted; model lifetime managed by parent (`MobilePower`).

## `sources/desktop/powerdevil/kcm_mobile/kcm_mobile_power.json`
- **Purpose:** Plugin metadata and discoverability descriptor for the mobile energy KCM.
- **Important symbols/configuration:** `KPlugin` name/description/translations; `FormFactors` (`handset`,`tablet`); icon; category/keywords; parent System Settings category; weight.
- **Dependencies:** KDE plugin/KCM metadata loaders and System Settings indexing.
- **Integration role:** Determines where/how module appears in settings UI and search.
- **Risks:** Metadata drift (wrong category/keywords/form factors) harms discoverability; translation staleness affects UX.
- **Study notes:** Large localization surface; useful for product naming consistency checks.

## `sources/desktop/powerdevil/kcm_mobile/mobilepower.cpp`
- **Purpose:** Main KCM controller: bridges UI settings to PowerDevil profile settings and runtime daemon refresh.
- **Important symbols/configuration:** `K_PLUGIN_CLASS_WITH_JSON`; shared time option mapping (`idxToSeconds`); manages three profiles (`AC`, `Battery`, `LowBattery`) in lockstep; QML type registrations (`BatteryModel`, `Solid::Battery`, `StatisticsProvider`); DBus `refreshStatus`.
- **Dependencies:** KCMUtils Quick, Kirigami tablet mode watcher, PowerDevil settings/management APIs, Qt DBus, Solid battery.
- **Integration role:** Central state owner for user actions (dim/screen-off/suspend/profile), persistence, and daemon notification.
- **Risks:** Saves on each setter call (possible frequent writes); assumes all three profile groups should mirror one global mobile setting; uses `QMap::value(idx)` default 0 for invalid index (can map invalid input to “Never”).
- **Study notes:** `isPowerProfileSupported` is inferred from model row count; profile index resolution is value-string based.

## `sources/desktop/powerdevil/kcm_mobile/mobilepower.h`
- **Purpose:** Public KCM interface exposed to QML with properties/signals and load/save overrides.
- **Important symbols/configuration:** Q_PROPERTIES for timeout indices, power-profile model/index/support flag, and batteries model; signals for each mutable property.
- **Dependencies:** `KQuickConfigModule`, `PowerDevilProfileSettings`, `BatteryModel`.
- **Integration role:** Defines the module’s binding contract used by QML pages.
- **Risks:** Declared `stringForValue(int)` has no implementation in provided source (potential dead declaration or link issue if referenced elsewhere).
- **Study notes:** Data members typed as `int` for times while setter logic uses `qreal` intermediary; worth checking implicit narrowing expectations.

## `sources/desktop/powerdevil/kcm_mobile/statisticsprovider.cpp`
- **Purpose:** Fetches battery history from UPower over system DBus and exposes chart-friendly points/statistics.
- **Important symbols/configuration:** DBus marshalling operators for `HistoryReply`; `GetHistory(type, duration, resolution)` call; filters out non-positive values; reverses order via `prepend`; drops last point in `asPoints()`.
- **Dependencies:** Qt DBus and QObject/QML parser status lifecycle.
- **Integration role:** Runtime data provider for battery history visualizations in mobile KCM.
- **Risks:** Silent empty data on DBus error except warning log; filtering `value <= 0` may remove meaningful transitions; `resolution` hardcoded to `100`.
- **Study notes:** Load gated by `componentComplete` and non-empty `device`, preventing premature calls during QML construction.

## `sources/desktop/powerdevil/kcm_mobile/statisticsprovider.h`
- **Purpose:** Declares QML-usable history provider and exposed derived metrics.
- **Important symbols/configuration:** `HistoryReply` metatype; `HistoryType` enum (`RateType`, `ChargeType`); properties for input (`device`,`duration`,`type`) and outputs (`points`,`count`,`first/last time`,`largestValue`).
- **Dependencies:** Qt QObject + `QQmlParserStatus`.
- **Integration role:** Contract layer between QML charts and DBus history acquisition logic.
- **Risks:** `HistoryRoles` enum exists but no model interface uses it here (possible legacy/unused artifact); consumers must tolerate asynchronous updates.
- **Study notes:** `refresh()` slot enables explicit UI-triggered reload beyond property-change auto-loads.

