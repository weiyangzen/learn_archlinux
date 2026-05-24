# Research: sources/desktop/gtk/po/fa.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/fa.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/fa.po/chunk-9deb5d563924-00001-of-00002_research.md` |
| 2 | 262144-332503 | `Docs/researches/chunks/sources/desktop/gtk/po/fa.po/chunk-9deb5d563924-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9deb5d563924-00001-of-00002`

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

### Chunk 2: `chunk-9deb5d563924-00002-of-00002`

### `sources/desktop/gtk/po/fa.po` (chunk `00002-of-00002`)
- **Purpose**: Persian (`fa`) gettext catalog content for GTK desktop strings, heavily focused here on legacy UI labels and runtime error messages (file chooser, printing, icon/theme loading, image codec loaders, input methods, accessibility/devtools text).
- **Important symbols/configuration**:
  - `#~` marks **obsolete** entries (dominant in this chunk), so these are historical translations retained in PO history.
  - `#, fuzzy` marks uncertain translations needing reviewer confirmation.
  - `msgctxt` disambiguates identical English strings across domains (e.g., stock labels, media/navigation, input method menu).
  - Plural and formatting-sensitive entries appear (`msgid_plural`, `%s`, `%d`, `%Id`, `%Iu`, `%ld`), plus mnemonic markers (`_`) for keyboard accelerators.
- **Dependencies**:
  - GNU gettext PO/MO toolchain (`msgfmt`, merge/update flows).
  - GTK/GDK/GdkPixbuf string IDs and contexts; many messages correspond to codec backends (PNG/JPEG/TIFF/GIF/XPM/etc.) and GTK widgets/dialogs.
- **Integration role**:
  - Provides localized UI/error text for Persian users.
  - In this chunk specifically, most content is archival/obsolete, so likely not emitted into current runtime catalogs unless reactivated.
- **Risks**:
  - Placeholder mismatches or malformed format specifiers can break runtime formatting.
  - Mnemonic `_` collisions can harm keyboard accessibility.
  - Fuzzy + obsolete entries can hide stale terminology and create maintenance noise.
  - Possible encoding/boundary artifact at chunk start (`�...`) suggests care with file integrity/UTF-8 validation.
- **Study notes**:
  - Treat this segment as mostly historical; prioritize active (non-`#~`) entries elsewhere for current behavior.
  - If cleaning, verify whether obsolete blocks should be pruned to reduce diff noise.
  - For any reactivated strings, re-check `%` placeholders, Persian digit formatting, and accelerator uniqueness.
