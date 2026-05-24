# Research: sources/desktop/powerdevil/po/th/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013322-ef84f5698ed8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/th/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Thai localization catalog for the PowerDevil KCM (System Settings module) that configures power profiles and advanced battery/power behavior.
- **Important symbols/configuration:**  
  - PO header shows `POT-Creation-Date: 2026-02-07` but `PO-Revision-Date: 2010-12-17` (very old translation state).  
  - `Plural-Forms: nplurals=1; plural=0;` (Thai single plural form).  
  - Heavy use of `msgctxt` for disambiguation (`Suspend to RAM`, UI roles like `@label:spinbox`, `@info:status`).
- **Dependencies:** Generated from strings in C++/QML sources like `PowerButtonActionModel.cpp`, `PowerKCM.cpp`, `ui/*.qml`; consumed by KDE i18n (`kde-format`/gettext pipeline).
- **Integration role:** Drives localized text for advanced settings: battery thresholds, critical actions, charge limits, dim/off timers, sleep mode selection, and related settings-page links.
- **Risks:**  
  - Many `msgstr ""` are untranslated; multiple `#, fuzzy` entries indicate low-confidence carryovers.  
  - Newer UI terminology (power profiles, accessibility labels, run conditions) likely missing/inconsistent in Thai.  
  - Obsolete `#~` block is large, showing major historical UI churn.
- **Study notes:** Prioritize translation of safety-critical and action-triggering strings (critical battery actions, suspend/shutdown wording), then accessibility/context-rich labels.

---

## `sources/desktop/powerdevil/po/th/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Thai localization for the Plasma battery/power applet popup and tooltip surfaces.
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2026-05-22`, but Thai revision is from 2010.  
  - Contains applet state labels (`Charging`, `Discharging`, `Fully Charged`), inhibition UX strings, and power-profile messaging.  
  - Includes pluralized app-request messages and accessibility-only status strings.
- **Dependencies:** QML sources (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`), KDE localization runtime.
- **Integration role:** User-facing battery status, health warnings, time estimates, sleep/screen-lock inhibition control, and profile mode feedback in the panel applet.
- **Risks:**  
  - Many untranslated and fuzzy entries in high-visibility status text.  
  - Inhibition strings are nuanced; mistranslation can mislead users about whether sleep/lock is blocked.  
  - Performance/power-profile warning text is policy-sensitive and should remain precise.
- **Study notes:** Validate terminology consistency across applet + KCM (`Power Save`, `Balanced`, `Performance`, “not charging” variants), and verify accessibility strings are fully translated.

---

## `sources/desktop/powerdevil/po/th/plasma_runner_powerdevil.po`

- **Purpose:** Thai localization for PowerDevil’s KRunner plugin (power commands and brightness commands).
- **Important symbols/configuration:**  
  - Keyword strings are explicit command triggers (`power`, `suspend`, `sleep`, `hibernate`, `screen brightness <percent value>`).  
  - Context notes include strict formatting requirements like trailing spaces and placeholder position.
- **Dependencies:** `PowerDevilRunner.cpp` command matching and action descriptions; gettext/KDE i18n.
- **Integration role:** Enables localized discoverability and descriptions for runner actions: suspend modes and screen brightness setting.
- **Risks:**  
  - Translating command keywords incorrectly can break matching behavior.  
  - Special forms (`"screen brightness "` ending with space) are fragile.  
  - Mixed translated/untranslated keywords may create inconsistent UX for Thai users.
- **Study notes:** Treat keyword entries as functional interface contracts, not just UI prose; verify which entries are intended to remain in English for command compatibility.

---

## `sources/desktop/powerdevil/po/th/powerdevil.po`

- **Purpose:** Main Thai localization catalog for the PowerDevil daemon/core service and shared actions/notifications.
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2026-04-28` vs `PO-Revision-Date: 2010-12-18` (large drift).  
  - Covers global shortcut labels, daemon metadata, battery alerts, AC plug/unplug notifications, critical timeout actions (`Shut Down Now`, `Hibernate Now`, `Sleep Now`).
- **Dependencies:** Core/backend C++ sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled action files, brightness controllers/agents), KDE notification and shortcut systems.
- **Integration role:** Supplies localized strings for system notifications, power-event messaging, shortcut category/action names, and daemon identity text.
- **Risks:**  
  - Safety-critical battery-critical warnings/actions are partially untranslated/fuzzy.  
  - Inconsistent terminology across historical/obsolete strings may leak into maintenance mistakes.  
  - Large obsolete `#~` section indicates long migration history and potential translator confusion.
- **Study notes:** Highest priority QA target among these files because it affects daemon notifications and urgent battery workflows; align wording with current KCM/applet terminology to reduce cross-component inconsistency.

