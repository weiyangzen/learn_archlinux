# Research: sources/desktop/plasma-workspace/components/calendar/eventpluginsmanager.cpp

Source group: `group-012491-dd619cbef547`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/components/calendar/CMakeLists.txt`
- **Purpose:** Builds and packages the Plasma calendar QML module/plugin (`org.kde.plasma.workspace.calendar`, version `2.0`).
- **Important symbols/configuration:** `ecm_add_qml_module(calendarplugin ...)`, `ecm_target_qml_sources(...)` split between exported (`MonthView.qml`) and private QML files, and `ecm_qt_declare_logging_category` for `org.kde.plasma.workspace.calendar`.
- **Dependencies:** Qt (`Core`, `Quick`, `Qml`, `Gui`) and KDE Frameworks (`I18n`, `CalendarEvents`, `CoreAddons`).
- **Integration role:** Produces the QML-importable calendar component and installs a `kconf_update` migration script (`migrate-calendar-to-plugin-id.py`) plus `.upd` metadata.
- **Risks:** QML URI/version mismatches break imports; migration path depends on generated script correctness and install destination (`KDE_INSTALL_KCONFUPDATEDIR`).
- **Study notes:** This file is the module boundary: build graph, runtime import name, logging category, and config migration are all defined here.

## `sources/desktop/plasma-workspace/components/calendar/calendar.cpp`
- **Purpose:** Implements `Calendar` state and date-grid generation logic for month views.
- **Important symbols/configuration:** `CalendarPrivate` fields (`displayedDate`, `today`, `dayList`, `daysModel`, `weekList`, `firstDayOfWeek`), signal bridge `monthNameChanged -> monthChanged`, and `updateData()` month-grid algorithm.
- **Dependencies:** `DayData`, `DaysModel`, Qt date/locale/json APIs.
- **Integration role:** Fills backing `dayList` consumed by `DaysModel`, emits property change signals for QML bindings, computes `weeksModel` week numbers.
- **Risks:** `setTypes()` currently emits `typesChanged` but does not store new value (commented assignment), so property change is effectively non-functional; `setFirstDayOfWeek()` rejects `>7` but not negative input; navigation methods can construct invalid dates if caller passes bad month/year.
- **Study notes:** `updateData()` assumes external setup of `days`/`weeks`; no work happens until both are non-zero.

## `sources/desktop/plasma-workspace/components/calendar/calendar.h`
- **Purpose:** QML-facing API contract for the calendar controller/model provider.
- **Important symbols/configuration:** `QML_ELEMENT`, many `Q_PROPERTY` entries (`displayedDate`, `today`, `types`, `days`, `weeks`, `firstDayOfWeek`, `weeksModel`, `daysModel`, etc.), `Type` flags enum, and date navigation `Q_INVOKABLE`s.
- **Dependencies:** `DaysModel`, Qt core/date/json/object system.
- **Integration role:** Defines what QML can bind to and call; encapsulates date logic and publishes model objects.
- **Risks:** API notes indicate partial implementation of non-event types; consumers may assume `Holiday/Todo/Journal` parity that is not fully implemented.
- **Study notes:** Header documents a deliberate `QDateTime` interface workaround for known QDate/JS conversion issues.

## `sources/desktop/plasma-workspace/components/calendar/daydata.h`
- **Purpose:** Lightweight POD-like structure for one day cell in the calendar grid.
- **Important symbols/configuration:** `isCurrent`, `dayNumber`, `monthNumber`, `yearNumber`.
- **Dependencies:** None beyond C++ language types.
- **Integration role:** Shared low-level record between `Calendar::updateData()` producer and `DaysModel` consumer.
- **Risks:** No default initialization in-class; correctness relies on every field being explicitly set before use.
- **Study notes:** Commented-out fields show prior/planned richer per-day flags moved elsewhere (event data now modeled in `DaysModel` maps).

## `sources/desktop/plasma-workspace/components/calendar/daysmodel.cpp`
- **Purpose:** Implements hierarchical item model: top-level day cells with child rows for per-day events.
- **Important symbols/configuration:** `DaysModelPrivate` caches (`eventsData`, `alternateDatesData`, `subLabelsData`, `qmlData`), role-driven `data()`, signal handlers (`onDataReady`, `onEventModified`, etc.), and custom `index()/parent()` internalId scheme.
- **Dependencies:** `EventPluginsManager`, `CalendarEvents::EventData`, `EventDataDecorator`, Qt model/view core.
- **Integration role:** Bridges plugin-provided calendar/event metadata into QML-friendly roles and agenda lists; updates when plugins or date grid change.
- **Risks:** `data()` child branch uses `if (eventDatas.count() < row)` (likely should guard `<=`); several paths assume `d->data` is non-null and non-empty; `indexForDate()` does not bounds-check computed row before `createIndex`.
- **Study notes:** Uses cached `eventsForDate()` results with `agendaNeedsUpdate`; useful for QML performance, but cache invalidation logic is worth extra review for non-current-date updates.

## `sources/desktop/plasma-workspace/components/calendar/daysmodel.h`
- **Purpose:** Declares QML-exposed model class and role schema for calendar day/event data.
- **Important symbols/configuration:** `Roles` enum (current-day flags, event flags/count/list, alternate calendar fields, sub-label fields), `QML_ELEMENT`, `QML_UNCREATABLE("")`, `agendaUpdated` signal.
- **Dependencies:** `DayData`, `EventPluginsManager`, `CalendarEventsPlugin`, Qt model base.
- **Integration role:** Defines the data contract consumed by calendar QML delegates/tooltips/agenda UI.
- **Risks:** Because roles include both day and event-child semantics, misuse of parent/child indexes in QML/C++ can produce subtle bugs.
- **Study notes:** `setPluginsManager()` is `Q_INVOKABLE`, so wiring model-to-plugin manager is expected from QML layer.

## `sources/desktop/plasma-workspace/components/calendar/eventdatadecorator.cpp`
- **Purpose:** Implements value-type wrapper around `CalendarEvents::EventData` for QML consumption.
- **Important symbols/configuration:** Pass-through getters plus localized `eventType()` mapping via `i18nc(...)`.
- **Dependencies:** `KLocalizedString`, `CalendarEvents::EventData`.
- **Integration role:** Used by `DaysModel::eventsForDate()` to return `QVariantList` entries that QML can inspect safely.
- **Risks:** `eventType()` handles known enum cases and falls back to `"Other"`; future enum expansion depends on fallback behavior unless updated.
- **Study notes:** This file is mostly translation/adapter logic; no ownership or async complexity.

## `sources/desktop/plasma-workspace/components/calendar/eventdatadecorator.h`
- **Purpose:** Declares QML value type `eventData` using `Q_GADGET` and read-only properties.
- **Important symbols/configuration:** `QML_VALUE_TYPE(eventData)`, constant/final properties (`startDateTime`, `title`, `eventColor`, etc.).
- **Dependencies:** Qt meta-object/QML registration and `CalendarEvents::EventData`.
- **Integration role:** Stable typed surface for event details in QML delegates without exposing plugin internals directly.
- **Risks:** Pure value wrapper; data staleness depends on upstream model updates, not this type.
- **Study notes:** Good example of C++ value-type exposure to QML without full `QObject`.

## `sources/desktop/plasma-workspace/components/calendar/eventpluginsmanager.cpp`
- **Purpose:** Discovers available calendar event plugins, tracks enabled set, loads/unloads active plugins, and relays plugin signals.
- **Important symbols/configuration:** `EventPluginsManagerPrivate::availablePlugins/enabledPlugins/plugins`, `EventPluginsModel` roles (`checked`, `configUi`, `pluginId`, `configModule`, `configComponent`), plugin discovery via `KPluginMetaData::findPlugins("plasmacalendarplugins")`.
- **Dependencies:** Qt plugin/model infrastructure, KDE plugin metadata, `CalendarEvents::CalendarEventsPlugin`, logging category `COMPONENTS::CALENDAR`.
- **Integration role:** Central coordinator between calendar UI/config UI and plugin runtime event streams.
- **Risks:** Plugin lifecycle is delicate (QObject ownership + loader mechanics); incorrect assumptions can leak plugins or leave stale pointers; `setEnabledPlugins(QStringList &)` mutates input list in-place, which can surprise callers.
- **Study notes:** Model and manager are tightly coupled via private class friendship; this is the operational center for plugin enablement UX.

## `sources/desktop/plasma-workspace/components/calendar/eventpluginsmanager.h`
- **Purpose:** Public/QML-facing interface for plugin management and relayed event signals.
- **Important symbols/configuration:** `Q_PROPERTY model`, `Q_PROPERTY enabledPlugins`, `populateEnabledPluginsList(...)`, relay signals (`dataReady`, `eventModified`, `eventRemoved`, `alternateCalendarDateReady`, `subLabelReady`).
- **Dependencies:** `CalendarEvents::CalendarEventsPlugin`, Qt object/property system.
- **Integration role:** Entry point for config UIs to toggle plugin enablement and for models (`DaysModel`) to subscribe to unified event streams.
- **Risks:** Setter signature `setEnabledPlugins(QStringList &)` is non-const reference; this is atypical for property setters and can create calling/conversion friction.
- **Study notes:** The relay-signal design avoids reconnecting downstream consumers per plugin instance and keeps `DaysModel` integration simple.

