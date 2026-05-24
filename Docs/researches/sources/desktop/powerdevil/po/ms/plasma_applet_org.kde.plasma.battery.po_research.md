# Research: sources/desktop/powerdevil/po/ms/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013289-62de62c6aa2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/kcm_powerdevilprofilesconfig.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/kcm_powerdevilprofilesconfig.po)
- **Purpose:** Malay localization catalog for the PowerDevil KCM (advanced power settings UI, profiles, battery thresholds, sleep/display behavior, run-script triggers).
- **Important symbols/configuration:** `Plural-Forms: nplurals=2; plural=1;`; extensive `msgctxt` usage for UI semantics (`@label`, `@info`, `@accessible`); many `%1` placeholders and plural pairs; header shows very old `PO-Revision-Date: 2011-07-16` vs modern POT (`2026-02-07`).
- **Dependencies:** Generated from C++/QML sources (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `ui/*.qml`); uses KDE gettext pipeline (`kde-format` markers).
- **Integration role:** Supplies translated strings for System Settings power module; context-rich strings drive accessibility labels and warnings in battery/suspend configuration flows.
- **Risks:** Very high untranslated volume (`msgstr ""`), fuzzy entries, and stale PO metadata increase English fallback and mistranslation risk; placeholder/plural errors could break runtime formatting or degrade UX clarity.
- **Study notes:** Prioritize critical battery/suspend action strings, accessibility contexts, and all `%1`/plural entries; clear `fuzzy` flags after verification; run gettext format checks after updates.

### [/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/plasma_applet_org.kde.plasma.battery.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/plasma_applet_org.kde.plasma.battery.po)
- **Purpose:** Malay localization for Plasma battery/power applet UI (battery state, inhibition controls, power profiles, tooltip/status text, context menu actions).
- **Important symbols/configuration:** `POT-Creation-Date: 2026-05-22`; old `PO-Revision-Date: 2010-06-21`; many applet-facing contexts (`@title:group`, `@action:button`, accessibility-only strings); plural forms and `%1` placeholders in status/time/profile request messages.
- **Dependencies:** Bound to QML applet files (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`); relies on KDE i18n formatting and Plasma power-management features.
- **Integration role:** User-visible translation layer for tray widget behavior, including policy inhibition explanations and profile constraints from system power backends.
- **Risks:** Many empty/fuzzy translations in safety-relevant messaging (sleep blocking, overheating, charging limits); inconsistent wording can mislead users about power state or policy overrides.
- **Study notes:** Validate all inhibition/performance-warning strings first; ensure `%1` mapping in battery/profile messages; review obsolete `#~` history only as reference, not active translation source.

### [/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/plasma_runner_powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/plasma_runner_powerdevil.po)
- **Purpose:** Malay localization for PowerDevil KRunner plugin (keywords and actions for sleep/hibernate/hybrid sleep and brightness commands).
- **Important symbols/configuration:** Keyword-sensitive `msgctxt` entries (“power”, “sleep”, “screen brightness <percent value>”, trailing-space keywords); command descriptions with examples; old PO revision (`2010-10-31`) vs POT (`2025-11-17`).
- **Dependencies:** Maps to `PowerDevilRunner.cpp`; consumed by KRunner matching/parsing logic and action presentation.
- **Integration role:** Controls discoverability of runner commands in Malay and correctness of localized command-help text.
- **Risks:** Keyword mistranslation or punctuation/space mistakes can reduce match quality or break intended command patterns; fuzzy strings around brightness syntax are especially sensitive.
- **Study notes:** Treat keyword strings as semi-technical tokens; preserve placeholders, trailing spaces, and percent semantics exactly; test runner matching behavior after localization edits.

### [/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ms/powerdevil.po)
- **Purpose:** Core Malay localization for PowerDevil daemon/service notifications, global shortcut names, battery alerts, and power-source transition messages.
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-28`; old PO revision (`2010-07-23`); many runtime notification strings with `%1` values and action buttons (“Shut Down Now”, “Hibernate Now”, “Cancel”); translator credit headers.
- **Dependencies:** Referenced by daemon and action modules (`powerdevilcore.cpp`, `powerdevilscreenbrightnessagent.cpp`, `actions/bundled/*.cpp`); uses KDE notification and shortcut UI surfaces.
- **Integration role:** Localization backbone for system-level power events (low/critical battery, AC plug/unplug, brightness shortcuts, device battery warnings).
- **Risks:** Untranslated/fuzzy critical-warning strings can impact user response to low-power events; placeholder errors in `%1% Remaining` notifications can distort severity display.
- **Study notes:** Highest-priority QA target due to safety/operational messaging; verify imperative action labels and timeout warnings; ensure consistent terminology across daemon, KCM, applet, and runner catalogs.

