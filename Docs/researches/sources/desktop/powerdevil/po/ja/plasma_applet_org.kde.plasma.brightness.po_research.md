# Research: sources/desktop/powerdevil/po/ja/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013276-faba481ee4b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ja/kcm_mobile_power.po`

- **Purpose**: Japanese localization catalog for the mobile-oriented PowerDevil KCM UI (`BatteryPage.qml`, `main.qml`, `Graph.qml`, `PowerProfileModel.cpp`), covering battery info, screen timeout actions, suspend timing, and power profiles.
- **Important symbols/config**:
  - Header shows `POT-Creation-Date: 2026-03-08` but `PO-Revision-Date: 2020-11-08`.
  - Many `msgstr` are empty, including core UI strings (`Power Save`, `Battery Information`, `Suspend device after`, etc.).
  - `Plural-Forms: nplurals=1; plural=0;` (Japanese).
- **Dependencies**: KDE i18n pipeline (`kde-format`, context-aware `msgctxt`), strings sourced from C++ and QML.
- **Integration role**: Provides runtime Japanese text for mobile power settings; currently behaves partly as fallback-to-English due to untranslated entries.
- **Risks**:
  - Major localization incompleteness; user-visible mixed language.
  - Old revision date suggests this catalog is not maintained in sync with current POT.
- **Study notes**:
  - Prioritize filling empty strings for high-frequency labels/actions.
  - Verify punctuation/spacing consistency for percent placeholders (`%1%`, `%1 %`).

---

## `sources/desktop/powerdevil/po/ja/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Main Japanese localization for Power Management profile configuration KCM (advanced/global settings + per-profile behavior).
- **Important symbols/config**:
  - Extensive coverage of `GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, `RunScriptEdit.qml`.
  - Includes accessibility strings (`@accessible:name:*`), warnings (`@info:status`), and command/script run-condition labels.
  - Has at least one `#, fuzzy` entry (`Open "Screen Locking" settings page`).
- **Dependencies**: KCM UI logic for battery thresholds, sleep modes, brightness, power button/lid actions, script hooks, related-settings deep links.
- **Integration role**: Core text layer for configuring power policies across AC/battery/low-battery profiles.
- **Risks**:
  - Fuzzy entry may ship outdated phrasing.
  - Very high string volume raises consistency risk (terminology drift: sleep/standby/suspend).
  - Potential copy mismatch: one Japanese description under shortcuts appears to mention notifications section.
- **Study notes**:
  - Audit all fuzzy and recently changed deep-link strings first.
  - Cross-check terminology mapping for `Sleep`, `Standby`, `Suspend`, `Hybrid sleep` across files.

---

## `sources/desktop/powerdevil/po/ja/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Japanese localization for Plasma battery/power applet popup and status text.
- **Important symbols/config**:
  - Covers battery states, health warnings, inhibition controls, power profile switching, and app-requested profile changes.
  - Contains regulatory-style energy-consumption warning copy and accessibility-only status strings.
  - POT is very recent (`2026-05-22`), PO revision is `2026-03-26` (likely newer source strings than translation).
- **Dependencies**: Applet QML (`BatteryItem`, `InhibitionItem`, `PowerProfileItem`, `main.qml`) and backend capability detection (TLP, `power-profiles-daemon`, thermal/lap constraints).
- **Integration role**: Primary end-user power state surface in Plasma panel; also communicates policy overrides/inhibitors.
- **Risks**:
  - Date mismatch implies possible untranslated/new strings.
  - Complex inhibitor grammar with `%1/%2` placeholders can produce awkward/incorrect Japanese if not carefully maintained.
- **Study notes**:
  - Compare against latest POT for missing entries.
  - Validate concise strings marked length-sensitive and context-dependent inhibition variants.

---

## `sources/desktop/powerdevil/po/ja/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose**: Japanese localization for Plasma brightness/color applet (screen brightness, keyboard backlight/color, Night Light, Dark Mode toggle).
- **Important symbols/config**:
  - Covers `BrightnessItem`, `NightLightItem`, popup sections, and applet status lines.
  - Some entries remain untranslated (`Dark Mode`, `Switch to %1`, `Theme`).
  - Contains one fuzzy marker on applet title shift (`Brightness & Color`).
- **Dependencies**: Applet QML modules and settings entry points (`Configure Night Light…`, power management config link).
- **Integration role**: User-facing controls/status for display illumination and color temperature behavior.
- **Risks**:
  - Mixed-language UI from untranslated strings.
  - Fuzzy title can cause inconsistent naming with other components/docs.
- **Study notes**:
  - Prioritize untranslated theme-related strings to avoid English leakage.
  - Verify consistency of “Night Light” handling (kept in English vs localized term).

---

## `sources/desktop/powerdevil/po/ja/plasma_runner_powerdevil.po`

- **Purpose**: Japanese localization for KRunner PowerDevil runner keywords, descriptions, and action labels.
- **Important symbols/config**:
  - Keyword entries (`power`, `hybrid sleep`, `hybrid`) include empty `msgstr`; others translated.
  - Contains keyword strings requiring exact matching behavior and trailing-space-sensitive entries (`screen brightness `, `dim screen `).
  - Old PO revision (`2022-08-18`) vs POT (`2025-11-17`).
- **Dependencies**: `PowerDevilRunner.cpp` command parser and KRunner matching semantics.
- **Integration role**: Enables Japanese discoverability of power commands through launcher search.
- **Risks**:
  - Untranslated keywords may reduce match quality for Japanese users.
  - Mis-editing spacing-sensitive keywords can break parsing/matching.
  - Stale catalog likely missing newer runner features.
- **Study notes**:
  - Treat keyword strings as functional tokens, not just UI text.
  - Reconcile hybrid sleep terminology with KCM/applet catalogs.

---

## `sources/desktop/powerdevil/po/ja/powerdevil.po`

- **Purpose**: Core daemon/service Japanese localization for PowerDevil backend notifications, shortcut names, battery alerts, and app metadata.
- **Important symbols/config**:
  - Strings span actions (`dpms`, `handlebuttonevents`, brightness agents), core notifications (`battery low/critical`, AC plug events), and app credits.
  - Includes fuzzy/newly reworded battery-low device messages (`“%1”` smart quotes) and some empty/new entries.
  - Global shortcut/action names are localized and category-grouped under “Power Management”.
- **Dependencies**: PowerDevil daemon core, notification system, global shortcut registration, hardware controllers.
- **Integration role**: Backbone localization for system-level power events and user prompts.
- **Risks**:
  - Fuzzy entries on warning texts can degrade clarity in critical battery scenarios.
  - Terminology inconsistency across device-specific low-battery alerts (mouse/phone/Bluetooth/device generic).
- **Study notes**:
  - Audit fuzzy/blank entries tied to safety-critical flows (critical battery countdown actions).
  - Ensure consistent translation style for quoted device names and `%1%` formatting across alert variants.

