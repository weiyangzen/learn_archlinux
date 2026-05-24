# Research: sources/desktop/powerdevil/po/be/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013234-d2cc8fd9f047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/be/kcm_mobile_power.po`
- **Purpose:** Belarusian localization for the mobile-oriented PowerDevil KCM (battery info, device list, screen timeout controls, power profile UI).
- **Important symbols/config:** PO header includes `Language: be`, Belarusian `Plural-Forms` (4 forms), Crowdin/Lokalize metadata, and source anchors to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI files.
- **Dependencies:** KDE i18n pipeline (`ki18n`), QML/C++ message extraction, PowerDevil mobile KCM components.
- **Integration role:** Supplies runtime UI strings for battery status/technology labels, timeout options, and profile labels in the mobile power settings surface.
- **Risks:**  
  - `"%1 %2"` variant is translated as `"%1%2"` (no separator), which may hurt readability in composed battery labels.  
  - Consistency risk across files for shared terms (e.g., “Sleep/Suspend”, profile names).
- **Study notes:** Check placeholder fidelity (`%1`, `%2`, `%1%`) and semantic consistency of battery technology terms across other PowerDevil PO files.

## `sources/desktop/powerdevil/po/be/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Belarusian localization for advanced/profile-based Power Management configuration KCM (AC/Battery/Low Battery profiles, critical actions, charge limits, scripts, suspend/display policies).
- **Important symbols/config:** Extensive use of `msgctxt` for accessibility and UI role clarity (`@label`, `@info`, `@accessible:name`), pluralized duration units, and profile-specific action strings.
- **Dependencies:** PowerDevil profile KCM QML (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.), action/sleep models in C++.
- **Integration role:** Drives almost all visible text in advanced power profile configuration, including warnings and policy explanations.
- **Risks:**  
  - Long translated status/help text may overflow tighter UI layouts.  
  - Large obsolete (`#~`) section increases maintenance noise and can hide regressions during updates.  
  - Terminology drift possible between “sleep/standby/hibernate” labels and subtitles.
- **Study notes:** Prioritize QA on plural forms, accessibility-context strings, and all “unsupported on your system” warnings (high user-impact messaging).

## `sources/desktop/powerdevil/po/be/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Belarusian localization for Plasma battery/power applet (tray popup, status text, inhibition controls, power profile widget states).
- **Important symbols/config:** Strings map to `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; includes app-requested profile activation messaging and inhibition/unblock flows.
- **Dependencies:** Plasma applet UI, PowerDevil inhibition APIs, power-profile backend signals.
- **Integration role:** User-facing operational layer for everyday battery state, automatic sleep/lock blocking, and profile switching feedback.
- **Risks:**  
  - Many nuanced inhibition-state variants; mistranslation can invert meaning (“blocked” vs “allowed”).  
  - Contains fuzzy/obsolete legacy entries; potential confusion during future merges.  
  - Hardware-condition warnings (heat/lap detection) require precise tone for safety/compliance.
- **Study notes:** Validate all near-duplicate inhibition sentences and pluralized “applications requested” forms for Belarusian grammar accuracy.

## `sources/desktop/powerdevil/po/be/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Belarusian localization for Plasma Brightness & Color applet (display brightness, keyboard backlight/color, Night Light, dark mode toggle messaging).
- **Important symbols/config:** Status vocabulary for Night Light phases/states, `%1%` and `%1K` placeholders, menu actions (“Configure…”, suspend/resume hints).
- **Dependencies:** Brightness applet QML modules (`BrightnessItem`, `NightLightItem`, `DarkModeItem`, `PopupDialog`), display/backlight/Night Light services.
- **Integration role:** Provides concise status and control text for rapid tray interactions and assistive status announcements.
- **Risks:**  
  - Time-based transition strings are context-sensitive; mistakes can swap “scheduled” vs “complete by”.  
  - Mixed feature domains (brightness/theme/night light) can cause terminology inconsistency.
- **Study notes:** Focus QA on dynamic placeholders (`%1`, `%2`) and day/night transition semantics.

## `sources/desktop/powerdevil/po/be/plasma_runner_powerdevil.po`
- **Purpose:** Belarusian localization for PowerDevil KRunner plugin keywords and action descriptions (sleep/hibernate/hybrid/dim/brightness commands).
- **Important symbols/config:** Keyword-centric entries in `PowerDevilRunner.cpp`; some keywords intentionally remain English (`sleep`, `hibernate`, `screen brightness`, `dim screen`).
- **Dependencies:** KRunner matching logic, PowerDevil runner command handlers.
- **Integration role:** Enables command discovery and execution text in launcher search results for power actions.
- **Risks:**  
  - Localized vs non-localized keywords may reduce discoverability for Belarusian-only users.  
  - Keyword strings with required trailing spaces (`"screen brightness "`, `"dim screen "`) are fragile.
- **Study notes:** Confirm whether English keywords are deliberate compatibility choices; if so, consider adding Belarusian synonyms upstream rather than replacing existing triggers.

## `sources/desktop/powerdevil/po/be/powerdevil.po`
- **Purpose:** Core Belarusian localization for the PowerDevil daemon/service notifications, global shortcuts, battery warnings, and action labels.
- **Important symbols/config:** Covers core C++ modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agent); includes notification titles/bodies and shortcut names.
- **Dependencies:** PowerDevil daemon, notification system, global shortcut framework, battery/power event handling.
- **Integration role:** Central user-visible messaging for critical battery behavior, AC/battery transitions, and daemon identity/credits.
- **Risks:**  
  - Contains `#, fuzzy` entries and at least one effectively untranslated item (`msgid "The battery in “%1” is running low."` with empty `msgstr`), which can cause fallback English or inconsistent UX.  
  - High-impact safety prompts (shutdown/hibernate countdown) demand exact wording clarity.
- **Study notes:** Highest-priority review target in this group due to critical-path notifications; audit fuzzy/empty translations first, then consistency of “sleep/hibernate/suspend” phrasing across daemon and applet domains.

