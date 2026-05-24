# Research: sources/desktop/powerdevil/po/sa/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013307-9779c3321bd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/po/sa/kcm_mobile_power.po`
**Purpose:** Sanskrit localization for Plasma Mobile power KCM (battery info, screen timeout, suspend, power profile UI).  
**Important symbols/configuration:** PO header targets `plasma-mobile`; `Plural-Forms: nplurals=2; plural=(n>2);`; strings mapped from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`).  
**Dependencies:** KDE i18n/Gettext pipeline, KI18n runtime loading, upstream C++/QML ids and contexts (`msgctxt`).  
**Integration role:** Supplies user-facing text for mobile battery/device list, charge state, technology labels, timeout dropdowns, and profile selector.  
**Risks:** Multiple untranslated entries (`Power Save`, `Balanced`, `Performance`, `Power Profile`, `Power profile`); some awkward/possibly truncated translations (`Vendor` -> `व`), formatting artifacts (`%1 % .`, `(... ) .`) can surface in UI.  
**Study notes:** Prioritize completion of profile-related strings and placeholder-format QA (`%1`, `%1%`, sentence fragments used as composable UI parts).

### FILE: `sources/desktop/powerdevil/po/sa/kcm_powerdevilprofilesconfig.po`
**Purpose:** Sanskrit localization for desktop Power Management configuration KCM (global thresholds, per-profile behavior, scripts, brightness, sleep modes).  
**Important symbols/configuration:** Broad coverage of models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) plus large QML config surfaces (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`).  
**Dependencies:** PowerDevil KCM modules, QML accessibility labels, pluralized duration units, action/profile enums.  
**Integration role:** Text layer for most advanced settings screens, including critical-battery action, charge limits, script triggers, and related-settings deep links.  
**Risks:** Several `#, fuzzy` entries where source meaning changed (notably standby→hibernate subtitle); untranslated strings remain (e.g., energy-consumption warnings, `Screen Locking`); wording inconsistencies in technical labels may reduce clarity.  
**Study notes:** Reconcile all fuzzy entries against current msgids; verify accessibility/context strings (`@accessible:*`, `@info:*`) and critical-action labels for correctness since these affect safety flows.

### FILE: `sources/desktop/powerdevil/po/sa/plasma_applet_org.kde.plasma.battery.po`
**Purpose:** Sanskrit localization for Plasma battery applet UI (status, inhibition controls, power profile controls, contextual messages).  
**Important symbols/configuration:** Strings from `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; includes plural forms and many accessibility-only status messages.  
**Dependencies:** Applet state machine for charging/inhibition/profile requests; app-provided inhibit reasons; power-profiles-daemon/TLP detection text.  
**Integration role:** Primary tray/popup messaging for battery percentage/time, manual block of sleep/lock, and profile mode selection/explanations.  
**Risks:** Multiple `fuzzy` and untranslated entries (e.g., some inhibition reason variants, `Allow` button); high sensitivity because these strings describe behavioral blocking and energy-impact notices (including EU-related phrasing).  
**Study notes:** Validate inhibit-state permutations (`sleep`, `screen locking`, both) and action labels (`Unblock`/`Allow`) to prevent user misoperation.

### FILE: `sources/desktop/powerdevil/po/sa/plasma_applet_org.kde.plasma.brightness.po`
**Purpose:** Sanskrit localization for Brightness & Color applet (display brightness, keyboard backlight/color, Night Light, dark mode toggle).  
**Important symbols/configuration:** QML sources `BrightnessItem`, `NightLightItem`, `DarkModeItem`, `PopupDialog`, `main.qml`; includes phase/status strings and `%1K` temperature placeholder.  
**Dependencies:** Brightness controllers, Night Light scheduler, theme toggle integration, applet menu actions.  
**Integration role:** User-visible status and controls in tray popup for light/temperature/theme behavior.  
**Risks:** Untranslated entries remain (`Dark Mode`, `Switch to %1`, `Theme`, some config action text); one fuzzy applet title entry; inconsistent terminology may weaken UX coherence.  
**Study notes:** Focus on dark-mode/theme vocabulary alignment and Night Light status/transition readability.

### FILE: `sources/desktop/powerdevil/po/sa/plasma_runner_powerdevil.po`
**Purpose:** Sanskrit localization for PowerDevil KRunner plugin keywords and action descriptions.  
**Important symbols/configuration:** Keyword msgctxt lines (`power`, `suspend`, `hibernate`, `screen brightness <percent value>`, trailing-space keywords like `screen brightness ` / `dim screen `).  
**Dependencies:** KRunner query matching, PowerDevil suspend/brightness actions, placeholder parsing for percent values.  
**Integration role:** Enables discoverable command-style power actions via launcher search.  
**Risks:** Keyword translation quality directly affects matchability/usability; trailing-space keywords are fragile if edited incorrectly; mixed transliteration may confuse users.  
**Study notes:** Preserve exact placeholder and trailing-space semantics; test localized query triggers end-to-end.

### FILE: `sources/desktop/powerdevil/po/sa/powerdevil.po`
**Purpose:** Core Sanskrit localization for PowerDevil daemon notifications, shortcut names, device labels, and runtime warnings.  
**Important symbols/configuration:** Covers bundled actions (`dpms`, `handlebuttonevents`, `keyboardbrightnesscontrol`, `powerprofile`), core events (`powerdevilcore.cpp`), app metadata (`powerdevilapp.cpp`), brightness agent shortcuts.  
**Dependencies:** Daemon runtime events (AC/battery transitions, low/critical battery timers), notification actions (`Shut Down Now`, `Hibernate Now`, `Cancel`), global shortcut registration.  
**Integration role:** Main system-level text surface for power policy feedback and intervention prompts across KDE desktop.  
**Risks:** Some `fuzzy` and untranslated entries remain (e.g., generic low-battery sentence); inconsistent terminology across mouse/keyboard/phone battery warnings; notification clarity is safety-critical.  
**Study notes:** Prioritize critical-path messages (low/critical battery, timed shutdown/suspend prompts) and consistency across device-type alerts and shortcut labels.

