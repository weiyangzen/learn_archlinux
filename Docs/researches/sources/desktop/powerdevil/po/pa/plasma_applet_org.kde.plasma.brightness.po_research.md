# Research: sources/desktop/powerdevil/po/pa/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013298-01a01763438b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/pa/kcm_mobile_power.po`
- **Purpose:** Punjabi localization for the mobile-oriented Power KCM (`plasma-settings`) battery/power UI.
- **Important symbols/config:** Time presets (`30 sec`…`Never`), battery metadata labels, device-type labels, charge-state strings, and power profile labels from `PowerProfileModel.cpp`/`ui/*.qml`.
- **Dependencies:** KDE i18n pipeline (`kde-format`), QML UI files (`BatteryPage.qml`, `main.qml`, `Graph.qml`), backend model strings from C++.
- **Integration role:** Provides user-facing text for mobile power settings and battery info views.
- **Risks:** Several active strings are untranslated (`Power Save`, `Balanced`, `Performance`, `Power Profile`, `Power profile`), and PO revision date (2024-01-28) lags POT (2026-03-08), suggesting localization drift.
- **Study notes:** Good use of context markers (`msgctxt`) and percent placeholders; audit untranslated entries first.

### `sources/desktop/powerdevil/po/pa/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Punjabi localization for desktop Power Profiles configuration KCM (advanced/global + per-profile controls).
- **Important symbols/config:** Models for power button/sleep/profile actions, `GlobalConfig.qml` battery thresholds + charge limits, `ProfileConfig.qml` idle/lid/display/brightness/script hooks, duration units/plurals.
- **Dependencies:** PowerDevil KCM QML/C++ models, accessibility labels, KCM deep links (Notifications, Shortcuts, Screen Locking, Activities).
- **Integration role:** Covers most policy-editing UX for AC/Battery/Low Battery profiles.
- **Risks:** Accelerator markers (`&`) and long caution strings are dense and may create UI/shortcut collisions; terminology consistency around “sleep/standby/hibernate” should be regression-checked.
- **Study notes:** Translation coverage is high and current (PO 2026-01-24 vs POT 2026-02-07); obsolete history shows major UI evolution from legacy profile manager flows.

### `sources/desktop/powerdevil/po/pa/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Punjabi localization for Plasma battery applet (`Power & Battery`) popup, tooltip/status text, inhibition controls, and power profiles widget text.
- **Important symbols/config:** Battery state/time/health strings, inhibition status/actions (`Unblock`/`Allow`), power profile statuses (`Automatic`, unavailable reasons), TLP and `power-profiles-daemon` guidance.
- **Dependencies:** QML components (`BatteryItem`, `InhibitionItem`, `PowerProfileItem`, `main.qml`), PowerDevil backend inhibition/profile state.
- **Integration role:** Primary end-user runtime surface for battery status and quick power-management toggles.
- **Risks:** Safety/energy messaging must stay precise (EU-related wording present); many nuanced inhibition strings increase risk of mistranslation inconsistency.
- **Study notes:** Broad and modern coverage (POT 2026-05-22); obsolete/fuzzy backlog exists but active strings appear largely translated.

### `sources/desktop/powerdevil/po/pa/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Punjabi localization for Plasma `Brightness & Color` applet (display/keyboard brightness, Night Light, Dark Mode).
- **Important symbols/config:** Brightness level labels (`Off/Low/Medium/High/On`), `%1%` placeholders, Night Light phase/status/transition scheduling, configuration actions.
- **Dependencies:** QML items (`BrightnessItem`, `NightLightItem`, `DarkModeItem`, `PopupDialog`, `main.qml`) and Night Light/theme services.
- **Integration role:** User-facing strings for quick brightness/color controls and status reporting.
- **Risks:** Mixed action/state phrasing (e.g., translated “Suspend” text) may affect clarity; time/temperature placeholders require strict runtime formatting correctness.
- **Study notes:** Compact, focused catalog with good contextual tagging; translation appears up-to-date and near-complete.

### `sources/desktop/powerdevil/po/pa/plasma_runner_powerdevil.po`
- **Purpose:** Punjabi localization for the KRunner PowerDevil runner (sleep/hibernate/dim/brightness command discovery and actions).
- **Important symbols/config:** Keyword tokens (`power`, `suspend`, `hibernate`, `dim screen`, `screen brightness <percent value>`), action labels (`Set Brightness to %1%`, `Sleep`, `Hibernate`, `Hybrid sleep`).
- **Dependencies:** `PowerDevilRunner.cpp`, KRunner keyword matching behavior, percent parsing patterns.
- **Integration role:** Enables localized command/query interaction for power actions via KRunner.
- **Risks:** Header is stale (PO 2023-10-23 vs POT 2025-11-17). Keyword entries marked “should end with a space” are translation-sensitive; missing/trimmed trailing spaces can break matching behavior.
- **Study notes:** Treat keyword/localized parser strings as high-risk test points; runtime validation in Punjabi locale is important.

### `sources/desktop/powerdevil/po/pa/powerdevil.po`
- **Purpose:** Core Punjabi localization for PowerDevil daemon/service notifications, global shortcut names, battery alerts, and runtime status messaging.
- **Important symbols/config:** Shortcut category/actions, AC/battery transition notifications, low/critical countdown actions (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), device-specific battery warnings.
- **Dependencies:** Core C++ modules (`powerdevilcore.cpp`, bundled actions, brightness agent), notification system, global shortcuts.
- **Integration role:** Central text layer for daemon behavior and safety-critical user prompts across KDE Power Management.
- **Risks:** Active fuzzy/untranslated content exists (e.g., one device-battery low string has empty `msgstr`; fuzzy flags on nearby battery messages), which can cause fallback-to-English or inconsistent Punjabi at runtime.
- **Study notes:** Prioritize clearing fuzzy/empty active entries in battery warning paths; these are high-visibility and user-impacting.

