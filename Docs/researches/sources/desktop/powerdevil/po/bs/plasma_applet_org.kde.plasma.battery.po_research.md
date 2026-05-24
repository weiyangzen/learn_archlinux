# Research: sources/desktop/powerdevil/po/bs/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013239-fb9ba0d67d66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/powerdevil/po/bs/kcm_powerdevilprofilesconfig.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/bs/kcm_powerdevilprofilesconfig.po)
- Purpose: Bosnian (`bs`) localization catalog for the PowerDevil KCM (advanced power settings + per-profile UI in QML/C++).
- Important symbols/config:
  - Header metadata shows very old translation revision (`PO-Revision-Date: 2013-10-18`) against new template extraction (`POT-Creation-Date: 2026-02-07`).
  - `Plural-Forms: nplurals=3` is defined; many unit/time strings use plural entries (`msgid_plural` + `msgstr[0..2]`).
  - Heavy `msgctxt` usage for disambiguation and accessibility labels (`@accessible:name:*`, `@info:*`, `@label:*`).
  - Most new strings are untranslated (`msgstr ""`), some legacy/fuzzy entries remain.
- Dependencies:
  - KDE i18n/Gettext pipeline (`kde-format` markers).
  - Source references indicate coupling to `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and `ui/*.qml`.
- Integration role:
  - Supplies UI text for power actions, sleep modes, battery thresholds, charge limit, and scripting hooks in System Settings.
  - Affects both visible UX and accessibility narration.
- Risks:
  - Large untranslated surface in `bs` will cause fallback-to-English mixed UI.
  - Fuzzy or outdated strings can mislead on critical battery/suspend actions.
  - Plural/unit mistranslations could create ambiguity in custom duration controls.
- Study notes:
  - Prioritize strings tied to destructive/critical actions (`Shut down`, `critical level`, suspend modes).
  - Validate context-sensitive strings with placeholders (`%1`) and accessibility contexts first.

### [sources/desktop/powerdevil/po/bs/plasma_applet_org.kde.plasma.battery.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/bs/plasma_applet_org.kde.plasma.battery.po)
- Purpose: Bosnian localization for Plasma Battery/Power applet UI.
- Important symbols/config:
  - Template is very recent (`POT-Creation-Date: 2026-05-22`) but translation revision is old (`2015-02-15`).
  - Includes many newer features: power profiles, app inhibition controls, thermal/performance warnings, EU-energy wording.
  - Widespread untranslated/fuzzy entries, especially new inhibition/profile strings.
  - `Plural-Forms` present and needed for app-count and time messages.
- Dependencies:
  - QML components referenced: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`, `CompactRepresentation.qml`.
  - Depends on Plasma/PowerDevil runtime state (battery presence, charging state, inhibition, requested profiles).
- Integration role:
  - User-facing status/tooltip/context-menu language in panel applet, including quick controls and policy feedback.
- Risks:
  - Inhibition and performance-mode text is policy-critical; partial translation can confuse behavior and energy implications.
  - Placeholder-heavy strings (`%1`, `%2`) risk grammatical/order issues if translated without context.
  - Accessibility-only messages may be overlooked but are essential for assistive tech parity.
- Study notes:
  - Audit `fuzzy` entries first; many are legacy strings no longer semantically equivalent.
  - Test with scenarios: charging, no battery, blocked sleep, thermal throttling, profile requests.

### [sources/desktop/powerdevil/po/bs/plasma_runner_powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/bs/plasma_runner_powerdevil.po)
- Purpose: Bosnian localization for the PowerDevil KRunner plugin (power/suspend/brightness commands).
- Important symbols/config:
  - Keyword translations are command triggers (`power`, `suspend`, `sleep`, `hibernate`, `dim screen`, `screen brightness <percent value>`).
  - Several keyword strings require exact trailing-space behavior per context notes.
  - Old translation date (`2012`) vs newer template (`2025-11-17`), with multiple empty/fuzzy entries.
- Dependencies:
  - Bound to `PowerDevilRunner.cpp` command matching and action descriptions.
  - Uses KDE i18n contexts to separate keyword semantics from display labels.
- Integration role:
  - Directly affects discoverability and execution of power commands from launcher search.
- Risks:
  - Incorrect keyword localization can break command matching (especially placeholder/trailing-space forms).
  - Ambiguous terms (“sleep”, “suspend”, “hybrid”) may lead to unintended power action selection.
- Study notes:
  - Treat keyword entries as functional, not just cosmetic translation.
  - Validate localized trigger phrases interactively in KRunner after updates.

### [sources/desktop/powerdevil/po/bs/powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/bs/powerdevil.po)
- Purpose: Core Bosnian localization for PowerDevil daemon notifications, actions, shortcuts, and runtime status.
- Important symbols/config:
  - Newer template (`2026-04-28`) with much older translation (`2013-10-18`).
  - Covers global shortcuts (`Turn Off Screen`, brightness increments, suspend/hibernate/power off), low/critical battery notifications, AC/battery transitions, and maintainer credits.
  - Contains many `fuzzy` and untranslated strings, including safety-critical notifications.
- Dependencies:
  - Source refs span daemon core and bundled actions (`actions/bundled/*.cpp`, `powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`).
  - Integrates with system notification and shortcut infrastructure.
- Integration role:
  - Provides language for the main power-management backend behavior surfaced to end users.
  - Critical for understanding emergency countdown actions (sleep/hibernate/shutdown on low battery).
- Risks:
  - Poor or missing translation in critical-battery countdown/action labels can cause user error or data loss.
  - Terminology drift between old and new power-profile concepts may produce inconsistent UX across daemon/KCM/applet.
  - Mixed localized/English shortcut names can reduce discoverability and accessibility.
- Study notes:
  - Align terminology set across all four catalogs (`Sleep`, `Hibernate`, `Power Save`, `Balanced`, `Performance`).
  - Prioritize high-severity notification paths and shortcut/action labels before cosmetic strings.

