# Research: sources/desktop/gnome-shell/data/emoji.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-shell/data/emoji.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-shell/data/emoji.json/chunk-3e7196c6c555-00001-of-00002_research.md` |
| 2 | 262144-297391 | `Docs/researches/chunks/sources/desktop/gnome-shell/data/emoji.json/chunk-3e7196c6c555-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3e7196c6c555-00001-of-00002`

## `sources/desktop/gnome-shell/data/emoji.json` (chunk `chunk-3e7196c6c555-00001-of-00002`)

- **Purpose**: Static emoji catalog data. Each item maps an ordinal (`no`) to Unicode code points (`code`), rendered glyph (`char`), and English label (`name`), likely for emoji browsing/search/insertion features.
- **Important symbols/configuration**:
  - `no`: sequential numeric ID (appears ordered in this chunk).
  - `code`: hex code points as a space-separated string; includes multi-codepoint sequences.
  - `char`: precomposed rendered emoji string.
  - `name`: searchable/display name; some entries prefixed with `⊛` (marker meaning not defined in this chunk).
  - Heavy use of Unicode composition markers like `200D` (ZWJ), `FE0F` (emoji presentation), and skin-tone modifiers (`1F3FB`–`1F3FF`).
- **Dependencies**:
  - JSON parser in GNOME Shell data-loading path.
  - Unicode-aware handling (grapheme clusters, ZWJ sequences, variation selectors).
  - Emoji-capable font/rendering stack for correct display.
- **Integration role**: Serves as a canonical lookup/index table for emoji UI logic (label lookup, variant expansion, display ordering, likely text search by `name`).
- **Risks**:
  - Parsing mistakes if consumers treat `code` as a single scalar instead of tokenized sequence.
  - Incorrect handling of ZWJ/FE0F/tone modifiers can break rendering or matching.
  - Potential version drift vs Unicode/CLDR updates (new emojis, renamed labels).
  - This chunk ends mid-entry (`"code": "2754"`), so no completeness guarantees without chunk 2.
- **Study notes**:
  - Verify full-file schema and closure in chunk 2.
  - Check whether `no` is semantically significant or only ordering.
  - Trace where `name` is used (search index vs UI label) and whether localization is layered elsewhere.
  - Confirm meaning/source of `⊛` marker in generation pipeline.

### Chunk 2: `chunk-3e7196c6c555-00002-of-00002`

### `sources/desktop/gnome-shell/data/emoji.json` (chunk `00002-of-00002`)

**Purpose**
- This chunk is the tail of a JSON emoji catalog used as static data.
- It covers symbol-like emoji (punctuation/buttons/shapes/flags) and ends with country/region flags plus England/Scotland/Wales tag flags.

**Important symbols / configuration**
- Repeated entry schema: `no` (sequential index), `code` (space-separated Unicode code points), `char` (rendered glyph), `name` (search/display label).
- Complex Unicode forms appear here:
  - Keycaps: e.g. `0031 FE0F 20E3`.
  - ZWJ sequences: e.g. rainbow flag `1F3F3 FE0F 200D 1F308`.
  - Regional-indicator pairs for flags: e.g. `1F1FA 1F1F8` (US).
  - Tag-sequence subdivision flags: e.g. `1F3F4 E0067 ... E007F` (England/Scotland/Wales).
- `name` values include punctuation and quoted/localized descriptors (e.g., Japanese button labels, “Hong Kong SAR China”).

**Dependencies**
- Depends on Unicode-aware JSON consumers and font/rendering support for multi-codepoint emoji sequences.
- Consumers must correctly parse `code` as tokenized hex code points, not a single scalar value.

**Integration role**
- Likely serves GNOME Shell emoji lookup/picker/search data (based on path), especially for searchable names and codepoint mapping.
- This tail chunk likely finalizes the full emoji list (array closes at end).

**Risks**
- Rendering inconsistencies across fonts/platforms for ZWJ/tag flags.
- Search/index bugs if matching relies only on `char` (some entries share same visible glyph, e.g. black flag-based sequences).
- Potential staleness/political naming drift in region labels over Unicode/CLDR updates.
- If `no` is treated as stable external ID, updates/reordering could break downstream references.

**Study notes**
- Verify in chunk 1 how categories/groups are represented (if at all); this chunk shows flat entries only.
- Confirm whether build/runtime code derives lookup tables from `code` or `char`, and how it handles multi-codepoint normalization.
- Check whether any tests assert emoji count/order and Unicode version alignment.
