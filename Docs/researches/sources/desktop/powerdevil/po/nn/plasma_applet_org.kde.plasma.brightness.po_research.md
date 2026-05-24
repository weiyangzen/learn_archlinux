# Research: sources/desktop/powerdevil/po/nn/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013295-224740cc3452`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/nn/kcm_mobile_power.po`
- Purpose: Norwegian Nynorsk (`nn`) localization for the mobile power KCM UI (battery info, device list, screen timeout/suspend controls, and power profile labels).
- Important symbols/configuration: Standard gettext/KDE PO header (`Plural-Forms: nplurals=2; plural=n != 1;`), heavy use of `msgctxt` for UI disambiguation, and source anchors to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files under `ui/`.
- Dependencies: Generated from PowerDevil C++/QML source strings; consumed by KDE i18n runtime via gettext catalogs.
- Integration role: Provides localized text for the mobile-oriented Power settings page in Plasma Settings/PowerDevil.
- Risks: Several profile-related entries are untranslated (`msgstr ""` for `Power Save`, `Balanced`, `Performance`, `Power Profile`, `Power profile`), and `PO-Revision-Date` (2024-03-17) lags behind `POT-Creation-Date` (2026-03-08), so new UI strings may appear in English.
- Study notes: Cross-check `PowerProfileModel.cpp` and `ui/main.qml` for profile selector UX and fallback behavior when translations are missing.

## `sources/desktop/powerdevil/po/nn/kcm_powerdevilprofilesconfig.po`
- Purpose: Nynorsk localization for the full PowerDevil profiles configuration KCM (AC/Battery/Low Battery profiles and advanced power settings).
- Important symbols/configuration: Broad coverage of action models (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`) and many accessibility/context labels in QML (`@accessible:name`, `@info:status`, `@label:*`).
- Dependencies: Tied to KCM source/QML (`PowerKCM.cpp`, `ui/GlobalConfig.qml`, `ui/ProfileConfig.qml`, etc.); loaded by KDE System Settings.
- Integration role: Defines user-facing wording for policy editing (sleep/hibernate actions, battery thresholds, charge limits, display behavior, script hooks, related settings links).
- Risks: Mostly complete and current (revision 2026-03-01), but string-length-sensitive entries (`caution: watch for string length`) can still cause UI truncation/regression if changed without layout checks.
- Study notes: Good reference file for terminology consistency across power actions and for how accessibility strings are localized in KDE QML forms.

## `sources/desktop/powerdevil/po/nn/plasma_applet_org.kde.plasma.battery.po`
- Purpose: Nynorsk localization for the Plasma battery/power tray applet UI, including battery status, inhibition controls, and power profile controls.
- Important symbols/configuration: Contains applet UI strings from `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; includes pluralized app-request messages and many accessibility-context strings.
- Dependencies: Runtime dependency on Plasma applet QML and PowerDevil back-end state (battery, inhibition, power profiles, thermal/lap detection hints).
- Integration role: User-facing status and actions in the system tray for power and battery management.
- Risks: Multiple `#, fuzzy` entries and some empty translations (`msgstr ""`, e.g., `Allow`, several inhibition/profile lines); PO revision (2024-09-22) is much older than POT (2026-05-22), increasing chance of mixed-language UI and outdated wording.
- Study notes: Prioritize reviewing `InhibitionItem.qml` entries first; they include nuanced policy states and new regulatory/accessibility messaging.

## `sources/desktop/powerdevil/po/nn/plasma_applet_org.kde.plasma.brightness.po`
- Purpose: Nynorsk localization for the Brightness & Color tray applet (screen brightness, keyboard backlight/color, Night Light, dark mode toggle).
- Important symbols/configuration: Source references span `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, and `main.qml`; includes mode/phase/status strings and shortcut hints.
- Dependencies: Plasma brightness applet QML + backend features (display brightness controls, Night Light, theme switching).
- Integration role: Provides localized text for quick settings popup and status text in tray interactions.
- Risks: Some strings remain untranslated (`Dark Mode`, `Switch to %1`, `Theme`, `&Configure Power Management…`) and at least one fuzzy entry (`Brightness & Color`), with POT (2026-01-18) newer than PO revision (2024-09-25).
- Study notes: Check untranslated theme/dark-mode terms for consistency with other KDE modules before filling gaps.

## `sources/desktop/powerdevil/po/nn/plasma_runner_powerdevil.po`
- Purpose: Nynorsk localization for the PowerDevil KRunner plugin (keywords, action labels, descriptions for sleep/hibernate/brightness commands).
- Important symbols/configuration: Keyword-sensitive `msgctxt` entries (e.g., `power`, `suspend`, `screen brightness ` with required trailing space), and command-pattern strings with placeholders.
- Dependencies: Bound to `PowerDevilRunner.cpp`; behavior depends on KRunner query matching and PowerDevil actions.
- Integration role: Enables localized discoverability and invocation of power actions from KRunner.
- Risks: Keyword translation quality is high-impact; inconsistent sleep/hibernate terminology in keyword mappings can reduce match accuracy or confuse users. Trailing-space keywords are fragile if edited.
- Study notes: Validate localized keywords against actual KRunner matching behavior, not just linguistic correctness.

## `sources/desktop/powerdevil/po/nn/powerdevil.po`
- Purpose: Core Nynorsk catalog for the PowerDevil daemon/backend notifications, global shortcut names, and power-state messaging.
- Important symbols/configuration: Covers C++ backend/action sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*.cpp`, brightness agent/controller files); includes notification titles/bodies and shortcut labels.
- Dependencies: PowerDevil daemon runtime, KDE notification system, global shortcuts, device/battery event handling.
- Integration role: Central localization layer for daemon-level UX: critical battery workflows, AC/battery transitions, peripheral battery alerts, and action names exposed elsewhere.
- Risks: Contains fuzzy and untranslated entries (e.g., one device battery low message variant and some recently updated wording), so runtime notifications may be partially English or inconsistent. Also includes many safety-critical battery warnings where wording clarity matters.
- Study notes: Prioritize verification of low/critical battery notification strings and action-button text (`Shut Down Now`, `Sleep Now`, `Cancel`) since these affect urgent user decisions.

