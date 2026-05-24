# Research: sources/desktop/powerdevil/po/sr@ijekavian/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013314-6d5935e7ae3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/sr@ijekavian/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Serbian (Ijekavian) localization catalog for the PowerDevil KCM/profile configuration UI (System Settings power management pages and dialogs).
- **Important symbols/configuration:** `Plural-Forms` with 4 forms; heavy `msgctxt` usage for UI semantics (`@label`, `@accessible:name`, `@info:status`); many time-unit plural entries (`millisecond` … `year`); strings tied to suspend/lid/power-button/brightness/profile actions.
- **Dependencies (from references):** `PowerButtonActionModel.cpp`, `PowerKCM.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and QML UIs such as `ui/GlobalConfig.qml`, `ui/ProfileConfig.qml`, `ui/DurationPromptDialog.qml`.
- **Integration role:** Provides user-facing text for advanced power settings, including accessibility names/descriptions and action labels used in controls.
- **Risks:** Large number of untranslated `msgstr ""`; some `#, fuzzy` entries; PO revision is old (2017) vs POT creation (2026), so new features likely fall back to English and terminology consistency may drift.
- **Study notes:** Context-sensitive wording matters (`Sleep` vs `Standby`, “when locked” variants, “Custom…” options). Accessibility contexts should be reviewed first because they affect screen-reader quality.

## `sources/desktop/powerdevil/po/sr@ijekavian/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Localization for the Plasma battery applet (status, tooltips, inhibition controls, power profile UI).
- **Important symbols/configuration:** 4-form Serbian plural rules; many inhibition-related strings in `InhibitionItem.qml`; power-profile mode strings (`Power Save`, `Balanced`, `Performance`) and thermal/lap-detection warnings; several `%1` placeholders and pluralized app-count messages.
- **Dependencies (from references):** `BatteryItem.qml`, `CompactRepresentation.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
- **Integration role:** Drives panel applet text for charging state, remaining time, manual sleep/lock blocking, per-app inhibition explanations, and profile switching feedback/errors.
- **Risks:** Multiple `fuzzy` or empty translations, including newer policy/regulatory-style messages; old PO revision (2017) vs POT (2026) implies substantial untranslated delta; short/minimized strings may regress UX if expanded too much.
- **Study notes:** Pay attention to nuanced inhibition states (manual block vs app block vs prevented block) and wording constraints (“minimize length” notes, accessible-only status text).

## `sources/desktop/powerdevil/po/sr@ijekavian/plasma_runner_powerdevil.po`
- **Purpose:** Localization for the PowerDevil KRunner plugin keywords and action descriptions (sleep/hibernate/brightness commands).
- **Important symbols/configuration:** Keyword-oriented `msgctxt` comments, including strict formatting constraints (`should end with a space`, placeholder placement like `screen brightness <percent value>`); action names/descriptions for suspend targets.
- **Dependencies (from references):** `PowerDevilRunner.cpp`.
- **Integration role:** Affects command discoverability and execution prompts in KRunner for power actions and brightness setting.
- **Risks:** Very old PO revision (2010) vs POT (2025) means likely stale coverage; fuzzy/untranslated keyword strings can break or weaken matching expectations; trailing-space-sensitive entries are error-prone.
- **Study notes:** Treat keyword tokens as quasi-command syntax, not normal prose. Preserve placeholders/spaces exactly to avoid behavior changes.

## `sources/desktop/powerdevil/po/sr@ijekavian/powerdevil.po`
- **Purpose:** Main localization catalog for the PowerDevil daemon/service: notifications, shortcut names, battery alerts, and core power-state messaging.
- **Important symbols/configuration:** `X-Associated-UI-Catalogs` links to related catalogs; numerous shortcut/action labels (`Turn Off Screen`, suspend/hibernate/power down, brightness +/-1%); critical battery countdown actions (`Shut Down Now`, `Hibernate Now`, `Sleep Now`); external device battery warning variants.
- **Dependencies (from references):** Core/service code and bundled actions (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`, `actions/bundled/*.cpp`, display controllers).
- **Integration role:** Supplies runtime notifications and control labels across daemon behavior, hotkeys, and hardware power events.
- **Risks:** Many fuzzy entries and untranslated modern strings; terminology migration in progress (“sleep” vs older “suspend”, “power cord” vs “adapter”); old PO revision (2017) vs POT (2026) suggests likely partial fallback to source language.
- **Study notes:** Prioritize high-impact runtime messages (critical battery, shutdown/sleep countdowns, charging/power-cord events) and shortcut labels, since mistranslation here directly affects user decisions and safety.

