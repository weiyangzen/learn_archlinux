# Research: sources/desktop/powerdevil/po/ml/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013287-3c469e05899d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/po/ml/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Malayalam localization catalog for the PowerDevil KCM (settings module), especially advanced power/profile configuration UI (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`).
- **Important symbols/config**:
  - Header metadata: `Language: ml`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Heavy use of `msgctxt` for UI semantics (`@label:*`, `@accessible:*`, `@info:*`, `@option:*`) to disambiguate identical English strings.
  - Contains many pluralized duration units (`millisecond` … `year`) and action labels (sleep/hibernate/lid/power button).
- **Dependencies**:
  - Generated from strings in C++ and QML sources (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, multiple `ui/*.qml`).
  - Consumed by KDE i18n/gettext pipeline at runtime.
- **Integration role**:
  - Provides translated labels, status texts, accessibility names, and warnings for the Power Management settings pages.
  - Directly impacts clarity of safety/energy prompts (critical battery actions, battery protection thresholds).
- **Risks**:
  - Most `msgstr` entries are empty: Malayalam UI likely falls back to English for large parts of this KCM.
  - Missing/incorrect localization in accessibility contexts can degrade screen-reader UX.
  - Terminology consistency risk between KCM and applet/runner catalogs.
- **Study notes**:
  - Prioritize translating safety-critical and action-trigger strings first (`critical level`, `sleep/hibernate`, `power button`, `run command/script`).
  - Keep context-aware translations aligned across `Sleep`, `Standby`, `Hybrid sleep` to avoid behavioral misunderstanding.

---

### FILE: `sources/desktop/powerdevil/po/ml/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Malayalam localization for Plasma Battery/Power applet UI (tray representation, inhibition controls, power profiles).
- **Important symbols/config**:
  - Updated template baseline (`POT-Creation-Date: 2026-05-22`) with older Malayalam revision (`2021-08-17`).
  - Many entries marked `#, fuzzy`; several newer strings untranslated (inhibition and profile-management messaging).
  - Includes plural messages for app-requested profile activation and dynamic status text.
- **Dependencies**:
  - Maps to QML components: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`, `CompactRepresentation.qml`.
  - Depends on applet features from PowerDevil and power profile backend exposure.
- **Integration role**:
  - User-facing runtime status in panel tooltip/applet: charging state, health, inhibition state, profile mode, failure messages.
  - Communicates policy controls (manual block sleep/screen lock, per-app allow/unblock).
- **Risks**:
  - Fuzzy/outdated translations can produce ambiguous or stale UX text for new behavior (EU energy-consumption warning, inhibition semantics).
  - Inconsistency between translated legacy wording and new terminology (`Power & Battery`, profile names) may confuse users.
  - Some safety/operational strings untranslated, reducing discoverability of controls.
- **Study notes**:
  - Review all `fuzzy` flags first; they likely need confirmation after source text changes.
  - Validate short strings used in compact UI for truncation and clarity.
  - Ensure inhibition-related accessibility strings remain explicit and policy-compliant.

---

### FILE: `sources/desktop/powerdevil/po/ml/plasma_runner_powerdevil.po`

- **Purpose**: Malayalam localization for PowerDevil’s KRunner plugin (power/suspend/brightness commands and result items).
- **Important symbols/config**:
  - Keyword-sensitive `msgctxt` entries (e.g., `power`, `suspend`, `screen brightness <percent value>`, trailing-space command forms).
  - Command-description strings explain runnable actions (sleep/hibernate/hybrid and brightness control).
  - Header shows very old PO revision (`2008`) against newer template (`2025-11-17`), signaling drift.
- **Dependencies**:
  - Source mapping is concentrated in `PowerDevilRunner.cpp`.
  - Consumed by KRunner matching/parsing and result rendering.
- **Integration role**:
  - Localization affects discoverability and correctness of natural-language command triggers in launcher.
  - Also affects action labels users execute directly from runner results.
- **Risks**:
  - Untranslated keywords reduce non-English command matching effectiveness.
  - Keyword formatting constraints (`placeholder at end`, trailing spaces) are fragile; mistranslation can break parser expectations.
  - Old translations may preserve deprecated terminology.
- **Study notes**:
  - Treat keyword strings as semi-technical tokens; maintain required spacing/placeholders exactly.
  - Test localized runner queries after translation changes (especially brightness parameter parsing).

---

### FILE: `sources/desktop/powerdevil/po/ml/powerdevil.po`

- **Purpose**: Core Malayalam localization for PowerDevil daemon/system messages, global shortcuts, and notifications.
- **Important symbols/config**:
  - Covers daemon identity, credits, global shortcut labels, battery notifications, AC/battery transition messages, and critical countdown actions.
  - Source anchors include core C++ modules: `powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled action controllers, brightness agents.
  - Contains many historical obsolete entries (`#~`), showing long evolution from older KDE4-era text.
- **Dependencies**:
  - Runtime integration with PowerDevil daemon, notification system, global shortcut registration, brightness/backlight controllers.
  - Interaction with external system services (AC state, batteries, activity policies, sleep/hibernate capabilities) is reflected in message set.
- **Integration role**:
  - Primary localization layer for operational and safety-critical power events.
  - Influences user decisions during low/critical battery flows (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- **Risks**:
  - Many active entries are still fuzzy/untranslated; critical warnings may appear in English or inconsistent Malayalam.
  - Legacy obsolete strings can hide terminology debt and create inconsistency if reused in future merges.
  - Ambiguous translation of power actions could cause wrong user response in time-sensitive alerts.
- **Study notes**:
  - Prioritize translation QA for critical battery and action-button strings.
  - Align wording with KCM/applet catalogs for consistent user mental model (`Sleep`, `Hibernate`, `Power Off`, `Power Management`).
  - Keep obsolete block as historical reference only; do not treat it as current runtime coverage.

