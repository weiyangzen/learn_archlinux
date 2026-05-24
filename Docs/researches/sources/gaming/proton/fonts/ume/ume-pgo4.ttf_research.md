# Research: sources/gaming/proton/fonts/ume/ume-pgo4.ttf

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf`
Chunk count: 17

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00001-of-00017_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00002-of-00017_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00003-of-00017_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00004-of-00017_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00005-of-00017_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00006-of-00017_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00007-of-00017_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00008-of-00017_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00009-of-00017_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00010-of-00017_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00011-of-00017_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00012-of-00017_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00013-of-00017_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00014-of-00017_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00015-of-00017_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00016-of-00017_research.md` |
| 17 | 4194304-4211736 | `Docs/researches/chunks/sources/gaming/proton/fonts/ume/ume-pgo4.ttf/chunk-bdcff52b5559-00017-of-00017_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bdcff52b5559-00001-of-00017`

### Chunk Notes: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `0-262144`)

**Purpose**
- Binary TrueType/OpenType font asset (`Ume P Gothic`, style `Regular`) likely used as a Japanese/CJK UI/text fallback in the Proton font bundle (based on path and embedded names).

**Important symbols / configuration observed**
- SFNT table directory includes: `GSUB`, `OS/2`, `cmap`, `cvt `, `fpgm`, `gasp`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `mort`, `name`, `post`, `prep`, `vhea`, `vmtx`.
- Layout features/tags visible: `kana`, `vert` (vertical substitution behavior), and `JAN ` in script/lang records.
- Embedded naming/license strings:
  - Family: `Ume P Gothic`
  - Style: `Regular`
  - PostScript-like name: `Ume-P-Gothic`
  - Author: `HORAI Wataru`
  - License text says free use/copy/distribute (commercial/noncommercial), “AS IS” warranty disclaimer.
- Large index/offset and instruction-heavy sections are present (hinting bytecode + glyph/metrics arrays), consistent with a large CJK-capable font.

**Dependencies**
- Runtime dependency on platform font engines/shapers (e.g., FreeType/HarfBuzz or OS equivalents) to parse TTF tables and apply GSUB features.
- Build-time/tooling dependency (if modified) on font tooling (`fonttools/ttx`, `otfinfo`, `fc-scan`) due to binary table/checksum complexity.

**Integration role**
- Likely a shipped font resource consumed directly by Proton/game runtime for glyph fallback and shaping.
- `vert`/`kana` feature presence suggests it is not just static Latin fallback; shaping behavior matters for Japanese text rendering modes.

**Risks**
- Binary asset is hard to diff/review manually; accidental corruption is easy without proper font tooling.
- Font parsing is historically security-sensitive in render stacks; malformed edits can trigger crashes or parser issues.
- Vertical/kana substitutions can alter in-game text layout unexpectedly if fallback order changes.
- License text is permissive in-file, but should still be mapped to repo policy/SPDX metadata explicitly.
- This is only chunk `1/17`; full cmap coverage, table integrity, and checksums cannot be confirmed from this slice alone.

**Study notes**
- Next verification steps: dump full table list/checksums (`ttx -l`), inspect naming/license fields (`otfinfo -i`), and validate shaping coverage for Japanese UI strings with and without vertical layout.
- Record file hash/version externally; embedded text includes “Look update time of this file.” but no reliable semantic version marker was evident in this chunk.

### Chunk 2: `chunk-bdcff52b5559-00002-of-00017`

## Chunk Notes: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `262144-524288`)

- **Purpose**
  - This chunk is from the middle of a TrueType font binary used by Proton (`ume-pgo4.ttf`), likely part of glyph/outlines and layout/program data rather than metadata headers.

- **Important symbols / configuration observed**
  - No reliable high-level symbols, names, or readable config keys are extractable from this chunk alone.
  - The repeated structured byte-like patterns suggest internal font tables/instructions, but not human-meaningful identifiers in this view.

- **Dependencies**
  - Runtime consumers are likely font/rendering stacks (FreeType/fontconfig/Pango/Harfbuzz via Wine/Proton paths), not code-level imports in this file.
  - This asset depends on correct OpenType/TrueType table integrity across the whole file, not just this segment.

- **Integration role**
  - Acts as a packaged font asset in Proton’s font set, likely for CJK text rendering/fallback in Windows game UI under Wine/Proton.
  - Integration is data-driven: apps load it through system/proton font discovery, not direct API calls from this file.

