# Research: sources/desktop/gtk/po/ug.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/ug.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/ug.po/chunk-ff2d5a5024dc-00001-of-00002_research.md` |
| 2 | 262144-275293 | `Docs/researches/chunks/sources/desktop/gtk/po/ug.po/chunk-ff2d5a5024dc-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ff2d5a5024dc-00001-of-00002`

## `sources/desktop/gtk/po/ug.po` (CHUNK `chunk-ff2d5a5024dc-00001-of-00002`)

- **Purpose:** Uyghur (`ug`) gettext catalog for GTK/GDK/GSK user-facing strings: runtime errors, dialogs, accessibility labels, keyboard key names, file chooser, print UI, inspector/tooling text, and CLI help output.
- **Scope in this chunk:** Header + a very large cross-module string set from core runtime (`gdk/*`, `gtk/*`) through developer tools (`tools/*`), plus many UI `.ui` resources and print backend strings.
- **Important configuration/symbols:**
  - PO header metadata: `Language: ug`, `Plural-Forms: nplurals=1; plural=0;`, UTF-8, translator/team fields, `POT-Creation-Date: 2025-10-01`, `PO-Revision-Date: 2025-10-04`.
  - Context-sensitive entries via `msgctxt` (e.g., `keyboard label`, `accessibility`, `printer option`).
  - Format-sensitive entries marked `#, c-format` with positional placeholders (`%1$s`, `%2$d`) and plural pairs (`msgid`/`msgid_plural` + `msgstr[0]`).
  - Obsolete legacy entries are present (`#~`), indicating catalog history and migration residue.
- **Dependencies:**
  - GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and GTK i18n build/install flow.
  - GTK source references embedded in comments (`#: path:line`) tie messages to upstream code paths and UI definition files.
- **Integration role:** Loaded by GTK locale resolution at runtime for Uyghur users; also affects CLI utilities shipped with GTK (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`, etc.).
- **Notable observations:**
  - Header still says `Project-Id-Version: gtk+2.0` while strings clearly target modern GTK4-era sources; likely historical carry-over.
  - Many technical key labels remain untranslated/borrowed (`Ctrl`, `Alt`, `KP_*`, etc.), which may be intentional for keyboard familiarity.
- **Risks:**
  - Placeholder/format mismatch risk in `c-format` strings (ordering/count/type), especially with localized punctuation and reordered arguments.
  - Mnemonic marker risk (`_X` accelerators) in UI strings: collisions or accidental underscore loss can break shortcuts/usability.
  - Consistency risk across very broad domains (runtime errors vs. tooling docs), including terminology drift and untranslated fragments.
  - Staleness risk from obsolete (`#~`) entries and mixed-era metadata.
- **Study notes / next checks:**
  - Run `msgfmt --check --check-format` on full file.
  - Validate accelerator uniqueness in high-traffic dialogs (file chooser, print dialog, inspector).
  - Spot-check high-risk formatted messages (plural, positional args, `%d/%s/%p/%zu`) and cross-reference with source expectations.
  - Review the second chunk for continuation/completeness before final catalog quality conclusions.

### Chunk 2: `chunk-ff2d5a5024dc-00002-of-00002`

## CHUNK Research Notes: `sources/desktop/gtk/po/ug.po` (chunk `00002/00002`)

### Purpose (observed in this chunk)
This tail chunk is a Uyghur GNU gettext PO catalog segment for GTK UI text, mostly **obsolete entries** (`#~`) covering legacy stock labels, parser/runtime errors, printing/file chooser strings, input method names, and bidi/typography control labels.

### Important symbols and configuration
- `#~ msgid` / `#~ msgstr`: obsolete translations retained for history/merge reference.
- `msgctxt`: disambiguates same English source text by domain (e.g., `"Stock label"`, `"switch"`, `"paper size"`, `"volume percentage"`).
- `#, c-format`: format-checked strings requiring placeholder fidelity (e.g., `%s`, `%d %%`).
- Mnemonic markers in UI labels: `_` in `msgid` and mirrored markers in `msgstr`.
- Includes technical UI domains:
  - Text markup/serialization diagnostics (`<%s>`, attributes, malformed serialized data).
  - Bidi control names (`LRE/RLE/LRO/RLO/PDF/ZWS/ZWJ/ZWNJ`).
  - Printing/status/messages, paper-size labels, path/file/image/icon load errors.

### Dependencies and integration role
- Consumed by GTK i18n pipeline (gettext/libintl) during locale build/runtime selection.
- Tied to GTK subsystems via source strings: text buffer markup parser, printing backend/UI, file chooser/completion, icon/theme loading, and generic stock-action labels.
- `c-format` entries implicitly depend on call sites passing correctly typed/ordered arguments.

### Risks and maintenance concerns
- High placeholder risk in translated diagnostics (`%s`, `%d`, escaped `%%`) if changed incorrectly.
- Mnemonic/accelerator collisions or broken mnemonics in RTL locale if underscore placement drifts.
- Because entries are obsolete, they may mask string churn history and create confusion during msgmerge reviews.
- Mixed technical tokens (`<tag>`, IDs, protocol/path text, control-code abbreviations) are error-prone for translators.

### Study notes
- Treat this chunk as historical/legacy-heavy due to pervasive `#~`; verify in the full file which strings are still active.
- For future QA, prioritize checks on:
  - `c-format` validation,
  - mnemonic uniqueness/usability,
  - XML/tag-like diagnostic string integrity,
  - bidi control term consistency across locales.
