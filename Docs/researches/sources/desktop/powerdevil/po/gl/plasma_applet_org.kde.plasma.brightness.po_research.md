# Research: sources/desktop/powerdevil/po/gl/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013262-10451e0c9c24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/gl/kcm_mobile_power.po`
- **Purpose:** Galician localization catalog for the mobile Power KCM UI (battery info, device list, screen timeout/suspend controls, power profile selector).
- **Important symbols/config:** `msgctxt` is used for disambiguation (`@option:combobox`, percentage placeholders like `%1 %`/`%1%`); time presets are hardcoded label strings from `mobilepower.cpp`.
- **Dependencies:** Source refs point to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML views (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`), plus KDE i18n/gettext tooling.
- **Integration role:** Supplies end-user text for the mobile battery/power settings surface in Plasma Mobile.
- **Risks:** Several power-profile strings are untranslated (`Power Save`, `Balanced`, `Performance`, `Power Profile`, `Power profile`), creating mixed-language UI in a key control path.
- **Study notes:** POT is newer (`2026-03-08`) than PO revision (`2024-06-09`), so drift is expected; verify all recently added power-profile entries and placeholder formatting consistency.

## FILE: `sources/desktop/powerdevil/po/gl/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Galician localization for the desktop Power Management KCM, including global battery thresholds, per-profile behavior (AC/Battery/Low Battery), suspend/display/brightness actions, and script hooks.
- **Important symbols/config:** Dense use of semantic contexts (`@label:*`, `@accessible:name:*`, `@info:status`), pluralized duration units, and state labels (`On AC Power`, `On Battery`, `On Low Battery`).
- **Dependencies:** C++ model strings (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) plus QML config screens (`GlobalConfig.qml`, `ProfileConfig.qml`, `RunScriptEdit.qml`, etc.).
- **Integration role:** Primary translation layer for System Settings power profiles configuration and related deep-link pages (Notifications/Shortcuts/Screen Locking/etc.).
- **Risks:** Contains fuzzy entries (for example the advanced settings button text), which may indicate unreviewed semantic changes; large volume of accessibility labels increases regression surface if placeholders/wording shift.
- **Study notes:** Obsolete `#~` history shows recent wording and behavior-model changes (inactivity/script phrasing); useful for migration diffs and translator QA.

## FILE: `sources/desktop/powerdevil/po/gl/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Galician catalog for the Plasma Battery applet (battery status, health/time estimates, inhibition controls, and power profile UI).
- **Important symbols/config:** Key components are `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; includes accessibility-only status text and inhibition action labels (`Unblock`, `Allow`).
- **Dependencies:** Plasma applet QML runtime, PowerDevil inhibition/power-profile state, and KDE localization contexts/plurals.
- **Integration role:** User-facing text for tray/popup behavior that surfaces real-time power policy, app inhibition conflicts, and performance/power-save requests.
- **Risks:** Multiple fuzzy and/or empty translations in newly added inhibition/accessibility strings (including `Allow` and several “...is blocking...” variants), likely causing mixed-language UX and weaker accessibility output.
- **Study notes:** POT (`2026-05-22`) is much newer than PO revision (`2025-06-19`); prioritize reviewing newly introduced inhibition semantics because wording encodes policy direction (block vs allow).

## FILE: `sources/desktop/powerdevil/po/gl/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Galician localization for the Brightness & Color applet (display/keyboard brightness, Night Light, theme/dark mode controls).
- **Important symbols/config:** Strings map to `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`; includes dynamic placeholders (`%1%`, `%1K`, `%1` time).
- **Dependencies:** Plasma brightness/night-light UI components and KDE i18n contexts.
- **Integration role:** Provides text for quick settings interactions and status narration around brightness and color temperature state.
- **Risks:** Untranslated entries exist for newer theme features (`Dark Mode`, `Switch to %1`, `Theme`), plus fuzzy header text (`Brightness & Color`), indicating partial coverage of recent UI additions.
- **Study notes:** Check consistency between Night Light state labels and main status sentences to avoid contradictory wording in notifications/tooltips.

## FILE: `sources/desktop/powerdevil/po/gl/plasma_runner_powerdevil.po`
- **Purpose:** Galician localization for the PowerDevil KRunner plugin commands/results (sleep/hibernate/hybrid and brightness commands).
- **Important symbols/config:** Keyword-sensitive strings (e.g., `power`, `suspend`, `screen brightness `, `dim screen `) and action/result labels (`Set Brightness to %1%`, `Sleep`, `Hibernate`).
- **Dependencies:** `PowerDevilRunner.cpp` command parser/matcher behavior and KDE i18n extraction.
- **Integration role:** Controls discoverability and natural-language invocation of power actions via KRunner.
- **Risks:** PO revision is old (`2023-09-09`) relative to POT (`2025-11-17`); keyword translations are high-risk because spacing/casing/content directly affects command matching quality.
- **Study notes:** Preserve trailing-space semantics in keyword entries and re-validate all parser-bound terms after updates.

## FILE: `sources/desktop/powerdevil/po/gl/powerdevil.po`
- **Purpose:** Core Galician catalog for the PowerDevil daemon/service: global shortcuts, battery/power-source notifications, critical battery countdown actions, and app metadata.
- **Important symbols/config:** Strings sourced from `actions/bundled/*`, `powerdevilcore.cpp`, brightness agents, and app bootstrap; includes actionable notification buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- **Dependencies:** Core PowerDevil C++ modules, notification stack, global shortcut system, and i18n contexts.
- **Integration role:** Base translation layer for daemon-level UX across desktop notifications and power control interactions.
- **Risks:** Some new/changed strings are fuzzy or untranslated (e.g., shortened peripheral battery warnings, `Running on AC Power`), which is significant because these messages are operational and time-sensitive.
- **Study notes:** Compare revised concise warning copy against older verbose `#~` entries to ensure meaning was preserved during localization updates.

