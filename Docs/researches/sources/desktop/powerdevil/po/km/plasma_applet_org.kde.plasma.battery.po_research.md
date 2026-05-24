# Research: sources/desktop/powerdevil/po/km/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013279-1f7e08788311`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/km/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Khmer (`km`) localization catalog for the PowerDevil KCM UI that configures power profiles, battery thresholds, suspend behavior, brightness, charge limits, and related settings links.
- **Important symbols/configuration:**  
  - Header shows very old translator revision (`PO-Revision-Date: 2012-06-14`) vs modern template (`POT-Creation-Date: 2026-02-07`).  
  - `Plural-Forms: nplurals=1; plural=0;` (Khmer single plural form).  
  - Heavy use of `msgctxt` for UI semantics (`@label`, `@info`, `@accessible:name`, `@option:combobox`) and action variants (`Sleep`/`Standby` contexts).  
  - Many `%1` placeholders and singular/plural unit strings in duration dialogs.
- **Dependencies:** KDE i18n/gettext pipeline; strings originate from `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and QML files under `ui/`.
- **Integration role:** Supplies all user-facing text in the advanced power settings module; directly affects accessibility labels, warning copy, and combobox option wording in System Settings.
- **Risks:**  
  - Many `msgstr ""` untranslated entries and some `#, fuzzy` entries indicate incomplete/possibly wrong localization.  
  - Stale translation metadata suggests drift from current UI/behavior.  
  - Placeholder/accelerator risks (`%1`, `&`, ellipsis) can break UX if mistranslated.
- **Study notes:** Prioritize fuzzy/untranslated safety-critical messages (critical battery actions), accessibility labels, and strings tagged with “caution: watch for string length”.

## FILE: `sources/desktop/powerdevil/po/km/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Khmer localization for the Plasma Battery applet (panel widget): battery state, health, remaining time, inhibition controls, power profiles, and context-menu actions.
- **Important symbols/configuration:**  
  - Very old PO revision (`2012-07-04`) vs current POT (`2026-05-22`).  
  - Extensive state/status vocabulary: `Charging`, `Not Charging`, `Fully Charged`, thermal/performance restrictions, inhibition flows (`Unblock`/`Allow`).  
  - Accessibility-specific context strings and regulation-sensitive energy-consumption warning text.  
  - Pluralized application-count notifications and `%1/%2` reason formatting.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`), KDE Plasma applet runtime, power profile backend messaging.
- **Integration role:** Localizes the most visible end-user power UX in Plasma shell; drives tooltip/status text, toggles, and explanatory warnings tied to live power events.
- **Risks:**  
  - High count of `fuzzy` and empty translations can produce mixed-language UI or misleading status text.  
  - Incorrect placeholder handling in contextual messages (`%1 wants to block... (%2)`) can damage clarity.  
  - Inhibition/power-profile wording errors can cause user misinterpretation of energy/security behavior.
- **Study notes:** Validate inhibition-related strings first (sleep/screen-lock policy), then battery health/thermal-performance warnings, then compact label length constraints.

## FILE: `sources/desktop/powerdevil/po/km/plasma_runner_powerdevil.po`

- **Purpose:** Khmer translations for the PowerDevil KRunner plugin that exposes suspend/hibernate/hybrid sleep and brightness commands.
- **Important symbols/configuration:**  
  - Header shows POT `2025-11-17` with much older PO revision (`2010-04-29`).  
  - Keyword-driven strings are critical (`power`, `suspend`, `sleep`, `screen brightness <percent value>`, trailing-space keywords).  
  - Command descriptions map to concrete runner actions (`Set Brightness to %1%`, suspend targets).
- **Dependencies:** `PowerDevilRunner.cpp`, KRunner query matching, KDE i18n for command keywords/help text.
- **Integration role:** Determines discoverability and correctness of power commands entered in KRunner for Khmer users.
- **Risks:**  
  - Keyword mistranslation or missing trailing-space semantics can break command matching.  
  - `fuzzy` entries on parameterized phrases may mis-handle `%1` or user guidance examples.  
  - Old/deprecated entries in comments indicate historical command-surface churn.
- **Study notes:** Treat keyword strings as functional interface, not just UI copy; verify spacing/placeholders and keep short imperative action names consistent.

## FILE: `sources/desktop/powerdevil/po/km/powerdevil.po`

- **Purpose:** Core Khmer localization for PowerDevil daemon/system component: shortcuts, notifications, battery events, AC/battery transitions, critical-action prompts.
- **Important symbols/configuration:**  
  - POT is recent (`2026-04-28`), PO revision is old (`2012-06-14`).  
  - Covers shortcuts (`Increase/Decrease Screen Brightness`, keyboard backlight), core alerts (`Battery Low/Critical`, shutdown/sleep timers), and device-specific low-battery notifications.  
  - Uses contextual labels for credits, action buttons, display naming (`%1 %2` vendor/product), and cancellation actions.
- **Dependencies:** Multiple backend sources (`actions/bundled/*.cpp`, `powerdevilcore.cpp`, `powerdevilapp.cpp`, brightness controllers), KDE notification and shortcut subsystems.
- **Integration role:** Provides localization for daemon-level behavior that users see during critical power state transitions and global shortcut registration.
- **Risks:**  
  - Incomplete/fuzzy translations in critical battery countdown and action buttons can cause unsafe user decisions.  
  - Placeholder-heavy notifications (`%1%`, `%1 %2`, quoted device names) are error-prone.  
  - Legacy strings in obsolete section show long-term evolution; stale live strings may lag current behavior terminology (“sleep” vs older “suspend” wording).
- **Study notes:** Audit all low/critical battery and immediate-action button translations first, then shortcut/action naming consistency across daemon, applet, and KCM catalogs.

