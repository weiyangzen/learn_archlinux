# Research: sources/desktop/gtk/po/mk.po

Source group: `group-010679-a6fa4489d611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/mk.po`

### Purpose
Macedonian (`mk`) gettext catalog for GTK/GDK user-facing strings: CLI help, dialogs, errors, printing, file chooser, input methods, keyboard labels, and platform/backend-specific runtime messages.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+.HEAD`
  - `POT-Creation-Date: 2010-10-01`
  - `Language: mk`
  - `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=3; plural= n==1 || n%10==1 ? 0 : 1`
- Uses standard gettext fields:
  - `msgid` / `msgstr`
  - plural forms via `msgid_plural` + `msgstr[0..2]`
  - context disambiguation via `msgctxt` (e.g., `keyboard label`, `Stock label`, `paper size`)
  - `#, fuzzy` flags indicating uncertain/outdated translations.
- Contains many obsolete strings prefixed with `#~` (historical entries retained by gettext workflow).

### Dependencies
- Consumed by gettext/libintl at runtime or build-time compilation to `.mo`.
- Source references map to GTK/GDK/CUPS modules (e.g., `gtk/gtkprintunixdialog.c`, `gdk/gdk.c`, `modules/printbackends/cups/...`), indicating coupling to upstream msgids.
- Correct plural handling depends on gettext plural-evaluation rules matching Macedonian grammar.

### Integration role
- Provides localization layer for broad GTK stack, including:
  - Core toolkit UI
  - X11/Win32-specific options
  - Printing backends (CUPS/file/lpr/papi/test)
  - File chooser and recent-items UX
  - Input method/module names
- Serves as a single language pack feeding many subsystems, so msgid drift in upstream code directly impacts translation coverage.

### Risks
- Significant untranslated or fuzzy entries (`msgstr ""`, `#, fuzzy`) can surface English text in Macedonian UI.
- Some translations appear semantically mismatched (likely stale fuzzy carryover), especially short labels (keyboard/navigation/status terms).
- Old header dates suggest maintenance lag versus template date, increasing chance of missing newer strings.
- Large obsolete block (`#~`) adds maintenance noise and can hide active gaps during review.

### Study notes
- Prioritize QA on high-frequency UX paths: file chooser, print dialog/status, auth prompts, accelerator labels.
- Audit all `#, fuzzy` and empty `msgstr` entries first; they are highest-value fixes.
- Validate pluralized strings with `nplurals=3` cases for counts `1`, `2`, `11`, etc.
- Preserve `msgctxt` distinctions to avoid collisions between identical English msgids used in different UI contexts.

