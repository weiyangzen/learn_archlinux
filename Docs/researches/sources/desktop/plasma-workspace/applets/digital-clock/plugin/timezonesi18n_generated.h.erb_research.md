# Research: sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonesi18n_generated.h.erb

Source group: `group-012440-dd95bd8a7f80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/CMakeLists.txt`
- Purpose: Builds the Digital Clock QML plugin module (`org.kde.plasma.private.digitalclock`) and wires its C++ sources/libraries.
- Important symbols/configuration: `TRANSLATION_DOMAIN`, `ecm_add_qml_module(... GENERATE_PLUGIN_SOURCE)`, `ecm_finalize_qml_module`, `find_package(IsoCodes)` with `TYPE RUNTIME`.
- Dependencies: Qt (`Core`, `Qml`, `Widgets`), KDE Frameworks (`CoreAddons`, `I18n`, `I18nLocaleData`, `KIOGui`, `Service`), ICU (`i18n`, `uc`), optional/runtime `IsoCodes`.
- Integration role: Declares QML-exposed backend classes (timezone model, clipboard menu, app integration) as one loadable applet plugin.
- Risks: Runtime behavior can degrade if locale/ICU or service metadata is missing; `IsoCodes` is not hard-required here, so translation completeness may vary by environment.
- Study notes: Compare this file with QML-side imports to confirm URI/version alignment and verify all QML-exposed types are linked into this target.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/applicationintegration.cpp`
- Purpose: Detects and launches the preferred calendar application for MIME type `text/calendar`.
- Important symbols/configuration: `ApplicationIntegration::refresh()`, `KApplicationTrader::preferredService("text/calendar")`, `KSycoca::databaseChanged`, `KIO::ApplicationLauncherJob`.
- Dependencies: `KService`/trader stack, `KIO` launcher jobs, `KSycoca` service database change signals.
- Integration role: Provides dynamic “calendar installed/name/launch” capability to QML, reacting to system app-database updates.
- Risks: Explicitly ignores inherited MIME associations (intentional), so some apps may not be detected even if they can open calendar files.
- Study notes: Signal emission is diff-based (`installed` and `name` changed checks), minimizing unnecessary UI updates.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/applicationintegration.h`
- Purpose: QML singleton API surface for calendar-app integration.
- Important symbols/configuration: `QML_ELEMENT`, `QML_SINGLETON`, properties `calendarInstalled`, `calendarApplicationName`, invokable `launchCalendar()`, slot `refresh()`.
- Dependencies: Qt object/QML metadata, `KService::Ptr` for cached app service.
- Integration role: Stable contract consumed by QML for conditional UI actions (“open calendar”).
- Risks: Singleton stores one cached service pointer; correctness depends on `refresh()` signal wiring remaining active.
- Study notes: Property-change notifiers align with QML binding expectations and are emitted only on effective change.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/clipboardmenu.cpp`
- Purpose: Builds a context menu of formatted date/time variants and copies the selected value to clipboard.
- Important symbols/configuration: `setupMenu(QAction*)`, runtime menu regeneration on `aboutToShow`, `timezone` and `secondsIncluded` behavior, “Other Calendars” submenu with UNIX/Julian values.
- Dependencies: Qt GUI (`QMenu`, `QAction`, `QClipboard`, `QGuiApplication`), locale/time APIs, KDE i18n (`i18n/i18nc`).
- Integration role: Supports user-facing quick-copy actions from clock UI with locale-aware formatting and timezone handling.
- Risks: Writes both standard clipboard and `Selection`; `Selection` is platform-specific and may be ignored outside X11-like environments.
- Study notes: Menu ownership is manually managed (`action destroyed -> menu deleteLater`) because `QAction::setMenu` does not take ownership.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/clipboardmenu.h`
- Purpose: Declares QML singleton for constructing and controlling copy-to-clipboard menu content.
- Important symbols/configuration: QML properties `timezone` (`QByteArray` IANA ID) and `secondsIncluded`; invokable `setupMenu`.
- Dependencies: Qt object model, QAction/QDateTime types.
- Integration role: Provides stateful backend for QML/Plasma action wiring.
- Risks: `timezone` is raw bytes; invalid IDs are not validated at setter level.
- Study notes: Destructor is virtual/defaulted in `.cpp`; class is intended for polymorphism-safe QObject lifecycle.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonedata.h`
- Purpose: Simple data carrier for one timezone row in model storage.
- Important symbols/configuration: Fields `id`, `region`, `city`, `comment`, `checked`, `isLocalTimeZone`, `offsetFromUtc`.
- Dependencies: Qt `QString`; otherwise POD-like struct class.
- Integration role: Internal model record used by `TimeZoneModel` for list roles and sorting.
- Risks: Public mutable fields with no invariants; correctness relies on model methods using consistent updates.
- Study notes: `offsetFromUtc` caching is used for ordering selected zones, not full model sorting.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonemodel.cpp`
- Purpose: Implements timezone list model, filtering proxy, selection tracking, and offset-based sorting utilities.
- Important symbols/configuration: `TimeZoneFilterProxy::filterAcceptsRow`, `TimeZoneModel::update/setData/setSelectedTimeZones/sortTimeZones`, DBus hook to `/org/kde/kcmshell_clock` `clockUpdated`, `TimeZoneUtils::sortedTimeZones`.
- Dependencies: Qt models/proxy/time APIs, DBus, KDE i18n, `TimeZonesI18n`.
- Integration role: Core data source for clock timezone configuration UI and runtime ordering logic.
- Risks: `setSelectedTimeZones` marks matches true but does not explicitly clear stale checks first; behavior depends on lifecycle/reset usage. DBus endpoint is hardcoded and assumes service signal contract.
- Study notes: Model keeps “Local” entry at index 0 and sorts other zones by city; selected list is separately sorted by UTC offset via cached map.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonemodel.h`
- Purpose: Declares filter proxy, timezone model roles/properties, and a utility singleton for sorted timezone IDs.
- Important symbols/configuration: Roles (`timeZoneId`, `region`, `city`, `comment`, `checked`, `isLocalTimeZone`), `selectedTimeZones` property, QML element registrations.
- Dependencies: Qt model framework, `timezonedata.h`, forward `TimeZonesI18n`.
- Integration role: Defines QML-facing model contracts used by applet settings/views.
- Risks: `selectedTimeZones` is `WRITE`+`MEMBER` (no READ accessor), so API shape is write-centric and relies on notify signal for change propagation.
- Study notes: Proxy uses `QStringMatcher` for case-insensitive substring matching across city/region/comment.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonesi18n.cpp`
- Purpose: Provides localized continent/country/city names for timezone presentation.
- Important symbols/configuration: Lazy `init()`, map from generated header, `KCountry::fromQLocale`, ICU `TimeZoneNames::createInstance`, `getExemplarLocationName`.
- Dependencies: KDE locale data (`KCountry`, `KLocalizedString`), ICU locale/timezone APIs, generated mapping header.
- Integration role: Localization layer consumed by `TimeZoneModel` during row construction.
- Risks: ICU init failure degrades city localization to raw timezone IDs; locale is based on `QLocale::system()`, so behavior varies with user environment.
- Study notes: Fallback chain is explicit: KCountry name -> `QLocale::countryToString`; ICU city name -> original timezone ID.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonesi18n.h`
- Purpose: Declares QML singleton/localization helper for timezone labels.
- Important symbols/configuration: Invokables `i18nContinents`, `i18nCountry`, `i18nCity`; internal cache `m_i18nContinents`; ICU pointer `m_tzNames`.
- Dependencies: Qt object/QML annotations, ICU `tznames`.
- Integration role: Reusable i18n utility for model and potentially QML consumers.
- Risks: Singleton-style object with mutable initialization state (`m_isInitialized`) is not guarded for concurrent access.
- Study notes: `QScopedPointer<icu::TimeZoneNames>` handles ownership and cleanup automatically.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonesi18n_generate.rb`
- Purpose: Generator script that parses `tzdata.zi` and emits translatable continent mapping header.
- Important symbols/configuration: Reads `/usr/share/zoneinfo/tzdata.zi`, parses `Zone`/`Link` entries, filters fake/special prefixes, renders `timezonesi18n_generated.h.erb`.
- Dependencies: Ruby stdlib (`erb`, `ostruct`), host tzdata file layout.
- Integration role: Build-time/source-maintenance tool that keeps continent string table aligned with tzdata.
- Risks: Hardcoded tzdata path and simplistic line splitting can break on unexpected distro formatting; typo `to_contient_name` is harmless but signals low polish.
- Study notes: Output is deduplicated, case-insensitive sorted continent list for stable generated diffs.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonesi18n_generated.h`
- Purpose: Auto-generated static function returning continent->localized-string hash.
- Important symbols/configuration: `TimeZonesI18nData::timezoneContinentToL10nMap()`, `i18nc` context string for translators.
- Dependencies: Qt `QHash/QString`, KDE `KLocalizedString`.
- Integration role: Runtime seed data loaded by `TimeZonesI18n::init()`.
- Risks: Manual edits will be lost; correctness tied to generator and translator catalog updates.
- Study notes: Current table includes major tz continents/areas (`Africa`..`Pacific`) only.

## `sources/desktop/plasma-workspace/applets/digital-clock/plugin/timezonesi18n_generated.h.erb`
- Purpose: ERB template defining structure of generated continent localization header.
- Important symbols/configuration: Iteration over `continents`, `i18nc` call with generator-provided description/name methods.
- Dependencies: Ruby ERB context (`RenderContext` methods used by placeholders).
- Integration role: Authoritative format template for generated C++ mapping code.
- Risks: Template logic relies on exact method names from generator context; changes there can silently break generation.
- Study notes: Keeps translator context centralized and consistent across all generated entries.

