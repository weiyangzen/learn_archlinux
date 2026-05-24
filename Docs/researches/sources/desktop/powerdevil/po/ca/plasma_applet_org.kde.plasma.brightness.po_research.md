# Research: sources/desktop/powerdevil/po/ca/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013240-816a54de5085`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/po/ca/kcm_mobile_power.po`
- **Purpose**: Catalan localization for the **mobile power KCM** UI (battery info, device battery list, screen/suspend timers, power profile picker).
- **Important symbols/config**: Standard PO header; `Plural-Forms: nplurals=2; plural=n != 1;`; many `%1` placeholders; contextual keys via `msgctxt` (notably power-profile labels and sentence fragments like “Dim screen after”).
- **Dependencies**: Strings are consumed from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`).
- **Integration role**: Supplies translated labels for mobile-facing power settings and battery telemetry display in KDE PowerDevil.
- **Risks**: Fragmented sentence construction (“…after”) can break grammar if upstream order changes; placeholder/percent formatting must stay exact (`%1%` vs `%1 %`).
- **Study notes**: Verify consistency of battery-state terms (“Charging/Discharging/Not charging”) against other PowerDevil catalogs to avoid user-visible terminology drift.

### FILE: `sources/desktop/powerdevil/po/ca/kcm_powerdevilprofilesconfig.po`
- **Purpose**: Catalan localization for the **main Power Management KCM** and advanced profile configuration dialogs.
- **Important symbols/config**: Heavy use of `msgctxt` for accessibility and UI semantics (`@label`, `@accessible:name`, `@info:status`); pluralized duration units; accelerator markers enabled via `X-Accelerator-Marker: &`.
- **Dependencies**: Backed by C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) and multiple QML forms (`GlobalConfig.qml`, `ProfileConfig.qml`, `RunScriptEdit.qml`, etc.).
- **Integration role**: Covers critical battery actions, charge limits, suspend/display policies, power-button/lid behavior, script hooks, and cross-links to other KCM pages.
- **Risks**: Very high placeholder/context density (`%1`, quoted state names, plural forms) makes regression likely during upstream string edits; long labels have explicit length cautions and can overflow narrow UI.
- **Study notes**: Prioritize QA on “unsupported action” warning strings and run-condition/script text, since these are safety/behavior-critical and context-sensitive.

### FILE: `sources/desktop/powerdevil/po/ca/plasma_applet_org.kde.plasma.battery.po`
- **Purpose**: Catalan localization for the **Plasma Battery/Power applet** popup, compact state text, inhibition controls, and power-profile messaging.
- **Important symbols/config**: Uses singular/plural notifications, many `%1/%2` placeholders, accessibility-only messages, and KUIT markup (`<nl/>`, `<command>`).
- **Dependencies**: QML components include `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`.
- **Integration role**: User-facing real-time power status layer: battery state/time, sleep/screen-lock inhibition mediation, profile switching, thermal/lap-detection warnings.
- **Risks**: Semantics are subtle (blocked vs prevented vs allowed); mistranslation can invert control meaning. There is a **POT/PO recency gap** (template newer than translation revision), so untranslated/new strings are a maintenance risk.
- **Study notes**: Validate consistency for “sleep vs suspend” terminology and inhibition-action verbs (`Unblock`, `Allow`) because they directly affect user decisions.

### FILE: `sources/desktop/powerdevil/po/ca/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose**: Catalan localization for the **Brightness & Color applet** (display brightness, keyboard backlight/color, dark mode toggle, Night Light status/actions).
- **Important symbols/config**: Contextual status vocabulary (“Suspended/Unavailable/Not enabled/On”); `%1%`, `%1K`, `%1` time placeholders; configure-entry labels used in menus and popup.
- **Dependencies**: QML files `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`.
- **Integration role**: Presents and controls visual comfort settings integrated with PowerDevil and desktop theme/night-color systems.
- **Risks**: Time/phase messages are state-machine-like; incorrect tense or swapped day/night text can mislead users. Temperature format spacing (`%1 K` vs `%1K`) must match intended UI style.
- **Study notes**: Check terminology alignment between quick status line and detailed popup labels to avoid duplicate-but-different phrasing.

### FILE: `sources/desktop/powerdevil/po/ca/plasma_runner_powerdevil.po`
- **Purpose**: Catalan localization for the **KRunner PowerDevil runner** (power/suspend actions plus brightness command parsing hints).
- **Important symbols/config**: Contains keyword strings that function as triggers (`power`, `suspend`, `screen brightness `, `dim screen `); includes placeholder-form command pattern (`<percent value>`).
- **Dependencies**: `PowerDevilRunner.cpp` command matching/help text and action labels.
- **Integration role**: Bridges natural-language runner queries to power actions and brightness adjustments.
- **Risks**: This catalog appears relatively old vs template date; stale keyword translations can reduce discoverability. Trailing-space keywords are fragile and must remain exact.
- **Study notes**: Audit runner keywords for search effectiveness in Catalan, especially alternate phrasing users are likely to type.

### FILE: `sources/desktop/powerdevil/po/ca/powerdevil.po`
- **Purpose**: Core Catalan localization for the **PowerDevil daemon/system service** (notifications, shortcuts, device labels, critical battery workflows, app metadata).
- **Important symbols/config**: Broad domain coverage across actions/controllers/core; includes safety-critical countdown actions (“Shut Down Now”, “Hibernate Now”, “Sleep Now”), `%1` battery/device placeholders, shortcut category naming.
- **Dependencies**: C++ backend files such as `powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled action modules, brightness agents/controllers.
- **Integration role**: Primary runtime text surface for system power events and global shortcut/action labels used across Plasma.
- **Risks**: High consequence if mistranslated (critical battery prompts, immediate actions). Placeholder/device-name grammar must remain robust for many hardware classes.
- **Study notes**: Focus review on low/critical battery notification wording and action-button clarity, since these are user safety and data-loss prevention paths.

