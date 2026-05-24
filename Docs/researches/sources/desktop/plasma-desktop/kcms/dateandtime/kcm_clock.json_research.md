# Research: sources/desktop/plasma-desktop/kcms/dateandtime/kcm_clock.json

Source group: `group-011868-2e73726cf35b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/dateandtime/CMakeLists.txt`
- **Purpose:** Builds the Date & Time KCM plugin module (`kcm_clock`) and wires UI, DBus interface generation, and install target.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcmkclock"`, `kcm_clock_PART_SRCS`, `ki18n_wrap_ui(...)`, `qt_add_dbus_interface(... timedated1.xml ...)`, `add_subdirectory(ui)`, plugin install path under `plasma/kcms/systemsettings_qwidgets`.
- **Dependencies:** Qt (`DBus`, `Quick`, `QuickWidgets`) and KF6 (`KCMUtils`, `I18n`, `I18nLocaleData`, `KIO*`, `Svg`, etc.).
- **Integration role:** Produces loadable KCModule backend/frontend binary and ensures generated DBus wrapper (`timedated_interface`) is compiled into it.
- **Risks:** Hardcoded install destination and runtime dependency on QML/resources from `ui` and `qrc:/kcm/kcm_clock/main.qml`; packaging mistakes can break timezone tab.

### `sources/desktop/plasma-desktop/kcms/dateandtime/Messages.sh`
- **Purpose:** i18n extraction script for this KCM.
- **Important symbols/config:** `$EXTRACTRC *.ui >> rc.cpp` and `$XGETTEXT *.cpp -o $podir/kcmkclock.pot`.
- **Dependencies:** KDE translation tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Generates POT entries from UI XML and C++ strings, matching translation domain usage.
- **Risks:** Only scans `*.ui` and `*.cpp` in this directory; strings in QML/resource files are not covered here.

### `sources/desktop/plasma-desktop/kcms/dateandtime/dateandtime.ui`
- **Purpose:** Designer-defined widget layout for Date/Time and Time Zone tabs.
- **Important symbols/config:** `QTabWidget` with tabs `"Date and Time"` and `QQuickWidget timezoneViewer`; controls `setDateTimeAuto`, `KDatePicker cal`, `QWidget timeBox`.
- **Dependencies:** Custom widgets `KDatePicker`, `KSeparator`, `QQuickWidget`.
- **Integration role:** Base UI scaffold used by `Dtime`; `timeBox` is filled at runtime with analog clock + `QTimeEdit`; timezone tab content is QML-driven.
- **Risks:** Auto-connection disables `cal` and `timeBox` when NTP auto toggle is on, so logic relies on this UI behavior; timezone tab depends on runtime QML source being valid.

### `sources/desktop/plasma-desktop/kcms/dateandtime/dtime.cpp`
- **Purpose:** Implements `Dtime` UI behavior and `Kclock` analog clock rendering/caching.
- **Important symbols/config:** `Dtime::load()`, `set_time()`, `changeDate()`, `timeout()`, `selectedTimeZone` property; DBus access via `OrgFreedesktopTimedate1Interface`; `timezoneViewer->setSource("qrc:/kcm/kcm_clock/main.qml")`; `Kclock` cache modes `RepaintNone/RepaintAll/RepaintHands`.
- **Dependencies:** Qt Widgets/Quick/QML/DBus/TimeZone; KDE i18n/localized context; KSvg theme assets (`widgets/clock`, desktop theme from `plasmarc`).
- **Integration role:** Bridges UI state to module save logic (`timeChanged`, `selectedTimeZoneChanged`) and presents both classic widget editing and QML timezone selection.
- **Risks:** `ontimeout` is used as guard before explicit initialization in constructor; behavior depends on header/default state. `load()` reads timezone from DBus into local variable but uses `currentZone()` instead. Rendering assumes specific SVG element names (`ClockFace`, `HourHand`, etc.), so theme asset incompatibility can degrade display.

