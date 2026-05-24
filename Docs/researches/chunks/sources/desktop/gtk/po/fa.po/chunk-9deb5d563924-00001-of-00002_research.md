## `sources/desktop/gtk/po/fa.po` (chunk 1/2, bytes 0–262144)

### Purpose
Persian (`fa`) localization catalog for GTK/GDK/GSK and GTK tooling. It maps English `msgid` strings to Persian `msgstr` for runtime UI text, errors, accessibility labels, dialogs, print flows, and command-line tool output.

### Important symbols/configuration
- PO header metadata: project/version, translator info, `Language: fa`, UTF-8, generator (`Poedit 3.8`).
- Plural rule: `Plural-Forms: nplurals=2; plural=(n > 1);` (critical for `msgid_plural` + `msgstr[0/1]`).
- Context-aware keys: `msgctxt` (e.g., `keyboard label`, `accessibility`, `OpenType layout`, `paper size`) to disambiguate identical English words.
- Format-sensitive entries: `#, c-format` with placeholders (`%s`, `%d`, `%u`, `%p`, positional forms like `%2$d`), plus localized-digit variants (`%Id` etc.).
- Shortcut/accelerator markers via underscores (`_Open`, `_Cancel`) and special control tokens (e.g., `calendar:week_start:*`, `calendar:MY/YM`) that must stay semantically exact.

### Dependencies
- GNU gettext PO/MO pipeline (`msgfmt`, runtime locale loading).
- GTK source extraction references (`#:` lines) across `gdk/`, `gtk/`, `gsk/`, `tools/`.
- Runtime behavior depends on C formatting, plural logic, and GTK’s context lookup.

### Integration role
This file is cross-cutting localization infrastructure: it affects desktop UI text, accessibility semantics, input/keyboard naming, file chooser and print dialogs, media controls, inspector/debug UI, and CLI diagnostics for GTK tools.

### Risks
- Placeholder mismatch/order errors can cause runtime formatting failures.
- Accelerator underscore collisions or missing mnemonics can break keyboard UX.
- Incorrect `msgctxt` handling can produce wrong translations in specific UI contexts.
- RTL/Persian numerals and bidi punctuation issues may degrade display/readability.
- Chunk includes many obsolete `#~` entries (and at least one `#, fuzzy`), which can hide stale terminology or accidental regressions if revived incorrectly.
- Some translations appear typo-prone/inconsistent in this slice; needs QA rather than blind reuse.

### Study notes
- Validate with `msgfmt --check-format` and plural checks.
- Run UI smoke tests for high-risk areas: file chooser, print dialog, keyboard labels, accessibility role names, GTK Inspector/tooling messages.
- In chunk 2, verify consistency of terminology and whether obsolete/fuzzy sections are cleaned or still accumulated.
