# Research: sources/desktop/powerdevil/po/en_GB/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013249-464cefb93dca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/en_GB/kcm_mobile_power.po`

- **Purpose**: en_GB localization for the mobile PowerDevil KCM (battery info, device list, screen timeout/suspend controls, power profile selector).
- **Important symbols/configuration**:
  - Metadata: `Project-Id-Version: plasma-mobile`, `POT-Creation-Date: 2026-03-08`.
  - Source anchors include `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`.
  - Key UI strings: timeout presets (`30 sec`…`Never`), battery states/technology labels, profile labels (`Power Save`, `Balanced`, `Performance`), “Dim/Turn off/Suspend after”.
- **Dependencies**:
  - KDE i18n pipeline (`kde-format`, `msgctxt`, plural forms).
  - QML/C++ IDs in mobile power module must stay in sync with msgids/contexts.
- **Integration role**: Supplies translated runtime text for the mobile power settings UI and model-backed profile/device labels.
- **Risks**:
  - Several strings are untranslated (`msgstr ""`) for power profile entries and related labels.
  - If source msgctxt/msgid changes in QML/C++, entries may become stale or orphaned.
- **Study notes**:
  - Good example of short preset labels + context-heavy format strings (`%1%`, `%1 %2 (Charging)`).
  - Includes obsolete (`#~`) history useful for migration/change tracking.

---

## `sources/desktop/powerdevil/po/en_GB/kcm_powerdevilprofilesconfig.po`

- **Purpose**: en_GB localization for advanced desktop Power Management profile configuration (AC/Battery/Low Battery behaviors, suspend/display/script actions, battery thresholds).
- **Important symbols/configuration**:
  - Metadata: `POT-Creation-Date: 2026-02-07`.
  - Source anchors: `PowerButtonActionModel.cpp`, `SleepModeModel.cpp`, `PowerProfileModel.cpp`, extensive `ui/*.qml`.
  - Rich contexts for accessibility and UI semantics (`@accessible:name`, `@label:combobox`, pluralized duration units).
  - Includes related-pages navigation strings (Notifications, Shortcuts, Screen Locking, Activities).
- **Dependencies**:
  - KCM QML forms and C++ models for actions/modes.
  - Correct plural forms and context disambiguation across many time/action strings.
- **Integration role**: Core translation file for desktop power profile UX and policy editing workflows.
- **Risks**:
  - Many untranslated entries (`msgstr ""`) in action/profile/mode labels.
  - Multiple `#, fuzzy` entries indicate uncertain carry-over and potential semantic mismatch.
  - High string-count file raises regression risk when upstream UI labels are refactored.
- **Study notes**:
  - Strong reference for KDE i18n best practices: contextual labels, accessibility naming, and action-specific wording.
  - Obsolete block documents legacy terminology shifts (“After a period of inactivity” -> newer phrasing).

---

## `sources/desktop/powerdevil/po/en_GB/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: en_GB localization for the Plasma battery applet (status text, inhibition controls, power profiles, tray/menu actions).
- **Important symbols/configuration**:
  - Metadata: `POT-Creation-Date: 2026-05-22`.
  - Source anchors: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`.
  - Covers battery state/time/health, inhibition states, per-app blocking messages, profile request/conflict messaging.
- **Dependencies**:
  - Applet QML components plus backend inhibition/profile state providers.
  - Accurate handling of `%1` placeholders/plurals for app counts and statuses.
- **Integration role**: User-facing strings for tray experience and interactive power/inhibition controls.
- **Risks**:
  - Several `fuzzy` entries around new inhibition UX copy and accessibility strings.
  - Mixed old/new terminology in obsolete block can cause inconsistency if reused.
  - Incorrect translation of inhibition semantics could mislead users about power-saving state.
- **Study notes**:
  - Notable shift toward explicit accessibility-only status text and compliance-style energy warning copy.
  - Good corpus for nuanced state messaging (“blocked”, “allowed”, “also blocking”, “wants to block”).

---

## `sources/desktop/powerdevil/po/en_GB/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose**: en_GB localization for Plasma Brightness & Color applet (display/keyboard brightness, Night Light, dark mode/theme controls).
- **Important symbols/configuration**:
  - Metadata: `POT-Creation-Date: 2026-01-18`.
  - Source anchors: `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`.
  - Key categories: brightness level labels, Night Light state/phase/timing, configure actions, applet title.
- **Dependencies**:
  - QML components tied to display backlight, Night Light service, and theme toggle logic.
  - Placeholder formatting for `%1%`, `%1K`, timed transitions.
- **Integration role**: Provides localized status and controls in the brightness/color tray popup and tooltip states.
- **Risks**:
  - Untranslated strings remain (e.g., `Dark Mode`, `Theme`, some configure-power-management action).
  - One fuzzy applet title entry indicates potential unresolved wording update.
- **Study notes**:
  - Demonstrates multi-feature applet localization where power and appearance controls intersect.
  - Useful for studying consistent “status sentence” patterns across dynamic phases.

---

## `sources/desktop/powerdevil/po/en_GB/plasma_runner_powerdevil.po`

- **Purpose**: en_GB localization for KRunner PowerDevil plugin commands and action descriptions (sleep/hibernate/hybrid/brightness).
- **Important symbols/configuration**:
  - Metadata: `POT-Creation-Date: 2025-11-17`.
  - Source anchors: `PowerDevilRunner.cpp`.
  - Command keywords include `power`, `suspend`, `sleep`, `hibernate`, `hybrid sleep`, `screen brightness <percent value>`, `dim screen`.
  - Explicit context notes about trailing spaces and placeholder placement are critical.
- **Dependencies**:
  - KRunner keyword matching behavior and command parser expectations.
  - i18n strings must preserve syntactic hints (e.g., ending space entries).
- **Integration role**: Enables discoverable natural-language command invocation for power actions via KRunner.
- **Risks**:
  - Any mistranslation of command keywords can break command matching/UX.
  - Placeholder misuse (`<percent value>`, `%1%`) can degrade command clarity.
- **Study notes**:
  - Strong example of localization with functional constraints, not just display text.
  - Obsolete entries show prior power-profile/governor command support history.

---

## `sources/desktop/powerdevil/po/en_GB/powerdevil.po`

- **Purpose**: main en_GB localization catalog for PowerDevil daemon/core actions, notifications, and shortcut labels.
- **Important symbols/configuration**:
  - Metadata: `POT-Creation-Date: 2026-04-28`.
  - Source anchors span daemon core and action modules: `powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*.cpp`, brightness agents/controllers.
  - Key domains: global shortcuts, AC/battery transition notifications, low/critical battery actions/timers, peripheral battery warnings, power profile switching.
- **Dependencies**:
  - Core daemon event flow and hardware/policy detection (battery type, charging status, thermal/peripheral conditions).
  - Notification/action framework expecting exact contexts/buttons.
- **Integration role**: Central translation layer for backend-driven user notifications and globally visible power actions across Plasma.
- **Risks**:
  - Some entries still fuzzy/newly revised (e.g., quote style and wording updates for low battery messages).
  - Large obsolete section indicates substantial historical churn; easy for outdated phrasing to leak into active strings during maintenance.
- **Study notes**:
  - Best file here for tracing PowerDevil behavior surface area (from shortcut registration to critical battery countdown UX).
  - Useful to map runtime event classes: state change, warning escalation, actionable notification, and user override/cancel paths.

