## `sources/desktop/gnome-control-center/po/gl.po` (Chunk `chunk-c6ca68a12c46-00001-of-00002`)

### Purpose
Galician (`gl`) gettext catalog for GNOME Control Center UI.  
This chunk contains header metadata plus a large set of `msgid`/`msgstr` entries spanning many panels (Apps, Network, Display, Privacy, Power, Printers, Users, etc.).

### Important symbols / configuration
- Catalog header:
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-21`
- Localization mechanics used heavily:
  - `msgctxt` for disambiguation
  - `msgid_plural` + `msgstr[0]/[1]`
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%1$s` formatting
  - Mnemonic markers with `_` (e.g., `_Cancel`)
  - Inline markup (`<b>`, `<a href=...>`) in translatable strings
- Source references (`#:`) map strings to concrete UI/code files (`.blp`, `.ui`, `.c`, `.desktop.in`).

### Dependencies
- GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and GNOME l10n workflow.
- Upstream GNOME Control Center source string stability (IDs from panels and dialogs).
- Runtime GTK/libadwaita UI expects correct mnemonics, placeholders, and markup in translations.

### Integration role
This file is the Galician language layer for Settings.  
At build/runtime, compiled MO output is used to render localized labels, dialogs, errors, accessibility descriptions, search keywords, and action buttons across nearly all control-center modules.

### Risks noted in this chunk
- **Format/placeholder risk:** many `c-format` strings; any mismatch can break rendering or cause runtime warnings.
- **Plural correctness risk:** some entries look suspicious (example: `%u type`/`%u types` mapped to `%u tipos` in both forms).
- **Translation quality drift:** visible typo-like strings in this chunk (e.g., `Horizontalp`, `PassadoU`, `Nobre de rede`) suggest QA needed.
- **Mnemonic collisions/usability:** dense `_` accelerator usage can conflict in dialogs.
- **Markup integrity:** translated strings containing HTML-like tags must preserve tag structure.

### Study notes
- Validate with `msgfmt --check --check-format` and run l10n QA scripts.
- Prioritize review of:
  - pluralized entries
  - `c-format` entries
  - strings with markup and mnemonics
  - `.desktop` keyword lists (search discoverability impact)
- This is only chunk 1/2; final assessment should include the remainder of `gl.po`.
