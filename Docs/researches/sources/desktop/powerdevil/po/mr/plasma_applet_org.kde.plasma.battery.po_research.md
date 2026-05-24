# Research: sources/desktop/powerdevil/po/mr/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013288-208f789e3b77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/mr/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Marathi localization catalog for the PowerDevil KCM (System Settings module), especially profile configuration and advanced power settings UI.
- **Important symbols/configuration:** Header shows `Language: mr`, `Plural-Forms: nplurals=2; plural=(n!=1);`, `POT-Creation-Date: 2026-02-07`; entries use rich `msgctxt` for accessibility/UI roles (`@label`, `@accessible:name`, `@info:status`, etc.).
- **Dependencies:** Generated from C++ and QML sources (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml`) via KDE gettext/l10n tooling (`kde-format`).
- **Integration role:** Provides user-facing text for critical battery thresholds, suspend behavior, lid/power-button actions, screen dim/off timings, script hooks, and related-settings navigation.
- **Risks:** Most `msgstr` are empty, so Marathi users will fall back to source language; at least one fuzzy carryover is semantically wrong (`Low battery level` mapped from old “On Low Battery”); older translator metadata (2013) versus 2026 template suggests substantial drift.
- **Study notes:** Prioritize translating safety/decision strings first (critical battery action, sleep/hibernate options, timeout units/plurals, accessibility labels) and run `msgfmt --check` plus fuzzy review.

### `sources/desktop/powerdevil/po/mr/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Marathi localization for the Plasma Battery/Power applet UI (panel popup, compact representation, inhibition and power-profile controls).
- **Important symbols/configuration:** `POT-Creation-Date: 2026-05-22`; many strings include behavior-critical context (manual blocking of sleep/locking, app inhibition reasons, thermal/performance constraints, tooltip summaries).
- **Dependencies:** Maps to QML frontend components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`, `CompactRepresentation.qml`) and backend state from PowerDevil/power-profiles services.
- **Integration role:** Text layer for battery status, health, charge limits, remaining time, inhibition toggles, profile switching, and error feedback (e.g., failed mode activation).
- **Risks:** Heavy fuzzy/legacy carryovers and many untranslated strings can degrade clarity; regulatory/accessibility phrasing explicitly mentions required inclusion (“higher energy consumption”), so mistranslation/omission is high-impact.
- **Study notes:** Verify placeholder handling (`%1`, plural forms) and short-form tooltip/action phrasing; ensure inhibition state distinctions (sleep vs lock vs both) remain unambiguous in Marathi.

### `sources/desktop/powerdevil/po/mr/plasma_runner_powerdevil.po`
- **Purpose:** Marathi localization for the KRunner PowerDevil runner (query keywords + action/result labels for suspend/hibernate/brightness commands).
- **Important symbols/configuration:** Contains keyword-like `msgid`s (`power`, `suspend`, `screen brightness <percent value>`, `dim screen `) with translator notes about placeholders and required trailing spaces.
- **Dependencies:** Bound to `PowerDevilRunner.cpp` command parsing/matching behavior inside KRunner.
- **Integration role:** Determines discoverability and correctness of natural-language runner commands and displayed actions (Sleep/Hibernate/Hybrid sleep, set brightness).
- **Risks:** Translating command keywords too literally can break expected query matching; losing required trailing spaces/placeholders can regress parser behavior or suggestion quality.
- **Study notes:** Treat keyword entries as interface tokens, not just prose; test Marathi queries in KRunner after translation, especially percent-input paths and hybrid sleep terms.

### `sources/desktop/powerdevil/po/mr/powerdevil.po`
- **Purpose:** Main Marathi localization catalog for the PowerDevil daemon/core, including notifications, global shortcuts, hardware/battery events, and maintainer metadata.
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-28`; entries span shortcut names, battery low/critical notifications, emergency action buttons (“Shut Down Now”, “Hibernate Now”, “Sleep Now”), AC/battery transition messages.
- **Dependencies:** Source references include daemon/core and action modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*.cpp`, brightness controllers/agents).
- **Integration role:** Supplies strings for runtime notifications and controls where user comprehension affects safety and power-state decisions.
- **Risks:** Outdated translation base (last revised 2014) with many fuzzy/obsolete entries increases semantic drift risk; incorrect emergency wording can cause wrong user response during critical battery events.
- **Study notes:** Audit high-priority runtime paths first (critical battery countdown, cancel/override actions, plugged/unplugged notifications, performance/thermal language), then clean obsolete `#~` backlog to reduce translator confusion.

