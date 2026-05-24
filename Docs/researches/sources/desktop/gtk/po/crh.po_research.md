# Research: sources/desktop/gtk/po/crh.po

Source group: `group-010640-9910677a69ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/crh.po`

### Purpose
Crimean Tatar (`Language: crh`) GNU gettext catalog for GTK/GDK UI text, CLI help, accessibility labels, file chooser, printing, input methods, and backend/runtime errors. It localizes user-facing strings across core GTK modules and print/input backends.

### Important symbols and configuration
- Header metadata:
  - `Project-Id-Version: gtk+ TRUNK`
  - `POT-Creation-Date` / `PO-Revision-Date` (2012-era snapshot)
  - `Plural-Forms: nplurals=1; plural=0`
  - UTF-8 encoding config
- Translation structures used heavily:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `Stock label`, `Color channel`)
  - plural pairs (`msgid` / `msgid_plural` with `msgstr[0]`)
  - flags: `#, fuzzy` (needs review), and many empty `msgstr ""` entries (untranslated)
  - obsolete history entries prefixed by `#~`

### Dependencies
- Consumed by gettext/i18n pipeline at build/runtime (`.po` -> `.mo`).
- String keys map to many GTK/GDK source paths (`gtk/*.c`, `gdk/*.c`, `modules/printbackends/*`, input modules).
- Correct behavior depends on preserving placeholders/format tokens (`%s`, `%d`, `%H:%M`, XML-like tags, mnemonics `_`).

### Integration role
Acts as the locale layer for `crh` across:
- Core widgets/dialogs (about, file chooser, color/font chooser, calendar, switches, lock button).
- Accessibility text and keyboard labels.
- Print stack (CUPS/LPR/file/test backends, job states/options/errors).
- Tooling/runtime diagnostics (`updateiconcache`, parser errors, mount/auth flows).

### Risks
- Incomplete localization: many empty translations and `fuzzy` entries can leak English or wrong wording.
- Age/staleness: 2012 catalog likely missing newer GTK strings or terminology alignment.
- Placeholder/mnemonic risk: mistranslating `%` tokens or `_` accelerators can break UI behavior.
- Context-sensitive terms (printer/auth/system states) may be inconsistent across modules.
- `Plural-Forms` is fixed to one form; if language rules differ in practice, plural rendering could be semantically off.

### Study notes
- Review workflow should prioritize:
  1. `fuzzy` entries,
  2. empty `msgstr`,
  3. format-string safety checks.
- Keep `msgctxt` distinctions intact; same English source often has different UI meaning.
- Obsolete `#~` blocks are historical only; avoid treating them as active translations.
- This file is broad in scope; module-focused QA passes (file chooser, print dialog, keyboard labels) will be more manageable than full-file review in one pass.

