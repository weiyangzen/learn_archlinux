# Research: sources/desktop/powerdevil/po/et/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013253-c5a9c63e1ab5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/et/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Estonian localization catalog for the PowerDevil KCM (System Settings module) covering advanced/global power settings and per-profile behavior UI.
- **Important symbols/configuration**:
  - Header metadata: `POT-Creation-Date: 2026-02-07`, but `PO-Revision-Date: 2020-09-28` (stale translation baseline).
  - Rich `msgctxt` usage for accessibility/UI semantics (`@accessible:name:*`, `@label:*`, `@info:*`, `@title:*`), plus plural forms for time units and delay options.
  - Strings map to specific sources: `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml` (`GlobalConfig.qml`, `ProfileConfig.qml`, etc.).
- **Dependencies**:
  - GNU gettext PO tooling + KDE i18n extraction pipeline.
  - Runtime consumers are QML/C++ KCM components in PowerDevil.
- **Integration role**:
  - Supplies translated labels/options for battery thresholds, critical actions, sleep modes, brightness/dimming timers, charge limit controls, and “related pages” navigation.
- **Risks**:
  - Many `msgstr ""` untranslated entries: likely fallback to English in UI.
  - `#, fuzzy` markers indicate uncertain translations that may be outdated/inaccurate.
  - Heavy context-specific strings (similar wording in different controls) increase mistranslation risk if context ignored.
- **Study notes**:
  - Prioritize untranslated and fuzzy entries in `ui/ProfileConfig.qml` and `ui/GlobalConfig.qml` since they are high-visibility settings surfaces.
  - Verify pluralized duration strings against Estonian grammar (`Plural-Forms: nplurals=2`).

---

## `sources/desktop/powerdevil/po/et/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Estonian localization for the Plasma battery/power applet UI (status text, inhibition controls, power profiles, tooltips, menu actions).
- **Important symbols/configuration**:
  - Header: `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2020-10-08` (translation lag).
  - Covers QML components: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
  - Includes accessibility-focused status strings and policy-sensitive warnings (manual blocking of sleep/lock, energy-consumption notices).
  - Contains pluralized application-count messages and `%1/%2` placeholder-driven app/reason strings.
- **Dependencies**:
  - Plasma applet QML runtime + KDE translation system.
  - Indirectly tied to PowerDevil/UPower/power-profile backends via displayed state.
- **Integration role**:
  - User-facing shell layer for battery state, charge estimates, inhibition state, and power-profile requests/conflicts from apps.
- **Risks**:
  - Multiple fuzzy entries around inhibition semantics can mislead users about what is blocked.
  - Untranslated/new strings for power profile behaviors and thermal restrictions may reduce clarity in critical UX paths.
  - Placeholder/context mistakes (`%1/%2`, singular/plural branches) can break message meaning.
- **Study notes**:
  - Review all inhibition-related strings first (`InhibitionItem.qml`) due to behavioral/legal clarity implications.
  - Validate profile-related messaging consistency with KCM terminology (`Power Save`, `Balanced`, `Performance`).

---

## `sources/desktop/powerdevil/po/et/plasma_runner_powerdevil.po`

- **Purpose**: Estonian localization for the KRunner PowerDevil plugin commands and result texts (sleep/hibernate/hybrid sleep/brightness actions).
- **Important symbols/configuration**:
  - Header: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2019-10-30`.
  - Key command keywords in `PowerDevilRunner.cpp` (`power`, `suspend`, `sleep`, `hibernate`, `screen brightness <percent value>`, `dim screen`).
  - Includes keyword variants requiring trailing spaces and parameter placeholders.
- **Dependencies**:
  - KRunner query matching behavior (keywords are functional triggers, not just display text).
  - PowerDevil action execution backend.
- **Integration role**:
  - Bridges textual runner queries to power actions and brightness control commands.
- **Risks**:
  - Keyword translation quality directly impacts discoverability and command matching behavior.
  - Fuzzy/untranslated command forms may produce partial localization and user confusion.
  - Placeholder formatting (`%1%`, `<percent value>`, required trailing space) is easy to break.
- **Study notes**:
  - Treat keyword strings as quasi-API contracts; validate against runner parsing expectations.
  - Compare translated keywords with common Estonian user search terms to preserve usability.

---

## `sources/desktop/powerdevil/po/et/powerdevil.po`

- **Purpose**: Core Estonian localization for the PowerDevil daemon and bundled actions (notifications, shortcuts, battery alerts, AC/battery transitions, brightness controls).
- **Important symbols/configuration**:
  - Header: `POT-Creation-Date: 2026-04-28`, `PO-Revision-Date: 2020-04-26`.
  - Source coverage includes daemon/core/action files: `powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*.cpp`, brightness agents/controllers.
  - Defines global shortcut names (`Turn Off Screen`, `Suspend`, `Hibernate`, brightness +/-), critical-battery countdown actions, and device-type battery warnings.
  - Includes modernized phrasing and typography (e.g., quoted device names with “ ” in msgids).
- **Dependencies**:
  - PowerDevil daemon runtime, KDE notification stack, global shortcut system, hardware power/battery backends.
- **Integration role**:
  - Primary localization layer for daemon-originated user-visible events and action labels across desktop power management.
- **Risks**:
  - Stale PO vs recent POT suggests missing coverage for newer behaviors.
  - High-severity notification strings (critical battery, shutdown/sleep countdown) must remain precise; fuzzy/untranslated entries can impact user response.
  - Legacy obsolete blocks are large; maintenance noise can hide active-string regressions.
- **Study notes**:
  - Audit active (non-obsolete) entries tied to critical flows first: `powerdevilcore.cpp` battery-critical messaging and immediate action buttons.
  - Cross-check terminology consistency with applet/KCM catalogs to avoid mixed wording across KDE surfaces.

