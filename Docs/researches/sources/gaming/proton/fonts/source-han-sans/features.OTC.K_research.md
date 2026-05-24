# Research: sources/gaming/proton/fonts/source-han-sans/features.OTC.K

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/fonts/source-han-sans/features.OTC.K`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.K/chunk-2f572729a006-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.K/chunk-2f572729a006-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.K/chunk-2f572729a006-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.K/chunk-2f572729a006-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.K/chunk-2f572729a006-00005-of-00006_research.md` |
| 6 | 1310720-1395909 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.K/chunk-2f572729a006-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2f572729a006-00001-of-00006`

## `sources/gaming/proton/fonts/source-han-sans/features.OTC.K` (chunk 1/6)

### Purpose
This is an AFDKO/OpenType feature source for a Source Han Sans OTC build variant (`.K`), defining global font tables plus large GSUB/GPOS behavior for multilingual text, especially Hangul/Old Hangul shaping and CJK locale-specific substitutions.

### Important symbols and configuration
- `languagesystem` declarations cover `DFLT`, `latn`, `grek`, `cyrl`, `kana`, `hang`, `hani` with language tags `dflt`, `JAN`, `KOR`, `ZHS`, `ZHT`, `ZHH`.
- Core table blocks: `head`, `hhea`, `name`, `vhea`, `vmtx`, `BASE`, `GDEF`, `OS/2`.
- Vertical metrics are heavily customized via `table vmtx` (`VertOriginY`/`VertAdvanceY` per glyph ID), indicating explicit vertical layout tuning.
- Feature orchestration:
  - `aalt` aggregates `fwid`, `hwid`, `pwid`, `ruby`, `vert`.
  - `ccmp` includes `std_ccmp`, `jamo_ccmp`, `oldhangul_ccmp_three`, `oldhangul_ccmp_two`.
  - Hangul shaping features: `ljmo`, `vjmo`, `tjmo` with multiple positional lookup stages.
  - `mark` + `Jip_Comb` define mark classes/anchors for tone/combining behavior.
  - `calt`, `hist`, `liga`, `dlig`, width-switch features (`fwid`/`hwid`/`pwid`), and `ruby`.
- Locale conversion lookups shown here: `kr2jp` and start of very large `kr2cn` (`useExtension` indicates overflow-safe GSUB extension usage).

### Dependencies
- Requires an OpenType feature compiler (AFDKO-style syntax).
- Depends on stable glyph ID inventory; substitutions are almost entirely numeric glyph IDs.
- Depends on layout engines honoring OpenType script/language feature routing and lookup order.

### Integration role
- Acts as a central shaping/config file in the font build, feeding GSUB/GPOS and metric tables for the produced OTC font.
- Bridges multilingual behavior: generic Latin/Greek/Cyrillic handling, CJK width variants, and advanced Hangul/Old Hangul composition and contextual forms.

### Risks
- Very high maintenance risk from raw numeric glyph IDs (fragile if glyph ordering changes).
- Lookup order is critical; accidental reordering can silently break shaping.
- Locale conversion maps (`kr2jp`/`kr2cn`) are long and error-prone to review manually.
- Chunk ends mid-`kr2cn`; this partial view cannot confirm closure/feature wiring for that lookup.

### Study notes
- In later chunks, verify where `kr2jp`/`kr2cn` are invoked (likely locale features such as `locl`).
- Confirm completion and scoping of `kr2cn` and whether parallel `kr2tw`/`kr2hk` style mappings exist.
- Audit whether any symbolic glyph classes exist elsewhere to reduce direct-ID coupling.

### Chunk 2: `chunk-2f572729a006-00002-of-00006`

### CHUNK Notes — [features.OTC.K](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/features.OTC.K) (chunk-2f572729a006-00002-of-00006)

- **Purpose**
  - This chunk is a large OpenType GSUB substitution table segment in AFDKO feature syntax (`substitute \X by \Y;`).
  - It appears to encode locale/script-specific Han glyph variant remaps, including the tail of `lookup kr2cn;` and the start of `lookup kr2tw useExtension { ... }`.

- **Important symbols/configuration**
  - `lookup kr2cn;` ends in this chunk, indicating Korea-to-China variant mapping rules.
  - `lookup kr2tw useExtension { ... }` begins here; `useExtension` signals an Extension Lookup (needed when rule volume exceeds normal GSUB lookup size limits).
  - Rules are mostly one-to-one glyph ID remaps with escaped numeric glyph names (e.g., `\27059 -> \27058`, `\28157 -> \61976`).
  - Mapping includes many IDs in higher/private ranges (e.g., `62xxx`, `63xxx`), suggesting private/CID-style glyph inventory usage.

- **Dependencies**
  - Depends on stable glyph ordering/naming in the font source; these rules are ID-driven, so glyph order drift can silently corrupt behavior.
  - Depends on OpenType feature compilation tooling (AFDKO-style feature parser/build pipeline) and downstream GSUB-capable shaping engines.

- **Integration role**
  - Provides locale-specific glyph form selection data likely consumed by higher-level feature wiring (not visible in this chunk), such as localized form application through language/system tags.
  - Acts as core data tables rather than algorithmic logic; integration correctness is mostly about correct lookup invocation and glyph index consistency.

- **Risks / quality concerns**
  - **High maintenance risk:** extremely large manual mapping surface, easy to introduce one-off errors.
  - **Index fragility:** numeric glyph references are brittle if glyph set/order changes.
  - **Collision/alias risk:** some targets repeat or “reverse” expected monotonic mapping (e.g., decrement mappings), which may be intentional but hard to audit.
  - **Chunk boundary truncation:** this excerpt ends mid-rule (`substitute \20573 by \2057`), so local syntactic validity cannot be confirmed from this chunk alone.

- **Study notes**
  - Treat this file as a generated or curated mapping database; diff-review should focus on semantic mapping deltas, not formatting.
  - For validation, prioritize:
    - compile-time feature parser checks,
    - lookup size/overflow checks (especially Extension Lookup paths),
    - locale rendering regression tests across CN/TW/KR text samples.

### Chunk 3: `chunk-2f572729a006-00003-of-00006`

### CHUNK: `sources/gaming/proton/fonts/source-han-sans/features.OTC.K` (bytes 524288–786432)

**Purpose**
- This chunk is a large OpenType GSUB substitution table segment for CJK locale normalization/variant mapping.
- It finishes one lookup block (`} kr2tw;`) and starts another (`lookup kr2hk useExtension { ... }`), indicating regional conversion sets (Korean-source forms to Traditional Chinese/Taiwan and Hong Kong-target forms).

**Important symbols/config**
- Repeated rules: `substitute \N by \M;` where `\N/\M` are numeric glyph IDs (CID-style), not readable Unicode characters directly.
- `lookup kr2hk useExtension {` is important: `useExtension` signals GSUB Extension Lookup usage (typically required for very large lookup payloads).
- Presence of many high IDs (`58xxx`, `62xxx`, `63xxx`, `65509` etc.) suggests mappings involving PUA/supplemental glyph inventory, not just BMP codepoints.
- There are many-to-one and occasional non-monotonic mappings (e.g., multiple sources mapping to one target), implying canonicalization to preferred regional forms.

**Dependencies**
- Depends on a stable CID/glyph-order definition for Source Han Sans OTC build artifacts.
- Depends on OpenType layout engines honoring GSUB lookup application for relevant script/language system bindings.
- Depends on upstream feature wiring elsewhere in the file (feature tag/language registration not visible in this chunk).

**Integration role**
- Acts as low-level locale conversion data used by higher-level feature declarations (likely locale-sensitive substitutions).
- Supports cross-region glyph form correctness in rendered text without changing codepoints.

**Risks**
- High fragility: any glyph reindexing can silently invalidate thousands of mappings.
- Large rule volume increases risk of duplicates, unintended overrides, or contradictory mappings across lookup blocks.
- Non-bijective mappings can lose reversibility (acceptable for display, risky for round-trip expectations).
- Hard to review manually due to numeric-only IDs and no inline semantic comments.

**Study notes**
- Next pass should locate where `kr2tw`/`kr2hk` are referenced (feature tag + `script`/`language` context).
- Verify whether lookup order introduces precedence issues between regional mappings.
- Check build-time validation tooling (AFDKO/OTF compile logs) for duplicate-substitution warnings and overflow handling.

### Chunk 4: `chunk-2f572729a006-00004-of-00006`

## `sources/gaming/proton/fonts/source-han-sans/features.OTC.K` (chunk `2f572729a006-00004-of-00006`)

- **Purpose (from this chunk):** A large OpenType Feature File substitution table fragment using rules of the form `substitute \N by \M;`. This is almost certainly part of a GSUB lookup for Source Han Sans OTC (Korean-targeted config, implied by `.OTC.K`).
- **Important symbols/configuration:**
  - Escaped numeric glyph identifiers (`\2916`, `\65485`, etc.) are used instead of human-readable glyph names.
  - Mostly 1:1 substitutions; many are near-neighbor IDs, but there are also non-local jumps and occasional reverse-direction mappings (e.g., `\10244 -> \10243`).
  - Some targets are in much higher ranges (`\6548x`, `\6550x`, `\62xxx`), suggesting alternate glyph pools/private ranges/CID-space-specific entries.
- **Dependencies:**
  - Depends on exact glyph ordering/CID mapping in the Source Han Sans OTC build.
  - Depends on surrounding feature/lookup declarations not visible in this chunk (feature tag, script/langsys context, lookup boundaries).
  - Requires OpenType feature compilation tooling that understands this syntax.
- **Integration role:**
  - Feeds into compiled GSUB tables used by Proton’s bundled Source Han Sans fonts.
  - Likely enforces locale/script-specific glyph form selection for Korean text shaping in games/UI.
- **Risks/quality concerns:**
  - Very high maintenance risk: manual mapping at this scale is error-prone.
  - Potential for silent regressions if glyph order changes upstream.
  - Possible collisions/non-bijective mapping patterns (multiple sources to one target) may be intentional but should be validated.
  - Chunk begins mid-token (`tute ...`), confirming this is a partial view; semantic intent cannot be fully determined without adjacent chunks.
- **Study notes / next checks:**
  - Inspect adjacent chunks to identify enclosing `lookup`/`feature` block and exact tag (`locl`, etc.).
  - Cross-check these numeric IDs against glyph order/cmap to understand what character classes are being altered.
  - Add automated validation for duplicate-source, duplicate-target, and out-of-range target IDs before font compile.

### Chunk 5: `chunk-2f572729a006-00005-of-00006`

## CHUNK Notes: `sources/gaming/proton/fonts/source-han-sans/features.OTC.K` (chunk `00005/00006`)

### Purpose
This chunk defines core OpenType behavior for CJK locale shaping and vertical typography, then begins an extensive kerning system. It is largely data-driven: massive `substitute` and `position` rules keyed by glyph IDs.

### Important Symbols / Configuration
- `lookup kr2hk` tail: very large KR-to-HK glyph remap table (includes many one-to-one mappings and PUA targets like `\62xxx`, `\6552x`).
- `lookup latin_special`, `jpcntwhk_special`, `kr_special`: locale/script-specific punctuation and symbol remaps, mostly into private glyph slots (`\631xx-\632xx`).
- `feature locl`: locale alternates by script (`latn`, `grek`, `cyrl`, `kana`, `hang`, `hani`) and language (`JAN`, `KOR`, `ZHS`, `ZHT`, `ZHH`), with `exclude_dflt` used heavily.
- `lookup vert_all`, `vert_jp`, `vert_cn`, `vert_krcn`, `vert_jpkrtwhk`, `vert_combining`, `vert_jamo`: vertical substitutions and mark/jamo positioning.
- `feature vert` / `feature vrt2`: full vertical layout path (`vert` includes language/script branching; `vrt2` applies `vert_all`).
- `feature halt`: horizontal-alternate positioning adjustments (mostly -500 X-advance patterns).
- `feature kern` (partial in this chunk): starts with JP-oriented pair kerning, then large class-based kerning (`@MMK_*`) for Cyrillic/Greek/Latin and punctuation.

### Dependencies
- OpenType GSUB/GPOS support in shaping engines (HarfBuzz/DirectWrite/CoreText-like behavior expected).
- Glyph ID stability across build pipeline; rules are numeric-ID based, not name-based.
- Predefined glyph classes/anchors referenced here (`@ToneSpacing`, `@ToneComb`, `@Yi`, `@bdgh`, `@YunMu`, `@MarkComb_Anchor`, many `@MMK_*`) must exist elsewhere in the source.
- Locale tagging from apps (`JAN`, `KOR`, `ZHS`, `ZHT`, `ZHH`) is required to activate intended alternates.

### Integration Role
This chunk is a central shaping layer for Source Han Sans in the Proton packaging path:
- Normalizes locale-specific CJK forms.
- Provides script/language-specific punctuation and symbol substitutions.
- Enables vertical writing support for CJK and associated marks/jamo.
- Applies large multilingual kerning adjustments for Latin/Greek/Cyrillic + punctuation.

### Risks / Maintenance Concerns
- Numeric lookup tables are brittle; any glyph reindexing can silently break mappings.
- Heavy use of PUA IDs increases coupling to this exact font build.
- Many-to-one and reversed mappings in the table can be hard to audit for regressions.
- Repeated script/language branches increase copy-paste drift risk.
- Very large kerning/class data can impact compile/debug complexity.
- Chunk ends mid-`kern`; full behavior cannot be validated from this slice alone.

### Study Notes
- Trace lookup order inside `locl` and `vert`; sequence matters for final glyph selection.
- Verify where `@MMK_*` classes and mark classes are declared (likely earlier chunks).
- For regression checks, focus on:
  - locale-tagged punctuation differences,
  - vertical bopomofo/jamo placement,
  - PUA remap correctness after any font rebuild/subset.

### Chunk 6: `chunk-2f572729a006-00006-of-00006`

## CHUNK Research Notes — `sources/gaming/proton/fonts/source-han-sans/features.OTC.K` (chunk `...00006-of-00006`)

### Purpose
This chunk is the tail of a large OpenType feature definition file. It finalizes broad kerning data and defines spacing/vertical-layout features used at shaping time:
- `kern` (class-based pair kerning, including Latin/Cyrillic/Greek + punctuation interactions)
- `palt` (proportional alternate horizontal metrics/sidebearing adjustments)
- `vhal` (vertical half-width-like placement adjustments)
- `vkrn` (vertical pair kerning)
- `vpal` (vertical proportional alternate placement; includes `# VMTXADJUSTED` note)

### Important Symbols / Configuration
- Massive use of class names like `@MMK_L_*` / `@MMK_R_*` for grouped kerning (left/right kerning classes).
- Many explicit glyph-ID based adjustments (`\1397`, `\65159`, etc.), including large ranges that appear to include fullwidth forms, Arabic presentation forms, punctuation, and PUA glyphs.
- Position statements use OpenType value records:
  - Pair kerning scalar form: `position A B -50;`
  - Full value records: `position \gid <xPlacement yPlacement xAdvance yAdvance>;`
- Repeated `-500` vertical/horizontal advances strongly suggest width/height normalization targets for specific glyph sets.

### Dependencies
- Depends on OpenType Layout feature compilation (AFDKO-style `.fea` syntax).
- Depends on upstream glyph order and class definitions from earlier in this file or included build inputs.
- Runtime dependency is the text shaper (HarfBuzz/DirectWrite/CoreText/etc.) honoring these features in supported scripts/layout modes.

### Integration Role
- Provides final typography tuning for multilingual rendering in this font build (likely Source Han Sans OTC variant used in Proton packaging).
- Bridges horizontal Latin-style kerning and vertical CJK-oriented behavior in one source, making it a critical shaping-quality layer rather than outline data.

### Risks
- High fragility from many hard-coded numeric values and glyph IDs; glyph reorder/remap can silently break intent.
- Script mixing risk: cross-script punctuation kerning may regress readability if class membership changes upstream.
- Vertical feature interactions (`vhal`/`vkrn`/`vpal`) can conflict or double-apply if feature-ordering/engine behavior differs across platforms.
- Maintainability risk: no local semantic comments for most value clusters; difficult to audit rationale per adjustment.

### Study Notes
- Treat this chunk as output-like tuning data: prioritize validation over manual reasoning.
- For deeper analysis, map glyph IDs to names/Unicode via glyph order/cmap from built font and inspect representative pairs visually.
- Verify feature precedence and activation in shaping tests:
  - Horizontal text: `kern` + `palt`
  - Vertical text: `vkrn` + `vpal` (+ `vhal` where applicable)
- Add regression strings focused on punctuation, quotes, fullwidth forms, and mixed-script pairs to catch subtle spacing drift.
