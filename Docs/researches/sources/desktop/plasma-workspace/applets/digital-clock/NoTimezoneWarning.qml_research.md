# Research: sources/desktop/plasma-workspace/applets/digital-clock/NoTimezoneWarning.qml

Source group: `group-012439-232652860ee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/digital-clock/CMakeLists.txt`
- **Purpose:** Declares the digital clock applet build unit and includes the `plugin` subdirectory.
- **Important symbols/config:** `plasma_add_applet(org.kde.plasma.digitalclock ...)` bundles QML entry/config/full/tooltip components plus `main.xml` config schema; `GENERATE_APPLET_CLASS` asks CMake/Plasma tooling to generate the applet wrapper class.
- **Dependencies:** KDE Plasma CMake macros (`plasma_add_applet`) and whatever is built in `plugin/`.
- **Integration role:** This is the packaging glue that makes runtime QML + config schema visible as one Plasma applet plugin.
- **Risks/study notes:** Adding/removing QML files without updating this list can break runtime loading; plugin behavior also depends on unseen `plugin/` code.

### `sources/desktop/plasma-workspace/applets/digital-clock/CalendarView.qml`
- **Purpose:** Full popup representation: left column for agenda + world clocks, right column for month calendar.
- **Important symbols/config:** `PlasmaExtras.Representation`; `EventPluginsManager` (`enabledCalendarPlugins`); `monthView`; `agenda.updateEventsForCurrentDate()`; keyboard routing (`KeyNavigation`, `Keys.on*`); dynamic visibility (`showAgenda`, `showClocks`).
- **Dependencies:** `org.kde.plasma.workspace.calendar` (`MonthView`, event model), `org.kde.plasma.clock` (`Clock`), private digital-clock helpers (`ApplicationIntegration`, `TimeZonesI18n`), KCM launcher for timezone settings.
- **Integration role:** Consumes `root` API from `main.qml` (`formatTime`, `formatOffset`, `selectedTimeZones...`, `currentTime`), and reflects plasmoid config into popup behavior.
- **Risks:** Heavy focus/keyboard graph is fragile; multiple date/time heuristics (all-day detection, 12h overlap windows) can mis-handle edge cases; imperative width bookkeeping (`longestTimeStringWidth`) may desync on locale/font changes.
- **Study notes:** Good map for interaction contracts between popup and compact clock; calendar plugin updates propagate through `onAgendaUpdated`.

### `sources/desktop/plasma-workspace/applets/digital-clock/DigitalClock.qml`
- **Purpose:** Compact representation shown in panel/desktop, with adaptive layouts across form factors.
- **Important symbols/config:** `dateFormatter` switch (`short/long/iso/custom`), `timeFormatCorrection()`, `setupLabels()`, `onWheel` timezone cycling (`wheelChangesTimezone`), four `State`s (`horizontalPanel`, `oneLineDate`, `verticalPanel`, `other`), `Clock` bound to `lastSelectedTimezone`.
- **Dependencies:** Plasma private digital-clock module (`TimeZoneUtils`, likely `ClipboardMenu`/`ApplicationIntegration` via context), `org.kde.plasma.clock` for live time, Kirigami/Plasma components for metrics and layout.
- **Integration role:** Primary user-facing clock text rendering; writes config (`lastSelectedTimezone`) and reacts to config changes to keep compact view consistent.
- **Risks:** Regex-based time format manipulation assumes `h...m` structure; lots of “magic” sizing constants; many layout state branches increase regression risk across panel thickness/orientation.
- **Study notes:** `sizehelper`/`fontHelper` pattern is central for fit-to-space behavior; accessibility delegates to tooltip content in `main.qml`.

