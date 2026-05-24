# Research: sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012235-50b3ac8bb7e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.taskmanager.po`

- **Purpose**: Russian localization for the Plasma Task Manager applet (task buttons, tooltips, context menus, config pages, audio/media controls, virtual desktop/activity actions).
- **Important symbols/config**:
  - Header metadata: `POT-Creation-Date: 2026-04-15`, `PO-Revision-Date: 2026-01-16`, `Plural-Forms` for Russian (4 forms), `X-Text-Markup: kde4`.
  - High-impact UI contexts: `ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`.
  - Contains many `msgctxt` disambiguators and pluralized entries (`msgid_plural`), critical for runtime correctness.
- **Dependencies**:
  - KDE/Qt i18n extraction and runtime (`kde-format` markers).
  - QML/C++ callsites listed in references (`backend.cpp`, `qml/*.qml`).
- **Integration role**: Core UX text surface for task lifecycle (launch, group/sort, mute, move across desktops/activities, close/restore, panel behavior).
- **Risks**:
  - String quality issues visible in snapshot (example: awkward/likely typo in “Forget Recent Connections” translation with extra word “файлов”).
  - Some terminology consistency risk (`комната` for Activities vs other KDE locales/users expecting “действия/активности”).
  - Obsolete (`#~`) blocks indicate churn; possible regressions when upstream wording changes.
- **Study notes**:
  - Prioritize review of action verbs in destructive actions (`Close`, `Forget`, `Unpin`).
  - Re-check pluralized notification strings and activity/desktop grammar paths (`|/|` forms).
  - Compare with current EN POT to ensure no untranslated new strings remain.

## `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.trash.po`

- **Purpose**: Russian localization for the Trash widget (state text + context menu actions).
- **Important symbols/config**:
  - Minimal active set in `main.qml`: title, emptying status, item count plural, open/empty/settings actions.
  - Header shows `POT-Creation-Date: 2025-11-27`, `PO-Revision-Date: 2025-05-18`.
- **Dependencies**:
  - KDE i18n plural handling and QML bindings.
- **Integration role**: User-visible status correctness for destructive file flow (empty trash action messaging).
- **Risks**:
  - Translation revision predates POT date, so newer source strings may be unreviewed or auto-merged.
  - Ambiguity between noun/adjective/verb “Empty” is handled by contexts; future context loss would break meaning.
- **Study notes**:
  - Validate menu action wording consistency (`Empty` as verb) against other Plasma components.
  - Check whether removed legacy multiline status strings are fully superseded in runtime UI.

## `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.windowlist.po`

- **Purpose**: Russian localization for Window List widget config and empty-state text.
- **Important symbols/config**:
  - `ConfigGeneral.qml` strings define display mode, hover-open delay, filtering scope, sorting strategies.
  - Header: `POT-Creation-Date: 2026-04-15`, `PO-Revision-Date: 2026-02-03`.
- **Dependencies**:
  - KDE/Qt translation runtime, QML listbox/checkbox labels, plural for milliseconds.
- **Integration role**: Governs discoverability and behavior comprehension for window-switching UI.
- **Risks**:
  - Translation choice “комната” for activity appears again; cross-module consistency required.
  - Settings text tied to panel orientation/desktop placement; misleading wording would cause configuration errors.
- **Study notes**:
  - Verify tooltip/usagetip precision for constraints (“vertical panel only icons”, desktop widget limitations).
  - Ensure sorting labels match actual backend sort semantics.

## `sources/desktop/plasma-desktop/po/ru/plasma_runner_kwin.po`

- **Purpose**: Russian localization for KRunner action that opens KWin debug console.
- **Important symbols/config**:
  - Two active strings from `kwin-runner.cpp`: command title and description.
  - Very old locale revision: `PO-Revision-Date: 2016-08-11` vs `POT-Creation-Date: 2025-11-17`.
- **Dependencies**:
  - KRunner plugin metadata + KDE i18n.
- **Integration role**: Developer/advanced-user command discoverability in launcher.
- **Risks**:
  - Stale file age suggests potential untranslated additions if plugin evolved.
  - Terminology drift (“debug console”) may not match modern UI wording.
- **Study notes**:
  - Audit against latest source for missing commands/keywords.
  - Confirm translation style aligns with newer runner files.

