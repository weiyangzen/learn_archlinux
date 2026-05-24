# Research: sources/desktop/powerdevil/po/he/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013264-d780f2ce69ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/he/kcm_mobile_power.po`
- **Purpose:** Hebrew localization for the Plasma Mobile power KCM (battery info, device battery types, screen timeout, suspend timing, power profile labels).
- **Important symbols/configuration:** Uses contextualized strings (`msgctxt`) for profile options and sentence fragments, plus runtime placeholders like `%1 %` and `%1%`.
- **Dependencies:** String keys come from `mobilepower.cpp`, `PowerProfileModel.cpp`, and mobile QML pages (`BatteryPage.qml`, `Graph.qml`, `main.qml`).
- **Integration role:** Provides end-user Hebrew text for mobile power settings UI and battery detail views.
- **Risks:** Placeholder/spacing correctness in RTL (`%1 %` vs `%1%`), consistency of repeated terms like “Never,” and context-sensitive fragments that can read awkwardly if reused outside intended sentence structure.
- **Study notes:** Good file to baseline shared terminology with desktop PowerDevil files (`Power Save`, `Balanced`, `Performance`).

### `sources/desktop/powerdevil/po/he/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Hebrew localization for desktop PowerDevil configuration UI, especially profile behavior on AC/battery/low-battery and advanced battery policy controls.
- **Important symbols/configuration:** Heavy use of `msgctxt`, accessibility labels, accelerator markers (`&`), and pluralized time units with Hebrew 4-form plural rules (`nplurals=4`).
- **Dependencies:** Backed by C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) plus QML config screens (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** Drives text for critical config flows: suspend policy, lid/power-button actions, brightness timeouts, charge limits, and run-script conditions.
- **Risks:** Long strings (some explicitly marked length-sensitive), plural-form correctness, accelerator collisions in Hebrew UI, and placeholder ordering in quoted state labels (`"%1"`).
- **Study notes:** Contains many obsolete `#~` entries, useful for understanding past UX/wording changes and migration history.

### `sources/desktop/powerdevil/po/he/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Hebrew localization for the Plasma battery/power tray applet.
- **Important symbols/configuration:** Includes battery status text, inhibition/override messages, power profile labels, app-request pluralization, and accessibility/regulatory phrasing.
- **Dependencies:** QML components such as `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, and applet `main.qml`.
- **Integration role:** User-facing runtime status, tooltips, action labels, and error messages for battery state, sleep/lock blocking, and power profile selection.
- **Risks:** High semantic sensitivity (block/unblock wording), pluralized app-count messages, and placeholder preservation (`%1`, `%2`). Metadata shows `POT-Creation-Date` newer than `PO-Revision-Date`, suggesting possible untranslated upstream additions.
- **Study notes:** Strong source for policy semantics (“manual block” vs app block) and how profile requests are explained to users.

### `sources/desktop/powerdevil/po/he/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Hebrew localization for Brightness & Color applet (display brightness, keyboard backlight/color, Night Light, dark mode toggle).
- **Important symbols/configuration:** Uses level/status taxonomies (`Off/Low/Medium/High`, Night Light phases), plus `%1%`, `%1K`, and scheduled-time placeholders.
- **Dependencies:** QML files including `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, and applet `main.qml`.
- **Integration role:** Supplies status-line and control text for quick settings popup and panel tooltip behavior.
- **Risks:** Placeholder ordering must stay exact for mixed display-name/percentage strings; interaction hint strings (e.g., middle-click actions) are easy to mistranslate and can mislead users.
- **Study notes:** Compact but important for UX correctness because most strings are short, stateful, and shown frequently.

### `sources/desktop/powerdevil/po/he/plasma_runner_powerdevil.po`
- **Purpose:** Hebrew localization for the KRunner PowerDevil runner (power/suspend/brightness commands).
- **Important symbols/configuration:** Keyword strings (some requiring trailing spaces), command templates (`screen brightness <percent value>`), and action/result descriptions.
- **Dependencies:** `PowerDevilRunner.cpp` command parsing and match presentation.
- **Integration role:** Affects discoverability and usability of power actions via launcher search.
- **Risks:** Keyword translations are behavior-critical; trailing-space keywords and placeholder syntax are easy to break. `PO-Revision-Date` predates the POT date by a long margin, so update drift is likely.
- **Study notes:** Commented-out obsolete entries indicate prior support for power-profile runner commands and evolution of query syntax.

### `sources/desktop/powerdevil/po/he/powerdevil.po`
- **Purpose:** Main Hebrew catalog for PowerDevil daemon/core: notifications, action labels, global shortcuts, and app metadata/about text.
- **Important symbols/configuration:** Covers shortcut category/action names, battery warnings/critical countdown actions, AC/battery transition notices, and translated credits/translator fields.
- **Dependencies:** Broad C++ surface (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agents, controllers).
- **Integration role:** Central localization layer for daemon runtime messaging across notifications, controls, and system integration points.
- **Risks:** Consistency across many modules/files, correctness of urgency/action wording (shutdown/hibernate/sleep), and placeholder integrity for device names and percentages.
- **Study notes:** Appears actively maintained (`PO-Revision-Date` aligned with POT date), making it a useful anchor for current preferred terminology.

