# Research: sources/desktop/powerdevil/po/sr@latin/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013316-807620930207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/sr@latin/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Serbian Latin localization catalog for the Power Management KCM (profiles/config UI), especially advanced settings and per-profile behavior in QML/C++ backed models.
- **Important symbols/config**:
  - Header metadata: `Language: sr@latin`, Serbian plural rule with 4 forms (`Plural-Forms: nplurals=4; ...`).
  - Heavy use of `msgctxt` for disambiguation (`Suspend to RAM`, accessibility labels, combobox/radiobutton roles).
  - Many pluralized duration/unit entries (`millisecond`…`year`) with `msgstr[0..3]`.
  - Source anchors span `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and multiple `ui/*.qml`.
- **Dependencies**: GNU gettext PO pipeline + KDE localization tooling (`kde-format`), consumed by PowerDevil KCM UI in Plasma/System Settings.
- **Integration role**: Provides all end-user labels/tooltips/warnings for battery levels, charge limits, sleep actions, brightness/dimming controls, and command/script triggers in the settings module.
- **Risks**:
  - Large number of empty `msgstr` entries => fallback to English/incomplete locale UX.
  - Several `#, fuzzy` entries may be semantically stale.
  - Old `PO-Revision-Date` (2017) vs new POT timestamp (2026) suggests translation drift.
  - Accelerator markers (`&`) and accessibility text need consistency checks in translated strings.
- **Study notes**:
  - Prioritize untranslated/fuzzy strings tied to safety/energy behavior (`critical battery`, `sleep`, `shutdown`).
  - Validate plural forms for duration strings in Serbian grammar.
  - Review obsolete `#~` entries for potentially reintroduced wording patterns.

## `sources/desktop/powerdevil/po/sr@latin/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Serbian Latin localization for the Plasma battery applet (status popup, compact icon text, inhibition controls, power profile UI).
- **Important symbols/config**:
  - Same Serbian 4-form plural rule and KDE PO metadata.
  - Strings cover battery state machine (`Charging`, `Discharging`, `Not Charging`, `Fully Charged`), estimates, battery health, and power-profile states.
  - Extensive inhibition UX text (`block sleep/screen locking`, app-requested inhibitors, allow/unblock actions), with accessibility-specific contexts.
  - Includes thermal/performance guard messages and package hint for `power-profiles-daemon`.
- **Dependencies**: Gettext/KDE i18n + Plasma QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Integration role**: User-facing language for live battery telemetry, policy control, and app-level power-management interactions from the system tray.
- **Risks**:
  - Many `fuzzy`/empty strings in critical UX paths (inhibition and profile switching) can confuse behavior.
  - Mixed legacy terminology may reduce consistency between applet and KCM.
  - Safety/regulatory phrasing (energy-consumption warnings) must remain precise after translation.
- **Study notes**:
  - Cross-check wording parity with KCM strings for profile names and sleep terminology.
  - Verify concise translations where comments request minimal length.
  - Test plural branches for app-count notifications and time phrases.

## `sources/desktop/powerdevil/po/sr@latin/plasma_runner_powerdevil.po`

- **Purpose**: Serbian Latin localization for the KRunner PowerDevil plugin (keywords + action descriptions for sleep/hibernate/brightness commands).
- **Important symbols/config**:
  - Keyword-centric entries with strict context notes (`Note this is a KRunner keyword`), including trailing-space-sensitive tokens (`"screen brightness "`).
  - Command descriptions for suspend targets (RAM/disk/hybrid) and brightness setting.
  - Mix of translated and untranslated command terms (`power`, `hybrid sleep`, etc.).
- **Dependencies**: KRunner query parser behavior + gettext catalogs from `PowerDevilRunner.cpp`.
- **Integration role**: Determines localized discoverability and invocation of power commands from launcher/search.
- **Risks**:
  - Keyword translation quality directly affects command matching; wrong spacing/order can break intent recognition.
  - Old PO revision (2010) vs POT (2025) indicates likely missing updates.
  - Fuzzy strings around `%` brightness could produce awkward or ambiguous commands.
- **Study notes**:
  - Validate which keywords should remain English vs localized for practical user queries.
  - Confirm trailing-space keyword entries are preserved exactly.
  - Check consistency between action labels (`Sleep`, `Hibernate`) and other PowerDevil catalogs.

## `sources/desktop/powerdevil/po/sr@latin/powerdevil.po`

- **Purpose**: Core Serbian Latin localization for the PowerDevil daemon/service, notifications, shortcuts, and runtime power events.
- **Important symbols/config**:
  - Header links associated UI catalogs: `powerdevilprofilesconfig kdelibs4`.
  - Strings map to C++ backend files (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agents).
  - Covers global shortcuts, battery low/critical notifications, AC plug events, external-device battery alerts, and immediate action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`).
- **Dependencies**: PowerDevil daemon runtime, KDE notification/action systems, global shortcut framework, gettext.
- **Integration role**: Main localization surface for daemon-originated user messaging and command naming across desktop power workflows.
- **Risks**:
  - Safety-critical strings (critical battery countdown/actions) include fuzzy/untranslated lines; mistranslation can impact user response.
  - Terminology shifts (`Suspend` vs `Sleep`, `Power Off` vs `Power Down`) may become inconsistent across UI surfaces.
  - Obsolete `#~` history shows frequent behavior/message evolution; stale translations may lag current semantics.
- **Study notes**:
  - Audit all low-battery and emergency-action strings first.
  - Align shortcut/action naming with KCM/applet catalogs for consistent mental model.
  - Review device-specific battery warnings (mouse/keyboard/phone/Bluetooth) for clarity and brevity.

