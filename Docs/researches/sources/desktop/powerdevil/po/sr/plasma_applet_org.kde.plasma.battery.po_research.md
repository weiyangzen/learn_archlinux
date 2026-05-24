# Research: sources/desktop/powerdevil/po/sr/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013313-f510b9838274`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/sr/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Serbian localization catalog for the PowerDevil KCM (advanced/systemsettings power profile configuration UI).
- **Important symbols/configuration:**
  - Metadata: `Project-Id-Version: powerdevilprofilesconfig`, `Language: sr`, KDE-specific markers (`X-Text-Markup: kde4`, `X-Associated-UI-Catalogs: systemsettings.desktop`).
  - Serbian plural rule: `nplurals=4` with complex `Plural-Forms` expression.
  - Source references span C++ models and QML UI (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml`).
- **Dependencies:** gettext PO toolchain + KDE i18n extraction (`kde-format`, `msgctxt`, plural entries), consumed by KCM QML/C++ runtime.
- **Integration role:** Provides end-user strings for battery thresholds, critical actions, sleep modes, display dim/off timings, script-run conditions, and related-settings navigation.
- **Risks:**
  - `PO-Revision-Date: 2017` vs `POT-Creation-Date: 2026` indicates strong staleness.
  - Many `msgstr ""` entries and several `#, fuzzy` markers likely cause English fallback or low-quality Serbian text.
  - Accessibility labels (`@accessible:name`, status/warning texts) are partly untranslated, impacting UX/accessibility parity.
- **Study notes:** Prioritize filling untranslated/fuzzy strings tied to safety/energy behavior (“critical battery”, suspend/shutdown actions) and accessibility strings first.

## `sources/desktop/powerdevil/po/sr/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Serbian localization for Plasma battery/power applet UI (`org.kde.plasma.battery`).
- **Important symbols/configuration:**
  - Metadata shows old translation baseline (`PO-Revision-Date: 2017`) against `POT-Creation-Date: 2026-05-22`.
  - Key UI domains in refs: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
  - Includes pluralized runtime messages (app-count requests, mode requests) and contextual strings for accessibility/tooltips.
- **Dependencies:** Plasma QML applet components + PowerDevil backend state (battery charge/health, inhibition, power profiles).
- **Integration role:** Localizes live status text, inhibition controls, profile switching feedback, thermal/performance warnings, and app-requested mode messaging.
- **Risks:**
  - Numerous untranslated/fuzzy entries, especially newer inhibition/power-profile wording.
  - User-facing policy text (manual blocking causes higher energy use) may be inconsistent if fuzzy/untranslated.
  - Safety/thermal messaging around performance mode may fall back to English.
- **Study notes:** Verify consistency of terminology for “sleep”, “screen locking”, and “power profiles” across applet and KCM catalogs to avoid mixed Serbian/English UX.

## `sources/desktop/powerdevil/po/sr/plasma_runner_powerdevil.po`

- **Purpose:** Serbian localization for KRunner PowerDevil runner commands and action descriptions.
- **Important symbols/configuration:**
  - Extremely old translation base (`PO-Revision-Date: 2010`) vs `POT-Creation-Date: 2025-11-17`.
  - Contains keyword-sensitive strings (`power`, `sleep`, `hibernate`, `screen brightness <percent value>`) where phrasing affects discoverability.
  - Includes context notes about required trailing spaces/end placeholders.
- **Dependencies:** KRunner query matching + PowerDevil runner plugin (`PowerDevilRunner.cpp`).
- **Integration role:** Drives localized command invocation and result labels for suspend/hibernate/hybrid sleep and brightness control.
- **Risks:**
  - Missing translations for newer keywords (e.g., hybrid sleep variants) may reduce localized command matching quality.
  - Formatting-sensitive keyword strings (trailing spaces/placeholders) can break behavior if translated incorrectly.
- **Study notes:** Treat keyword entries as functional tokens, not just UI text; validate with runner search tests in Serbian locale.

## `sources/desktop/powerdevil/po/sr/powerdevil.po`

- **Purpose:** Core Serbian localization catalog for the PowerDevil daemon, notifications, actions, and global shortcuts.
- **Important symbols/configuration:**
  - Metadata: `Project-Id-Version: powerdevil`, `X-Associated-UI-Catalogs: powerdevilprofilesconfig kdelibs4`.
  - Refs include daemon/core and action modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*`, brightness agents/controllers).
  - Covers notification/action labels for low/critical battery, AC plug state, sleep/hibernate/shutdown timers, and shortcut names.
- **Dependencies:** PowerDevil daemon + Plasma notification system + global shortcut/action framework.
- **Integration role:** Primary locale layer for runtime power events and user decision prompts (including immediate action buttons like “Shut Down Now”).
- **Risks:**
  - `PO-Revision-Date: 2017` vs `POT-Creation-Date: 2026` with many fuzzy/untranslated entries.
  - Critical-path safety strings (battery critical countdown, action buttons) partially stale could degrade clarity under low-power emergencies.
  - Terminology drift (“suspend/sleep”, “power off/down”) across old and new entries.
- **Study notes:** Highest-impact catalog for correctness; audit all critical battery and action-button strings first, then shortcut/action labels for consistency with KCM/applet catalogs.

