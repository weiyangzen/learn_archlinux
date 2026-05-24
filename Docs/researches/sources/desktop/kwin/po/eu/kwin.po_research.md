# Research: sources/desktop/kwin/po/eu/kwin.po

Source group: `group-011006-9c0b1e60c739`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/eu/kwin.po`

### Purpose
Basque (`eu`) gettext catalog for KWin UI/runtime strings. It localizes messages from core compositor code, plugins, helpers, QML/UI forms, and KConfig schema labels.

### Important symbols and configuration
- PO header metadata defines catalog behavior:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-03-01`
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- `#, kde-format` / `#, kde-kuit-format` indicate KDE formatting and KUIT markup handling.
- `msgctxt` is heavily used to disambiguate identical English strings by UI context.
- Source references (`#: ...cpp/.ui/.qml/.kcfg`) map each string to code locations.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `#~` obsolete entries preserve removed legacy strings.

### Dependencies
- GNU gettext PO toolchain.
- KDE localization pipeline (`ki18n`, `xgettext`-style extraction, runtime lookup).
- KWin source tree as string origin (C++, QML, `.ui`, `.kcfg`).
- Lokalize workflow (`X-Generator: Lokalize 25.12.2`).

### Integration role
This file is the Basque language layer consumed at runtime by KWin and related helper binaries. It affects:
- user-facing notifications/dialogs,
- window/system action labels,
- effect/plugin configuration UIs,
- debugging consoles and diagnostics,
- command/shortcut names and rules editor labels.

### Risks
- **Staleness drift**: POT date (`2026-05-22`) is newer than PO revision (`2026-03-01`), so new upstream strings are likely untranslated or outdated.
- **Untranslated new strings**: several entries have empty `msgstr` (notably newer permission/security and output-management texts).
- **Fuzzy mistranslations**: multiple `fuzzy` entries appear to carry legacy text not matching current msgid.
- **Placeholder/markup fragility**: `%1`, `%2`, HTML/KUIT tags must remain structurally correct.
- **Possible semantic inversion**: the Wayland pointer grab/ungrab pair appears swapped in Basque translation at `backends/wayland/wayland_output.cpp:480-482`.
- **Terminology consistency**: mixed wording for pointer/cursor, screen/output, and action verbs could reduce UX consistency.

### Study notes
- Prioritize QA on:
  - all `fuzzy` entries,
  - empty `msgstr`,
  - security/permission prompts (EIS remote control),
  - new capture/privacy labels (“Hide from screenshots and screen recordings”),
  - display/output error strings.
- Validate placeholder and tag integrity (`%n`, `%1`, `<para>...`).
- Run msgfmt/l10n checks after edits and compare against recent POT updates.

