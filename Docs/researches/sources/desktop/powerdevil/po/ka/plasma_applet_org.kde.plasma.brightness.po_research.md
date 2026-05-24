# Research: sources/desktop/powerdevil/po/ka/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013277-ebdcac0361ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/ka/kcm_mobile_power.po`
- **Purpose:** Georgian (`ka`) localization for the mobile-oriented Power KCM (`plasma-settings`), especially battery info, device types, screen timeout labels, and power profile labels.
- **Important symbols/config:** Standard PO header (`Project-Id-Version: plasma-settings`), `Plural-Forms: nplurals=2; plural=(n != 1);`, heavy use of `msgctxt` for disambiguation (for profiles and formatted percentages), source anchors in `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI files.
- **Dependencies:** KDE i18n/KI18n pipeline, Gettext PO compilation, runtime QML/C++ string lookups from the referenced PowerDevil/KCM components.
- **Integration role:** Supplies locale text for battery pages and quick settings in mobile power configuration UX; keeps labels consistent with shared power-profile vocabulary.
- **Risks:** Placeholder-sensitive strings (`%1`, `%1%`) can break UI meaning if altered; semantic drift between source and translation can happen in status labels; obsolete (`#~`) entries indicate historical churn and possible terminology carryover.
- **Study notes:** Cross-check with `ui/main.qml` and `ui/BatteryPage.qml` for context-sensitive phrasing and with profile model strings to ensure consistent “Power Save/Balanced/Performance” terminology across modules.

## FILE: `sources/desktop/powerdevil/po/ka/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Georgian localization for advanced PowerDevil profile configuration KCM (`powerdevil`), covering suspend behavior, button/lid actions, battery thresholds, charge limits, script hooks, and related-settings navigation.
- **Important symbols/config:** `Project-Id-Version: powerdevil`; pluralized time-unit families (`millisecond`→`year`); many accessibility contexts (`@accessible:name:*`), warning/info statuses, and “Custom…” option strings across multiple comboboxes.
- **Dependencies:** PowerDevil profile backend models (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`) plus QML configuration views (`GlobalConfig.qml`, `ProfileConfig.qml`, dialog/edit components).
- **Integration role:** Defines the text surface of the primary desktop power policy editor, including compliance-oriented warnings (energy-consumption notices) and action descriptions that map directly to backend capabilities.
- **Risks:** High placeholder density (`%1`, quoted state names) and duplicated-but-contextual strings increase mistranslation risk; long caution-tagged labels may overflow in constrained UI; unsupported-action warnings require precise wording to avoid user misconfiguration.
- **Study notes:** Verify consistency of action verbs across power-button/lid/inactivity paths; review deprecated `#~` history to understand renamed UX concepts (e.g., inactivity phrasing and script execution labels).

## FILE: `sources/desktop/powerdevil/po/ka/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Georgian localization for Plasma Battery applet UI in `plasma-workspace`, including battery state, inhibition controls, profile switching, and tooltip/status messaging.
- **Important symbols/config:** `Project-Id-Version: plasma-workspace`; plural strings for application-request counts; strong use of contextual strings for accessibility-only text and inhibition semantics; profile-state and error/reporting strings (`Failed to activate %1 mode`).
- **Dependencies:** QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and runtime services like power profile daemon/TLP integration.
- **Integration role:** User-facing runtime status layer for power/battery controls in the panel, bridging daemon state (charging, inhibition, profile availability) into actionable applet text.
- **Risks:** Behavioral nuance in inhibition strings is easy to lose (manual block vs app block vs prevented block); plural/placeholder mistakes can invert meaning; guidance about `power-profiles-daemon` must stay technically accurate with backend detection logic.
- **Study notes:** Track relationships between inhibition actions (`Unblock`/`Allow`) and their explanatory strings; compare applet power-profile wording against KCM wording for cross-surface consistency.

## FILE: `sources/desktop/powerdevil/po/ka/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Georgian localization for Plasma Brightness & Color applet, including display/keyboard brightness, dark mode toggle, and Night Light status/controls.
- **Important symbols/config:** Status-phase vocabulary for Night Light (morning/day/evening/night), action labels (`Configure…`, `Suspend`), temperature placeholder format `%1K`, and per-display brightness patterns.
- **Dependencies:** QML modules (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`) and underlying brightness/night-light services.
- **Integration role:** Presents live brightness/color state and quick actions in the panel popup; ties into both power-management entry points and theme/color workflows.
- **Risks:** Time/phase status strings can be confusing if translated inconsistently; `%1` placeholders for time/temperature/display names are critical; compact UI demands short, clear labels.
- **Study notes:** Validate that “suspended/unavailable/not enabled/not running” distinctions remain semantically distinct; check consistency of “Configure Night Light…” and power-management navigation language.

## FILE: `sources/desktop/powerdevil/po/ka/plasma_runner_powerdevil.po`
- **Purpose:** Georgian localization for the KRunner PowerDevil runner commands and descriptions (sleep/hibernate/hybrid, dimming, brightness setting).
- **Important symbols/config:** Keyword-oriented `msgctxt` notes (runner trigger terms), command-pattern strings with required trailing space (`"screen brightness "` / `"dim screen "`), and placeholder command syntax (`<percent value>`).
- **Dependencies:** `PowerDevilRunner.cpp` command parser/matcher; KRunner localization pipeline.
- **Integration role:** Enables localized command discovery and action text in launcher search, mapping typed keywords to power actions.
- **Risks:** This file appears older (`PO-Revision-Date: 2023-09-08`) than POT date (`2025-11-17`), suggesting potential staleness; keyword translation quality directly affects command discoverability; formatting constraints (trailing spaces/placeholders) are fragile.
- **Study notes:** Prioritize checking whether new upstream runner strings are untranslated; verify localized keywords still align with parser expectations and user typing behavior.

## FILE: `sources/desktop/powerdevil/po/ka/powerdevil.po`
- **Purpose:** Core Georgian localization for the PowerDevil daemon/service, including notifications, critical-battery countdown actions, shortcut names, and device battery alerts.
- **Important symbols/config:** `Project-Id-Version: powerdevil`; translator metadata; extensive notification/action strings tied to concrete code paths (`powerdevilcore.cpp`, bundled action modules, brightness agent).
- **Dependencies:** PowerDevil daemon runtime, notification framework, global shortcut registration, power/battery hardware state controllers.
- **Integration role:** Provides localized operational messaging for system-level power events (AC/battery transitions, low/critical warnings, charging complete, suspend/hibernate/shutdown triggers).
- **Risks:** Safety-critical messaging must remain unambiguous (critical battery countdown and immediate action buttons); placeholder/device-name interpolation (`%1`, `%1 %2`) must be exact; translation mistakes here can affect user response to urgent power events.
- **Study notes:** Map critical warning strings to timeout/action code in `powerdevilcore.cpp`; compare terminology for “sleep/hibernate/power off” with KCM/applet/runner files to maintain end-to-end consistency.

