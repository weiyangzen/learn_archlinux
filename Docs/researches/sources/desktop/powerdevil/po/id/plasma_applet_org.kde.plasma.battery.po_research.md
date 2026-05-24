# Research: sources/desktop/powerdevil/po/id/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013271-943d1b9fd156`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/id/kcm_mobile_power.po`
- **Purpose**: Indonesian localization for the mobile/battery KCM UI (`kcm_mobile_power`) covering battery info pages, power profile labels, and screen/suspend timing controls.
- **Important symbols/config**: PO header (`Language: id`, `Plural-Forms: nplurals=2; plural=(n != 1);`), many entries sourced from `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/*.qml`.
- **Dependencies**: KDE i18n/Gettext pipeline; runtime strings come from PowerDevil QML/C++ modules referenced in `#:` comments.
- **Integration role**: Supplies end-user text in System Settings/mobile power pages (battery technology labels, charge state, profile selector, timeout sentence fragments).
- **Risks**: Contains `fuzzy` entries and many untranslated `msgstr ""`; one clear mismatch (`"30 min"` currently translated as `"10 mnt"`), which can cause incorrect UI text.
- **Study notes**: Prioritize fixing fuzzy/time-unit strings and filling missing profile/battery-page translations; re-run merge against recent POT (`2026-03-08`) since PO revision is much older (`2022-03-18`).

### `sources/desktop/powerdevil/po/id/kcm_powerdevilprofilesconfig.po`
- **Purpose**: Indonesian localization for advanced PowerDevil profile/config KCM (AC/Battery/Low Battery profiles, suspend/display actions, command/script triggers, advanced battery thresholds).
- **Important symbols/config**: Rich contextual msgctxt usage (`@label:*`, `@info:*`, accessibility labels), pluralized duration units, profile/action model strings (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`), extensive `ui/*.qml` coverage.
- **Dependencies**: KDE KCM QML/C++ components and gettext plural rules; correctness depends on context-sensitive translations and accelerator markers (`&`).
- **Integration role**: Core configuration UX translation for policy editing and advanced settings navigation (Notifications, Shortcuts, Screen Locking, Activities).
- **Risks**: Multiple `fuzzy` entries and some untranslated new strings; at least one likely typo/error (`"seconds"` radio label translated as `"milidetik"`), plus terminology drift from “script” to “command or script”.
- **Study notes**: Audit fuzzy items first (especially new “command or script” wording), validate accelerators/accessibility labels, and run consistency pass across inactivity/suspend/lid-action terminology.

### `sources/desktop/powerdevil/po/id/plasma_applet_org.kde.plasma.battery.po`
- **Purpose**: Indonesian localization for Plasma battery applet UI, including battery status, inhibition controls, and power profile switching.
- **Important symbols/config**: Strings from `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; pluralized notifications and accessibility-only status text; POT is very recent (`2026-05-22`).
- **Dependencies**: Plasma applet QML, PowerDevil inhibition/profile backends, gettext context/plural handling.
- **Integration role**: User-facing panel applet text for live battery state, manual sleep/screen-lock blocking, per-app inhibition allow/unblock actions, and profile mode feedback.
- **Risks**: Several `fuzzy` or empty translations for newly introduced inhibition wording and accessibility strings; these are high-impact for clarity/compliance messaging (energy-consumption warning text).
- **Study notes**: Focus review on `InhibitionItem.qml` branches (blocked vs allowed vs app-request states) and profile status/error messages to avoid semantic inversion.

### `sources/desktop/powerdevil/po/id/plasma_runner_powerdevil.po`
- **Purpose**: Indonesian localization for the KRunner PowerDevil runner (sleep/hibernate/hybrid/brightness commands and descriptions).
- **Important symbols/config**: Keyword-style entries with strict phrasing requirements (`"screen brightness "` and trailing-space contexts), action labels (`Set Brightness to %1%`), and help descriptions.
- **Dependencies**: KRunner matching behavior; command discovery depends on exact localized keywords and placeholders.
- **Integration role**: Enables localized power commands in launcher/search workflow.
- **Risks**: Some command keywords are untranslated/empty (`power`, `hybrid sleep`, `hybrid`) which can reduce discoverability for Indonesian users; keyword strings are brittle (spacing/placeholders must remain exact).
- **Study notes**: Validate every keyword entry for command matching constraints, especially those with trailing spaces and `<percent value>` placeholders.

### `sources/desktop/powerdevil/po/id/powerdevil.po`
- **Purpose**: Main Indonesian localization catalog for PowerDevil daemon/core, global shortcuts, notifications, and power-event messages.
- **Important symbols/config**: Broad coverage across daemon files (`powerdevilcore.cpp`, shortcut actions, brightness agents); many context-tagged action labels and user notifications (low/critical battery, AC changes, shutdown/hibernate countdown).
- **Dependencies**: PowerDevil runtime services, KDE notification system, shortcut/action registration, gettext contexts.
- **Integration role**: Primary text layer for system-level power management behavior and prompts; also feeds global shortcut category/action names.
- **Risks**: Some new strings remain fuzzy/untranslated (e.g., newer “power cord” wording, built-in screen label); mismatch risk between legacy “AC adapter” and newer terminology can cause inconsistency.
- **Study notes**: Do a targeted terminology harmonization pass (AC adapter vs power cord, sleep/hibernate verbs), then verify critical warning/action strings for accuracy since they are safety/behavioral prompts.

