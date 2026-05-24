# Research: sources/desktop/powerdevil/po/fr/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013258-b747cc77e8a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/fr/kcm_mobile_power.po`
- **Purpose:** French localization for the mobile-focused PowerDevil KCM UI (battery info, device battery types, screen timeout controls, and power profile labels).
- **Important symbols/configuration:**  
  `msgctxt` is used for disambiguation (for example power profile combobox labels, `%1` formatting contexts). Includes fixed timeout strings (`30 sec` … `Never`), battery state enums (`Charging`, `Discharging`, etc.), and battery technology enums.
- **Dependencies:** Source references point to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML pages (`ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`); formatting relies on KDE i18n (`kde-format`) and French plural rule header.
- **Integration role:** Supplies translated strings consumed by the mobile battery/power settings UI; keeps terminology aligned with profile model and battery applet vocabulary.
- **Risks:** Mixed punctuation/spacing conventions around `%` and legacy obsolete entries (`#~`) indicate historical formatting churn; translation changes can break UI sentence composition if `%1/%2` placeholders or sentence fragments are altered.
- **Study notes:** Header timestamps show this file is recently synced to a 2026 POT; useful baseline for current mobile power UX terminology in French.

## `sources/desktop/powerdevil/po/fr/kcm_powerdevilprofilesconfig.po`
- **Purpose:** French localization for the main Power Management configuration KCM, including global thresholds and per-profile behavior.
- **Important symbols/configuration:**  
  Covers action models (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`), duration-unit pluralization (`millisecond`…`year`), critical/low battery thresholds, charge limit controls, inactivity/lid/power-button behavior, and command/script trigger UI. Extensive use of `@label`, `@info`, `@accessible:name`, and `@option` contexts.
- **Dependencies:** Tied to C++ models and many QML components (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, `RunScriptEdit.qml`, `TimeDurationComboBox.qml`); depends heavily on placeholder correctness (`%1`, quoted `%1` states).
- **Integration role:** Central translation layer for the full profiles-config UX in System Settings; bridges policy engine concepts (sleep modes, profiles, thresholds) into user-facing French UI and accessibility text.
- **Risks:**  
  Pluralized French outputs for some singular forms appear grammatically inconsistent (`Après %1 secondes`, `%1 minutes` for singular branches), which can degrade UX quality.  
  Large number of conditional status messages increases chance of drift if upstream behavior changes.  
  Obsolete blocks (`#~`) show renamed flows (“After a period of inactivity”) that may still appear in docs/screenshots.
- **Study notes:** This is the densest locale file for policy semantics; best source for mapping PowerDevil configuration feature surface and warning language.

## `sources/desktop/powerdevil/po/fr/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** French localization for the Plasma battery/power applet popup, tooltip/status text, inhibition controls, and power profile interaction messaging.
- **Important symbols/configuration:**  
  Battery state strings, time-to-full/remaining labels, health warnings, inhibition status matrix (manual vs app-requested blocks), middle-click hints, profile mode statuses (`Performance`, `Power Save`, `Balanced`), and thermal/lap-detection constraints. Includes pluralized app-request messages and action buttons (`Unblock`, `Allow`).
- **Dependencies:** QML-driven components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`); depends on runtime power-profile backend availability (`power-profiles-daemon`, TLP interaction) reflected in strings.
- **Integration role:** User-visible operational layer of PowerDevil in Plasma shell; communicates live policy state, app inhibitions, and profile arbitration.
- **Risks:**  
  High density of closely related inhibition phrases can cause mistranslation ambiguity (sleep vs screen lock vs both).  
  Some strings include regulation-sensitive wording (“higher energy consumption”) and accessibility-specific phrasing that must stay semantically exact.  
  Older obsolete entries suggest significant UX evolution; stale translations could conflict with current behavior.
- **Study notes:** Best file to understand end-user state messaging and conflict handling between manual controls, applications, and backend power profile constraints.

## `sources/desktop/powerdevil/po/fr/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** French localization for Plasma Brightness & Color applet (display brightness, keyboard backlight/color, dark mode toggle, night light state).
- **Important symbols/configuration:**  
  Brightness level labels (`Off`/`Low`/`Medium`/`High`/`On`), `%1%` placeholders, dark mode action text, night light phase/state taxonomy (`Suspended`, `Morning Transition`, etc.), temperature format `%1K`, and scheduled transition messages.
- **Dependencies:** QML components (`BrightnessItem.qml`, `DarkModeItem.qml`, `NightLightItem.qml`, `PopupDialog.qml`, `main.qml`); integrates with night light and theme subsystems via surfaced controls/messages.
- **Integration role:** Provides localized UI strings for brightness/color quick controls in Plasma, including discoverability text for gestures (scroll/middle-click).
- **Risks:** Transition-status wording is time-sensitive and context-heavy; incorrect placeholders or tense can confuse users about current vs scheduled state. Consistency with battery/power applet terminology matters for cross-applet coherence.
- **Study notes:** Small but semantically rich file for state-machine wording (night light phases and transitions).

## `sources/desktop/powerdevil/po/fr/plasma_runner_powerdevil.po`
- **Purpose:** French localization for the KRunner PowerDevil runner that exposes suspend and brightness commands.
- **Important symbols/configuration:**  
  Keyword-trigger strings (`power`, `suspend`, `hibernate`, `dim screen`, `screen brightness <percent value>`), action descriptions, and result labels (`Set Brightness to %1%`, `Sleep`, `Hybrid sleep`). Includes keywords that must end with a space for parser matching.
- **Dependencies:** Bound to `PowerDevilRunner.cpp` command parsing and KRunner query matching behavior.
- **Integration role:** Enables natural-language/keyword command invocation for power actions and brightness adjustment through KRunner.
- **Risks:** Keyword translation directly affects discoverability and parser hit-rate; punctuation/casing deviations (for example localized capitalization) can reduce match quality. Header revision date (2023) lags POT date (2025), suggesting possible untranslated/new strings risk.
- **Study notes:** Crucial for understanding command-surface i18n constraints where literal tokens are functional, not just cosmetic.

## `sources/desktop/powerdevil/po/fr/powerdevil.po`
- **Purpose:** Core French localization for PowerDevil daemon/service notifications, global shortcuts, battery alerts, and app metadata.
- **Important symbols/configuration:**  
  Shortcut/action labels (screen off, suspend, hibernate, power off, brightness up/down), daemon description/credits, activity-policy inhibition messages, low/critical battery notifications, timed critical actions with CTA buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`), AC plug/unplug and charging-complete statuses.
- **Dependencies:** References C++ core/service modules (`actions/bundled/*`, `powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`, display controllers); relies on notifications framework and global shortcut categories.
- **Integration role:** Canonical translation backbone for runtime PowerDevil behavior across daemon, notifications, and shortcut surfaces; feeds multiple UX entry points beyond KCM/applets.
- **Risks:**  
  Safety-critical wording (critical battery countdown, immediate action buttons) must remain unambiguous.  
  Placeholder-rich device/battery messages (`%1`, `%2`) are sensitive to formatting/quoting errors.  
  Large obsolete tail indicates long-term API/UX changes; stale translations can reappear if legacy codepaths are revived.
- **Study notes:** Primary file for operational semantics and emergency flow language; combine with KCM/app applet files to map full PowerDevil user journey from config to runtime alerts.