- **Risks**
  - Editing bytes manually is high risk (checksum/table corruption, invalid glyph programs, crashes in strict parsers).
  - Potential rendering regressions: missing glyphs, spacing/kerning defects, hinting artifacts.
  - Licensing/distribution constraints should be verified before replacement/modification.

- **Study notes**
  - Analyze full-file table map with `ttx -l` or `otfinfo -i` before deeper work.
  - Validate integrity with font tools after any change (`ftdump`, `ots-sanitize`).
  - If research goal is behavior, inspect cmap/GSUB/GPOS/glyf/head/maxp tables from full file or earlier chunks, since this chunk alone lacks reliable semantic markers.

### Chunk 3: `chunk-bdcff52b5559-00003-of-00017`

## `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (chunk `524288-786432`)
### Purpose
This chunk is raw TrueType binary data from the middle of the font file. It appears to be table payload (likely glyph/program/metrics data), not human-readable metadata.

### Important symbols/configuration
No stable textual symbols or config keys are visible in this slice.  
Observed structure is repeated binary record-like patterns and control-byte blocks, consistent with compiled font tables rather than source text.

### Dependencies
This data is consumed by the font stack (e.g., FreeType and shaping/rendering layers used by Proton/Wine paths).  
The chunk has no standalone meaning; correctness depends on global TTF table directory, offsets, and checksums elsewhere in the file.

### Integration role
In Proton font packaging, this chunk likely contributes runtime glyph rendering/fallback behavior (shape/outline/hint/metrics data), not app logic.

### Risks
- Any byte corruption can invalidate table offsets/checksums and break font loading.
- Malformed TTF content can trigger parser vulnerabilities in downstream font engines.
- Binary-only diffs here are hard to review manually; semantic change detection requires font tooling.

### Study notes
- Inspect full table map with `ttx -l ume-pgo4.ttf`.
- Dump likely heavy tables (`glyf`, `loca`, `cmap`, `hmtx`, `fpgm`, `prep`) to XML for meaningful diffing.
- Run sanitizers/validators (`ots-sanitize`, FreeType validators) after modifications.
- Track provenance/hash against known upstream font release before shipping.

### Chunk 4: `chunk-bdcff52b5559-00004-of-00017`

### Chunk Analysis — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `786432-1048576`)

- **Purpose**
  - This is a binary TrueType font asset (`.ttf`) used in the Proton gaming font bundle (`ume` family), likely for CJK glyph coverage in Wine/Proton-rendered UI/text.

- **What this chunk appears to contain**
  - The chunk is non-text binary with dense, repetitive structured byte patterns and almost no readable strings.
  - Given its location (late-file region) and pattern style, it is most likely part of glyph/outline-related tables (commonly `glyf`/instruction-heavy regions), not config or source code.

- **Important symbols/configuration in this chunk**
  - No stable human-readable symbols, constants, or repo-level configuration keys are present here.
  - Any “tokens” visible in the dump are binary decode artifacts, not reliable semantic identifiers.

- **Dependencies**
  - Consumed indirectly by font/rendering stacks: FreeType/fontconfig/HarfBuzz, and Proton/Wine text systems.
  - Rendering behavior depends on upstream parser correctness and table integrity across platforms.

- **Integration role**
  - Acts as a runtime resource file, not executable logic.
  - Likely selected as a fallback/coverage font for East Asian text in game launchers, overlays, and in-game UI under Proton.

- **Risks**
  - **Binary integrity risk:** a single-byte change can corrupt outlines or break parser compatibility.
  - **Security surface:** malformed fonts are a known parser attack vector; third-party font binaries should be validated.
  - **Reviewability gap:** this chunk is not meaningfully reviewable by raw diff; requires font-aware tooling.
  - **Licensing/compliance risk:** must track original source and license metadata for redistribution.

- **Study notes / next verification steps**
  - Use font-aware inspection instead of raw chunk reading:
    - `ttx -l ume-pgo4.ttf` (table inventory)
    - `ots-sanitize ume-pgo4.ttf` (sanity/security validation)
    - `fc-scan ume-pgo4.ttf` / `ftdump` (metadata/coverage)
  - Record and pin file hash (e.g., SHA-256) for reproducibility and supply-chain checks.

### Chunk 5: `chunk-bdcff52b5559-00005-of-00017`

