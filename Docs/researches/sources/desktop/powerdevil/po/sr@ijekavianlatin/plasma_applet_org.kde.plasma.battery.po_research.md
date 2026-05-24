# Research: sources/desktop/powerdevil/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013315-5d39b6a3b41c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/sr@ijekavianlatin/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Serbian (Ijekavian Latin) localization for the PowerDevil KCM (System Settings power profiles/advanced settings UI).
- **Important symbols/config**:
  - Header: `Language: sr@ijekavianlatin`, `Plural-Forms: nplurals=4 ...`.
  - Heavy use of `msgctxt` for UI semantics (`@label`, `@accessible:name`, `@info:status`) and disambiguation (e.g., Sleep/Standby).
  - `%1` placeholders and pluralized duration units (`second/minute/.../year`) appear throughout.
  - Many entries are empty (`msgstr ""`), plus some `#, fuzzy`.
- **Dependencies**:
  - Source references include `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and multiple QML files under `ui/`.
  - Consumed by KDE i18n/gettext pipeline (`kde-format` markers).
- **Integration role**:
  - Provides localized text for advanced power policy editing: battery thresholds, critical actions, charge limits, suspend behavior, brightness/timeout controls, and related-settings navigation.
- **Risks**:
  - `PO-Revision-Date` (2017) vs `POT-Creation-Date` (2026) indicates likely drift.
  - Untranslated/fuzzy accessibility and safety text can degrade UX/compliance clarity.
  - Placeholder/plural mismatches would be high-impact in duration and threshold UI.
- **Study notes**:
  - Prioritize translating empty entries tied to critical battery actions and accessibility contexts.
  - Verify all `%1`/plural forms and accelerator markers (`&`) survive translation safely.

---

## FILE: `sources/desktop/powerdevil/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Localization for the Plasma battery/power applet UI and status messaging.
- **Important symbols/config**:
  - Header has same Serbian locale + 4-form plural rule; `POT-Creation-Date` is very recent (2026-05-22) but PO revision is 2017.
  - Strings cover battery state, inhibition toggles, power profiles, thermal constraints, and app-requested profile overrides.
  - Context-sensitive strings for accessibility and policy/legal phrasing (higher energy consumption warning).
  - Multiple plural forms and `%1` placeholders for percentages, time, and app counts.
- **Dependencies**:
  - Referenced QML: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`.
  - Depends on PowerDevil backend state/inhibition/profile APIs surfaced into Plasma UI.
- **Integration role**:
  - User-facing runtime status surface: charging/discharging, block sleep/lock behavior, profile switching feedback, failure notices.
- **Risks**:
  - Many new strings are untranslated or fuzzy; mixed English/Serbian likely in live applet.
  - Inhibition/power-profile messaging is behavior-critical; mistranslation can mislead user about sleep-lock state.
  - “Minimize string length” contexts can break layout if not respected.
- **Study notes**:
  - Audit fuzzy entries first in `InhibitionItem.qml` and notification/tooltip lines in `main.qml`.
  - Validate placeholder consistency in `%1` profile/app-count messages and short tooltip texts.

---

## FILE: `sources/desktop/powerdevil/po/sr@ijekavianlatin/plasma_runner_powerdevil.po`

- **Purpose**: Localization for KRunner power commands (sleep/hibernate/brightness actions and keywords).
- **Important symbols/config**:
  - Keyword-sensitive `msgctxt` entries (`power`, `sleep`, `screen brightness <percent value>`, trailing-space keywords).
  - Command descriptions and action labels (`Set Brightness to %1%`, `Suspend to RAM`, etc.).
  - PO revision is very old (2010) compared to POT (2025), with several empty/fuzzy strings.
- **Dependencies**:
  - Bound to `PowerDevilRunner.cpp` command matching and result presentation.
  - Uses KDE translation system with context-critical keyword tokens.
- **Integration role**:
  - Enables localized command discovery/execution in KRunner for suspend/hibernate/hybrid sleep and brightness adjustments.
- **Risks**:
  - Keyword translations can break discoverability if they diverge from expected matching behavior.
  - Trailing-space keyword entries are fragile; trimming/incorrect translation may break parsing.
  - Fuzzy command syntax help text can produce incorrect user expectations.
- **Study notes**:
  - Treat keyword/context strings as functional interface, not only UI text.
  - Verify `%1%` formatting and command examples align with actual parser behavior.

---

## FILE: `sources/desktop/powerdevil/po/sr@ijekavianlatin/powerdevil.po`

- **Purpose**: Core daemon/service localization for PowerDevil notifications, shortcuts, device battery warnings, and app metadata.
- **Important symbols/config**:
  - Associated catalogs include `powerdevilprofilesconfig` and `kdelibs4`.
  - Contains global shortcut labels (`Turn Off Screen`, brightness up/down, suspend/hibernate/power down), critical battery countdown actions, and external device battery alerts.
  - Broad use of contexts (`@action:inmenu`, `@info:credit`, device placeholders `%1 %2`, `%1% Remaining`).
  - Numerous fuzzy and empty modernized strings.
- **Dependencies**:
  - References C++ sources across actions/controllers/core (`actions/bundled/*`, `powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`).
  - Integrated with notification system, policy handling, activity manager, and hardware power events.
- **Integration role**:
  - Primary localization layer for runtime daemon prompts and critical power-state safety messaging.
- **Risks**:
  - Old PO revision (2017) vs POT 2026 suggests stale translations for newly introduced behavior text.
  - Critical battery/shutdown/hibernate countdown strings are safety-relevant; ambiguity is high risk.
  - Shortcut/action naming inconsistencies can confuse UI bindings and user mental model.
- **Study notes**:
  - Prioritize low-battery and emergency-action messages for translation quality.
  - Re-check fuzzy shortcut labels and modern terminology changes (“sleep” vs “suspend”, “power cord” wording).

