# Research: sources/desktop/gtk/gtk/emoji/nl.data

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/gtk/emoji/nl.data`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/gtk/emoji/nl.data/chunk-e500de3c6abf-00001-of-00002_research.md` |
| 2 | 262144-262613 | `Docs/researches/chunks/sources/desktop/gtk/gtk/emoji/nl.data/chunk-e500de3c6abf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e500de3c6abf-00001-of-00002`

### `sources/desktop/gtk/gtk/emoji/nl.data` (CHUNK `e500de3c6abf-00001-of-00002`, bytes `0-262144`)
**Purpose**
- Binary locale dataset for GTK emoji search/indexing in Dutch (`nl`).
- This chunk contains many emoji entries with English canonical names plus Dutch localized names/keywords (e.g., `grinning face` / `grijnzend gezicht`), covering faces, people, activities, objects, symbols, and country flags.

**Important symbols / configuration visible in this chunk**
- Locale is effectively `nl` (Dutch vocabulary throughout).
- Repeating record pattern is visible:
  - emoji name in English
  - localized Dutch label
  - English search keywords
  - binary control/index bytes
  - Dutch search keywords
- The file is NUL-delimited with dense non-text byte regions (likely offsets/index tables / compact encoding metadata).
- Includes newer emoji concepts (e.g., accessibility variants, gender variants, facing-direction variants), suggesting Unicode-era-aware data.

**Dependencies**
- Consumed by GTK emoji UI/search code (emoji chooser / filter logic).
- Likely generated from upstream emoji/CLDR-style sources plus GTK-specific packing tooling.
- Tightly coupled to the parser/loader for this exact binary layout and to Unicode emoji version used at generation time.

**Integration role**
- Provides localized search behavior: users can find emoji using Dutch terms while preserving canonical emoji mapping.
- Acts as runtime lookup/index data rather than source logic.

**Risks**
- Format fragility: any byte-level corruption or parser mismatch can break lookup.
- Localization quality drift: slang/keyword choices may be inconsistent or culturally dated.
- Unicode/version skew: if app logic and data are from different emoji versions, search/display gaps can appear.
- Hard to review manually due to binary packing; regressions are easy to miss without tooling.

**Study notes**
- Treat this as generated artifact; avoid hand-editing.
- For deeper understanding, compare with sibling locale files (e.g., `en.data`) and locate the generator in the GTK emoji pipeline.
- Use `strings`, `hexdump`, and parser-side struct definitions together; this chunk alone shows content clearly but not full binary schema definition.

### Chunk 2: `chunk-e500de3c6abf-00002-of-00002`

## `sources/desktop/gtk/gtk/emoji/nl.data` (CHUNK `chunk-e500de3c6abf-00002-of-00002`)

### Purpose
This chunk is the tail of a compiled Dutch emoji data blob (`nl.data`, 262,613 bytes) used by GTK’s emoji chooser/completion path. It is not source text; it is serialized `GVariant` payload data loaded at runtime.

### Important Symbols / Configuration
- Declared format (from generator and consumer code): `a(aussasasu)`:
  - codepoint array, English label, localized label, English keywords, localized keywords, group id.
- Runtime loading path:
  - Resource key: `/org/gtk/libgtk/emoji/nl.data`
  - Fallback bundle location: `/usr/share/gtk-4.0/emoji/nl.gresource`
- This chunk (offset `0x40000` to EOF) is dominated by little-endian 32-bit values that monotonically increase (e.g. `00 f5 c0 03`, `00 41 c1 03`, ...), consistent with internal offset/index tables near the end of serialized variant data.

### Dependencies
- Build-time generation: `emoji/convert-emoji.c` using `json-glib` and Emojibase JSON.
- Runtime decode/use: `gtkemojichooser.c` via `g_variant_new_from_bytes(..., G_VARIANT_TYPE("a(aussasasu)"), TRUE)` and GLib resource APIs.

### Integration Role
- `nl.data` is one locale-specific member of GTK emoji datasets (`*.data`) packaged into gresources.
- `GtkEmojiChooser` selects locale data via language resolution (`full locale` -> `short locale` -> `en` fallback), then iterates entries and uses names/keywords for search and group placement.

### Risks
- Binary format coupling: any schema drift between generator and consumer (`a(aussasasu)`) will break parsing.
- Corruption risk: tail index/offset regions are sensitive; minor byte damage can invalidate lookups or iteration.
- Locale quality dependency: search relevance depends on localized keywords/labels quality from upstream emoji JSON.

### Study Notes
- The provided chunk is only a partial binary view; symbols are inferred from adjacent source (`convert-emoji.c`, `gtkemojichooser.c`) rather than directly readable in this region.
- For deeper reverse mapping, inspect the full variant with a decoder against `a(aussasasu)` instead of raw hex.
