# Research: sources/desktop/powerdevil/po/ga/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013261-de15fff93553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ga/kcm_mobile_power.po`
- **Purpose:** Irish (`ga`) localization for the mobile/battery-facing PowerDevil KCM UI (battery info, device list, screen timeout, suspend timing, power profile labels).
- **Important symbols/configuration:** Header metadata (`POT-Creation-Date: 2026-03-08`, `PO-Revision-Date: 2026-04-11`), `Plural-Forms: nplurals=5`, and multiple context-sensitive entries (`msgctxt`) for profile/options and `%1` placeholders (`%1%`, `%1 %`).
- **Dependencies:** Strings originate from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files (`ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`); runtime dependency is KDE i18n lookup through KI18n.
- **Integration role:** Supplies user-visible text for battery telemetry and quick power behavior controls in Plasma settings.
- **Risks:** Terminology drift across files (`Sábháil Chumhachta` vs `Sábháil Cumhachta`), capitalization inconsistencies, and placeholder-format sensitivity (`%1%` vs `%1 %`) that can break rendering if altered.
- **Study notes:** Compare shared strings with the applet/profile PO files to enforce consistent profile naming and battery-state vocabulary.

## `sources/desktop/powerdevil/po/ga/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Irish localization for advanced power profile configuration UI (AC/Battery/Low Battery policies, suspend behavior, brightness policy, critical thresholds, script hooks).
- **Important symbols/configuration:** Large use of accessibility and UI context markers (`@label`, `@accessible:name`, `@info:status`, `@option:combobox`), pluralized duration units, and accelerator markers (`&`).
- **Dependencies:** Bound to `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and multiple QML config pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** This is the main translation surface for policy authoring in System Settings, including safety-critical battery thresholds and power-button/lid actions.
- **Risks:** Many `msgstr ""` untranslated entries indicate partial coverage; plural entries in the excerpt show only low-index forms despite `nplurals=5`, which may produce incorrect Irish grammar or validation/build issues depending on file completeness.
- **Study notes:** Prioritize completion of critical-warning and action strings first (critical battery, unsupported action warnings, suspend mode text), then verify accelerator collisions and plural correctness with `msgfmt`/KDE l10n tooling.

## `sources/desktop/powerdevil/po/ga/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Irish localization for Plasma “Power & Battery” applet (status text, battery details, inhibition controls, power profile switching feedback).
- **Important symbols/configuration:** Includes pluralized app-request notifications, extensive `msgctxt` disambiguation for accessibility and behavior states, and profile-state messaging (Automatic/Not available/TLP-controlled).
- **Dependencies:** Strings map to `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, and `main.qml`; behavior depends on PowerDevil daemon, profile backend, and possibly TLP/power-profiles-daemon availability.
- **Integration role:** Primary day-to-day user surface for battery status, thermal/performance constraints, and temporary sleep/lock inhibition.
- **Risks:** `POT-Creation-Date` (2026-05-22) is newer than `PO-Revision-Date` (2026-02-25), so newly added strings are likely untranslated; several empty `msgstr` confirm this. Some translations appear semantically risky (example: “No Batteries Available” translated as “Gach Cadhnra Ar Fáil”, opposite meaning) and one visible trailing whitespace exists in “Fully Charged”.
- **Study notes:** Audit high-visibility status lines first (tray tooltip and notifications), then validate inhibition/legal-energy wording and profile-mode strings for consistency with KCM files.

## `sources/desktop/powerdevil/po/ga/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Irish localization for Plasma “Brightness & Color” applet (display brightness, keyboard backlight/color, dark mode toggle, Night Light states/scheduling).
- **Important symbols/configuration:** Context-heavy status strings for Night Light phases/schedules, `%1%` and `%1K` numeric placeholders, and action labels (`Configure…`, `Suspend`, `Enable and Configure…`).
- **Dependencies:** Tied to QML components (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`).
- **Integration role:** Provides text layer for brightness controls and color-temperature workflow surfaced from the panel popup.
- **Risks:** Multiple untranslated entries remain (`msgstr ""`), especially in state/tooltip guidance; inconsistent completion quality may produce mixed-language UI in core applet flows.
- **Study notes:** Verify phrase consistency for mode/state labels (“On/Off”, transition phases), and check that placeholder-bearing strings remain intact under localization.

## `sources/desktop/powerdevil/po/ga/plasma_runner_powerdevil.po`
- **Purpose:** Irish localization for KRunner power commands (sleep/hibernate/hybrid sleep and brightness command parsing/help text).
- **Important symbols/configuration:** Keyword entries are command triggers (`power`, `suspend`, `screen brightness `, `dim screen `); spacing and token shape are functional, not purely cosmetic.
- **Dependencies:** Source references are in `PowerDevilRunner.cpp`; runtime integration is through KRunner query matching and action execution.
- **Integration role:** Enables localized command discovery and command-style control from launcher/search UI.
- **Risks:** Untranslated/empty entries for hybrid sleep and brightness help reduce discoverability; malformed keyword localization (missing trailing space or altered placeholder form `<percent value>`) can break command matching expectations.
- **Study notes:** Treat keyword strings as interface contracts; regression-test localized query examples (`screen brightness 50`, `dim screen`) after updates.

## `sources/desktop/powerdevil/po/ga/powerdevil.po`
- **Purpose:** Core Irish localization for PowerDevil daemon/app: shortcuts, notifications, battery/AC events, critical-action countdowns, and about metadata.
- **Important symbols/configuration:** Broad coverage across C++ sources (`actions/bundled/*`, `powerdevilcore.cpp`, `powerdevilscreenbrightnessagent.cpp`), accelerator-bearing menu labels, and emergency action buttons (“Shut Down Now”, “Hibernate Now”, “Sleep Now”).
- **Dependencies:** Consumed by daemon, shortcut actions, and notification stack; relies on battery/power hardware state and policy engine outputs.
- **Integration role:** Central text layer for user-facing power lifecycle events and safety-critical low-battery workflows system-wide.
- **Risks:** Some strings are still untranslated (notably activity-policy and advisory messages). Several translations appear potentially semantically off for state changes (for example “will no longer go to sleep” renderings), which can mislead users during critical battery events.
- **Study notes:** Prioritize correctness review for low-battery warnings/countdowns and AC/Battery transition notifications; keep terminology aligned with applet/KCM files to avoid contradictory UI language.

