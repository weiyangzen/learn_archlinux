# Research: sources/base-system/glibc/localedata/charmaps/EUC-TW

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/EUC-TW`
Chunk count: 9

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00001-of-00009_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00002-of-00009_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00003-of-00009_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00004-of-00009_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00005-of-00009_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00006-of-00009_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00007-of-00009_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00008-of-00009_research.md` |
| 9 | 2097152-2250814 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-TW/chunk-0a942bfb6e0c-00009-of-00009_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0a942bfb6e0c-00001-of-00009`

## CHUNK Notes: `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes 0-262144)

### Purpose
Defines a glibc `charmap` for the EUC-TW encoding: Unicode code points (`<Uxxxx>`) mapped to EUC-TW byte sequences (`/x..`). This data drives conversion/localization behavior for Traditional Chinese text in this legacy encoding.

### Important symbols and configuration
- Header config:
  - `<code_set_name> EUC-TW`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_min> 1`, `<mb_cur_max> 4` (variable-width; up to 4 bytes)
- Mapping syntax:
  - `<Uxxxx> /x.. [/x.. ...] description`
- Visible mapping structure in this chunk:
  - 1-byte ASCII/control block (`U+0000`..`U+007F`).
  - Large 2-byte CNS 11643 Plane 1 block (many punctuation/symbol/fullwidth/Bopomofo/CJK entries).
  - A repeated “Plane 1 again” block using 4-byte sequences beginning `0x8E 0xA1 ...`, marked `%IRREVERSIBLE%`.

### Dependencies
- Consumed by glibc locale tooling (`localedef`) and char conversion paths (`iconv`/gconv tables derived from charmaps).
- Semantics depend on glibc charmap parser conventions (`%IRREVERSIBLE%`, `CHARMAP` sections, escape/comment chars).

### Integration role
- Foundational encoding table used when building/using EUC-TW locales.
- Supports both forward and reverse conversion behavior; `%IRREVERSIBLE%` entries indicate decode-only (or non-roundtrippable) mappings in reverse-map generation.

### Risks / caveats
- `%IRREVERSIBLE%` duplicated mappings can create non-bijective behavior (round-trip loss for some byte forms).
- Very large static map is error-prone for maintenance (duplication, accidental remaps, hard-to-spot drift).
- This chunk is partial/truncated (ends mid-entry), so full-plane coverage and final section closure cannot be validated from this view alone.

### Study notes
- Verify in later chunks:
  - completion of repeated/extended plane mappings,
  - whether additional CNS planes (beyond Plane 1) are present,
  - `END CHARMAP` and any aliases/metadata sections.
- If auditing conversion correctness, explicitly test round-trip cases for entries marked `%IRREVERSIBLE%` versus normal entries.

### Chunk 2: `chunk-0a942bfb6e0c-00002-of-00009`

## Chunk Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes 262144–524288)

### Purpose
This chunk is a dense mapping table from Unicode code points (`<Uxxxx>`) to EUC-TW byte sequences, primarily for CJK ideographs. It defines how glibc should encode/decode Traditional Chinese text in the EUC-TW charmap.

### Important symbols / configuration seen
- Entry format: `<UXXXX> /x.. /x.. ... <CJK>`
- Frequent marker: `%IRREVERSIBLE%`
  - Indicates mappings that should not be used for lossless reverse conversion (round-trip ambiguity handling).
- Plane addressing pattern:
  - Large run of mappings using `/x8e/xa1/...` (CNS plane-indicated form).
  - Explicit section switch appears:
    - `% CNS 11643-1992 Planes 2-16`
  - Then mappings continue with `/x8e/xa2/...`, confirming multi-plane CNS coverage in EUC-TW extended form.

### Dependencies
- Depends on glibc charmap parser semantics (`localedef`/locale build tooling).
- Semantically tied to CNS 11643 mapping definitions and Unicode code point assignments.
- Used by iconv/locale conversion paths that consume compiled locale/charmap data.

### Integration role
- This is core data, not algorithmic code: it feeds libc’s encoding conversion behavior.
- It bridges Unicode and legacy Taiwanese CNS/EUC-TW byte encodings, including extended planes beyond base plane mappings.

### Risks
- High typo risk: single hex-byte mistakes silently corrupt specific character mappings.
- `%IRREVERSIBLE%` misuse can cause unexpected reverse-conversion behavior.
- Ambiguous/duplicate mappings across planes can break round-trip expectations.
- Chunk boundary truncation (ends mid-entry) means validation requires adjacent chunks/file context.

### Study notes
- Track plane transitions (`/x8e/xa1` → `/x8e/xa2` etc.) to understand CNS plane structure.
- Separate “reversible” vs `%IRREVERSIBLE%` entries when reasoning about encode vs decode behavior.
- For verification, focus on:
  - duplicate Unicode targets,
  - byte-sequence collisions,
  - and correctness around section headers/comments indicating standard planes.

### Chunk 3: `chunk-0a942bfb6e0c-00003-of-00009`

### CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes `524288-786432`)

**Purpose**
- This chunk is a dense part of the `CHARMAP` mapping table: Unicode code points (`<U....>`) to EUC‑TW byte sequences.
- It is focused almost entirely on CJK ideographs and related Han variants (`<CJK>` tag on each line).

**Important symbols / configuration**
- Entry pattern is consistent: ``<UXXXX> /x..../x..../x..../x.... <CJK>``.
- Most mappings here are 4-byte EUC‑TW extended form beginning with `0x8E`, then plane selector bytes like `0xA2` and later `0xA3`.
- Byte pairs mostly stay in `0xA1–0xFE`, matching CNS-style row/cell layout.
- This chunk includes BMP and non-BMP code points (examples visible: `<U0002000B>`, `<U0002F817>`), so supplementary mappings are present.

**Dependencies**
- Consumed by glibc locale tooling (`localedef`) to build compiled locale data.
- Used by EUC‑TW conversion paths (iconv/charmap-driven conversion tables).
- Indirectly depends on locale definitions that reference this charmap.

**Integration role**
- Serves as core conversion truth data for EUC‑TW in glibc localedata.
- Ensures round-trip behavior between Unicode and legacy Traditional Chinese encoding planes.

**Risks / quality concerns**
- High risk of silent corruption from any single-byte typo in these 4-byte sequences.
- Duplicate or conflicting Unicode mappings would be hard to spot manually in this volume.
- Chunk ends mid-entry (`<U518B> /x8e/xa3/...`), so this excerpt alone is not self-validating.
- Supplementary code point handling is fragile if downstream tools assume BMP-only behavior.

**Study notes**
- Treat this as machine-maintained table data, not hand-edit material.
- For auditing, focus on:
  1. plane transitions (`/x8e/xa2/...` to `/x8e/xa3/...`),
  2. uniqueness of Unicode keys,
  3. continuity of row/cell byte ranges,
  4. non-BMP entries and compatibility ideographs.

### Chunk 4: `chunk-0a942bfb6e0c-00004-of-00009`

## CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes `786432-1048576`)

- **Purpose**
  - This chunk is part of the EUC-TW charmap’s core mapping table: Unicode code points (`<U....>`) mapped to EUC-TW byte sequences (`/x..`), tagged as `<CJK>`.
  - It is data, not executable logic.

- **Important symbols/configuration visible here**
  - Mapping form: `<UXXXX>` or `<UXXXXXXXX>` → `/x..` byte sequence.
  - Many entries use 4-byte EUC-TW form beginning with `/x8e/...`, indicating CNS 11643 supplementary planes (non-plane-1 data).
  - This chunk crosses plane-byte regions (notably many `/x8e/xa3/...` entries, later `/x8e/xa4/...`), showing different CNS planes.
  - Presence of non-BMP and compatibility code points (for example `U0002F...`, `U00020...`, `U00024...`) indicates support for rare/extension Han characters.

- **Dependencies**
  - Consumed by glibc locale/charmap tooling (`localedef` charmap parser and generated locale data).
  - Indirectly used by conversion paths that rely on locale/charmap definitions for EUC-TW behavior.

- **Integration role**
  - Provides canonical byte↔Unicode mapping data needed for correct EUC-TW encoding/decoding and round-trip behavior in glibc locale infrastructure.
  - This chunk appears to be a dense mid/late segment focused on extended CJK inventory rather than ASCII/common punctuation.

- **Risks**
  - **Data integrity risk:** any wrong byte tuple or code point breaks conversion correctness.
  - **Round-trip risk:** duplicate or conflicting mappings can create ambiguous reverse conversion.
  - **Non-BMP handling risk:** tooling must correctly parse 8-hex Unicode forms.
  - **Chunk-boundary risk:** this excerpt starts/ends mid-stream (last line is truncated), so validation must be done against full file.

- **Study notes**
  - Verify mapping uniqueness across full file (both forward and reverse direction).
  - Confirm plane transition semantics around `/x8e/xa3` → `/x8e/xa4` against EUC-TW/CNS rules.
  - When reviewing adjacent chunks, track whether any code point appears multiple times with different byte sequences.
  - Check final assembled file for malformed lines introduced at chunk boundaries.

### Chunk 5: `chunk-0a942bfb6e0c-00005-of-00009`

## CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (chunk-0a942bfb6e0c-00005-of-00009)

### Purpose
This chunk is a mid-file slice of the EUC-TW charmap mapping table: Unicode code points (`<U...>`) to EUC-TW byte sequences (`/x..`). It is data-only (no control flow), used for character encoding conversion.

### Important symbols / configuration seen
- Mapping form: `<UXXXXXXXX> /x..(/x..){1,3} <CJK>`
- Frequent 4-byte EUC-TW form with SS2 lead byte: `/x8e/.../.../...`
- Plane-like second-byte segments are visible (notably `/xa4`, then `/xa5`, etc.), indicating movement across non-primary CNS planes.
- Mix of:
  - BMP Han code points (`<U3xxx>`, `<U4xxx>`, etc.)
  - Supplementary Han (`<U0002....>`)
  - Compatibility/special ideographs (`<U0002F...>`)
- Chunk begins and ends mid-line/table, so boundaries are partial.

### Dependencies
- Depends on glibc charmap syntax and localedef/iconv parsing rules.
- Semantically tied to CNS 11643/EUC-TW mapping data (multi-plane traditional Chinese repertoire).

### Integration role
- Feeds glibc locale/encoding infrastructure so EUC-TW text can be encoded/decoded to/from Unicode.
- Affects round-trip behavior for rare CJK ideographs, including supplementary-plane characters.

### Risks
- High regression risk from manual edits: one wrong byte or code point breaks conversions.
- Boundary truncation in chunk view can hide context (duplicate checks, sequence continuity).
- Potential silent issues:
  - duplicate byte sequences,
  - duplicate Unicode targets,
  - out-of-order or missing entries in plane ranges.
- Rare ideographs make testing coverage weak in typical app workloads.

### Study notes
- Cross-check surrounding chunks for `CHARMAP`/`END CHARMAP` context and continuity.
- Validate uniqueness and monotonicity with tooling (e.g., parse and detect collisions).
- Focus review on plane transitions (`/x8e/xa4/...` to `/x8e/xa5/...`) and truncated boundary lines.

### Chunk 6: `chunk-0a942bfb6e0c-00006-of-00009`

### CHUNK `chunk-0a942bfb6e0c-00006-of-00009` — `sources/base-system/glibc/localedata/charmaps/EUC-TW`

- **Purpose**: This chunk is part of glibc’s EUC-TW charmap table, mapping Unicode code points (`<U...>`) to EUC-TW byte sequences (`/x..`) for locale/iconv conversion.
- **What’s in this slice**: It is almost entirely dense mapping rows of CJK characters, especially non-BMP code points (`U+20000+`) plus compatibility ideographs (`U+2Fxxx`), with byte patterns mostly starting `0x8E` (supplementary EUC-TW planes).
- **Important symbols/configuration**:
  - `<UXXXXXXXX>`: Unicode scalar value key.
  - `/x8e/...`: EUC-TW multibyte encoded value; second byte changes by plane block (here notably `.../xa5/...` then `.../xa6/...`).
  - `<CJK>`: category/tag used in charmap entries.
- **Dependencies**:
  - Parsed by glibc locale tooling (`localedef`/charmap parser).
  - Must stay consistent with EUC-TW conversion behavior in iconv (`iconvdata/euc-tw` side of glibc).
  - Semantically depends on CNS 11643-to-Unicode mapping decisions.
- **Integration role**:
  - Enables EUC-TW locale generation and byte↔Unicode conversion for Traditional Chinese data in legacy encodings.
  - Critical for round-trip fidelity of archival/legacy text.
- **Risks in this area**:
  - Very high edit risk: one wrong byte/codepoint silently corrupts conversion for that character.
  - Duplicate or conflicting mappings can create ambiguous reverse conversion.
  - Heavy use of rare/ext-B/ext-compat characters raises practical rendering/fallback issues even when conversion is correct.
  - Chunk starts/ends mid-content (`2>` prefix at start, truncated final line), so local correctness cannot be fully validated from this excerpt alone.
- **Study notes**:
  - Treat as table data, not logic: validate with automated round-trip tests (`EUC-TW -> UTF-8 -> EUC-TW`).
  - Verify encoded-byte ordering continuity across plane transitions (`...xa5...` to `...xa6...`).
  - If investigating bugs, focus on exact codepoint-byte pair mismatches rather than glyph appearance (font issues are separate).

### Chunk 7: `chunk-0a942bfb6e0c-00007-of-00009`

### CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (`chunk-0a942bfb6e0c-00007-of-00009`)

**Purpose**
- This chunk is a dense mapping table from Unicode code points (`<U...>`) to EUC-TW byte sequences (`/x..`), tagged as `<CJK>`.
- It represents the high-volume CJK portion of the charmap, including many rare and supplementary ideographs.

**Important symbols / configuration patterns**
- Record format is consistent: `<UXXXXXXXX> /x..(/x..)+ <CJK>`.
- Most entries are 4-byte EUC-TW forms beginning with `0x8E`, e.g. `/x8e/xa6/...` and later `/x8e/xa7/...`, indicating extended-plane mapping blocks.
- Unicode values include:
  - BMP ideographs (e.g. `<U38C9>`, `<U43CD>`)
  - Supplementary CJK and compatibility ideographs (many `U+2xxxx`, `U+2Fxxx`).
- Byte ordering appears primarily sequential by encoded byte space (third/fourth bytes progressing through `0xA1..0xFE`), not semantically by Unicode meaning.

**Dependencies / integration role**
- Depends on glibc charmap parser rules used by locale build tooling (`localedef`) and conversion infrastructure (`iconv` path for EUC-TW mappings).
- Serves as a source-of-truth table for EUC-TW⇄Unicode conversion behavior in locale/encoding handling.

**Risks in this area**
- Any single-byte error can corrupt round-trip conversion for one or more characters.
- Duplicate byte mappings or duplicate Unicode targets (not verifiable from this chunk alone) can create ambiguity.
- Supplementary-plane code points are numerous; parser/consumer bugs around non-BMP handling are a practical risk.
- This chunk ends mid-entry (`... <CJ`), so boundary integrity must be validated against adjacent chunks/files.

**Study notes**
- Focus review on plane transitions (`/x8e/xa6/...` to `/x8e/xa7/...`) and monotonic byte coverage.
- Track compatibility code points (`U+2F8xx`, `U+2F9xx`) separately during audits; they are easy to mis-handle in normalization-sensitive pipelines.
- Validate with automated round-trip tests (`Unicode -> EUC-TW -> Unicode`) for sampled ranges across each plane block.

### Chunk 8: `chunk-0a942bfb6e0c-00008-of-00009`

### `sources/base-system/glibc/localedata/charmaps/EUC-TW` (chunk `chunk-0a942bfb6e0c-00008-of-00009`)

- **Purpose:** This chunk is a dense mapping table from Unicode code points (`<U...>`) to EUC-TW byte sequences (`/x..`), used by glibc locale/charmap machinery for encoding conversion.
- **What this slice contains:** Mostly rare/supplementary CJK mappings (many `U+20000+` entries), plus some BMP and compatibility ideographs (`U2F...`), all tagged `<CJK>`.
- **Important symbols/config:**
  - `<UXXXXXXXX>`: Unicode scalar key.
  - `/xNN...`: encoded EUC-TW byte bytes.
  - `<CJK>`: character class/tag in the charmap.
  - 4-byte EUC-TW forms beginning with `0x8E` dominate here, indicating CNS plane-extended encoding.
- **Notable structural signal in this chunk:** It transitions from `0x8E 0xA7 ...` mappings to `0x8E 0xAF ...` mappings (e.g., around `<U00020002> /x8e/xaf/xa1/xa1`), suggesting movement across CNS plane blocks within EUC-TW.
- **Dependencies:** Consumed by glibc `localedef`/charmap parsing and conversion paths (not standalone code). Downstream impact is in locale generation and iconv-style conversions.
- **Integration role:** This file is core data for Traditional Chinese legacy-encoding compatibility. It enables deterministic byte↔Unicode translation in the base system when `EUC-TW` is requested.
- **Risks:** High fragility for manual edits: off-by-one byte errors, duplicate mappings, broken round-trip behavior, or invalid plane-byte combinations can silently corrupt conversion results.
- **Study notes:** The table is encoding-order oriented (by byte blocks) rather than human-readable lexical order; verification should focus on parser acceptance, uniqueness/consistency checks, and round-trip conversion tests for sampled code points near plane-boundary transitions.

### Chunk 9: `chunk-0a942bfb6e0c-00009-of-00009`

## `sources/base-system/glibc/localedata/charmaps/EUC-TW` (chunk `00009/00009`)

**Purpose**
- This tail chunk is the end of the EUC-TW charmap used by glibc locale/iconv tooling.
- It defines byte-to-Unicode mappings for high CJK planes and closes with `END CHARMAP`.
- It also defines display width rules (`WIDTH` section), mainly marking CJK ranges as width `2`.

**Important symbols/configuration in this chunk**
- Mapping records follow the form: `<UXXXXXXXX> /x.. /x.. /x.. /x.. <CJK>`.
- Most entries here use 4-byte EUC-TW sequences starting with `/x8e/xaf/...`, indicating an extended EUC-TW plane (non-primary plane).
- Includes many non-BMP ideographs (`U+20000+`), compatibility ideographs (`U+Fxxx`/`U+2Fxxx`), and BMP CJK points.
- Terminators present: `END CHARMAP`, then:
  - `<U3000>...<U7C72> 2`
  - `<U4E42>...<U00028C3D> 2`
  - `END WIDTH`

**Dependencies**
- Consumed by glibc locale build path (`localedef`) and char conversion runtime (`iconv`/gconv modules).
- Width table feeds libc wide-character width behavior (`wcwidth`/`wcswidth`) under locales using this charmap.

**Integration role**
- Provides canonical EUC-TW decoding/encoding coverage for legacy Traditional Chinese text interoperability.
- Ensures terminal/text-layout behavior stays consistent for double-width CJK code points.

**Risks / correctness concerns**
- High density of rare/extension ideographs increases risk of silent mis-maps (wrong code point but syntactically valid line).
- Extended-plane prefix handling (`/x8e/xaf/...`) must stay consistent with EUC-TW plane semantics; a single byte error shifts meaning.
- Width ranges are broad; if Unicode East Asian Width expectations evolve, legacy fixed width `2` may diverge in edge cases.
- Compatibility ideographs and variant forms can create normalization/search mismatches across systems.

**Study notes**
- This chunk is structurally important because it finalizes both mapping and width sections.
- For validation, focus on:
  - round-trip tests for `/x8e/xaf/*` sequences,
  - spot checks of `U+2xxxx` mappings against CNS/EUC-TW references,
  - `wcwidth` checks for boundary points near `<U7C72>`, `<U4E42>`, and `<U00028C3D>`.