### `sources/desktop/plasma-workspace/applets/digital-clock/Messages.sh`
- **Purpose:** Translation extraction script.
- **Important symbols/config:** `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; output POT `plasma_applet_org.kde.plasma.digitalclock.pot`.
- **Dependencies:** KDE i18n tooling environment (`$XGETTEXT`, `$podir`).
- **Integration role:** Keeps translatable strings from applet sources in localization pipeline.
- **Risks/study notes:** Simple `find` expression may include unintended files if tree layout changes; relies on environment variables being set by build/l10n tooling.

### `sources/desktop/plasma-workspace/applets/digital-clock/NoTimezoneWarning.qml`
- **Purpose:** Fallback compact UI when no valid timezone is set.
- **Important symbols/config:** `MouseArea` click opens `kcm_clock`; text shown only in horizontal form factor.
- **Dependencies:** Plasma/Kirigami UI modules and `KCM.KCMLauncher`.
- **Integration role:** Loaded by `main.qml` when `currentClock.valid` is false.
- **Risks/study notes:** Message visibility differs by form factor; no explicit accessibility text beyond default control semantics.

### `sources/desktop/plasma-workspace/applets/digital-clock/Tooltip.qml`
- **Purpose:** Tooltip content for current date/time and optional multi-timezone table.
- **Important symbols/config:** `Accessible.name/description` synthesis; `tooltipMaintext`/`tooltipSubtext`; `timeZoneRepeater` doubles model entries to emulate 2-column table; uses `root.dateFormatString`, `root.formatTime`, `root.formatOffset`.
- **Dependencies:** `Clock`, private digital-clock i18n helpers (`TimeZonesI18n`), `ApplicationIntegration` for calendar app hint.
- **Integration role:** Serves both visual tooltip and accessibility text consumed by compact representation.
- **Risks:** Assumes repeater items come in label/value pairs (`count` stepping by 2); cast-based item access can be brittle if delegate type changes.
- **Study notes:** Tooltip doubles as a structured screen-reader summary of all shown time zones.

### `sources/desktop/plasma-workspace/applets/digital-clock/config.qml`
- **Purpose:** Defines configuration category model for plasmoid settings pages.
- **Important symbols/config:** Static categories (Appearance/Calendar/Time Zones) plus dynamic plugin categories from `EventPluginsManager.model`.
- **Dependencies:** Plasma config framework (`ConfigModel`, `ConfigCategory`), calendar plugin manager.
- **Integration role:** Entry point for settings UI tabs; appends/removes plugin-provided config pages at runtime.
- **Risks/study notes:** Dynamic pages depend on plugin metadata fields (`configUi`, `configModule`, `configComponent`); visibility filtered by `enabledCalendarPlugins`.

### `sources/desktop/plasma-workspace/applets/digital-clock/configAppearance.qml`
- **Purpose:** Appearance/time/date formatting settings page.
- **Important symbols/config:** `cfg_*` aliases map UI controls to config keys (`showDate`, `showSeconds`, `displayTimezoneFormat`, `use24hFormat`, font settings, `dateDisplayFormat`); Qt Labs `Platform.FontDialog`.
- **Dependencies:** Kirigami form controls, KConfig authorization checks, KCMLauncher links to clock/region KCMs.
- **Integration role:** Writes keys consumed heavily by `DigitalClock.qml` and tooltip/calendar rendering.
- **Risks:** Two-way config aliasing + manual `onActivated` assignments can drift if options reorder; custom date format relies on user-entered Qt format string validity.
- **Study notes:** Preserves extra font metadata (`boldText`, `fontStyleName`) to keep style fidelity across dialog reopen.

### `sources/desktop/plasma-workspace/applets/digital-clock/configCalendar.qml`
- **Purpose:** Calendar settings page for week behavior and event plugin enablement.
- **Important symbols/config:** `cfg_showWeekNumbers`, `cfg_firstDayOfWeek`; local `EventPluginsManager`; unsaved plugin diff detection (`checkUnsavedChanges()`), explicit `saveConfig()`.
- **Dependencies:** Plasma calendar plugin model, Kirigami/KCM scroll view scaffolding.
- **Integration role:** Controls popup calendar rendering and which agenda data providers are active.
- **Risks:** Manual set-equality check for plugin lists can be order-sensitive depending on source behavior; save path mixes explicit `writeConfig()` with alias-bound fields.
- **Study notes:** Plugin list delegate updates model via `model.checked = checked` (important for QAbstractItemModel-backed delegates).

### `sources/desktop/plasma-workspace/applets/digital-clock/configTimeZones.qml`
- **Purpose:** Time zone management page (select current zone, add/remove zones, wheel behavior).
- **Important symbols/config:** `cfg_lastSelectedTimezone`, `cfg_selectedTimeZones`, `cfg_wheelChangesTimezone`; `TimeZoneModel` + `TimeZoneFilterProxy`; custom footer swap when navigating to selector page.
- **Dependencies:** `org.kde.plasma.workspace.timezoneselector`, private digital-clock module, KCMLauncher to system clock settings.
- **Integration role:** Produces `selectedTimeZones` and active timezone state used by compact/popup/tooltip displays.
- **Risks:** Footer reassignment (`applicationWindow().footer`) is stateful and easy to break; guard logic auto-restores local zone when list emptied (good safety, but implicit behavior).
- **Study notes:** Explicit UX around “hidden duplicate local city” aligns with dedup logic in `main.qml`.

### `sources/desktop/plasma-workspace/applets/digital-clock/main.qml`
- **Purpose:** Root plasmoid item wiring compact/full/tooltip representations and shared formatting helpers.
- **Important symbols/config:** `currentClock` vs `systemClock`; `selectedTimeZonesDeduplicatingExplicitLocalTimeZone()`; `formatTime()` + `formatOffset()`; conditional compact loader (`DigitalClock` vs `NoTimezoneWarning`); `hideOnWindowDeactivate` tied to `pin`.
- **Dependencies:** Plasma shell APIs (`PlasmoidItem`, `contextualActions`), private digital-clock utilities (`TimeZoneUtils`, `ClipboardMenu`), `Clock`.
- **Integration role:** Central contract surface (`root`) consumed by `CalendarView.qml` and `Tooltip.qml`; maintains timezone list invariants.
- **Risks:** Dedup logic intentionally suppresses explicit zone matching current system zone; behavior is subtle and can confuse if changed without matching UI text.
- **Study notes:** `dateFormatString` strips weekday token from locale long date for tooltip subtext; locale assumptions documented in code comments.

### `sources/desktop/plasma-workspace/applets/digital-clock/main.xml`
- **Purpose:** KConfig schema for all persistent applet settings.
- **Important symbols/config:** Defines defaults/types/enums for appearance, date/time formatting, timezone list/selection, calendar options, plugin enablement, popup pinning.
- **Dependencies:** KDE KConfigXT (`kcfg`) schema consumption by plasmoid config system.
- **Integration role:** Single source of truth for `Plasmoid.configuration.*` keys referenced throughout QML.
- **Risks:** Enum order must stay aligned with UI combo indices and code `switch` statements; changing defaults impacts existing/new user behavior.
- **Study notes:** `use24hFormat` uses tri-state semantics (`12h`, `region default`, `24h`) mapped numerically in UI/code.

### `sources/desktop/plasma-workspace/applets/digital-clock/metadata.json`
- **Purpose:** Plugin metadata and localization payload for Plasma discovery/catalog.
- **Important symbols/config:** `KPlugin` identity (`Name`, `Description`, `Category`, `Icon`, `BugReportUrl`, `License`), `X-Plasma-API-Minimum-Version: 6.0`, provided capabilities (`org.kde.plasma.time`, `org.kde.plasma.date`).
- **Dependencies:** Plasma plugin loader and metadata consumers.
- **Integration role:** Enables shell to list/load the applet, show translated names/descriptions, and categorize capabilities.
- **Risks/study notes:** Metadata drift (ID/name/capabilities) can affect discoverability/compatibility; large translation blocks are data-only and should not be hand-edited casually.

