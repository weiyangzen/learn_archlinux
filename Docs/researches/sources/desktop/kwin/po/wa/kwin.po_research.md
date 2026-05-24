# Research: sources/desktop/kwin/po/wa/kwin.po

Source group: `group-011223-9ce2512d27ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/wa/kwin.po`

### Purpose
Walloon (`wa`) gettext catalog for KWin UI/CLI/runtime messages. It localizes strings from core compositor, input/debug tools, plugins, dialogs, and window actions into Walloon.

### Important symbols/configuration
- Header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2011-07-17` (very old vs template date)
  - `Language: wa`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Translation units:
  - `msgid` source text, `msgstr` localized text.
  - `msgctxt` disambiguation (critical for identical English strings in different UI meanings).
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#~` obsolete entries from removed source strings.
- Source references (`#: path:line`) map each message back to KWin code/UI files.

### Dependencies
- GNU gettext PO workflow (`msgid/msgstr`, plural handling).
- KDE i18n extraction/formatting (`kde-format`, `kde-kuit-format`).
- Qt/KWin message consumers (C++, QML, `.ui`, `.kcfg`-derived labels).
- Lokalize tooling history (`X-Generator: Lokalize 1.2`).

### Integration role
This file is part of KWin’s localization pipeline: extracted English strings from many subsystems are matched at runtime/build-time to Walloon translations when locale is `wa`. It affects user-visible text in:
- compositor/backend status and errors,
- debug console/input event labels,
- plugin configuration UIs,
- window management actions/shortcuts,
- session/logout and crash prompts.

### Risks
- **Severe staleness**: template is 2026; catalog revision is 2011.
- Many `msgstr ""` entries indicate untranslated new strings.
- `fuzzy` entries can ship wrong semantics (e.g., old mappings reused for different contexts).
- Placeholder/markup safety risk (`%1`, KUIT tags, shortcut text) if translated incorrectly.
- Terminology inconsistency likely across modern Wayland/Xwayland/output-management features.

### Study notes
- Prioritize review of:
  1. empty `msgstr` entries,
  2. `fuzzy` entries,
  3. strings with placeholders/markup/plurals.
- Re-sync against current POT and clear obsolete `#~` noise after merge/update.
- Validate context-sensitive terms (`msgctxt`) to avoid mistranslating shared words like “Left”, “Right”, “Close”, etc.
- Run localization QA checks for format specifiers and plural rules before release.