### `sources/desktop/plasma-desktop/kcms/dateandtime/dtime.h`
- **Purpose:** Declares `Dtime` controller widget and `Kclock` drawing widget.
- **Important symbols/config:** `Q_PROPERTY(QString selectedTimeZone ...)`; signals `timeChanged(bool)` and `selectedTimeZoneChanged(bool)`; `ntpEnabled()` and `userTime()` accessors; repaint cache enum in `Kclock`.
- **Dependencies:** `ui_dateandtime.h`, Qt widgets/event/time classes, `KDatePicker`, KSvg forward declarations.
- **Integration role:** Contract consumed by `main.cpp` KCModule for load/save lifecycle and apply-state tracking.
- **Risks:** Several fields/method declarations appear legacy in provided code (`findNTPutility`, `ntpUtility`, `timeServer`, `BufI`, `refresh`, `tab` in module header) and may increase maintenance confusion if truly unused.

### `sources/desktop/plasma-desktop/kcms/dateandtime/kcm_clock.json`
- **Purpose:** Plugin metadata for KCM discovery, labeling, categorization, and search indexing.
- **Important symbols/config:** `KPlugin` block (`Name`, `Description`, `Icon`, `BugReportUrl`), `X-DocPath`, `X-KDE-Keywords` (many locales), parent category `regionalsettings`, weight `30`.
- **Dependencies:** KDE plugin loader/System Settings metadata conventions.
- **Integration role:** Controls how module appears in System Settings and how users find it via keyword search across languages.
- **Risks:** Large localized keyword surface is easy to drift/stale; metadata mismatch with functionality can hurt discoverability or docs linkage.

### `sources/desktop/plasma-desktop/kcms/dateandtime/main.cpp`
- **Purpose:** KCModule entrypoint and save/load orchestration for Date & Time settings.
- **Important symbols/config:** `K_PLUGIN_CLASS_WITH_JSON(KclockModule, "kcm_clock.json")`; `setAuthActionName("org.freedesktop.timedate1.set-time")`; `timedatedSave()` DBus sequence `SetNTP` -> optional `SetTime` -> optional `SetTimezone`.
- **Dependencies:** KCModule framework, DBus `org.freedesktop.timedate1`, `Dtime` widget.
- **Integration role:** Connects UI dirty-state signals to `setNeedsSave`, performs privileged writes via timedated, emits session signal `/org/kde/kcmshell_clock` `"clockUpdated"` on success.
- **Risks:** Correctness depends on strict call ordering (explicitly documented in code) to avoid timedated parallel-processing errors. AccessDenied handling suppresses popup but still logs warning; user feedback may be subtle in auth-failure scenarios.

### `sources/desktop/plasma-desktop/kcms/dateandtime/main.h`
- **Purpose:** Declares `KclockModule` KCModule wrapper API.
- **Important symbols/config:** overrides `save()` and `load()`, private helper `timedatedSave()`, members `Dtime *dtime`, `QTabWidget *tab`.
- **Dependencies:** `KCModule`.
- **Integration role:** Thin interface between plugin framework and module implementation.
- **Risks:** `tab` member is declared but not used in provided implementation, indicating possible leftover API state.

### `sources/desktop/plasma-desktop/kcms/dateandtime/timedated1.xml`
- **Purpose:** DBus introspection spec used to generate Qt DBus proxy for `org.freedesktop.timedate1`.
- **Important symbols/config:** Read properties (`Timezone`, `CanNTP`, `NTP`, `TimeUSec`, etc.) and mutators (`SetTime`, `SetTimezone`, `SetLocalRTC`, `SetNTP`).
- **Dependencies:** `qt_add_dbus_interface` codegen in CMake; systemd timedated DBus service semantics.
- **Integration role:** Defines the typed API consumed in `Dtime::load()` and `KclockModule::timedatedSave()`.
- **Risks:** Signature mismatch vs runtime service would break calls; property names map to generated C++ accessors with transformed casing, which can be non-obvious when maintaining call sites.

### Study Notes
- The module is a hybrid UI: QWidget controls for date/time + QML timezone viewer.
- Persisted writes are centralized in `main.cpp`; `Dtime` mostly tracks staged UI state.
- DBus/polkit path is the critical behavior boundary; rendering/theme code is mostly presentation.
- Cleanup candidates for future audit: potentially uninitialized/legacy members and unused declarations visible in provided snippets.

