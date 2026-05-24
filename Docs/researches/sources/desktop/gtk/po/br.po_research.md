# Research: sources/desktop/gtk/po/br.po

Source group: `group-010636-e466ae1188db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/br.po`

### Purpose
Breton (`br`) gettext catalog for GTK 3 UI/runtime strings. It localizes messages from many GTK/GDK modules (core widgets, file chooser, printing backends, inspector, accessibility, input methods, CLI tools like `gtk-launch`/`updateiconcache`).

### Important symbols/configuration
- Header metadata defines locale behavior and provenance:
  - `Language: br`
  - `Plural-Forms: nplurals=2; plural=n > 1;`
  - `POT-Creation-Date` / `PO-Revision-Date` for sync freshness.
- Uses gettext constructs heavily:
  - `msgctxt` for disambiguation (`keyboard label`, `Stock label`, `input method menu`, etc.).
  - `msgid_plural` + indexed `msgstr[0..]`.
  - `#, c-format` entries requiring placeholder fidelity (`%s`, `%d`, positional formats).
- Contains active translations, untranslated entries (`msgstr ""`), `#, fuzzy` marker(s), and obsolete history entries (`#~`).

### Dependencies
- Runtime i18n stack: gettext/libintl-style MO compilation and GTK message lookup.
- Coupled to GTK source string IDs; line references (`gtk/...`, `gdk/...`, `modules/...`) indicate extraction origin.
- Depends on Breton locale conventions for pluralization, keyboard labels, and calendar directives (`calendar:week_start:1`, `default:mm`, `default:LTR`).

### Integration role
- Loaded as part of GTK localization assets; affects visible UI text, errors, accessibility action names/descriptions, print dialog options, inspector labels, and key labels.
- Cross-module coverage means this single PO contributes to consistent UX language across desktop, printing, and diagnostics surfaces.

### Risks
- Many untranslated strings leave mixed-language UI (Breton + English), especially in newer/technical areas (GL, inspector, print/auth flows).
- `c-format` mistakes would be high-impact (format errors/crashes/misrendered messages); should be validated with `msgfmt --check-format`.
- `fuzzy` entries may ship semantically incorrect translations if not reviewed.
- Terminology drift/inconsistency likely across large domains (printing, accessibility, developer tooling).

### Study notes
- Prioritize completion of empty `msgstr` entries in high-frequency UX paths: file chooser, print dialogs, error/reporting text.
- Run QA passes for:
  - Placeholder parity (`%s/%d`, punctuation/quotes).
  - Context-sensitive terms (`msgctxt`) to avoid false friends.
  - Breton style consistency for navigation/action verbs.
- Review calendar/units/direction directives carefully since they alter widget behavior, not just wording.

