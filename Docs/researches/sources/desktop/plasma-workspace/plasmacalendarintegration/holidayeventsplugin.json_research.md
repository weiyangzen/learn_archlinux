# Research: sources/desktop/plasma-workspace/plasmacalendarintegration/holidayeventsplugin.json

Source group: `group-012699-bbca8082dfaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/plasmacalendarintegration/CMakeLists.txt`

- **Purpose:** Builds and installs the calendar holidays plugin and its config UI assets.
- **Important symbols/config:**
  - `kcoreaddons_add_plugin(holidaysevents ... INSTALL_NAMESPACE "plasmacalendarplugins")` registers plugin target under Plasma calendar plugin namespace.
  - `target_link_libraries(...)` binds runtime to `Qt::Core`, `KF6::ConfigCore`, `KF6::Holidays`, `KF6::CalendarEvents`.
  - `install(FILES HolidaysConfig.qml DESTINATION ${KDE_INSTALL_PLUGINDIR}/plasmacalendarplugins/holidays)` deploys QML config UI where plugin metadata expects it.
  - `add_subdirectory(qmlhelper)` indicates extra helper component required for QML side.
- **Dependencies:** KDE Frameworks 6 build macros and libraries, Qt Core, KDE install dir variables.
- **Integration role:** Build-system glue connecting C++ plugin, QML configuration, and helper module into Plasma calendar plugin discovery layout.
- **Risks:**
  - Namespace/install path drift can break plugin discovery or config UI loading.
  - Missing/incorrect `qmlhelper` build could break `Private.HolidayRegionsConfig` import at runtime.
- **Study notes:** Verify runtime plugin search paths and QML import paths align with both `INSTALL_NAMESPACE` and JSON `ConfigUi` key.

## `sources/desktop/plasma-workspace/plasmacalendarintegration/HolidaysConfig.qml`

- **Purpose:** Provides KCM UI for selecting holiday regions used by the holidays calendar plugin.
- **Important symbols/config:**
  - Root: `KCMUtils.ScrollViewKCM` with `saveConfig()` and unsaved-change detection via set-equivalence checks.
  - `Private.HolidayRegionsConfig` (`configHelper`) is the state bridge for reading/writing `selectedRegions`.
  - `KItemModels.KSortFilterProxyModel` wraps `KHolidays.HolidayRegionsModel`, filtered by `Kirigami.SearchField`.
  - Delegate toggles region membership using `configHelper.addRegion/removeRegion`.
  - Uses custom `contentItem` (`KD.IconTitleSubtitle`) for multiline subtitle behavior.
- **Dependencies:** QtQuick/QQC2, Kirigami/KCMUtils, `org.kde.kholidays`, `org.kde.kitemmodels`, and private QML helper module.
- **Integration role:** User-facing config endpoint referenced by plugin metadata (`holidays/HolidaysConfig.qml`), writing region selection consumed by C++ plugin config watcher.
- **Risks:**
  - `selectedRegions.includes(region)` is linear; large models could make repeated checks costly (probably acceptable for region list size).
  - Unsaved-change logic assumes unique region entries; backend should continue deduplicating.
  - Private import dependency (`org.kde.plasma.private.holidayevents`) is a packaging/runtime fragility point.
- **Study notes:** Confirm where `HolidayRegionsConfig` persists data (expected `plasma_calendar_holiday_regions`/`General`/`selectedRegions`) to ensure full UI↔backend consistency.

## `sources/desktop/plasma-workspace/plasmacalendarintegration/holidayeventsplugin.json`

- **Purpose:** Plugin metadata manifest for KDE plugin system and Plasma calendar integration.
- **Important symbols/config:**
  - `KPlugin` block: author, translated `Name`/`Description`, icon.
  - `X-KDE-PlasmaCalendar-ConfigUi: "holidays/HolidaysConfig.qml"` links plugin to its config UI.
- **Dependencies:** KDE plugin metadata loader and Plasma calendar’s custom metadata key handling.
- **Integration role:** Declares plugin identity and localization; establishes config UI path contract with install layout.
- **Risks:**
  - Config UI path mismatch with installed file location will silently break settings UI.
  - Translation-heavy manifest is high-churn; accidental JSON formatting issues can invalidate plugin loading.
- **Study notes:** Treat this file as ABI-like contract for plugin discovery and settings integration.

## `sources/desktop/plasma-workspace/plasmacalendarintegration/holidaysevents.cpp`

- **Purpose:** Implements holiday event provider for date ranges, with config-driven region selection and cache reuse.
- **Important symbols/config:**
  - Constructor opens config file `plasma_calendar_holiday_regions` (`KConfig::NoGlobals`), reads `General`, installs `KConfigWatcher`.
  - `loadEventsForDateRange(startDate, endDate)`:
    - Returns cached data if same range.
    - Queries each `KHolidays::HolidayRegion::rawHolidays`.
    - Converts each holiday to `CalendarEvents::EventData` (all-day, holiday type).
    - Expands multi-day holidays across each day in `QMultiHash`.
    - Adds one `SubLabel` per start date (first seen holiday name).
  - `updateSettings(...)`:
    - Reads/deduplicates `selectedRegions`; falls back to `defaultRegionCode()` if empty.
    - Rebuilds `m_regions`.
    - Emits `eventRemoved(uid)` for cached entries before clearing cache.
- **Dependencies:** `KConfigGroup`, `KSharedConfig`, `KConfigWatcher`, `KHolidays`, `CalendarEvents` API, Qt containers/signals.
- **Integration role:** Core runtime engine between persisted region settings and emitted calendar events/sublabels.
- **Risks:**
  - Manual ownership of `KHolidays::HolidayRegion*` via raw pointers requires strict lifecycle discipline (currently handled with `qDeleteAll`).
  - On settings change, only `General` group updates are honored; config schema changes elsewhere would be ignored.
  - SubLabel policy is first-come on start date; concurrent holidays may hide alternatives.
  - Potential duplication across regions if overlapping region selections include same holiday.
- **Study notes:** Useful to trace `eventRemoved` semantics in `CalendarEventsPlugin` consumers; behavior on config change depends on that contract.

## `sources/desktop/plasma-workspace/plasmacalendarintegration/holidaysevents.h`

- **Purpose:** Declares plugin class and KDE/Qt plugin metadata bindings.
- **Important symbols/config:**
  - `Q_PLUGIN_METADATA(IID "org.kde.CalendarEventsPlugin" FILE "holidayeventsplugin.json")` ties class to JSON manifest.
  - Inherits `CalendarEvents::CalendarEventsPlugin`; overrides `loadEventsForDateRange`.
  - State members:
    - Last requested range (`m_lastStartDate`, `m_lastEndDate`)
    - Active regions (`m_regions`)
    - Cached event/subLabel maps (`m_lastData`, `m_lastSubLabelData`)
    - Live config watcher (`m_configWatcher`)
- **Dependencies:** Qt meta-object system, KDE config stack, KHolidays, CalendarEvents interface.
- **Integration role:** Defines plugin’s public contract and internal cache/config structures used by implementation.
- **Risks:**
  - Raw pointer container (`QList<KHolidays::HolidayRegion *>`) is error-prone if future edits skip cleanup paths.
  - Cache fields are mutable shared state; future threading changes would require synchronization review.
- **Study notes:** Header cleanly shows plugin lifecycle shape: init config → watch changes → serve date-range queries with caching.

