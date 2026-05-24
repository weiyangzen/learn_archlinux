# Research: sources/desktop/powerdevil/po/is/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013273-78a40a723e70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/is/kcm_mobile_power.po`
- **Purpose:** Icelandic localization for the mobile-oriented PowerDevil KCM (battery info, device list, screen timeout, suspend timing, power profile selection).
- **Important symbols/config:**
  - `Plural-Forms: nplurals=2; plural=n != 1;` (Icelandic plural rule).
  - Power profile labels from `PowerProfileModel.cpp` (`Power Save`, `Balanced`, `Performance`).
  - Time preset strings (`30 sec`, `1 min`, …, `Never`) used in UI combos.
  - Multiple `%1%`/`%1 %` placeholders and `msgctxt` entries for disambiguation.
- **Dependencies:** KDE i18n/gettext pipeline, QML views (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`), C++ model sources (`mobilepower.cpp`, `PowerProfileModel.cpp`).
- **Integration role:** Supplies user-visible Icelandic text for battery/device status and quick power behavior controls in the mobile power settings UI.
- **Risks:**
  - Placeholder correctness (`%1`, `%1%`) must remain exact.
  - Context collisions if `msgctxt` is altered or removed.
  - Short labels in combo boxes can truncate if translated longer.
- **Study notes:** Verify runtime formatting for charging labels (`%1 %2 (Charging)`), ensure battery technology terms are consistent with other PowerDevil PO files.

## `sources/desktop/powerdevil/po/is/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Icelandic localization for advanced/profile-based power management configuration KCM.
- **Important symbols/config:**
  - Covers action models (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`).
  - Heavy use of accessibility contexts (`@accessible:name:*`) and UI semantic contexts (`@label:*`, `@info:*`).
  - Time-unit pluralization and custom duration dialog strings (`milliseconds`…`years`).
  - Preserved obsolete history (`#~`) indicates prior wording/feature evolution.
- **Dependencies:** QML settings pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `RunScriptEdit.qml`, `DurationPromptDialog.qml`) and C++ KCM models.
- **Integration role:** Localizes critical configuration flows: low/critical battery policies, suspend behavior, display/keyboard brightness policies, script hooks, and cross-KCM navigation.
- **Risks:**
  - Accelerator markers (`&`) must remain unique/usable in related UI groups.
  - Long warning/help strings may overflow constrained dialogs.
  - Action semantics can be mistranslated (sleep vs standby vs hibernate).
  - Obsolete strings can confuse maintainers if mistaken for active entries.
- **Study notes:** Prioritize checks of safety-critical prompts (critical battery action), run-condition script labels, and all `%1`-parameterized timing strings.

## `sources/desktop/powerdevil/po/is/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Icelandic localization for Plasma battery/power applet UI (tray popup, compact state, inhibition controls, power profile panel).
- **Important symbols/config:**
  - Battery state/status vocabulary (`Charging`, `Discharging`, `Fully Charged`, `Not present`).
  - Inhibition UX strings for sleep/screen-lock blocking, including app-specific reason templates (`%1`, `%2`).
  - EU-regulation-facing energy consumption wording (explicit accessibility/status text).
  - Power profile state/error guidance including daemon dependency hint (`power-profiles-daemon`).
- **Dependencies:** QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and backend status providers.
- **Integration role:** Presents real-time battery/charging and policy-control messaging directly in user-facing shell interactions.
- **Risks:**
  - Inhibition strings are nuanced; small wording changes can invert meaning (block vs allow).
  - Accessibility-only status text must stay semantically complete.
  - `%1` app-name/reason placeholders require strict ordering/escaping.
  - String-length-sensitive lines (explicitly noted) risk clipping.
- **Study notes:** Validate all inhibition variants as a matrix (manual block/app block/sleep-only/lock-only), and ensure profile-mode warnings remain distinct.

## `sources/desktop/powerdevil/po/is/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Icelandic localization for Plasma Brightness & Color applet (display/keyboard brightness, Night Light, Dark Mode).
- **Important symbols/config:**
  - Discrete brightness labels (`Off/Low/Medium/High/On`) and percentage placeholders.
  - Night Light lifecycle/status phrases (scheduled, transitioning, suspended).
  - Temperature placeholder `%1K` and time placeholders `%1`.
- **Dependencies:** QML applet modules (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`) and display/night-light controllers.
- **Integration role:** Provides localized dynamic status and controls in the shell for brightness and color-temperature workflows.
- **Risks:**
  - Temporal/status phrases are easy to mistrender (scheduled vs complete).
  - Mixed terminology consistency (`Night Light`, `Næturlitir`, suspend/resume) affects UX clarity.
  - Placeholder formatting in compact status text must remain exact.
- **Study notes:** Confirm wording consistency between tooltip/status/popup contexts and check menu-action ellipsis style consistency (`…` vs `...`) against project conventions.

## `sources/desktop/powerdevil/po/is/plasma_runner_powerdevil.po`
- **Purpose:** Icelandic localization for KRunner power commands and descriptions.
- **Important symbols/config:**
  - Keyword translations (`power`, `suspend`, `hibernate`, `screen brightness`, `dim screen`) used for command matching.
  - Action labels/descriptions for suspend modes and brightness control.
  - Keyword entries requiring trailing spaces for parser behavior (`"screen brightness "`, `"dim screen "`).
- **Dependencies:** `PowerDevilRunner.cpp`, KRunner query matching/parsing, PowerDevil action backend.
- **Integration role:** Enables localized natural-language command discovery/execution from KRunner.
- **Risks:**
  - Keyword translation directly impacts discoverability and command triggering.
  - Trailing-space-sensitive tokens can silently break matching if edited.
  - Ambiguity between similar Icelandic verbs may reduce hit quality.
- **Study notes:** Test representative queries in Icelandic (`skjábirta 50`, `svæfa`, `leggja í dvala`) and verify both exact-keyword and descriptive matching behavior.

## `sources/desktop/powerdevil/po/is/powerdevil.po`
- **Purpose:** Core Icelandic localization for PowerDevil daemon/service notifications, shortcut names, and runtime power-event messaging.
- **Important symbols/config:**
  - Global shortcut/action labels (`Turn Off Screen`, `Suspend`, `Hibernate`, brightness adjustments).
  - Event notifications for low/critical battery, AC plug/unplug, charge completion, external device battery warnings.
  - Activity policy inhibition messages from `powerdevilcore.cpp`.
  - Command-line/app metadata (`powerdevilapp.cpp` description and credits).
- **Dependencies:** Core daemon C++ modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, action controllers, brightness agents) and KDE notification framework.
- **Integration role:** Localizes system-level power behavior communication across notifications, settings categories, and shortcut catalogs.
- **Risks:**
  - Safety-critical warning text must be unambiguous (shutdown/hibernate/sleep countdown).
  - Device-specific low-battery messages rely on `%1` substitution and correct typographic quoting.
  - Terminology drift across files (`gangstýring`, `orkuprófíl`, sleep/standby wording) can confuse users.
- **Study notes:** Cross-check consistency with applet/KCM PO files for shared terms, and verify countdown/action button texts remain action-safe under stress conditions.

