# Research: sources/desktop/powerdevil/po/pl/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013299-65d4ec2d6b3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/pl/kcm_mobile_power.po`

- **Purpose:** Polish localization for the mobile power KCM (battery/device view + basic power behavior controls).
- **Important symbols/configuration:** Standard PO header, Polish plural rule (`nplurals=3`), many UI strings from `ui/main.qml`, `ui/BatteryPage.qml`, `PowerProfileModel.cpp`, and timeout presets from `mobilepower.cpp` (`30 sec`…`Never`).
- **Dependencies:** KDE i18n/gettext pipeline; runtime UI in QML/C++; PowerDevil power profile model.
- **Integration role:** Supplies visible labels/statuses for mobile-oriented power settings and battery detail pages.
- **Risks:**  
  - Placeholder/context sensitivity (`%1%`, `%1 %2`, contextual charging text) can break UX if mistranslated.  
  - Historical `#~` entries show churn; stale assumptions may persist in translator memory.
- **Study notes:** Good reference for battery taxonomy terms (battery types, charge states) and short-form timing vocabulary used across mobile power UI.

## FILE: `sources/desktop/powerdevil/po/pl/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Polish localization for advanced/profile-based PowerDevil settings KCM.
- **Important symbols/configuration:**  
  - Action models: `PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`.  
  - Heavy `ui/ProfileConfig.qml` and `ui/GlobalConfig.qml` coverage (idle actions, lid/power button behavior, dim/off timing, charge limits, scripts, related KCM links).  
  - Extensive pluralized duration units (`millisecond`…`year`).
- **Dependencies:** KDE System Settings KCM framework, PowerDevil backend capability detection (supported/unsupported actions), script runner UI.
- **Integration role:** Text layer for the main configurable policy surface (AC/Battery/Low Battery profiles and global thresholds).
- **Risks:**  
  - Accessibility and semantic contexts (`@accessible:name`, `@info:status`) require precision; errors impact screen-reader quality and warnings clarity.  
  - Many similar time/action strings increase inconsistency risk.  
  - Some Polish wording choices (“posiedzenie”) may be stylistically unusual for session-related strings.
- **Study notes:** Central file for understanding how PowerDevil exposes policy knobs and validation messaging to users.

## FILE: `sources/desktop/powerdevil/po/pl/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Polish localization for Plasma Battery applet popup, status text, and interaction hints.
- **Important symbols/configuration:**  
  - `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.  
  - Covers battery state, health, time estimates, sleep/lock inhibition flows, app-requested profile activation, thermal/lap constraints.
- **Dependencies:** Plasma applet UI, PowerDevil inhibition APIs, power profile backend (`power-profiles-daemon` messaging), possibly TLP coexistence.
- **Integration role:** User-facing operational control center in panel popup for battery + inhibition + profile switching.
- **Risks:**  
  - Critical explanatory strings (manual block → higher energy use) carry regulatory/compliance intent; mistranslation risk is high-impact.  
  - Dynamic placeholders (`%1`, `%2`) and plural forms in app-request counts must remain grammatically and semantically correct.  
  - POT date (`2026-05-22`) is newer than PO revision date (`2026-02-21`), indicating likely untranslated/new delta risk.
- **Study notes:** Best source for runtime behavior language around inhibition arbitration (manual block vs app block vs allow/unblock actions).

## FILE: `sources/desktop/powerdevil/po/pl/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose:** Polish localization for Plasma Brightness & Color applet (display brightness, keyboard backlight, Night Light, dark mode toggle).
- **Important symbols/configuration:**  
  - `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`.  
  - Status-phase vocabulary for Night Light transitions and schedule/complete times.
- **Dependencies:** Plasma brightness controls, Night Color subsystem, theme switching integration.
- **Integration role:** Supplies panel-facing text for quick brightness/color controls and status reporting.
- **Risks:**  
  - Time-phase labels are easy to swap semantically (scheduled vs complete, day vs night transition).  
  - Compact labels (`Off/On`, `%1K`) must stay short for constrained UI space.
- **Study notes:** Useful for mapping user-visible states to underlying Night Light lifecycle and multi-control popup structure.

## FILE: `sources/desktop/powerdevil/po/pl/plasma_runner_powerdevil.po`

- **Purpose:** Polish localization for PowerDevil KRunner plugin keywords, descriptions, and action labels.
- **Important symbols/configuration:**  
  - Keyword entries in `PowerDevilRunner.cpp` (`power`, `suspend`, `hibernate`, `screen brightness <percent value>`, etc.).  
  - Command-style phrases with trailing-space constraints and placeholder rules.
- **Dependencies:** KRunner query parsing/matching, PowerDevil suspend/brightness actions.
- **Integration role:** Bridges natural-language runner queries to power actions (sleep/hibernate/hybrid/dim/set brightness).
- **Risks:**  
  - Keyword translations directly affect discoverability and command matching behavior.  
  - Special constraints (“should end with a space”, placeholder position) are easy to violate.  
  - PO revision (`2024-07-20`) vs POT (`2025-11-17`) suggests likely lag.
- **Study notes:** Key file for localization-sensitive command UX; validates how translated aliases influence runner ergonomics.

## FILE: `sources/desktop/powerdevil/po/pl/powerdevil.po`

- **Purpose:** Core Polish localization for the PowerDevil daemon/service, notifications, and global shortcut names.
- **Important symbols/configuration:**  
  - Strings from daemon/core C++ paths (`powerdevilcore.cpp`, `powerdevilapp.cpp`, action controllers, brightness agents).  
  - Notification flows: low/critical battery, AC plug/unplug, shutdown/hibernate/sleep countdown, device battery alerts.  
  - Global shortcut/action labels for screen and keyboard brightness/power actions.
- **Dependencies:** PowerDevil core daemon, notifications framework, activity manager, hardware backlight and power backend.
- **Integration role:** Canonical text source for system-level power events and actionable warnings across desktop session.
- **Risks:**  
  - Safety-critical messages (“system will shut down in 60 seconds”) must be unambiguous.  
  - Device-specific placeholders and quoted names can produce awkward output if punctuation/grammar mismatches occur.  
  - Large obsolete block indicates long-term evolution; legacy terms may drift from current UX terminology.
- **Study notes:** Primary file to understand runtime semantics of PowerDevil state transitions, warnings, and user intervention prompts.

