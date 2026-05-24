# Research: sources/desktop/powerdevil/po/lt/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013283-84c5a373b0ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/lt/kcm_mobile_power.po`

- **Purpose:** Lithuanian localization for the mobile-oriented PowerDevil KCM UI (battery info, device list, screen timeout/suspend controls, power profile labels).
- **Important symbols/configuration:** Standard PO header (`Language: lt`, Lithuanian `Plural-Forms` with 4 forms), many `%1` placeholders, contextual entries via `msgctxt` for power-profile and sentence-fragment labels.
- **Dependencies:** Gettext PO pipeline, KDE i18n extraction (`kde-format`), upstream C++/QML keys from `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/*.qml`.
- **Integration role:** Supplies runtime UI strings for the Power settings module; maps technical battery states and timers to user-facing Lithuanian text.
- **Risks:** Fragment-based strings (“Dim screen after”, etc.) can become ungrammatical if source sentence composition changes; placeholder/context mismatches can break readability; terminology consistency with other PowerDevil catalogs is critical.
- **Study notes:** Cross-check shared terms (`Charging`, `Power Save`, `Never`) against other LT catalogs to keep unified wording across applet/KCM/daemon surfaces.

## `sources/desktop/powerdevil/po/lt/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Lithuanian localization for advanced/profile-based power management configuration KCM (AC/Battery/Low Battery profiles, suspend modes, brightness/dimming, script hooks, charge limits).
- **Important symbols/configuration:** High density of `msgctxt` for accessibility and UI semantics; extensive pluralized duration units; many status/warning strings about unsupported actions and energy impact; includes obsolete (`#~`) history.
- **Dependencies:** Gettext + KDE localization, source models (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`) and large QML settings pages (`GlobalConfig.qml`, `ProfileConfig.qml`, etc.).
- **Integration role:** Primary translation layer for policy editing UX; directly affects clarity of critical battery behavior and automation settings.
- **Risks:** Complex plural grammar and `%1` interpolation are error-prone; old obsolete translations indicate churn and potential semantic drift; long warning strings may face UI truncation.
- **Study notes:** Validate all duration-related plural forms and accessibility labels; review obsolete entries to understand recent UX/API changes in inactivity/script-trigger terminology.

## `sources/desktop/powerdevil/po/lt/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Lithuanian localization for Plasma Battery applet (status, remaining time, health, inhibition controls, power profile switching hints, context menu).
- **Important symbols/configuration:** Multiple state-dependent strings (charging/not charging/hot/lap-detect), plural forms for app-request counts, inhibition messaging variants, action labels (`Allow`, `Unblock`), `%1/%2` placeholders.
- **Dependencies:** Plasma QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`), PowerDevil backend state, gettext/KDE i18n.
- **Integration role:** User-facing operational layer in panel popup/tray; communicates safety/power consequences and mediates manual/app inhibition behavior.
- **Risks:** Subtle wording differences can invert meaning in inhibition flows; many similar strings increase chance of mistranslation; stale `#~` entries show behavior evolution that can desync translator assumptions.
- **Study notes:** Verify consistency of “sleep/suspend/lock” verbs across inhibition states; test placeholder-heavy notifications for grammatical correctness in Lithuanian.

## `sources/desktop/powerdevil/po/lt/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose:** Lithuanian localization for Plasma Brightness & Color applet (display/keyboard brightness, Dark Mode toggle, Night Light states and scheduling).
- **Important symbols/configuration:** Compact status vocabulary (`Off/Low/Medium/High/On`), time-based Night Light transition messages, `%1%` and `%1K` placeholders, action labels (`Configure…`, `Suspend`).
- **Dependencies:** QML applet files (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`), KDE i18n infrastructure.
- **Integration role:** Provides real-time status and controls for display color/brightness systems in Plasma shell.
- **Risks:** Status strings are short and context-sensitive; mistranslation can confuse mode/phase transitions; typo risk visible in user-visible hints (e.g., middle-click instruction quality matters).
- **Study notes:** Check consistency with battery applet phrasing for shared interaction hints; verify Night Light phase/schedule strings remain distinct and unambiguous.

## `sources/desktop/powerdevil/po/lt/plasma_runner_powerdevil.po`

- **Purpose:** Lithuanian localization for KRunner power runner keywords, descriptions, and actions (sleep/hibernate/hybrid/brightness commands).
- **Important symbols/configuration:** Keyword entries with strict matching intent, including trailing-space forms (`"screen brightness "`), parameterized command patterns (`<percent value>`), and semicolon-separated synonyms in LT for hybrid sleep.
- **Dependencies:** `PowerDevilRunner.cpp`, KRunner query matching behavior, gettext/KDE i18n.
- **Integration role:** Directly affects discoverability and execution of power commands via launcher search.
- **Risks:** Keyword translation quality is high-impact; wrong spacing/synonyms can break matching; ambiguity between user-facing prose and parser-oriented tokens must be preserved.
- **Study notes:** Treat keyword entries as command grammar, not normal prose; regression-test with representative LT queries (sleep/hibernate/brightness numeric inputs).

## `sources/desktop/powerdevil/po/lt/powerdevil.po`

- **Purpose:** Core Lithuanian localization for PowerDevil daemon/system messages: shortcuts, notifications, battery critical flows, AC/Battery transitions, device battery alerts, app metadata/credits.
- **Important symbols/configuration:** Broad C++ coverage (`powerdevilcore.cpp`, bundled actions, brightness agents), critical-action countdown texts with CTA buttons, many `%1/%2` placeholders, standardized shortcut category labels.
- **Dependencies:** PowerDevil core daemon, action plugins, notification framework, global shortcut system, KDE i18n/gettext.
- **Integration role:** Canonical runtime messaging layer for backend-driven power events and emergency battery handling across desktop UX.
- **Risks:** Safety-critical phrasing must be precise (shutdown/hibernate/sleep countdowns); inconsistency with applet/KCM terms can confuse users; obsolete section indicates long-term API/message evolution.
- **Study notes:** Prioritize audit of low-battery escalation and action-button strings; cross-compare shared terms with KCM/applet catalogs to maintain one consistent Lithuanian power vocabulary.

