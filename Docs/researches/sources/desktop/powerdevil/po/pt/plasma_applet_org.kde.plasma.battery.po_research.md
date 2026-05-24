# Research: sources/desktop/powerdevil/po/pt/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013300-649b785e2d19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/pt/kcm_mobile_power.po`
- **Purpose**: Portuguese localization for the mobile-focused PowerDevil KCM (`plasma-settings`), covering battery info UI, timeout presets, device labels, and power profile labels.
- **Important symbols/config**: Standard PO header (`Language: pt`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `msgctxt` hints for UI semantics, and source anchors to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files.
- **Dependencies**: KDE i18n/gettext pipeline, `kde-format` extraction, runtime strings from C++/QML in PowerDevil mobile KCM.
- **Integration role**: Supplies end-user text for battery status/details and controls like “Dim/Turn off/Suspend after…”, plus per-device battery type naming in the mobile settings app.
- **Risks**: `Power Save`, `Balanced`, `Performance`, and `Power Profile` entries are untranslated (`msgstr ""`), so UI may fall back to English; potential inconsistency with desktop module terminology.
- **Study notes**: Contains obsolete historical entries (`#~`) useful for tracking string evolution; contexts are generally strong and reduce ambiguity.

## `sources/desktop/powerdevil/po/pt/kcm_powerdevilprofilesconfig.po`
- **Purpose**: Portuguese localization for advanced desktop PowerDevil profile configuration KCM (AC/Battery/Low Battery profiles, global battery thresholds, suspend/display/script actions).
- **Important symbols/config**: Extensive context usage (`@label`, `@info:status`, `@accessible:name`, `@option:combobox`), pluralized duration units, and many warnings/assistive strings tied to policy and hardware capability checks.
- **Dependencies**: PowerDevil backend models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) and QML config pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role**: Provides most of the configurable power-policy UX text in System Settings, including accessibility labels and explanatory regulatory/energy-impact messaging.
- **Risks**: High-string-volume file with many near-duplicate timing/action phrases; prone to consistency drift and minor grammar mismatches across similar controls.
- **Study notes**: Good source for mapping feature surface area of PowerDevil KCM (battery levels, charge limits, lid/power button actions, scripts, profile switching).

## `sources/desktop/powerdevil/po/pt/plasma_applet_org.kde.plasma.battery.po`
- **Purpose**: Portuguese localization for the Plasma battery/power applet UI, including battery state, inhibition controls, power profile switching, and app-requested profile changes.
- **Important symbols/config**: Rich status and accessibility strings (`accessible-only status text`), plural logic for app counts, KUIT usage (`<nl/>`, `<command>`), and applet action labels/tooltip text.
- **Dependencies**: QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and PowerDevil runtime state (charging, inhibition, thermal/performance constraints).
- **Integration role**: Frontline user-facing power tray experience; communicates current battery state, blocking conditions, and policy controls in real time.
- **Risks**: File has `#, fuzzy` obsolete entries and `PO-Revision-Date` older than `POT-Creation-Date`, indicating potential untranslated/new strings; one visible typo-like join (`poderáser`) may affect polish.
- **Study notes**: Strong example of how localization must encode both actionability (“Unblock/Allow”) and compliance-oriented energy warnings.

## `sources/desktop/powerdevil/po/pt/plasma_runner_powerdevil.po`
- **Purpose**: Portuguese localization for the KRunner PowerDevil runner (sleep/hibernate commands and brightness command parsing/help).
- **Important symbols/config**: Keyword-sensitive strings (e.g., `power`, `suspend`, `screen brightness `) where spacing and phrasing are functional; includes placeholder format guidance (`<percent value>`).
- **Dependencies**: `PowerDevilRunner.cpp`, KRunner matching behavior, brightness/suspend action backends.
- **Integration role**: Enables natural-language-ish power commands in launcher/search workflow.
- **Risks**: Keyword translations are behavior-critical; changing wording/spacing can break discoverability or trigger matching regressions.
- **Study notes**: Prioritize testing of translated command keywords and trailing-space keyword entries after localization changes.

## `sources/desktop/powerdevil/po/pt/powerdevil.po`
- **Purpose**: Core Portuguese localization for the PowerDevil daemon and shared actions: shortcuts, notifications, battery alerts, AC/battery transitions, and critical-action prompts.
- **Important symbols/config**: Mix of shortcut category/action strings, notification bodies/titles, credit metadata, and device-specific low-battery messages; includes context-bound `%1/%2` placeholders.
- **Dependencies**: Core daemon sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`), bundled action modules (`dpms`, `handlebuttonevents`, `keyboardbrightnesscontrol`, `powerprofile`), brightness agents/controllers.
- **Integration role**: Central text layer for runtime power-management events across desktop UX (notifications, global shortcuts, critical battery countdown actions).
- **Risks**: Contains current `fuzzy` markers and at least one newly added untranslated entry (`msgstr ""` for low battery fallback), so mixed-language notifications are possible.
- **Study notes**: Useful for tracing all user-visible daemon pathways (critical battery flow, plug/unplug events, peripheral battery alerts) and for validating placeholder/context correctness.