### CHUNK Analysis: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `1048576–1310720`)

- **Purpose**: This is a mid-file binary slice of a TrueType font asset used under Proton’s font bundle (`ume` family), likely for in-game/UI text rendering fallback.
- **What this chunk contains**: The dump is mostly non-printable binary with repetitive opcode-like patterns, consistent with internal font table payload (glyph data/hinting/instructions), not human-readable source text.
- **Important symbols/config seen here**: No reliable high-level table tags or metadata keys are readable in this window; this chunk appears to be interior table content rather than table directory/header.
- **Dependencies**: Runtime consumption depends on font rendering stack components (typically FreeType/fontconfig and Proton/Wine text APIs), not code-level symbol linkage in this file itself.
- **Integration role**: Packaged as a static asset in Proton’s font set; selected by font fallback/matching logic when required glyph coverage is needed.
- **Risks**:
  - Any byte-level edit can corrupt checksums/table offsets and break font loading.
  - Binary assets are hard to review in text diffs; regressions may only appear at render time.
  - License/compliance risk if this file is redistributed/modified without tracking provenance.
- **Study notes**:
  - Use binary-safe font tooling (`ttx -l`, `ttx`, `otfinfo`, `ftdump`) to identify exact tables and validate structure.
  - Verify integrity with checksums/hash and load tests in a Proton/Wine environment.
  - Treat this as immutable unless you regenerate from trusted font tooling/source files.

### Chunk 6: `chunk-bdcff52b5559-00006-of-00017`

