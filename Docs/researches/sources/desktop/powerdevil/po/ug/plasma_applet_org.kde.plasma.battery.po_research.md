# Research: sources/desktop/powerdevil/po/ug/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013326-9acaf3440844`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ug/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Uyghur localization for the PowerDevil KCM (system settings module) covering profile configuration, battery thresholds, sleep modes, brightness, script hooks, and related settings-page links.
- **Important symbols/config**:
  - Header metadata is current (`POT-Creation-Date: 2026-02-07`, `PO-Revision-Date: 2026-04-01`).
  - `Plural-Forms: nplurals=1; plural=0;` matches Uyghur grammar handling.
  - Heavy use of `msgctxt` for disambiguation (e.g., sleep variants, accessibility labels, button semantics).
  - Includes pluralized unit strings and `%1` placeholders across timing/percentage UI.
- **Dependencies**: KDE i18n/gettext pipeline, QML UI files (`ui/*.qml`) and C++ models (`PowerButtonActionModel`, `SleepModeModel`, etc.) referenced by source locations.
- **Integration role**: Supplies user-facing text for advanced power settings UI; directly affects clarity of critical actions (sleep/hibernate/shutdown thresholds and behaviors).
- **Risks**:
  - Placeholder/grammar mismatches in long explanatory strings could mislead on critical battery actions.
  - Accessibility-context strings must remain semantically exact; regressions here affect screen-reader UX.
  - Obsolete `#~` entries are present; low risk runtime-wise but can add translator maintenance noise.
- **Study notes**:
  - Verify `%1` and plural unit consistency against current QML formatting logic.
  - Prioritize review of warning/status messages tied to power loss and critical-level actions.

---

## `sources/desktop/powerdevil/po/ug/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Uyghur localization for Plasma battery applet UI: battery state, time estimates, inhibition (sleep/screen-lock blocking), and power profile controls.
- **Important symbols/config**:
  - Fresh catalog dates (`POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2026-04-01`).
  - Many accessibility-only status strings and action labels (`Unblock`, `Allow`, manual block toggle).
  - `%1` placeholders used for percentages, app names, reasons, and remaining time.
  - Includes conditional messaging for thermal/lap-detection performance constraints.
- **Dependencies**: QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`), PowerDevil backend state, profile daemon/TLP detection paths.
- **Integration role**: Primary end-user power status surface in Plasma panel; localization quality directly impacts operational decisions (charging, blocking sleep, performance mode).
- **Risks**:
  - Ambiguity in inhibition strings can cause users to incorrectly think sleep/lock is active/inactive.
  - Long strings flagged for minimal length may overflow in constrained applet layouts.
  - Old `#~` legacy entries suggest feature churn; easy to carry stale terminology.
- **Study notes**:
  - Audit “blocked vs allowed” wording for strict polarity correctness.
  - UI-fit check for compact-mode strings and `%1` interpolations.

---

## `sources/desktop/powerdevil/po/ug/plasma_runner_powerdevil.po`

- **Purpose**: Uyghur localization for the PowerDevil KRunner plugin commands and action descriptions (sleep/hibernate/hybrid/brightness controls).
- **Important symbols/config**:
  - Old translator revision (`PO-Revision-Date: 2013-09-08`) versus newer template (`2025-11-17`) indicates likely lag.
  - Keyword entries (`power`, `suspend`, `screen brightness ...`) are functionally important, not just cosmetic.
  - Trailing-space-sensitive keywords are explicitly marked in context.
- **Dependencies**: `PowerDevilRunner.cpp`, KRunner query parsing behavior, KDE localization matching rules.
- **Integration role**: Enables command discovery and execution from launcher/search; translation quality affects command matching usability.
- **Risks**:
  - Translating keywords too literally can reduce discoverability if users type English command forms.
  - Trailing-space keyword entries are fragile; accidental edits can break parsing patterns.
  - Stale catalog likely misses newer command/profile capabilities.
- **Study notes**:
  - Revalidate keyword strategy (localized-only vs mixed discoverability).
  - Diff against current POT to identify missing/obsolete runner intents.

---

## `sources/desktop/powerdevil/po/ug/powerdevil.po`

- **Purpose**: Core Uyghur localization for PowerDevil daemon notifications, global shortcut names, battery warnings, and power-state transitions.
- **Important symbols/config**:
  - Template is recent (`POT-Creation-Date: 2026-04-28`) but translation revision is old (`2013-09-08`), high staleness signal.
  - Contains shortcut/action strings for screen/keyboard brightness and power actions.
  - Has fuzzy markers and at least one apparently untranslated active entry (`msgstr ""` for a low-battery device message).
- **Dependencies**: Core C++ modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions/controllers), KDE notification and shortcut systems.
- **Integration role**: Feeds critical runtime warnings and action prompts (low/critical battery countdown, shutdown/sleep buttons, AC/battery transitions).
- **Risks**:
  - Outdated translations in safety-critical notifications can cause user misinterpretation during low-power events.
  - Fuzzy/untranslated strings can surface mixed-language UX in high-urgency dialogs.
  - Legacy `#~` backlog indicates long-term drift from current feature set.
- **Study notes**:
  - High-priority candidate for translation refresh/sync with latest POT.
  - Validate all `%1/%2/%3` placeholders and quoted device-name messages in critical battery paths.

