# Research: sources/desktop/gtk/po/et.po

Source group: `group-010650-28fa2cb5f6d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/et.po`

### Purpose
Estonian (`et`) gettext catalog for GTK/GDK and related GTK modules/tools. It maps English source strings (`msgid`) to Estonian translations (`msgstr`) for UI labels, errors, accessibility text, printing dialogs, inspector UI, input methods, and backend/runtime messages.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+ MASTER`
  - `POT-Creation-Date: 2018-02-09`
  - `PO-Revision-Date: 2018-02-13`
  - `Language: et`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Translation constructs in use:
  - `msgctxt` for disambiguation (e.g., `"keyboard label"`, `"Stock label"`, `"printing option"`).
  - Plurals via `msgid`/`msgid_plural` and indexed `msgstr[0]`, `msgstr[1]`.
  - Flags like `#, fuzzy` indicating uncertain/stale translations.
  - Obsolete legacy entries prefixed with `#~`.
- Source references (`#:`) tie each string to concrete GTK/GDK C/UI files.

### Dependencies
- GNU gettext PO workflow (`xgettext`, `msgmerge`, `msgfmt`-style validation).
- GTK/GDK source domains referenced throughout (`gdk/*`, `gtk/*`, `modules/*`, `gtk/ui/*.ui`).
- Locale/runtime loading for Estonian translations in GTK apps.
- Editing tooling noted in header: `Poedit 2.0.6`.

### Integration role
This file is a cross-cutting localization layer consumed by GTK runtime and GTK utilities, affecting:
- Core toolkit dialogs/widgets (file chooser, print, color/font choosers, shortcuts).
- Accessibility/AT strings.
- Platform/backends (X11, Wayland, Win32, CUPS, cloud print, input methods).
- Developer tooling/inspector text.
It directly influences end-user UI quality for Estonian locale across many GTK-based applications.

### Risks
- Many untranslated entries (`msgstr ""`) remain.
- Numerous `fuzzy` entries can ship semantically wrong strings.
- Placeholder/format risks (`%s`, `%d`, `%1$s`, escaped quotes) if not preserved exactly.
- Context-sensitive labels (keyboard keys, stock/action labels, printer options) may be mistranslated without `msgctxt` discipline.
- Accelerator markers (`_`) and punctuation style changes (ASCII vs typographic quotes) can cause UX inconsistency.
- Some translations appear semantically inverted (example: brightness up/down strings), worth targeted review.

### Study notes
- Prioritize QA by:
  1. empty `msgstr`,
  2. `fuzzy` entries,
  3. format-string and plural correctness,
  4. accelerator collisions.
- Validate with strict PO checks (`msgfmt --check`) and context review in GTK UI.
- Given 2018 revision date, expect drift against newer upstream msgids; re-merge with current POT before deeper linguistic cleanup.

