# Research: sources/desktop/gtk/po/gd.po

Source group: `group-010656-2b73d3240198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/gd.po`

- **Purpose:** Scottish Gaelic (`gd`) gettext catalog for GTK+ 3 UI/runtime strings. It localizes messages across GDK/GTK core, accessibility, file chooser, printing backends, inspector UI, input methods, and tool CLIs.
- **Important symbols/configuration:**  
  - PO header fields (`Project-Id-Version`, `Language: gd`, timestamps, translator metadata).  
  - `Plural-Forms: nplurals=4; ...` is critical for Gaelic plural handling.  
  - Core gettext units: `msgid`/`msgstr`, `msgctxt`, `msgid_plural` + `msgstr[0..3]`, `#, c-format`.  
  - Behavior-control string keys that must stay exact in meaning/format (examples: `calendar:MY`, `calendar:week_start:1`, `default:mm`, `default:LTR`, `%d`/`%Id` templates, strftime formats).
- **Dependencies:** Consumed by GTK’s gettext pipeline (POT extraction from C/UI files, compile to `.mo` via `msgfmt`, runtime locale loading through GLib/GTK). Source references (`#:`) tie entries to many GTK/GDK modules.
- **Integration role:** Provides end-user Gaelic text for desktop UI, dialogs, accessibility action names/descriptions, keyboard labels, print options, and command-line help/errors; directly affects UX clarity and correctness in `gd` locale sessions.
- **Risks:**  
  - Placeholder/format mismatch (`%s`, `%d`, positional `%1$s`) can cause runtime formatting errors.  
  - Plural-index mistakes against 4-form Gaelic rule can produce grammatically wrong output.  
  - Mnemonic markers (`_`) and technical tokens (URI schemes, protocol hints, key labels) can break shortcuts or parsing if altered incorrectly.  
  - Some strings are intentionally untranslated technical labels; over-localizing these may hurt recognizability.  
  - File shows obsolete entries (`#~`) and 2018 revision date, indicating potential staleness vs newer GTK strings.
- **Study notes:**  
  - Validate with `msgfmt --check --check-format`.  
  - Review context-sensitive entries (`msgctxt`) separately from same `msgid` without context.  
  - Audit special “do-not-freely-translate” instruction strings (calendar/unit/direction/format templates).  
  - If updating, diff against latest GTK POT to reconcile new/removed strings and reduce obsolete backlog.

