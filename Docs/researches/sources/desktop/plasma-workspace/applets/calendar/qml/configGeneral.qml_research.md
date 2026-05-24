# Research: sources/desktop/plasma-workspace/applets/calendar/qml/configGeneral.qml

Source group: `group-012430-c92a99b81802`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/applets/calendar/qml/config.qml`

- **Purpose**: Declares the applet’s configuration model and exposes a single settings category (`General`) that loads `configGeneral.qml`.
- **Important symbols/configuration**:  
  - `ConfigModel` and one `ConfigCategory` with:
  - `name: i18n("General")`
  - `icon: "preferences-desktop-plasma"`
  - `source: "configGeneral.qml"`
- **Dependencies**: `QtQuick`, `org.kde.plasma.configuration` (for `ConfigModel`/`ConfigCategory`).
- **Integration role**: Entry point for Plasma’s config UI routing; tells the shell which config page(s) to show.
- **Risks**: Minimal logic here; main risk is mismatch/rename of `configGeneral.qml` causing broken settings page load.
- **Study notes**: This file is structural metadata, not behavior-heavy; real setting bindings live in `configGeneral.qml` and are consumed in `main.qml`.

## `sources/desktop/plasma-workspace/applets/calendar/qml/configGeneral.qml`

- **Purpose**: Implements the “General” settings page for the calendar applet.
- **Important symbols/configuration**:
  - Root `KCM.SimpleKCM` (`id: root`).
  - `property alias cfg_showWeekNumbers: showWeekNumbers.checked` binds checkbox state to config key.
  - `property string cfg_compactDisplay` stores compact icon display mode.
  - `CheckBox` labeled “Show week numbers”.
  - Two `RadioButton`s mapping compact mode:
  - `"d"` = show day of month.
  - `"w"` = show week number.
  - `onCheckedChanged` writes selected mode back to `root.cfg_compactDisplay`.
- **Dependencies**: `QtQuick`, `QtQuick.Controls`, `org.kde.kirigami` (`FormLayout`, `FormData`), `org.kde.kcmutils`.
- **Integration role**: Produces/edits configuration values read later via `Plasmoid.configuration.*` in `main.qml`.
- **Risks**:
  - Sentinel string values (`"d"`, `"w"`) are implicit contract; drift with display logic in `main.qml` would break behavior.
  - Label text “Calendar version:” appears semantically odd for week-number toggle (possible UX/i18n wording issue).
- **Study notes**: `cfg_*` naming is a KCM/Plasma pattern for automatic config binding; verify default of `cfg_compactDisplay` in metadata/config schema elsewhere.

## `sources/desktop/plasma-workspace/applets/calendar/qml/main.qml`

- **Purpose**: Main applet UI and behavior for compact tray icon + expanded month calendar view.
- **Important symbols/configuration**:
  - `PlasmoidItem` root with `switchWidth/Height`, tooltip texts from current date/time.
  - `Clock { id: clockSource }` as live date/time source.
  - `compactRepresentation`: custom `MouseArea` + `KSvg.SvgItem` icon overlay with month/day-or-week text.
  - Compact text mode reads `Plasmoid.configuration.compactDisplay`; if `"w"` uses `Plasmoid.weekNumber(d)`, else formats date.
  - `fullRepresentation`: `MonthView` with:
  - `today: clockSource.dateTime`
  - `showWeekNumbers: Plasmoid.configuration.showWeekNumbers`
  - Dynamic minimum width depends on `showWeekNumbers`.
- **Dependencies**: QtQuick/Layouts, Plasma APIs (`org.kde.plasma.plasmoid`, `org.kde.plasma.clock`, `org.kde.plasma.components`), Kirigami units, KSvg rendering, `org.kde.plasma.workspace.calendar` (`MonthView`).
- **Integration role**:
  - Consumes settings authored in config KCM (`compactDisplay`, `showWeekNumbers`).
  - Bridges live time source to both compact badge display and expanded calendar.
  - Uses explicit custom compact UI due to framework limitation (commented TODO).
- **Risks**:
  - Tooltip date-format regex assumes locale `LongFormat` places weekday at start/end; nonconforming locales may produce awkward subtitle formatting.
  - Hardcoded black text on icon assumes white background asset; theme/icon changes could hurt contrast/accessibility.
  - Custom compact overlay is workaround-dependent; upstream compact representation changes may require refactor.
  - `compactDisplay` values beyond expected set may lead to unintended `Qt.formatDate` output.
- **Study notes**:
  - Good cross-file contract point: `cfg_compactDisplay` (`"d"/"w"`) and `cfg_showWeekNumbers` flow directly into UI branches.
  - Width heuristic in expanded view is tied to week-number column presence; useful for understanding sizing behavior regressions.

