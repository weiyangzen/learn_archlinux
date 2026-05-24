# Research: sources/desktop/gtk/po/tg.po

Source group: `group-010704-6b63faf178e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/tg.po`

**Purpose**
- Tajik (`tg`) gettext catalog for GTK/GDK user-facing strings: UI labels, errors, accessibility text, print/file dialogs, inspector text, input methods, and paper sizes.
- Provides locale-specific rendering for a very broad surface of GTK runtime messages.

**Important symbols/configuration**
- PO header metadata defines locale behavior:
  - `Language: tg`, UTF-8, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Revision/source metadata (`POT-Creation-Date`, `PO-Revision-Date`, `X-Generator`).
- Uses gettext structures heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., `"keyboard label"`, `"Stock label"`, `"input method menu"`)
  - plural pairs (`msgid_plural` + `msgstr[0]`, `msgstr[1]`)
  - `#, c-format` entries with `%s`, `%d`, etc.
  - `#, fuzzy` marks entries needing translator review.
- Contains locale control tokens that must remain semantically exact (e.g., `calendar:MY`, `calendar:week_start:0`, `default:mm`, `default:LTR`).

**Dependencies**
- GNU gettext toolchain (PO→MO compilation and runtime lookup).
- GTK/GDK source keys referenced by `#:` comments (e.g., `gtk/*.c`, `gdk/*.c`, modules/printbackends).
- Runtime locale selection/environment in GTK applications.

**Integration role**
- Acts as the Tajik localization layer consumed by GTK at runtime.
- Centralizes translations across core toolkit components and optional modules (print backends, inspector, input methods), so a single catalog affects many UI paths.

**Risks**
- `fuzzy` entries may ship with stale/incorrect wording.
- Some `msgstr` entries are empty, causing fallback to English.
- Placeholder/format mismatches in `c-format` strings can cause runtime formatting errors.
- Mnemonic markers (`_`) and context-sensitive labels can conflict or become inconsistent.
- Terminology consistency risk across repeated domains (printing, accessibility, keyboard labels).

**Study notes**
- Validate with strict checks (`msgfmt --check --check-format`) before shipping.
- Preserve `msgctxt`, plural indexing, and format specifiers exactly.
- Review all `fuzzy` and empty translations first; they are highest impact.
- Treat `#~` obsolete entries as historical only; don’t rely on them for active UI behavior.

