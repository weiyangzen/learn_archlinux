### `sources/desktop/gtk/po/ne.po` (CHUNK `00001/00002`)
- **Purpose**
  - Nepali (`ne`) gettext catalog for GTK/GDK/GSK/GTK tools UI and error strings.
  - Maps upstream English `msgid` strings to Nepali `msgstr` for runtime localization.

- **Important symbols/configuration**
  - PO header metadata is present and current-looking:
    - `Language: ne`
    - `Plural-Forms: nplurals=2; plural=(n!=1);`
    - `POT-Creation-Date: 2025-02-13`
    - `PO-Revision-Date: 2025-02-23`
    - `X-Generator: Poedit 3.5`
  - Uses key gettext structures:
    - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `paper size`, etc.).
    - `msgid_plural` + `msgstr[0]/[1]` for pluralized messages.
    - Source references (`#:`) tie entries to GTK C/UI files.
    - Flags/comments like `#, c-format`, `#, fuzzy`, and historical `#~` obsolete strings.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and locale loading at runtime.
  - GTK/GDK/GSK source string IDs must remain in sync with this catalog.
  - Formatting safety depends on C-style placeholders (`%s`, `%d`, `%u`, `%p`, positional `%1$s`).

- **Integration role**
  - This file is a localization boundary between GTK code and Nepali UI output.
  - Covers broad modules in this chunk: rendering/backend errors, clipboard/DnD, file chooser, printing stack, inspector tools, builder/image/path/rendernode CLI tools.

- **Risks observed in this chunk**
  - **Untranslated entries**: many `msgstr ""` remain (newer strings, especially graphics/backend/tooling paths).
  - **Potential format risks**: placeholder-heavy strings need strict specifier parity; some complex positional formats are present.
  - **Quality drift indicators**:
    - Some odd punctuation/duplication (`।.` or repeated fragments).
    - Mixed untranslated technical tokens (`None`, `FILE`, command names) may be intentional but inconsistent.
    - `#, fuzzy` entries indicate uncertain mappings.
  - **Chunk limitation**: this is only bytes `0-262144`; full catalog completeness/consistency cannot be concluded yet.

- **Study notes**
  - Prioritize QA on:
    1. all empty `msgstr` entries,
    2. all `c-format` and positional-format strings,
    3. fuzzy entries and strings with context (`msgctxt`) where mistranslation changes UX semantics.
  - Run `msgfmt --check` and a diff-based review against the latest POT before release.
