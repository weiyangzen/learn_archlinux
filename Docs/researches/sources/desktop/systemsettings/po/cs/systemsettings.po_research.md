# Research: sources/desktop/systemsettings/po/cs/systemsettings.po

Source group: `group-017563-33768f836bbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/cs/systemsettings.po`

### Purpose
Czech (`cs`) gettext catalog for KDE System Settings / Info Center UI strings. It localizes user-facing text from C++ (`app/*.cpp`, `runner/*.cpp`) and QML/UI files into Czech.

### Important Symbols / Configuration
- Header metadata defines catalog identity and tooling:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-02-27`
  - `Language: cs`
  - `X-Generator: Lokalize 25.12.2`
- Plural handling:
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`
- Translator identity contexts:
  - `msgctxt "NAME OF TRANSLATORS"` / `EMAIL OF TRANSLATORS`
- Context-qualified translations appear for UI precision:
  - `msgctxt "@info:whatsthis"`, `msgctxt "@action:button go back"`, etc.
- Source mapping is explicit via references like:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`

### Dependencies
- Standard GNU gettext PO pipeline (`msgid`/`msgstr`), likely consumed via KDE i18n framework.
- Depends on upstream template (`.pot`) extraction from C++/QML sources.
- Context correctness depends on stable `msgctxt` and source strings in code.

### Integration Role
- Supplies Czech locale at runtime for:
  - Application identity text (“System Settings”, “Info Center”)
  - Navigation/actions (“Back”, “Show menu”, “Apply Settings”)
  - Settings workflow prompts (unsaved changes, reset/apply)
  - KRunner integration descriptions (`systemsettingsrunner.cpp`)
- Serves both System Settings and system information entry points, indicating shared catalog scope.

### Risks
- `PO-Revision-Date` predates `POT-Creation-Date`, so newly added/changed source strings after template creation may be untranslated or fuzzy outside this excerpt.
- UX nuance risk from context-heavy strings (e.g., “Show Inapplicable Pages”) if translation drifts from functional meaning.
- Terminology consistency risk across Plasma/System Settings domains (e.g., “module”, “page”, “settings”) if not centrally curated.

### Study Notes
- For localization audits, prioritize:
  - Context-tagged entries (`msgctxt`) and workflow-critical dialogs (`unsaved changes`, `apply/discard`).
  - Strings tied to command-line/module launching (`Configuration module to open`, external app relaunch).
- Useful quick checks in full file (not visible in snippet): fuzzy flags, obsolete entries, and untranslated `msgstr ""`.
- This file is data-only localization; no executable logic, but high user-facing impact.

