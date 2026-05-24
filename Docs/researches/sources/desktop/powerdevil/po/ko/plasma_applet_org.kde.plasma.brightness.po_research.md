# Research: sources/desktop/powerdevil/po/ko/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013281-7469eeacf664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/powerdevil/po/ko/kcm_mobile_power.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ko/kcm_mobile_power.po)
- **Purpose:** Korean localization catalog for the mobile PowerDevil KCM UI (battery info, device list, screen timeout, suspend timing, power profile labels).
- **Important symbols/config:** `msgctxt` is used heavily for disambiguation (`@option:combobox`, sentence fragments); header sets `Plural-Forms: nplurals=1`; source anchors include `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML pages.
- **Dependencies:** KDE i18n/gettext pipeline, KI18n runtime loading, and matching msgids in referenced C++/QML.
- **Integration role:** Provides runtime Korean strings for Plasma mobile power settings and battery detail views.
- **Risks:** A few translations look semantically awkward (for example `Health` translated as “건강 장치”); formatting-sensitive strings (`%1`, `%1%`, parenthesized state text) can regress UI readability if spacing differs from source.
- **Study notes:** Obsolete `#~` entries show prior terminology and can help trace UX wording changes across older KCM versions.

### [sources/desktop/powerdevil/po/ko/kcm_powerdevilprofilesconfig.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ko/kcm_powerdevilprofilesconfig.po)
- **Purpose:** Korean localization for the full desktop power profile configuration module (AC/battery/low-battery profiles, suspend behavior, brightness, charge limits, run-script hooks, related settings links).
- **Important symbols/config:** Models and pages surfaced in refs include `PowerButtonActionModel`, `SleepModeModel`, `GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`; rich accessibility contexts (`@accessible:name`) and pluralized time units are central.
- **Dependencies:** PowerDevil KCM backend capability detection (supported actions/sleep modes), QML forms, and localization engine with plural/context support.
- **Integration role:** User-facing configuration text for core power policy editing; directly affects comprehension of high-impact actions (critical battery behavior, lid/power-button actions).
- **Risks:** Long strings marked with “caution: watch for string length” are layout-sensitive; several state/action strings are safety-critical and must remain unambiguous; there are signs of possible wording drift/mistargeted labels in related-page entries.
- **Study notes:** This file is a good map of PowerDevil policy surface area; follow referenced QML line groups to correlate each translated label with its actual control and validation state.

### [sources/desktop/powerdevil/po/ko/plasma_applet_org.kde.plasma.battery.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ko/plasma_applet_org.kde.plasma.battery.po)
- **Purpose:** Korean localization for the Plasma battery tray applet (battery status, inhibition controls, power profile UI, warnings/tooltips, quick actions).
- **Important symbols/config:** Key components are `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; many strings encode behavior states (manual inhibition vs app inhibition, profile requests, thermal constraints).
- **Dependencies:** PowerDevil daemon status, inhibition APIs, power profile backend (`power-profiles-daemon`/TLP interactions), and notification/status text rendering.
- **Integration role:** Main end-user status/control surface for daily power management in Plasma shell.
- **Risks:** Accessibility-only and compliance-oriented strings (energy-consumption warnings) are high-impact if mistranslated; dynamic placeholders and plural strings must stay grammatically correct under rapid state changes; large `#~` history indicates frequent UX wording evolution.
- **Study notes:** Treat this as behavior documentation for inhibition and profile arbitration logic; message variants reveal policy precedence (manual block vs per-app allow/block).

### [sources/desktop/powerdevil/po/ko/plasma_applet_org.kde.plasma.brightness.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ko/plasma_applet_org.kde.plasma.brightness.po)
- **Purpose:** Korean localization for the Brightness & Color applet (display brightness, keyboard backlight/color, dark mode toggle, Night Light states/transitions).
- **Important symbols/config:** Refs span `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`; includes temperature (`%1K`) and scheduled-transition time placeholders.
- **Dependencies:** Display/keyboard brightness controllers, Night Light service state machine, theme switching integration, KI18n formatting behavior.
- **Integration role:** User-visible status and controls for luminance/color comfort features in Plasma.
- **Risks:** State-heavy Night Light text can become misleading if translation collapses phase distinctions (day/night vs transition vs suspended); grammar-transform string for dark mode switching is formatter-sensitive.
- **Study notes:** Useful for reconstructing Night Light UX state model without reading logic code, since most user-facing states are enumerated in msgids.

### [sources/desktop/powerdevil/po/ko/plasma_runner_powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ko/plasma_runner_powerdevil.po)
- **Purpose:** Korean localization for the KRunner PowerDevil runner (sleep/hibernate actions and brightness command parsing/help text).
- **Important symbols/config:** Keyword msgids (`power`, `suspend`, `sleep`, `screen brightness <percent value>`, trailing-space variants) are functional triggers, not just labels.
- **Dependencies:** KRunner query matching, PowerDevil action invocation, and exact keyword tokenization behavior.
- **Integration role:** Enables command-driven power actions from launcher/search workflow.
- **Risks:** Old PO revision date vs newer POT suggests possible drift; keyword translations can affect discoverability and parsing accuracy; strings explicitly requiring trailing spaces are fragile if spacing is normalized.
- **Study notes:** Distinguish translatable UI descriptions from translatable command keywords; keyword changes can be behavior changes.

### [sources/desktop/powerdevil/po/ko/powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ko/powerdevil.po)
- **Purpose:** Core Korean catalog for the PowerDevil daemon and shared components (notifications, low/critical battery flows, charging state, global shortcut names, device-specific battery warnings).
- **Important symbols/config:** Refs include action modules (`dpms`, `handlebuttonevents`, `keyboardbrightnesscontrol`, `powerprofile`), controllers, `powerdevilcore.cpp`, and brightness agent; many messages are user safety prompts with countdown actions.
- **Dependencies:** PowerDevil core runtime, battery/UPower data, activities policy manager, notification framework, global shortcuts.
- **Integration role:** Central localization layer for backend-driven power events surfaced across desktop notifications and shortcut UI.
- **Risks:** Contains `fuzzy` markers and at least one empty `msgstr` for a live msgid, indicating incomplete localization; battery-critical and shutdown/hibernate countdown strings are high-risk if inaccurate.
- **Study notes:** Prioritize verification of all critical-path alert strings and placeholders (`%1`, action buttons) because this file governs emergency power UX semantics.

