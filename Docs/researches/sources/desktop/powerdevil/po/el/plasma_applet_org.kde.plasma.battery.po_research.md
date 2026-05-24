# Research: sources/desktop/powerdevil/po/el/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013248-60209d0ffc4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/el/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Greek localization catalog for the PowerDevil KCM (advanced/profile power-management settings UI in System Settings), including profile actions, battery thresholds, sleep modes, and QML form labels/tooltips.
- **Important symbols/configuration:**  
  - Header metadata: `POT-Creation-Date: 2026-02-07`, but `PO-Revision-Date: 2021-07-24` (stale vs template).  
  - `Plural-Forms: nplurals=2; plural=n != 1;` (Greek plural logic).  
  - Many `msgctxt` entries for disambiguation and accessibility (`@accessible:name:*`, `@info:*`, `@label:*`).
  - Numerous untranslated `msgstr ""` entries, plus some `#, fuzzy`.
- **Dependencies:** Generated from C++/QML sources such as `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml`; consumed by KDE i18n/gettext stack at runtime.
- **Integration role:** Supplies localized text for KCM controls and warnings; affects usability, accessibility labels, and policy-critical wording (e.g., critical battery actions).
- **Risks:**  
  - High untranslated surface area can cause mixed-language UI.  
  - Fuzzy entries may ship semantically outdated strings.  
  - Old revision date suggests lag against new upstream strings/features.
- **Study notes:** Prioritize completion of empty/fuzzy entries around safety/power actions, sleep mode descriptions, and accessibility contexts; verify pluralized duration units in `DurationPromptDialog.qml`.

## FILE: `sources/desktop/powerdevil/po/el/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Greek localization for Plasma Battery applet UI (status, inhibition controls, power profile switching, tray text/tooltips, action labels).
- **Important symbols/configuration:**  
  - Header is relatively current: `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2024-09-09`.  
  - Extensive strings for new behavior: manual blocking of sleep/screen lock, app-level allow/unblock flows, thermal/performance constraints, profile requests.  
  - Many entries marked `#, fuzzy`; some untranslated `msgstr ""`, including plural forms and accessibility strings.
- **Dependencies:** Maps to QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`, `CompactRepresentation.qml`) in the Plasma applet.
- **Integration role:** User-facing power status and controls in panel/tray; directly impacts clarity of battery state, inhibition reasons, and power profile decisions.
- **Risks:**  
  - Fuzzy/empty strings in inhibition and profile messaging can miscommunicate control state.  
  - New regulatory/accessibility wording (explicit higher energy use text) must be accurate and preserved.
- **Study notes:** Audit all `fuzzy` entries first, then untranslated status/tooltip strings (`Remaining Time`, `Estimating…`, profile request plurals); keep short-string constraints where noted (“minimize length”).

## FILE: `sources/desktop/powerdevil/po/el/plasma_runner_powerdevil.po`

- **Purpose:** Greek localization for PowerDevil KRunner plugin keywords/actions (sleep/hibernate/hybrid sleep, brightness commands).
- **Important symbols/configuration:**  
  - Very stale translation metadata: `PO-Revision-Date: 2013-04-07` vs `POT-Creation-Date: 2025-11-17`.  
  - Critical keyword strings with spacing/placeholder requirements (e.g., `"screen brightness <percent value>"`, trailing-space keywords).  
  - Some key commands remain untranslated (`power`, `hybrid sleep`, `hybrid`) and fuzzy updates.
- **Dependencies:** Bound to `PowerDevilRunner.cpp` command matching and action text; consumed by KRunner query parser/presentation.
- **Integration role:** Governs discoverability and invocation of power actions from launcher search; keyword quality directly affects command recognition.
- **Risks:**  
  - Incorrect translation of keywords/placeholders/trailing spaces can break matching behavior.  
  - Large historical obsolete block indicates major drift and potential semantic mismatch with modern runner features.
- **Study notes:** Treat keyword entries as functional tokens, not just UI prose; validate search-term examples and parser-sensitive spacing after translation refresh.

## FILE: `sources/desktop/powerdevil/po/el/powerdevil.po`

- **Purpose:** Main Greek catalog for PowerDevil daemon/core components: notifications, shortcuts, battery/AC events, critical-action countdown prompts, device battery alerts.
- **Important symbols/configuration:**  
  - Header is relatively recent (`POT-Creation-Date: 2026-04-28`, `PO-Revision-Date: 2024-09-19`).  
  - Covers multiple modules (`actions/bundled/*`, `controllers/*`, `powerdevilcore.cpp`, `powerdevilapp.cpp`).  
  - Includes modern wording changes (“power cord” vs “adapter”), action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), and fuzzy translations.
- **Dependencies:** Used by PowerDevil daemon and related agents (brightness, shortcut categories, notifications); depends on KDE localization runtime and source string extraction.
- **Integration role:** Central localization layer for runtime power-management behavior and user notifications across desktop session.
- **Risks:**  
  - Fuzzy/outdated translations in safety-critical notifications (low/critical battery, shutdown/sleep countdown) can reduce user response quality.  
  - Terminology inconsistency across catalogs (sleep/suspend/standby, adapter/cord) may confuse users.
- **Study notes:** Harmonize glossary across all PowerDevil PO files; prioritize notification/action strings tied to automatic critical-battery behavior and hardware-state changes.

