# Research: sources/desktop/systemsettings/po/ug/systemsettings.po

Source group: `group-017646-a75468353f24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ug/systemsettings.po`

**Purpose**
- Uyghur (`ug`) localization catalog for KDE System Settings / Info Center UI strings.
- Maps source `msgid` text to Uyghur `msgstr` for runtime translation in app, QML UI, and runner components.

**Important symbols/configuration**
- Header metadata defines locale behavior and provenance:
  - `Language: ug`
  - `Plural-Forms: nplurals=1; plural=0;` (single plural form handling)
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-02-18`
  - `X-Generator: Poedit 3.8`
- Contextual translation keys used via `msgctxt` (e.g., translator identity fields, search/no-result UI, button semantics).
- Source references (`app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`) indicate where strings are consumed.
- Contains active entries plus obsolete historical entries prefixed with `#~`.

**Dependencies**
- Depends on KDE i18n/gettext tooling and PO compilation pipeline (POT extraction + catalog merge).
- Tied to string identifiers in C++/QML source; changes in source `msgid` require catalog updates.
- Runtime behavior depends on locale loading in KDE/Qt translation framework.

**Integration role**
- Provides end-user Uyghur text for key flows: app identity, module navigation, unsaved-change prompts, settings actions, sidebar labels, and KRunner module search description.
- Helps keep both “System Settings” and “Info Center” naming consistent across entry points.

**Risks**
- One active untranslated string: `msgid "Back"` has empty `msgstr`, likely causing fallback to source language.
- `PO-Revision-Date` predates `POT-Creation-Date`, suggesting template updates may not be fully merged/reviewed.
- Potential terminology inconsistency across old/new UI due to many obsolete (`#~`) legacy strings still present for history.

**Study notes**
- Prioritize checking untranslated/fuzzy entries first (here: `Back`).
- Review UX-critical prompts (`Apply Settings`, unsaved changes dialog) for linguistic clarity and action tone.
- Ignore `#~` entries for runtime behavior; they are archival unless reintroduced by merge/update.

