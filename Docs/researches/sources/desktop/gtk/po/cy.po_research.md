# Research: sources/desktop/gtk/po/cy.po

Source group: `group-010642-6e50d099abc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/cy.po`

**Purpose**
- Welsh (`cy`) GNU gettext catalog for GTK+ UI/runtime strings.
- Localizes user-facing text across GDK/GTK core, file chooser, printing backends, input methods, accessibility labels, and diagnostics.

**Important symbols/configuration**
- PO header defines locale behavior and catalog metadata:
  - `Language: cy`
  - `Plural-Forms: nplurals=2; plural=(n==2) ? 1 : 0;` (Welsh plural rule in this catalog)
  - `POT-Creation-Date: 2010-10-01`, `PO-Revision-Date: 2009-12-24`
- Uses `msgctxt` for disambiguation (`keyboard label`, `Stock label`, `print operation status`, etc.).
- Contains pluralized entries (`msgid_plural` + `msgstr[0|1]`), format strings (`%s`, `%d`, `%H:%M`), and UI mnemonic markers (`_`).
- Large `#~` obsolete block preserves removed/legacy translations for prior GTK strings.

**Dependencies**
- Consumed by gettext/libintl at runtime; relies on compiled `.mo` output from this `.po`.
- Tied to source-string keys emitted by many modules referenced in comments (`gdk/*`, `gtk/*`, `modules/printbackends/*`, `tests/*`).
- Correct behavior depends on exact placeholder/mnemonic/context compatibility with upstream msgids.

**Integration role**
- Acts as a cross-cutting localization layer for desktop UX: command-line help, dialogs, errors, print workflows, keyboard labels, and backend-specific prompts.
- Directly affects usability/clarity for Welsh users in both core widgets and platform backends (X11/Win32/CUPS/LPR/File).

**Risks**
- Many entries are marked `#, fuzzy` or empty `msgstr`, signaling potential mistranslations or fallback to English.
- Format-string or mnemonic drift risk: incorrect `%` specifiers / `_` placement can break UI behavior or cause runtime warnings.
- Old revision date vs newer msgids suggests translation staleness and probable coverage gaps.
- Very large obsolete section can hide useful prior translations if not systematically mined during updates.

**Study notes**
- Prioritize audit of `fuzzy` and blank translations in critical paths: auth dialogs, print errors/status, file chooser validation, and keyboard labels.
- Validate placeholder integrity (`%s/%d`, plural forms, escaped newlines) with `msgfmt --check`.
- Compare active vs `#~` obsolete entries to recover high-quality older Welsh phrasing where upstream strings evolved slightly.
- Review mnemonic collisions in dense menus/dialogs (`_File`, `_Find`, `_Open`, etc.) for accessibility and keyboard navigation quality.

