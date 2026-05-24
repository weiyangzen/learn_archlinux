# Research: sources/desktop/powerdevil/po/lv/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013284-c946e0be14d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/lv/kcm_mobile_power.po`
- **Purpose:** Latvian localization for the Plasma Mobile power KCM (battery info, screen timeouts, suspend timing, power profile labels).
- **Important symbols/config:** Standard PO metadata (`Plural-Forms` for Latvian, KDE `kde-format`, many `msgctxt` hints for UI semantics); references point to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI pages.
- **Dependencies:** Consumed by KDE i18n tooling at build/runtime; tied to PowerDevil mobile KCM C++ models and QML (`BatteryPage.qml`, `Graph.qml`, `main.qml`).
- **Integration role:** Provides user-facing text for mobile power settings and battery type/state rendering.
- **Risks:** `Power Save`, `Balanced`, `Performance`, and `Power Profile` entries are untranslated (`msgstr ""`), so UI may fall back to English. One wording appears semantically off (`Suspend device after` translated as suspending “screen”).
- **Study notes:** Check completion status for profile-related strings first; verify placeholder/percent formatting consistency (`%1%` vs `%1 %`) against Latvian style policy.

## `sources/desktop/powerdevil/po/lv/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Latvian localization for desktop Power Management KCM profile configuration and advanced settings.
- **Important symbols/config:** Extensive `msgctxt` usage for accessibility and UI roles (`@label`, `@accessible:name`, `@info:status`), pluralized duration units, and many power-action enums from C++ models.
- **Dependencies:** Linked to PowerDevil KCM backend models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) and QML forms (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`).
- **Integration role:** Covers nearly all profile-editing flows: inactivity actions, lid/power-button behavior, brightness timings, charge limits, and script hooks.
- **Risks:** Contains at least one `#, fuzzy` entry (advanced settings button), indicating potentially stale translation. Some strings look linguistically inconsistent/typo-prone (example: critical-level label pluralization, quoting/punctuation issues in “Related pages” helper text).
- **Study notes:** Prioritize fuzzy cleanup and terminology consistency for core actions (`Sleep`, `Standby`, `Hibernate`) because these terms repeat across modules and affect UX clarity.

## `sources/desktop/powerdevil/po/lv/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Latvian localization for Plasma battery applet UI, status text, inhibition controls, and power profile panel.
- **Important symbols/config:** Heavy use of context-specific strings for accessibility, inhibition reasons, and pluralized app-request messages; includes modern power-profile and thermal-state messaging.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and backend power/inhibition services.
- **Integration role:** User-visible shell integration for battery state, ETA text, manual sleep-lock blocking, and profile switching feedback.
- **Risks:** Long/complex inhibition strings can be error-prone in localization and accessibility output; legacy obsolete entries suggest ongoing UI evolution and possible terminology drift.
- **Study notes:** Validate the most critical interaction strings (manual block/unblock, app override reasons, thermal limitations) for brevity and correctness, especially where accessibility text must include regulatory warnings.

## `sources/desktop/powerdevil/po/lv/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Latvian localization for Brightness & Color applet (display brightness, keyboard backlight/color, Night Light, dark mode toggle).
- **Important symbols/config:** Clear phase/status taxonomy for Night Light (`Morning Transition`, `Day`, `Evening Transition`, `Night`) and `%1K` temperature placeholder.
- **Dependencies:** QML modules (`BrightnessItem`, `NightLightItem`, `DarkModeItem`, `PopupDialog`, `main.qml`) and Plasma color/brightness services.
- **Integration role:** Provides shell-level status narration and controls for display/keyboard brightness and circadian color temperature behavior.
- **Risks:** Time/phase status strings are user-critical and easy to mistranslate semantically; middle-click instruction phrasing must stay concise to fit tooltip surfaces.
- **Study notes:** Re-check consistency between status lines and action labels (suspend/resume/configure) since they appear in both compact and expanded views.

## `sources/desktop/powerdevil/po/lv/plasma_runner_powerdevil.po`
- **Purpose:** Latvian localization for KRunner power commands and brightness control queries.
- **Important symbols/config:** Keyword-driven entries (`power`, `sleep`, `hibernate`, `dim screen`, `screen brightness <percent value>`), descriptive runner text, and action labels.
- **Dependencies:** `PowerDevilRunner.cpp` command matching logic; KRunner query parsing behavior depends on these localized keywords.
- **Integration role:** Enables localized natural-language command discovery and execution for suspend/hibernate/brightness actions.
- **Risks:** Keyword quality directly impacts command match success; one translated action string appears to drop `%` (`Set Brightness to %1%` -> `%1`), which may degrade output correctness.
- **Study notes:** Audit localized keywords for discoverability and synonym coverage; verify placeholders and literal suffix spaces in keyword entries intended to end with a space.

## `sources/desktop/powerdevil/po/lv/powerdevil.po`
- **Purpose:** Core Latvian localization for PowerDevil daemon/app notifications, global shortcuts, battery warnings, and CLI metadata.
- **Important symbols/config:** References span daemon core, bundled actions, controllers, and brightness agent; includes actionable warning flows (low/critical battery countdown and immediate actions).
- **Dependencies:** PowerDevil runtime components (`powerdevilcore.cpp`, `powerdevilapp.cpp`, action plugins, brightness agents) and Plasma notification system.
- **Integration role:** Central translation domain for core power-management behavior and notifications seen across desktop sessions.
- **Risks:** Contains fuzzy/unfinalized entries and at least one untranslated active string (`The battery in “%1” is running low.` with empty `msgstr`), likely causing English fallback in important warnings.
- **Study notes:** High-priority QA target: battery-critical and shutdown/suspend warning text. Also normalize terminology shared with KCM/applet catalogs to avoid cross-surface inconsistency.

