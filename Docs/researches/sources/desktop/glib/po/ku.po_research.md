# Research: sources/desktop/glib/po/ku.po

Source group: `group-009956-aad37063a46f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/ku.po`

### Purpose
Kurdish (`ku`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, validation messages, runtime diagnostics). It localizes messages emitted across `glib/*` and `gio/*`.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: glib.glib-2-8`
  - `POT-Creation-Date: 2011-09-04`
  - `PO-Revision-Date: 2006-04-20`
  - `Language: ku`
  - `Content-Type: text/plain; charset=UTF-8`
- Uses gettext constructs:
  - `msgid`/`msgstr`
  - `msgctxt` (for disambiguation, e.g., date/time tokens)
  - `msgid_plural` with plural `msgstr[n]`
  - flags like `#, c-format` and `#, fuzzy`
  - obsolete entries (`#~`)
- Source anchors (`#: ../glib/...`, `../gio/...`) map strings to originating C files and line numbers.

### Dependencies
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and GLib i18n integration.
- Runtime locale resolution for `ku`.
- Format-string safety depends on keeping placeholders (`%s`, `%d`, `%u`, etc.) consistent with `msgid`.

### Integration role
- Acts as the Kurdish localization layer for broad GLib/GIO surface area:
  - file I/O, encoding conversion, regex, markup parsing,
  - process spawning, socket/networking,
  - D-Bus, GSettings, schema compiler/tooling, stream APIs.
- At build/release time, compiled catalog is consumed by apps/libraries using GLib translations; untranslated entries fall back to English.

### Risks
- High staleness risk: header dates indicate old revision relative to POT.
- Large untranslated coverage (`msgstr ""` for many entries) degrades localization completeness.
- `fuzzy` entries may be semantically outdated or placeholder-incompatible.
- Potential formatting breakage if translated `c-format` strings diverge from argument signature.
- Pluralized messages exist; correctness depends on proper plural handling and locale rules consistency.

### Study notes
- Prioritize QA on:
  - all `#, fuzzy` entries,
  - all `#, c-format` entries (placeholder parity/order),
  - plural entries (`msgid_plural` / `msgstr[n]`),
  - CLI/help text consistency (`gsettings-tool`, `gdbus-tool`, `goption`).
- Compare against newer upstream POT for drift and newly added/changed messages.
- Keep an eye on context-sensitive tokens (`msgctxt`, date/time/month/day names) for locale correctness and style consistency.

