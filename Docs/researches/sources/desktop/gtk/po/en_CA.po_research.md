# Research: sources/desktop/gtk/po/en_CA.po

Source group: `group-010647-8bbe8d929142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/en_CA.po`

- **Purpose**
  - Canadian English (`en_CA`) gettext catalog for GTK+/GDK UI strings.
  - Localizes runtime text for core toolkit surfaces: file chooser, print dialogs/backends, keyboard labels, color/font pickers, mount/auth prompts, icon cache tool output, etc.

- **Important symbols/configuration**
  - Header metadata defines locale behavior:
    - `Language: en_CA`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `Content-Type: text/plain; charset=UTF-8`
    - Very old lifecycle markers (`POT-Creation-Date: 2010-10-01`, `PO-Revision-Date: 2005-07-18`).
  - Uses gettext features heavily:
    - `msgctxt` for disambiguation (`keyboard label`, `paper size`, `print operation status`, etc.).
    - `c-format`/pluralized entries (`msgid_plural`, `%s`, `%d`, `%H:%M`, `%Y`, `%d %%`).
    - Locale control keys encoded as translatable tokens (`calendar:MY`, `calendar:week_start:0`, `default:LTR`, `default:mm` translated to `default:inch`).

- **Dependencies**
  - Gettext toolchain and GTK i18n loader behavior (`msgid` lookup, context-sensitive lookup, fallback to source string).
  - Bound to many upstream source locations (`gtk/*.c`, `gdk/*.c`, `modules/printbackends/*`, etc.), so string-key stability depends on upstream GTK code.

- **Integration role**
  - Sits between GTK source `msgid` strings and user-visible UI in Canadian English.
  - Influences both wording and locale conventions (notably `colour/licence`, inch defaults, keyboard/menu labels).
  - Includes active entries plus obsolete historical entries (`#~`) useful for translation archaeology but not active at runtime.

- **Risks**
  - Many `#, fuzzy` and empty `msgstr ""` entries suggest incomplete/uncertain translations; runtime may show fallback/original text inconsistently.
  - Placeholder-sensitive strings (`%s`, `%d`, time/date formats) are high-risk if edited incorrectly.
  - Mixed translation quality in context-heavy labels (e.g., accelerator/menu/stock strings) can cause UX inconsistency.
  - Stale catalog age implies possible drift from modern GTK string sets and behavior.

- **Study notes**
  - Prioritize auditing `fuzzy` + empty translations in user-critical flows: file chooser, printing, authentication/mount, error dialogs.
  - Validate format-string safety (`msgfmt --check-format`) and plural/context correctness.
  - Keep locale policy decisions explicit: `colour` spellings, `default:inch`, calendar/week-start tokens.
  - Obsolete `#~` block is large; useful for history, but should be separated from active maintenance focus.