## Chunk `chunk-bdcff52b5559-00006-of-00017`  
File: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf`  
Bytes: `1310720-1572864`

- **Purpose**
  - This chunk is raw binary data from a `.ttf` font asset, not human-readable source code.
  - Given path/extension, it is part of the Ume font bundle used in the Proton gaming font set.

- **Important symbols/configuration**
  - No reliable code-level symbols, constants, or configs are extractable from this partial binary view.
  - The repeated binary patterns are consistent with internal TrueType table payloads (glyph/hint/lookup-style structured data), but table-level attribution is not possible from this chunk alone.

- **Dependencies**
  - Runtime consumers are likely font rendering components (e.g., FreeType/fontconfig/Wine/Proton text stack), not project code modules.
  - No direct callable APIs/functions in this chunk.

- **Integration role**
  - Acts as a static rendering asset in the Proton font pipeline.
  - Likely provides script coverage/fallback shaping for game/UI text.

- **Risks**
  - High corruption risk if edited as text or partially rewritten.
  - Binary size contributes to repo bloat and slower clone/diff operations.
  - License/compliance risk should be tracked separately for redistributed font files.

- **Study notes**
  - Treat as opaque binary in reviews; prefer hash/checksum-based integrity checks.
  - For deeper analysis, inspect the full font with `fonttools/ttx`, `otfinfo`, or `ftdump` to map tables and coverage.
  - If this chunk is flagged in diffs, validate with binary compare (`cmp`, `sha256sum`) rather than line-based review.

### Chunk 7: `chunk-bdcff52b5559-00007-of-00017`

## CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `1572864-1835008`)

### Purpose
This chunk is part of the TrueType `glyf` table payload (raw glyph outline/instruction data), not config/metadata text. It contributes rendered vector outlines and hint programs for a contiguous set of CJK glyphs.

### Important Symbols / Configuration
- File-level facts:
  - TrueType font, 18 tables, `numGlyphs=15563`, `unitsPerEm=4096`, `indexToLocFormat=1`.
  - Includes both `GSUB` and Apple `mort` shaping tables.
- Chunk mapping:
  - `glyf` table starts at file offset `238616`.
  - This chunk maps to `glyf` relative bytes `1334248..1596392`.
  - Overlaps glyph IDs `6625..7587` (963 glyphs).
- Glyph characteristics in this span:
  - All are **simple glyphs** (no composites in this slice).
  - Contours: min `1`, max `16`, avg `5.51`.
  - Per-glyph instruction bytes: min `3`, max `18`, avg `3.02`.
- Sample codepoint linkage from this range:
  - `gid 6625 -> uni675C (U+675C)`, up through examples around `U+6D9C`.
  - Indicates this region is dominated by CJK Unified Ideographs in this ordering band.

### Dependencies
- Structural dependency on:
  - `loca` (offset index into `glyf`)
  - `head.indexToLocFormat=1` (long offsets)
  - `maxp` limits (stack/instruction bounds)
- Runtime rendering dependency on rasterizers/layout engines (e.g., FreeType in Proton/Wine paths).
- Logical dependence with `cmap` for codepoint→glyph mapping; substitutions may pass through `GSUB`/`mort` before final glyph selection.

### Integration Role
- This chunk is core render data used after shaping/mapping, supplying:
  - contour endpoints/flags
  - coordinate deltas
  - short TrueType glyph programs
- In Proton context, this file likely serves fallback/coverage for Japanese/CJK UI/game text where Western fonts lack glyphs.

### Risks
- Any byte-level corruption here can produce:
  - missing tofu/invalid glyphs for a specific ideograph band
  - malformed outlines or rasterizer failures
- Because these are simple (non-composite) glyphs, corruption impact is localized but broad across ~963 directly encoded glyphs.
- The dense instruction+outline stream makes binary diffs hard to review semantically; table-aware validation is required.

### Study Notes
- For future chunk analysis, always first map file offset → table → glyph ID span via `glyf`+`loca`.
- If quality/debugging is needed:
  - dump glyphs in this ID range with `ttx -g` and inspect selected glyph XML
  - run OTS/fontTools validation after edits/repacking
  - test rendering with representative codepoints (`U+675C`, `U+699B`, `U+6C57`, `U+6D9C`) to confirm this band.

### Chunk 8: `chunk-bdcff52b5559-00008-of-00017`

## CHUNK Analysis: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `1835008-2097152`)

- **Purpose:** This slice is binary TrueType payload from a Japanese/CJK font asset; it is data for glyph rendering, not executable app logic.
- **Important symbols/configuration:** No source-level symbols appear in this chunk. The repeated short-field patterns and dense instruction-like byte runs are consistent with TrueType glyph/hint data (likely `glyf` + instruction streams), but table boundaries are not visible in this partial view.
- **Dependencies:** Consumed by font engines (FreeType/Fontconfig stack; in Proton/Wine pipelines this is typically text rasterization fallback). It also depends on a valid TTF table directory and checksums elsewhere in the file.
- **Integration role:** Acts as a static runtime asset enabling CJK glyph coverage and hinted rasterization quality for game/UI text where this font is selected or used as fallback.
- **Risks:**  
  - Chunk-level corruption can break glyph decoding, cause missing/garbled characters, or trigger sanitizer rejection.  
  - Manual byte edits are high risk because offsets/checksums and hint programs must stay consistent.  
  - Partial-chunk review cannot confirm licensing metadata, cmap coverage, or table integrity.
- **Study notes:**  
  - Use `ttx -l ume-pgo4.ttf` to map exact tables and offsets around this byte range.  
  - Run `ots-sanitize` and a FreeType load test to catch structural issues early.  
  - If modification is needed, use `fonttools`/glyph editors and recompile, then diff table checksums and render sample strings (ASCII + Hiragana + Katakana + Kanji).

### Chunk 9: `chunk-bdcff52b5559-00009-of-00017`

### CHUNK Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `2097152-2359296`)

- **Purpose (inferred from path/file type):** This is a mid-file slice of a TrueType font asset (`.ttf`) used under Proton’s bundled fonts (`ume-pgo4`, a Ume P Gothic variant) for glyph rendering/fallback.
- **What this chunk contains:** Binary, highly structured/repetitive data with no readable source symbols; patterns suggest dense table payload (likely glyph/hinting-related regions), not human-authored text/config.
- **Important symbols/configuration visible here:** None in a code sense. No table tags (`cmap`, `name`, etc.) are visible in this slice, so exact subtable attribution cannot be confirmed from chunk alone.
- **Dependencies:** Parsed by font stack components (e.g., FreeType/fontconfig/Pango/Wine/Proton text rendering path). This file is data-only and depends on strict TTF table integrity.
- **Integration role:** Provides multilingual/CJK glyph coverage for Proton runtime environments; helps avoid missing-glyph boxes and layout fallback failures in games/apps expecting system fonts.
- **Risks:**
  - Direct byte edits are high-risk: offsets/checksums across SFNT tables can desynchronize and corrupt rendering.
  - Corruption in this region could impact many glyphs at once (not isolated behavior).
  - Asset replacement with non-metric-compatible fonts can cause UI clipping/spacing regressions.
  - Large font assets can add load/cache overhead in constrained prefixes.
- **Study notes / next validation steps:**
  - Map this byte range to exact SFNT table offsets (`ttx -l` or equivalent) before any modification.
  - If changes are required, regenerate via font toolchain instead of hex editing.
  - Run font sanity checks (`ots-sanitize`/FreeType validation) and render smoke tests for CJK-heavy UI paths.

### Chunk 10: `chunk-bdcff52b5559-00010-of-00017`

## CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `2359296-2621440`)

- **Purpose (from observable context)**: This is a mid/late binary slice of a `.ttf` font asset. Given the path (`proton/fonts/ume`), it is likely part of Proton’s bundled font coverage/fallback set.
- **What is visible in this chunk**: Raw non-text binary only; no readable metadata strings or table names appear in this slice. The repetitive binary patterns are consistent with packed font internals (likely glyph/outlines and/or hinting/program data), not config or source code.
- **Important symbols/configuration**: None directly recoverable from this chunk alone. No explicit constants, table tags (`cmap`, `glyf`, `name`, etc.), version strings, or feature flags are visible in this byte window.
- **Dependencies**: This file depends on the runtime font stack (e.g., FreeType/OS text renderer/fontconfig) to parse and use it. The chunk itself has no standalone executable meaning outside the full TTF structure.
- **Integration role**: As an asset chunk, it contributes to rendered text quality/coverage in Proton environments. Integration is by file presence/path and font loading rules, not by compile-time symbol linkage.
- **Risks / maintenance concerns**:
  - Binary corruption in this region can break glyph rendering or fallback behavior in non-obvious ways.
  - Because this is opaque binary, diffs are hard to review semantically.
  - Asset provenance/licensing and checksum integrity are key control points.
- **Study notes / next steps**:
  - To make this actionable, inspect full-file TTF tables with tooling (`ttx`, `otfinfo`, `fc-scan`, `ftdump`) and map this byte range to a specific table.
  - Record file hash and table-level stats for reproducibility.
  - If doing repo-wide analysis, pair this with where Proton selects/loads this font in config/scripts.

### Chunk 11: `chunk-bdcff52b5559-00011-of-00017`

## Chunk Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `2621440-2883584`)

- **Purpose (inferred):** This is a mid/late-file binary slice of a TrueType font used by Proton’s bundled font set. By path/name, it is likely part of UME-family CJK fallback coverage.
- **What is visible here:** Mostly dense binary data with repeated short-value patterns and instruction-like sequences; no human-readable config block or metadata headers appear in this slice.
- **Important symbols/config in this chunk:**  
  - No stable text symbols, keys, or table names are clearly identifiable in this partial view.  
  - Repetition suggests this area is likely glyph/program data rather than top-level naming/version tables.
- **Dependencies:** Consumed by font engines (typically FreeType in Linux/Proton/Wine stacks). Behavior depends on renderer hinting/interpreter support, not source code symbols.
- **Integration role:** Font asset layer only; selected by font fallback logic at runtime for missing glyph coverage in games/launchers/UI text.
- **Risks:**  
  - Binary corruption in this region can cause missing/garbled glyphs or font load failures.  
  - Large embedded font assets increase package size and load overhead.  
  - Malformed font data can trigger renderer edge-case bugs/security issues in parsers.
- **Study notes / next steps:**  
  - Use `ttx`/`fonttools`/`ftdump` with table offsets to map this byte range to exact tables (`glyf`, `loca`, `prep`, etc.).  
  - Validate with checksum/table integrity tools before and after any asset update.  
  - If fallback behavior is being researched, pair this with runtime font substitution logs from Proton/Wine.

### Chunk 12: `chunk-bdcff52b5559-00012-of-00017`

### CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `2883584-3145728`)

- **Purpose (from path + content):** This is a binary TrueType font asset (`.ttf`) under Proton font resources, likely used for in-game/UI text rendering and fallback coverage (inference from `gaming/proton/fonts/ume`).
- **What this chunk appears to contain:** Middle-of-file binary data with highly repetitive, structured byte patterns and many short repeated blocks; this is consistent with glyph-related table payloads and/or hinting/program data rather than metadata/name strings.
- **Important symbols/configuration visible:** No source-level symbols, constants, or text config keys are directly readable in this slice. No obvious table headers are visible in this range, so exact table identity cannot be confirmed from chunk alone.
- **Dependencies:** Consumed by font rasterizers (e.g., FreeType-class stack) via TrueType table offsets/checksums. Upstream integration likely goes through Proton/Wine font loading and system font fallback logic.
- **Integration role:** Font binary is a deploy-time data dependency; runtime code expects strict TTF structure. This range likely contributes directly to many glyph render paths.
- **Risks:**  
  - Binary corruption here can silently break subsets of glyphs or hinting behavior.  
  - Single-byte edits can invalidate offsets/checksums and make the whole font unusable.  
  - Binary diffs are low-signal for review; regressions are hard to detect without render tests.
- **Study notes:**  
  - Use `ttx -l ume-pgo4.ttf` to list tables, then map this byte window to table boundaries.  
  - Dump candidate tables (`glyf`, `loca`, `cmap`, `prep`, `fpgm`) for readable inspection.  
  - Validate with `ftvalid`/`ots-sanitize` and compare glyph raster output before/after any change.

### Chunk 13: `chunk-bdcff52b5559-00013-of-00017`

### CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `3145728-3407872`)

- **Purpose**
  - This chunk is part of a binary TrueType font (`.ttf`) used in Proton’s bundled font set, likely for broad glyph coverage (including CJK text) in games/UI.

- **Important symbols/configuration observed**
  - No human-readable source symbols are present in this slice; data is binary with repeated structured byte patterns.
  - Repetition suggests dense glyph/program data blocks (likely outline/hint-related table content rather than metadata headers).
  - The visible pseudo-text fragments are decoding artifacts, not stable identifiers.

- **Dependencies**
  - Consumed by font engines (typically FreeType/HarfBuzz stack in Linux/Wine/Proton runtime paths).
  - Indirectly depends on shaping/rasterization behavior in the host graphics/text pipeline.

- **Integration role**
  - Acts as a runtime asset, not executable app logic.
  - Provides rendering fallback/coverage so Proton titles can display multilingual text consistently.

- **Risks**
  - Binary corruption in this region can cause missing glyphs, rendering artifacts, or font-load failures.
  - Malformed-font parsing remains a security surface in rasterizers.
  - Large embedded font assets can affect startup/load I/O and memory pressure.

- **Study notes / next steps**
  - Map this byte range to exact TTF tables (`ttx -l` or equivalent) to confirm whether it is in `glyf`/`loca`/hint tables.
  - Run a sanitizer (`ots-sanitize`) and checksum validation to detect structural issues.
  - If optimizing, evaluate subsetting/compression only after confirming required glyph coverage for Proton targets.

### Chunk 14: `chunk-bdcff52b5559-00014-of-00017`

### CHUNK: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `3407872-3670016`)

- **Purpose (inferred from path):** This is a TrueType font asset (`.ttf`) under Proton’s bundled fonts, likely for East Asian/CJK text coverage in games.
- **What this chunk contains:** Raw binary font data from a late file offset; no human-readable metadata, names, or config strings are visible in this slice.
- **Important symbols/configuration in this chunk:**  
  - No explicit symbolic identifiers are readable here (no table labels or names in plain text).  
  - Repetitive byte patterns suggest encoded glyph/program/table payloads, but exact table attribution cannot be confirmed from this chunk alone.
- **Dependencies:** Consumed by font/rendering stacks (e.g., FreeType/fontconfig/HarfBuzz in Linux/Proton runtime), not directly executable source code.
- **Integration role:** Acts as a static resource that Proton can use for font fallback/substitution so Windows games display missing glyphs correctly on Linux.
- **Risks:**  
  - **Integrity risk:** Corruption in this region could break glyph rendering or cause fallback failures.  
  - **Security risk:** Malformed font data can trigger parser vulnerabilities in font engines.  
  - **Maintenance risk:** License/version/provenance cannot be validated from this binary slice.
- **Study notes / next checks:** Use table-level inspection (`ttx -l`, `otfinfo`, `fc-scan`) and checksum/hash verification to map this offset to specific font tables and verify health/licensing metadata.

### Chunk 15: `chunk-bdcff52b5559-00015-of-00017`

## CHUNK `chunk-bdcff52b5559-00015-of-00017` (`ume-pgo4.ttf`, bytes `3670016-3932160`)

- **Purpose (inferred):** This is a late-file binary slice of a TrueType font used under Proton (`sources/gaming/proton/fonts/ume/ume-pgo4.ttf`), likely part of dense glyph/hinting/table payload rather than metadata.
- **Important symbols/config in this chunk:** No stable human-readable symbols are present. The repeated control-like byte patterns and short recurring sequences suggest encoded font internals (likely compiled glyph/table data), not declarative config.
- **Dependencies:** Interpreted by font rasterizers/parsers (e.g., FreeType / platform font stacks) that Proton/Wine rely on for text rendering.
- **Integration role:** Acts as a runtime font asset for game/UI text fallback/rendering (especially CJK coverage, inferred from UME naming), not executable app code.
- **Risks:**  
  - Byte corruption here can cause missing/garbled glyphs or parser rejection.  
  - Malformed font data can trigger parser edge cases/security issues in downstream font engines.  
  - Binary diffs are hard to review; accidental edits are high-risk.
- **Study notes:**  
  - Map this byte range to exact TTF tables first (`ttx -l`, `ftdump`, `otfinfo`) before deeper analysis.  
  - Verify table checksums and offsets against the font directory.  
  - If investigating rendering bugs, correlate this range with glyph IDs via `loca/glyf` mapping rather than raw byte inspection.

### Chunk 16: `chunk-bdcff52b5559-00016-of-00017`

### Chunk Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `3932160-4194304`)

**Purpose**
- This is a late-file chunk of a large TrueType font (`.ttf`) used in Proton’s font bundle, likely for broad CJK glyph coverage (UME family).

**What this chunk appears to contain**
- Raw binary data with dense repeating byte patterns and no readable metadata/text.
- Based on offset (near file end) and entropy/pattern style, this is likely glyph-related payload (`glyf` and/or hint/program data), not naming/config tables.  
  - Inference only: exact table boundaries are not visible from this chunk alone.

**Important symbols/config in this chunk**
- No stable symbolic identifiers are present in this slice (no table tags like `name`, `OS/2`, `cmap` visible here).
- The repeated control-like byte structure is consistent with low-level font internals rather than human-authored config.

**Dependencies**
- Runtime consumers are font engines and stack components (e.g., FreeType/fontconfig/Wine/Proton text rendering path), not source-code link dependencies.

**Integration role**
- Provides rendered glyph outlines/behavior for game/UI text fallback in Proton environments, especially where CJK coverage is needed.

**Risks**
- Any byte-level corruption in this region can cause missing/broken glyphs, rendering artifacts, or font load failure.
- Binary diffs are hard to review; integrity and checksum validation are important.
- Licensing/compliance risk if redistributed without preserving required font license terms.

**Study notes**
- Map offset-to-table before deeper analysis (`ttx -l ume-pgo4.ttf` or `otfinfo -t`).
- Validate file integrity (`ftvalid`, FreeType load test, or checksum comparison).
- For behavior-level study, inspect `cmap`, `GSUB/GPOS`, and glyph coverage from full file context; this chunk alone is insufficient for semantic mapping.

### Chunk 17: `chunk-bdcff52b5559-00017-of-00017`

## CHUNK Notes: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `4194304-4211736`)

- **Purpose (inferred from path):** Binary TrueType font asset (`.ttf`) likely bundled for Proton/Wine font fallback and text rendering compatibility in games.
- **What this chunk contains:** Non-text binary data from the file tail. The repeated structured byte patterns are consistent with compiled font internals (glyph/program/index data), not source code or readable config.
- **Important symbols/configuration visible here:** None directly readable from raw bytes. No reliable extraction of font-family name, cmap coverage, OpenType features, or hinting settings from this chunk alone.
- **Dependencies:** Consumed by font rasterizers/shapers in the runtime stack (e.g., FreeType/Fontconfig/HarfBuzz via Proton/Wine/Linux graphics stack), but exact call sites are outside this chunk.
- **Integration role:** Static resource file; integration is by packaging/lookup path, not by code symbols in this data segment.
- **Risks:**  
  - Binary corruption risk (single-byte damage can break glyphs/tables).  
  - Large asset size affects distribution footprint.  
  - Licensing/compliance risk if provenance and license metadata are not tracked.  
  - Hard to diff/review manually; requires font-aware tooling.
- **Study notes:**  
  - Use font tools to inspect authoritative metadata and tables: `ttx -l`, `otfinfo -i`, `fc-scan`, `ftdump`.  
  - Validate integrity with checksums and render smoke tests (multilingual glyph coverage, fallback behavior in Proton titles).
