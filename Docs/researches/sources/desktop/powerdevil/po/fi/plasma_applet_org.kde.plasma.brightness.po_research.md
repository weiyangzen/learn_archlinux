# Research: sources/desktop/powerdevil/po/fi/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013257-96235842c57a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/fi/kcm_mobile_power.po`
**Purpose**
- Finnish localization for the mobile-focused PowerDevil KCM (battery info, screen timeouts, suspend timing, power profile labels).

**Important symbols/configuration**
- Header targets `plasma-settings`; `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Strong use of contextual strings (`msgctxt`) for power profile options and sentence fragments.
- Time option strings are phrased as “`x ... kuluttua`”, and several translator comments explicitly enforce grammar consistency with sentence composition.
- `PowerProfileModel` strings (`Power Save`, `Balanced`, `Performance`) and some UI labels (`Power Profile`, `Power profile`) are untranslated (`msgstr ""`).

**Dependencies**
- Bound to C++ and QML sources referenced in comments (`mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/*.qml`).
- Depends on KDE i18n formatting (`kde-format`) and runtime interpolation (`%1`, `%2`).

**Integration role**
- Supplies localized text for the mobile power settings UI, battery detail pages, graph labels, and action timing controls.

**Risks**
- Untranslated entries will leak English into Finnish UI.
- Mixed percent formatting variants (`%1%` source vs `%1 %` target) are intentional but must stay consistent across QML formatting expectations.
- Old translation comments (`TARKISTA`) indicate potentially unresolved terminology choices.

**Study notes**
- Prioritize filling missing power-profile strings.
- Verify sentence-fragment strings in actual composed UI (“Dim screen after …”) to ensure Finnish grammar still reads naturally after upstream changes.

---

## `sources/desktop/powerdevil/po/fi/kcm_powerdevilprofilesconfig.po`
**Purpose**
- Finnish localization for advanced PowerDevil profile/config KCM (AC/Battery/Low Battery behavior, suspend modes, brightness, battery thresholds, script hooks).

**Important symbols/configuration**
- Header is up-to-date relative to many others (`PO-Revision-Date: 2026-01-05`), with plural rules for Finnish.
- Extensive `msgctxt` usage for accessibility roles, combobox labels, action descriptions, and unit pluralization.
- Critical placeholders: `%1`, `%2`, quoted state names (`"%1"`), accelerator markers (`&`), and rich-text tags in some strings.

**Dependencies**
- Maps to multiple backend models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) and many QML forms (`GlobalConfig.qml`, `ProfileConfig.qml`, etc.).
- Interacts conceptually with notification, shortcut, locking, activity KCM pages via “Related pages” strings.

**Integration role**
- Central localization layer for user-configurable power policy logic and advanced controls, including automation triggers (run command/script on enter/exit/inactive).

**Risks**
- Very high string-density file: regression-prone during upstream UI churn.
- Several “unsupported on your system” status messages imply runtime-dependent option lists; mistranslations here can mislead recovery steps.
- “caution: watch for string length” contexts indicate layout overflow risk in translated UI.

**Study notes**
- Audit all accelerator keys (`&`) for collisions in Finnish UI groups.
- Recheck script/action phrasing consistency across enter/exit/inactive conditions to prevent user confusion in automation setup.

---

## `sources/desktop/powerdevil/po/fi/plasma_applet_org.kde.plasma.battery.po`
**Purpose**
- Finnish localization for Plasma Battery applet UI: battery state, remaining/charge time, inhibition controls, power profile surface, and tray/status text.

**Important symbols/configuration**
- Includes many new/updated inhibition strings with accessibility-only contexts.
- Contains fuzzy entries and some empty translations (`msgstr ""`), including newer inhibition and “Allow”/status variants.
- Uses plural logic for “application(s) requested activating …” and many `%1/%2` placeholders.
- Contains policy/legal-sensitive wording about higher energy consumption (explicitly noted in context).

**Dependencies**
- Tied to applet QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- Integrates with Power Profiles backend availability and inhibition APIs exposed to applets.

**Integration role**
- User-facing operational layer in system tray for immediate power status and control (manual block/unblock behavior, profile switching, warnings).

**Risks**
- Fuzzy/empty strings can degrade accessibility output and produce mixed-language applet text.
- Inhibition-state messaging is nuanced (manual block vs app block vs prevented app block); mistranslation can invert user understanding/actions.
- One plural translation appears grammatically broken in Finnish (`... että %2 aktivoimaan:`), worth review.

**Study notes**
- Highest-priority QA target among these files due to fuzzy density and behavior-critical messaging.
- Validate accessible-only labels with screen reader flow, not just visible UI.

---

## `sources/desktop/powerdevil/po/fi/plasma_applet_org.kde.plasma.brightness.po`
**Purpose**
- Finnish localization for Brightness & Color applet (display brightness, keyboard backlight/color, night light, dark mode controls).

**Important symbols/configuration**
- Covers state scales (`Off/Low/Medium/High/On`), Night Light phases, and temperature `%1K`.
- Dark mode strings (`Dark Mode`, `Switch to %1`) and `Theme` are untranslated.
- Includes one fuzzy applet title string (`Brightness & Color`).

**Dependencies**
- References QML modules: `BrightnessItem`, `DarkModeItem`, `NightLightItem`, `PopupDialog`, `main.qml`.
- Depends on Night Light subsystem state machine and theme toggling integration.

**Integration role**
- Provides localized labels and status narration for the tray applet that combines brightness, color temperature, and theme actions.

**Risks**
- Untranslated dark-mode/theme text causes visible language inconsistency in a high-frequency UI.
- Time-based Night Light status lines are placeholder-sensitive; incorrect locale phrasing can confuse schedule interpretation.

**Study notes**
- Fill missing Dark Mode/Theme translations first.
- Revalidate fuzzy title and ensure consistent Finnish terminology between this applet and battery/power KCM surfaces.

---

## `sources/desktop/powerdevil/po/fi/plasma_runner_powerdevil.po`
**Purpose**
- Finnish localization for PowerDevil KRunner plugin commands and result labels (sleep/hibernate/hybrid, dim/brightness commands).

**Important symbols/configuration**
- Command keyword entries are explicitly marked as KRunner keywords; exact phrasing matters for discoverability.
- Includes keyword forms requiring trailing spaces (`"screen brightness "` / `"dim screen "` contexts).
- Uses `%1%` formatting in actionable results (`Set Brightness to %1%`).

**Dependencies**
- Bound to `PowerDevilRunner.cpp` logic: command parsing, matching, and action execution result text.
- Depends on KRunner tokenization and keyword matching behavior.

**Integration role**
- Localization layer for command-driven power actions outside GUI settings, enabling quick launcher workflows.

**Risks**
- `PO-Revision-Date` (2023) is much older than `POT-Creation-Date` (2025), so translation drift is likely.
- Keyword translation changes can reduce match quality if they diverge from user habits or parser expectations.
- Trailing-space keyword contexts are easy to break accidentally.

**Study notes**
- Treat keyword strings as functional interfaces, not just prose.
- Compare translated keyword set against current Finnish KRunner usage patterns before edits.

---

## `sources/desktop/powerdevil/po/fi/powerdevil.po`
**Purpose**
- Core Finnish localization for PowerDevil daemon/service notifications, global shortcut names, battery alerts, AC/battery transitions, and CLI/app metadata.

**Important symbols/configuration**
- Maps to daemon/backend C++ units (`powerdevilcore.cpp`, action handlers, brightness agents).
- Rich use of context for action labels and notification buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- Contains newer strings for peripheral battery types and low-power guidance; some are fuzzy/empty.

**Dependencies**
- Integrates with system power events, notification subsystem, input shortcuts, and hardware battery reporting.
- Uses shared power profile and display naming conventions from controllers.

**Integration role**
- This is the operational text backbone for runtime power-management behavior and user warnings across KDE session.

**Risks**
- Behavior-critical notifications (critical battery countdown/action buttons) must remain unambiguous.
- Newer per-device low-battery strings include fuzzy/empty entries, risking inconsistent notification quality.
- Slight wording shifts can change urgency perception during critical battery flow.

**Study notes**
- Prioritize validation of critical battery path strings and peripheral battery alerts.
- Check consistency of “sleep/standby/hibernate” terminology across daemon, applet, runner, and KCM files to avoid user-facing semantic drift.

