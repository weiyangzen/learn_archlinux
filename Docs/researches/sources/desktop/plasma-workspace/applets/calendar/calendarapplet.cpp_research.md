# Research: sources/desktop/plasma-workspace/applets/calendar/calendarapplet.cpp

Source group: `group-012429-f62a3b239b20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/plasma-workspace/applets/calendar/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/calendar/CMakeLists.txt)
- **Purpose:** Build definition for the Plasma Calendar applet plugin (`org.kde.plasma.calendar`).
- **Important symbols/configuration:** `plasma_add_applet(...)` declares QML sources (`main.qml`, `config.qml`, `configGeneral.qml`), C++ source (`calendarapplet.cpp`), and packaged resources (`main.xml`, `mini-calendar.svgz`); `target_link_libraries(... Plasma::Plasma)` links Plasma framework API.
- **Dependencies:** KDE Plasma CMake macros and `Plasma::Plasma` target; implicit Qt/QML toolchain via macro.
- **Integration role:** Entry point for compiling/packaging this applet into Plasma’s plugin ecosystem with plugin ID `org.kde.plasma.calendar`.
- **Risks:** Build/runtime breakage if listed QML/resources drift from actual files; plugin ID must stay aligned with metadata/plugin loading expectations.
- **Study notes:** Inspect the macro implementation to confirm auto-generated targets, install paths, and whether `main.xml` is used for KConfig codegen or packaged raw.

## [sources/desktop/plasma-workspace/applets/calendar/Messages.sh](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/calendar/Messages.sh)
- **Purpose:** Translation extraction script for this applet.
- **Important symbols/configuration:** Runs `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; outputs POT at `$podir/plasma_applet_org.kde.plasma.calendar.pot`.
- **Dependencies:** KDE localization tooling environment (`XGETTEXT`, `podir` vars), `find`, shell.
- **Integration role:** Feeds i18n pipeline with translatable strings from UI/QML/C++.
- **Risks:** Uses backticks and unquoted `find` expansion, which can be fragile with unusual filenames; misses strings in non-listed extensions.
- **Study notes:** Verify CI/l10n jobs invoke this script and that domain naming matches translation catalog expectations.

## [sources/desktop/plasma-workspace/applets/calendar/calendarapplet.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/calendar/calendarapplet.cpp)
- **Purpose:** Minimal C++ backend class for the Calendar applet.
- **Important symbols/configuration:** `CalendarApplet` ctor delegates to `Plasma::Applet`; `weekNumber(const QDateTime&)` returns `dateTime.date().weekNumber()`; `K_PLUGIN_CLASS_WITH_JSON(CalendarApplet, "metadata.json")` registers plugin class using metadata.
- **Dependencies:** `Plasma::Applet`, `QDateTime`, KDE plugin macro machinery, MOC-generated code.
- **Integration role:** Exposes a Q_INVOKABLE helper to QML and binds C++ plugin class to `metadata.json`.
- **Risks:** Week number behavior is entirely Qt semantics; caller-provided `QDateTime` date/timezone context can affect results near day boundaries; very thin class means most behavior lives elsewhere (likely QML).
- **Study notes:** Trace where QML calls `weekNumber` and whether localized/non-ISO week rules are expected.

## [sources/desktop/plasma-workspace/applets/calendar/calendarapplet.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/calendar/calendarapplet.h)
- **Purpose:** Header declaring the applet backend type.
- **Important symbols/configuration:** `class CalendarApplet : public Plasma::Applet`, `Q_OBJECT`, `Q_INVOKABLE int weekNumber(...) const`.
- **Dependencies:** Plasma Applet API; Qt meta-object system.
- **Integration role:** Defines the C++/QML interface boundary for this applet.
- **Risks:** Interface is intentionally narrow; adding behavior later may require ABI/API care depending on plugin loading assumptions.
- **Study notes:** Confirm whether additional invokables/properties are provided in QML-side wrappers instead of C++.

## [sources/desktop/plasma-workspace/applets/calendar/main.xml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/calendar/main.xml)
- **Purpose:** KConfigXT schema for applet settings.
- **Important symbols/configuration:** Group `Agenda` with entries:
  - `startOfWorkingDay` (int, default `9`)
  - `endOfWorkingDay` (int, default `17`)
  - `showWeekNumbers` (Bool, default `false`)
  - `compactDisplay` (String, default `d`)
- **Dependencies:** KDE KConfig schema format (`kcfg`).
- **Integration role:** Defines persisted configuration keys consumed by applet UI/runtime.
- **Risks:** No explicit validation constraints in schema (e.g., hour ranges, start <= end, allowed enum set for `compactDisplay`), so correctness depends on UI/runtime checks.
- **Study notes:** Locate consumers of `compactDisplay` to decode valid values and ensure migration/backward compatibility handling.

## [sources/desktop/plasma-workspace/applets/calendar/metadata.json](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/calendar/metadata.json)
- **Purpose:** Plasma plugin metadata manifest (identity, compatibility, localization, discoverability).
- **Important symbols/configuration:**  
  - `KPlugin` block: name/description (highly localized), authors, bug URL, category, icon, website, license.  
  - `FormFactors`: `tablet`, `handset`, `desktop`.  
  - `X-Plasma-API-Minimum-Version`: `6.0`.  
  - `X-Plasma-Provides`: `org.kde.plasma.date`.
- **Dependencies:** Plasma plugin loader/metadata parser and applet discovery mechanisms.
- **Integration role:** Controls how the applet is exposed to shell/widget chooser, compatibility gating, and virtual capability provisioning (`org.kde.plasma.date`).
- **Risks:** Metadata drift (plugin ID/capabilities/API min version) can break discovery or compatibility; large translated fields increase maintenance burden.
- **Study notes:** Cross-check capability `org.kde.plasma.date` consumers to understand why this applet is selected/resolved in broader Plasma components.

## [sources/desktop/plasma-workspace/applets/calendar/mini-calendar.svgz](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/calendar/mini-calendar.svgz)
- **Purpose:** Compressed SVG resource asset bundled with the applet.
- **Important symbols/configuration:** Binary `.svgz` content; referenced in CMake `RESOURCES`.
- **Dependencies:** Qt/KDE resource loading and SVG rendering support.
- **Integration role:** Provides visual asset(s) for calendar UI/theme rendering.
- **Risks:** Binary/compressed asset is hard to diff/review; accessibility/theming details are not visible without decompression; potential rendering differences across SVG engines/themes.
- **Study notes:** Decompress for audit (`gzip -dc`) and inspect SVG IDs/colors/sizing to verify theme-awareness and high-DPI behavior.

