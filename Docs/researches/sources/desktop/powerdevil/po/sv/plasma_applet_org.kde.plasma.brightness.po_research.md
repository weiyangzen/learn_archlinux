# Research: sources/desktop/powerdevil/po/sv/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013317-a4b782d9bd7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/sv/kcm_mobile_power.po`

- **Purpose**: Swedish localization for the mobile power KCM (battery info page + basic screen/suspend/profile controls).
- **Important symbols/configuration**:
  - Header: `Project-Id-Version: plasma-settings`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - UI strings tied to `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`.
  - Includes battery technologies, charge states, timeout presets (`30 sec` … `Never`), and power profile labels.
- **Dependencies / integration role**:
  - Loaded via KDE i18n for the mobile power settings module.
  - Placeholder/context-heavy entries (`%1 %`, `%1%`, `msgctxt`) depend on exact formatting contracts in QML/C++.
- **Risks**:
  - `Power Save`, `Balanced`, `Performance`, and some “Power profile” labels are untranslated (`msgstr ""`), causing English fallback/inconsistent UX.
  - Mixed percent formatting (`%1%` source vs `%1 %` target) is intentional in Swedish but must remain placeholder-safe.
- **Study notes**:
  - Obsolete (`#~`) entries show UI evolution from older “Energy Settings” wording.
  - Good candidate for translation completeness audit focused on profile-related labels.

---

## FILE: `sources/desktop/powerdevil/po/sv/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Swedish localization for advanced PowerDevil profile configuration KCM (AC/Battery/Low Battery behaviors, thresholds, scripts, display, sleep modes).
- **Important symbols/configuration**:
  - Header: recent translator revision (`2025-11-21`), `Plural-Forms: nplurals=2`.
  - Core models referenced: `PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`.
  - Large QML surface: `GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, `RunScriptEdit.qml`, `TimeDurationComboBox.qml`.
  - Heavy use of `msgctxt` for accessibility labels and nuanced action descriptions.
- **Dependencies / integration role**:
  - Drives localized text for high-impact system settings (critical battery actions, lid/power button actions, brightness timers, script hooks).
  - Interacts indirectly with supported backend capabilities (unsupported-action warnings are localized here).
- **Risks**:
  - High placeholder/plural density (`%1`, singular/plural time units) makes regression risk high if source strings change.
  - Some Swedish phrasing differs subtly from source semantics in old/obsolete entries; maintainers should avoid reusing `#~` strings blindly.
- **Study notes**:
  - This file is a strong map of PowerDevil UX scope; useful to trace feature coverage without reading QML first.
  - Accessibility text coverage appears broad and deliberate; preserve contexts during updates.

---

## FILE: `sources/desktop/powerdevil/po/sv/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Swedish localization for Plasma “Power & Battery” applet (status, inhibition controls, power profiles, battery health/time messaging).
- **Important symbols/configuration**:
  - Header shows very recent POT (`2026-05-22`) and translation revision (`2026-01-23`)—likely partial lag.
  - Main components: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
  - Key domains: charging states, inhibition toggles (“block sleep/lock”), profile modes (`Power Save/Balanced/Performance`), thermal/performance constraints.
- **Dependencies / integration role**:
  - Frontline user-facing runtime status text for daemon/app interactions and policy overrides.
  - Reflects integration with power-profiles-daemon/TLP and per-app profile requests.
- **Risks**:
  - `PO-Revision-Date` predates `POT-Creation-Date`, so new upstream strings may be untranslated/missing until next update.
  - One notable style inconsistency: `Balanced` translated as lowercase `balanserad` in one entry (`PowerProfileItem.qml:45`), potentially inconsistent with title-case peers.
  - Complex inhibition reason strings are easy to break if placeholders/punctuation drift.
- **Study notes**:
  - Obsolete block documents major behavior redesign (manual/app blocking model got expanded).
  - Useful source for understanding policy arbitration messaging between user, app requests, and thermal constraints.

---

## FILE: `sources/desktop/powerdevil/po/sv/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose**: Swedish localization for Plasma “Brightness & Color” applet (display brightness, keyboard backlight/color, dark mode, night light).
- **Important symbols/configuration**:
  - Header: `Project-Id-Version: plasma-workspace`, plural rule for Swedish.
  - Components: `BrightnessItem.qml`, `DarkModeItem.qml`, `NightLightItem.qml`, `PopupDialog.qml`, `main.qml`.
  - Includes state labels (Off/Low/Medium/High/On), transition scheduling text, color temperature format `%1K`.
- **Dependencies / integration role**:
  - Integrates visually adjacent but distinct subsystems: backlight control, theme mode switching, Night Light scheduling/state.
  - Uses action labels linking to configuration pages (“Configure…”, “Configure Night Light…”).
- **Risks**:
  - Time/placeholders in transition messages (`%1`) must stay format-compatible with locale time rendering.
  - Potential UX ambiguity from translated “Suspend” meaning “disable Night Light” (context is provided, but translators must keep semantics crisp).
- **Study notes**:
  - Good example of context-tagged status taxonomy (`status` vs `phase`).
  - Compact file, low noise, suitable as baseline for terminology consistency across applets.

---

## FILE: `sources/desktop/powerdevil/po/sv/plasma_runner_powerdevil.po`

- **Purpose**: Swedish localization for KRunner PowerDevil plugin (query keywords + action/result text for sleep/hibernate/brightness commands).
- **Important symbols/configuration**:
  - Keyword-centric entries in `PowerDevilRunner.cpp` (`power`, `sleep`, `hibernate`, `screen brightness <percent value>`, etc.).
  - Includes parser-sensitive trailing-space keywords (`"screen brightness "`, `"dim screen "`).
  - Descriptive action strings: “Set Brightness to %1%”, “Dim screen totally/by half”.
- **Dependencies / integration role**:
  - Directly affects command discoverability and matching quality in KRunner for Swedish users.
  - Bridges free-text user input to power actions.
- **Risks**:
  - Translator changes to keyword tokens (especially trailing spaces/placeholders) can break matching behavior.
  - Old removed capabilities in `#~` (power profile/cpu policy keywords) indicate historical command churn; avoid reviving stale commands.
- **Study notes**:
  - This file is more functional than cosmetic; test coverage should include localized keyword matching, not just rendered output.
  - Context comments are operational requirements, not stylistic hints.

---

## FILE: `sources/desktop/powerdevil/po/sv/powerdevil.po`

- **Purpose**: Swedish localization for core PowerDevil daemon and shared backend actions (notifications, shortcut labels, low/critical battery flows, device battery alerts).
- **Important symbols/configuration**:
  - Header: `Project-Id-Version: powerdevil`, POT `2026-04-28`, PO revision `2025-07-28` (translation lag signal).
  - References span backend C++: bundled actions, controllers, `powerdevilcore.cpp`, `powerdevilapp.cpp`, brightness agent.
  - Contains critical user warnings and action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- **Dependencies / integration role**:
  - Central string layer for daemon behavior surfaced in notifications and global shortcuts across desktop components.
  - Tied to hardware state interpretation (AC plug, battery low/critical, peripheral batteries, thermal/power constraints).
- **Risks**:
  - There are `#, fuzzy` entries and at least one new string with empty `msgstr` (`The battery in “%1” is running low.`), implying incomplete/uncertain translation.
  - PO revision predates POT, so untranslated additions are expected.
  - High-severity messaging domain: mistranslations can mislead users during shutdown/hibernate countdowns.
- **Study notes**:
  - Obsolete section is extensive and useful for historical architecture/feature deprecation tracking.
  - Prioritize QA on fuzzy/empty strings in `powerdevilcore.cpp` paths before release.

