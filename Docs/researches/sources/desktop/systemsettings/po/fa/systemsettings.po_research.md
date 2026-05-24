# Research: sources/desktop/systemsettings/po/fa/systemsettings.po

Source group: `group-017575-ba8e41ed58fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/fa/systemsettings.po`

**Purpose**
Persian (`fa`) localization catalog for KDE System Settings / Info Center UI strings. It maps source `msgid` text from C++/QML components to Persian `msgstr` values for runtime i18n display.

**Important Symbols / Configuration**
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2025-09-26`
  - `Language: fa`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-Generator: Lokalize 25.08.1`
- Context and extraction markers:
  - `msgctxt` used for disambiguation (e.g., translator identity, button/action context).
  - Source references like `app/main.cpp:72`, `app/qml/SubCategoryPage.qml:74`.
  - `#, kde-format` indicates KDE formatting/i18n handling.
- Obsolete history retained via `#~` entries; some are marked `#, fuzzy`.

**Dependencies**
- KDE/Qt i18n toolchain (`gettext`-style `.po`, KDE format handling).
- Source template (`.pot`) generated from referenced C++/QML files.
- Runtime integration via KDE translation loading by locale.

**Integration Role**
Acts as the Persian language resource consumed by System Settings modules and related runner components (`systemsettingsrunner.cpp`). It localizes:
- App identity and descriptions (`System Settings`, `Info Center`).
- UI actions/dialogs (`Apply Settings`, `Show menu`, unsaved-changes prompts).
- Search and navigation strings in QML pages.

**Risks / Quality Flags**
- One active untranslated entry observed:
  - `msgid "Back"` has empty `msgstr` (falls back to source language at runtime).
- Some wording inconsistencies/legacy phrasing may exist due to long-lived catalog and older translator layers.
- Obsolete/fuzzy `#~` entries are harmless at runtime but can add maintenance noise.
- Potential typo/terminology drift in translated strings should be reviewed against current KDE Persian glossary.

**Study Notes**
- This file is localization data only, not behavior logic.
- For research traceability, source references provide a map from UI text back to implementation files.
- Priority follow-up for localization completeness: fill empty `msgstr` entries and run standard l10n QA (`msgfmt --check`, KDE Lokalize QA).