## `sources/desktop/plasma-desktop/po/ru/plasma_runner_plasma-desktop.po`

- **Purpose**: Russian localization for Plasma desktop/KWin interactive-console runner keywords and actions.
- **Important symbols/config**:
  - Keywords remain English by design: `desktop console`, `wm console`, and `:q:` variants.
  - Action descriptions from `plasma-desktop-runner.cpp` explain script path usage.
  - Very old revision: `PO-Revision-Date: 2013-01-14`, POT 2025.
- **Dependencies**:
  - KRunner keyword matching behavior and KDE i18n contexts.
- **Integration role**: Bridges launcher commands to scripting/debug consoles.
- **Risks**:
  - Extremely stale translation likely misses modern terminology or new strings.
  - Keeping keywords untranslated is intentional for command stability, but RU users may find discoverability lower.
- **Study notes**:
  - Verify whether localized aliases are supported/desired without breaking canonical keywords.
  - Reassess descriptions for clarity about file-path argument semantics.

## `sources/desktop/plasma-desktop/po/ru/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**: Large Russian localization domain for Plasma shell desktop: activity manager, widget explorer, panel config/edit mode, lock screen, generic applet config dialogs.
- **Important symbols/config**:
  - Broad coverage across many QML paths (`contents/configuration/*`, `contents/explorer/*`, `contents/lockscreen/*`, etc.).
  - Header currentness: `POT-Creation-Date: 2026-04-29`, `PO-Revision-Date: 2026-04-03`.
  - Includes accessibility-focused strings (`@info:whatsthis`, accessible names/descriptions), plural forms, and contextual disambiguation.
  - One visible untranslated target: `Margins Separator` has empty `msgstr`.
  - Contains `#, fuzzy` markers in obsolete history and one active “New!” entry marked fuzzy in snippet.
- **Dependencies**:
  - Plasma shell QML UI, KDE i18n framework, accessibility tooling.
- **Integration role**: Primary localization layer for core desktop shell interactions and configuration UX.
- **Risks**:
  - Empty/fuzzy translations can leak English into RU UI.
  - High string volume and frequent upstream churn increase regression probability.
  - Some wording quality concerns in destructive/undo actions and accessibility text could impact usability.
- **Study notes**:
  - Prioritize QA pass on active fuzzy/empty entries and panel configuration critical actions.
  - Validate lock-screen phrasing for security-sensitive clarity (unlock, auth prompts, power actions).
  - Check consistency for “activity/room” terminology across this file and related modules.

## `sources/desktop/plasma-desktop/po/ru/plasma_toolbox_org.kde.paneltoolbox.po`

- **Purpose**: Russian localization for panel toolbox entry point (“Configure Panel…” and its accessibility description).
- **Important symbols/config**:
  - Tiny domain, only two strings from `contents/ui/main.qml`.
  - Header current: POT 2026-01-08, revision 2026-01-27.
- **Dependencies**:
  - Panel toolbox QML and accessibility label usage.
- **Integration role**: Small but high-frequency affordance for entering panel settings.
- **Risks**:
  - Low functional risk due to minimal scope, but accessibility wording quality matters.
- **Study notes**:
  - Keep wording synchronized with main panel settings terminology in shell PO.

## `sources/desktop/plasma-desktop/po/ru/plasmaactivitymanager.po`

- **Purpose**: Russian localization for activity manager backend time-bucket labels and activity switching actions.
- **Important symbols/config**:
  - `sortedactivitiesmodel.cpp` relative-time strings with plural forms (months/days/hours/minutes).
  - `switcherbackend.cpp` actions: forward/reverse activity traversal.
  - Stale revision: `PO-Revision-Date: 2016-09-03` vs POT 2025.
- **Dependencies**:
  - Activity manager backend models and KDE plural logic.
- **Integration role**: Textual recency classification and switcher command labels used in activity navigation UX.
- **Risks**:
  - Old translation increases chance of drift from current activity model semantics.
  - Relative-time phrasing must stay grammatically correct across plural categories; errors are user-visible and frequent.
- **Study notes**:
  - Re-validate plural forms with runtime examples (`1/2/5/21` patterns).
  - Compare switcher labels with current shortcut/help surfaces for consistency.

