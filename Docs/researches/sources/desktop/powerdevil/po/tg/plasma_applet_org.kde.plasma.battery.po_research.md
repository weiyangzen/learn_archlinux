# Research: sources/desktop/powerdevil/po/tg/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013321-ccc0fcc777f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/tg/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Tajik (`tg`) localization catalog for the PowerDevil KCM/profile configuration UI (advanced power settings, per-profile behavior, sleep/display timers, script hooks).
- **Important symbols/configuration:** `Plural-Forms: nplurals=2; plural=n != 1;`; heavy use of `msgctxt` for disambiguation (`Suspend to RAM`, accessibility labels, button labels); many `%1` placeholders and singular/plural unit strings; source refs span `PowerButtonActionModel.cpp`, `PowerKCM.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and multiple `ui/*.qml`.
- **Dependencies:** KDE i18n/gettext pipeline (`kde-format`), KI18n runtime lookups from C++/QML, and KCM UI components that consume these keys.
- **Integration role:** Supplies user-facing strings for system settings pages controlling battery thresholds, critical actions, brightness/suspend behavior, and related-page navigation.
- **Risks:** Most `msgstr` are empty while POT is from **2026-02-07** and PO revision is **2019-09-26**, so Tajik UI will largely fall back to English; potential placeholder/plural mistakes if later translated without context checks.
- **Study notes:** Prioritize high-impact safety/action text first (critical battery, shutdown/hibernate/sleep actions), then accessibility labels and duration/plural units.

## FILE: `sources/desktop/powerdevil/po/tg/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Tajik localization for the Plasma battery applet (status, charging/health, inhibition controls, power profile UI/tooltips).
- **Important symbols/configuration:** `POT-Creation-Date: 2026-05-22`; pluralized status messages; many `%1` placeholders; accessibility-only strings; inhibition reason templates; `#, fuzzy` markers and many obsolete `#~` entries indicate ongoing string churn.
- **Dependencies:** Plasma QML applet files (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and KDE translation runtime.
- **Integration role:** Drives text in panel popup/tooltip interactions, including manual sleep-lock blocking, profile switching feedback, and battery state summaries.
- **Risks:** Untranslated/fuzzy entries can degrade clarity for critical power behavior; some strings carry policy/regulatory intent (explicit “higher energy consumption” wording), so mistranslation/omission is compliance and UX risk.
- **Study notes:** Validate placeholders and plural forms in notification-like strings first; then resolve fuzzy entries tied to “Power & Battery”, charging/discharging states, and inhibition toggles.

## FILE: `sources/desktop/powerdevil/po/tg/plasma_runner_powerdevil.po`

- **Purpose:** Tajik localization for the PowerDevil KRunner plugin (power actions and brightness command matching).
- **Important symbols/configuration:** Keyword-style `msgctxt` entries (`power`, `sleep`, `hibernate`, `dim screen`); strict command-pattern hints like `screen brightness <percent value>` and keys that must end with a trailing space; plural config remains `nplurals=2`.
- **Dependencies:** `PowerDevilRunner.cpp` command parser/matcher behavior and KRunner result presentation.
- **Integration role:** Affects discoverability and phrasing of launcher commands/results for suspend/hibernate/hybrid sleep and brightness changes.
- **Risks:** Translating command keywords incorrectly (or ignoring spacing/placeholder-position notes) can break query matching or user expectations; many empty/fuzzy entries suggest low readiness for Tajik command UX.
- **Study notes:** Treat “keyword” strings as functional tokens, not only prose; verify trailing-space and parameter-placement constraints before translating.

## FILE: `sources/desktop/powerdevil/po/tg/powerdevil.po`

- **Purpose:** Main Tajik localization catalog for the PowerDevil daemon and core actions (shortcuts, notifications, battery/AC events, critical battery countdown actions).
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-28` vs PO revision **2020-09-05**; includes translator metadata; strings from core modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, brightness/keyboard/dpms actions); extensive `%1/%2` placeholders and action-button labels (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- **Dependencies:** Core daemon components, bundled actions, brightness controllers, and KDE notification/shortcut subsystems.
- **Integration role:** Provides text for system-level prompts and notifications that influence user decisions during low/critical battery and power-source transitions.
- **Risks:** Stale/partial translations in safety-critical flows can reduce urgency comprehension; fuzzy legacy entries and large obsolete block suggest migration debt and potential inconsistency in terminology across modules.
- **Study notes:** Normalize terminology for Sleep/Hibernate/Power Off across daemon, applet, and runner catalogs; prioritize critical battery countdown and immediate-action buttons for translation QA.

