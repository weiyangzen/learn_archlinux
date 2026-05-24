# Research: sources/desktop/powerdevil/po/eu/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013255-ff5db0343029`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/eu/kcm_mobile_power.po`
- **Purpose:** Basque localization for the Plasma Mobile power KCM (battery info, screen/suspend timers, power profile selection).
- **Important symbols/config:** Timer presets (`30 sec`…`Never`), power profile labels (`Power Save/Balanced/Performance`), battery state/technology enums, and multiple `%1` percent-format strings with `msgctxt`.
- **Dependencies:** Strings are sourced from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI files (`ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`).
- **Integration role:** User-facing language layer for mobile power settings and battery diagnostics UI.
- **Risks:** High placeholder sensitivity (`%1%`, `%1 %`, `%%1` patterns); any mismatch can break display. Some legacy `#~` entries indicate churn and possible regression surface during merges.
- **Study notes:** Metadata is current (POT and PO revision both 2026-03-08), suggesting active maintenance.

## `sources/desktop/powerdevil/po/eu/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Basque localization for desktop advanced power profile configuration KCM.
- **Important symbols/config:** Action models (power button, lid, sleep modes), duration units (singular/plural), battery thresholds, charge-limit controls, profile-specific behavior, command/script triggers, accessibility labels.
- **Dependencies:** C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) plus many QML pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `RunScriptEdit.qml`, etc.).
- **Integration role:** Core text surface for configuring AC/Battery/Low-battery behavior and advanced policy wiring.
- **Risks:** Semantic mistranslation risk spotted: “Limit the maximum battery charge” appears translated as limiting *minimum* charge; could mislead users. Also many length-constrained combobox strings (explicit cautions in source comments).
- **Study notes:** Strong use of `@accessible:*` and `@info:*` contexts; this file is central for UX clarity and compliance messaging.

## `sources/desktop/powerdevil/po/eu/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Basque localization for Plasma battery/power applet (status, inhibition controls, power profile UI).
- **Important symbols/config:** Battery states, health warnings, remaining/full time messaging, manual/app inhibition text, profile mode states, app-request pluralization.
- **Dependencies:** QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Integration role:** Primary quick-access runtime UX for power status and policy overrides.
- **Risks:** Several strings are behavior-critical and nuanced (manual block vs app block). One mapping appears inconsistent: a “screen locking only” msgid is translated like “sleep + screen locking,” which can confuse action scope.
- **Study notes:** Includes policy/energy-consumption warning text and app-level inhibition governance, not just battery telemetry.

## `sources/desktop/powerdevil/po/eu/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Basque localization for Brightness & Color applet (display brightness, keyboard backlight/color, Night Light, dark mode toggle).
- **Important symbols/config:** Level labels (`Off/Low/Medium/High/On`), `%1%` brightness placeholders, Night Light phase/status matrix, transition schedule/completion times, Kelvin placeholder `%1K`.
- **Dependencies:** QML components (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`).
- **Integration role:** Runtime control surface for visual comfort and illumination features.
- **Risks:** State/action wording must stay distinct (status vs button labels like “Suspend”). Gesture hints (scroll/middle-click) are discoverability-critical and easy to mistranslate.
- **Study notes:** This file bridges multiple subsystems (display, theme, Night Light, keyboard hardware), so terminology consistency matters across modules.

## `sources/desktop/powerdevil/po/eu/plasma_runner_powerdevil.po`
- **Purpose:** Basque localization for PowerDevil KRunner plugin keywords and action descriptions.
- **Important symbols/config:** Trigger keywords (`power`, `suspend`, `hibernate`, `dim screen`, `screen brightness <percent value>`), imperative result labels (`Set Brightness to %1%`), and keyword entries that must end with a space.
- **Dependencies:** `PowerDevilRunner.cpp` and KRunner query matching behavior.
- **Integration role:** Natural-language command entrypoint for power/suspend/brightness actions.
- **Risks:** Very high parser sensitivity: keyword wording, placeholders, and trailing spaces directly affect matchability. Revision is older (PO 2023 vs POT 2025), so freshness gap should be watched.
- **Study notes:** Obsolete entries show historical scope changes (older profile/governor commands removed), useful for archaeology when debugging missing runner intents.

## `sources/desktop/powerdevil/po/eu/powerdevil.po`
- **Purpose:** Basque localization for the PowerDevil daemon core, notifications, and global shortcut labels.
- **Important symbols/config:** Shortcut action names, battery low/critical notifications, 60-second emergency countdown actions (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), device-specific low-battery messages (mouse/keyboard/phone/Bluetooth), AC plug/unplug state messages.
- **Dependencies:** Core C++ sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agent/controllers).
- **Integration role:** Backend-facing user communication layer across daemon events, system notifications, and shortcut catalog.
- **Risks:** Active `fuzzy` markers and at least one empty `msgstr` suggest untranslated or not-finalized entries that may fall back to source language. Also spotted probable mistranslations in keyboard-brightness shortcut labels (translated as screen brightness).
- **Study notes:** This is the highest-impact localization file for runtime trust/safety messaging; prioritize QA on placeholders, fuzzy entries, and emergency-action text clarity.

