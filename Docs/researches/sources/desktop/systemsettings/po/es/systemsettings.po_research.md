# Research: sources/desktop/systemsettings/po/es/systemsettings.po

Source group: `group-017571-61216b0d53f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/es/systemsettings.po`

### Purpose
Spanish (`es`) localization catalog for KDE `systemsettings`/Info Center UI text. It maps English source strings (`msgid`) to Spanish translations (`msgstr`) for app UI, prompts, actions, metadata, and KRunner integration.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `Language: es`
  - `Plural-Forms: nplurals=2; plural=n != 1;` (Spanish plural logic)
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `X-Generator: Lokalize 25.12.1`
- KDE/Gettext markers:
  - `#, kde-format` indicates KDE i18n formatting expectations.
  - `msgctxt` used for disambiguation (`NAME OF TRANSLATORS`, button/action contexts, etc.).
- Placeholder-sensitive strings:
  - `%1` appears in launch/relaunch messages and must remain intact.
- Source references (`#: app/...`, `runner/...`, `qml/...`) show where each string is consumed.

### Dependencies
- Standard gettext PO toolchain and KDE i18n/`ki18n` runtime.
- Upstream source strings in C++ (`app/*.cpp`, `runner/*.cpp`) and QML (`app/qml/*.qml`, `.ui` files).
- Translation workflow tools like Lokalize.

### Integration Role
Acts as a runtime language resource loaded when UI locale is Spanish. It localizes:
- Main app identity (`System Settings`, `Info Center`)
- Navigation/actions (`Back`, `Show menu`, apply/discard changes)
- Warnings/confirmation dialogs
- Search/runner descriptions and empty states

### Risks
- Header date mismatch (`POT` newer than `PO`) suggests potential untranslated/new upstream strings outside this excerpt.
- Placeholder integrity risk (`%1`) if edited incorrectly.
- Context collisions if `msgctxt` is removed/changed.
- UX consistency risks from terminology differences across modules (e.g., “Preferencias” vs “Configuración”).

### Study Notes
- Treat this file as data, not logic; behavior impact is UX/language quality.
- When reviewing updates, prioritize:
  1. New/fuzzy/untranslated entries,
  2. Placeholder and punctuation correctness,
  3. Terminology consistency with KDE Spanish conventions.
- Source path annotations are useful for tracing translation usage back to specific UI surfaces.

