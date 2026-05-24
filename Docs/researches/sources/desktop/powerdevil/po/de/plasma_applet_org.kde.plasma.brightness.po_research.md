# Research: sources/desktop/powerdevil/po/de/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013246-bb2948c29740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/de/kcm_mobile_power.po`

- **Purpose:** German localization for the mobile power KCM UI (battery info, device list, screen timeout/suspend controls, power profile labels).
- **Important symbols/configuration:** Standard PO header metadata (`Project-Id-Version`, `POT-Creation-Date`, `Plural-Forms`); many `msgctxt` disambiguations (power profiles, percent placeholders, sentence fragments like “Dim screen after”); translated enum-like values for battery states/technologies and timeout presets.
- **Dependencies:** Consumes source strings from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`); runtime i18n stack is KDE/Qt gettext-style PO loading.
- **Integration role:** Supplies de locale text for the mobile-oriented power settings module in Plasma Settings/PowerDevil, including formatting-sensitive status text shown in controls and summaries.
- **Risks:** Fragment-based strings can break grammar/order in German if source sentence composition changes; mixed percent formatting (`%1%` vs `%1 %`) must match UI expectations; stale `#~` entries indicate prior UI wording and can mask churn.
- **Study notes:** Compare with upstream POT to detect untranslated/new strings; verify context-bound strings used in concatenated UI sentences and battery type mapping completeness.

## FILE: `sources/desktop/powerdevil/po/de/kcm_powerdevilprofilesconfig.po`

- **Purpose:** German localization for the advanced power profile configuration KCM (AC/Battery/Low Battery profiles, suspend behavior, lid/power button actions, charge limits, run-script hooks).
- **Important symbols/configuration:** Rich `msgctxt` coverage for accessibility labels, whatsthis/help text, combobox options, and pluralized time units; includes warnings about unsupported actions and energy-consumption notices; extensive `Custom…`/duration prompt vocabulary.
- **Dependencies:** Source references across C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) and QML pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** Critical translation surface for core system settings UX where users configure policy behavior; directly affects safety-critical prompts (critical battery action), accessibility names, and cross-link buttons to other KCMs.
- **Risks:** Terminology consistency issues across “Sleep/Standby/Hibernate” can confuse behavior; high string-length sensitivity noted in contexts can cause UI truncation; mistranslation in run-condition labels may invert trigger semantics.
- **Study notes:** Validate action labels against actual backend semantics; review accessibility contexts (`@accessible:name`) for clarity; check old `#~` strings for migration from older profile editor wording.

## FILE: `sources/desktop/powerdevil/po/de/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** German localization for the Plasma battery/power applet popup, status lines, inhibition controls, and power profile chooser.
- **Important symbols/configuration:** Many dynamic placeholders (`%1%`, `%1 remaining`, `%1 until fully charged`), plural handling for application counts, and policy-compliance text (explicit energy-consumption statement, likely regulatory-facing).
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`) plus backend state providers for battery, inhibition, and power profiles.
- **Integration role:** User-facing runtime status messaging in panel applet/tooltip and quick actions (manual block sleep/lock, profile switching), bridging PowerDevil state into everyday desktop interaction.
- **Risks:** Status text precision is high-stakes (charging/discharging/blocked states); mistranslation of unblock/allow actions can reverse user intent; profile availability explanations must stay aligned with daemon/package conditions (`power-profiles-daemon`, TLP control).
- **Study notes:** Trace inhibition message variants (`wants to block`, `is blocking`, `also blocking`) to ensure semantic distinctions survive translation; verify consistency of capitalization and punctuation across compact vs detailed views.

## FILE: `sources/desktop/powerdevil/po/de/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose:** German localization for the Brightness & Color applet (display/keyboard brightness, Night Light, dark mode toggle, keyboard color).
- **Important symbols/configuration:** Short state vocabulary (`Off/Low/Medium/High/On`), `%1%` brightness placeholders, Night Light phase/status labels, and action labels (`Configure…`, `Suspend`, `Enable and Configure…`).
- **Dependencies:** QML sources (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`) and underlying brightness/night-color services.
- **Integration role:** Localized quick-control UI for visual comfort features and brightness management from the panel applet.
- **Risks:** Time/phase wording for Night Light transitions can be misread if tense is wrong (“scheduled for” vs “complete by”); compact labels must remain short to avoid clipping in popup rows.
- **Study notes:** Check consistency between applet status text and Night Light detail panel terms; validate translated middle-click hints and imperative action verbs.

## FILE: `sources/desktop/powerdevil/po/de/plasma_runner_powerdevil.po`

- **Purpose:** German localization for PowerDevil’s KRunner plugin commands and descriptions (sleep/hibernate/hybrid sleep, brightness commands).
- **Important symbols/configuration:** Keyword-trigger strings (`power`, `sleep`, `hibernate`, `screen brightness <percent value>`, trailing-space keywords) and command-result labels (“Set Brightness to %1%”).
- **Dependencies:** `PowerDevilRunner.cpp` command parser and matcher behavior; KRunner keyword matching relies on exact translated tokens.
- **Integration role:** Enables natural-language/keyword invocation of power actions from KRunner in German locale.
- **Risks:** Keyword translations are behavior-critical; changing token shape, spacing, or morphology may break discoverability/matching; trailing-space contexts explicitly indicate parser expectations.
- **Study notes:** Audit translated keywords against parser logic (prefix vs full-token matching); keep synonym set broad enough for German usage without causing ambiguous matches.

## FILE: `sources/desktop/powerdevil/po/de/powerdevil.po`

- **Purpose:** Main German localization catalog for PowerDevil daemon/core: notifications, critical battery countdown actions, shortcut names, device battery alerts, and app metadata.
- **Important symbols/configuration:** Strings tied to C++ core modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, action controllers); includes notification titles/messages, action buttons (`Shut Down Now`, `Sleep Now`, `Cancel`), and device-specific low-battery variants.
- **Dependencies:** PowerDevil daemon runtime, bundled action plugins (`dpms`, `handlebuttonevents`, `keyboardbrightnesscontrol`, `powerprofile`), brightness agents/controllers, KDE notification system and global shortcuts.
- **Integration role:** Canonical localization layer for daemon-level UX and system notifications across Plasma power management.
- **Risks:** Safety/urgency messaging accuracy is critical (60-second shutdown/suspend warnings); inconsistent terminology between daemon and UI modules can confuse users; legacy `#~` block is large, increasing maintenance noise.
- **Study notes:** Prioritize review of critical battery flows and button labels for unambiguous user decisions; map overlapping terms (“Sleep”, “Standby”, “Suspend”) across all PowerDevil catalogs for consistency.

