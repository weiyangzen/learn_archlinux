# Research: sources/gaming/proton/fonts/source-han-sans/features.OTC.SC

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.SC/chunk-210e807deed5-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.SC/chunk-210e807deed5-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.SC/chunk-210e807deed5-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.SC/chunk-210e807deed5-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.SC/chunk-210e807deed5-00005-of-00006_research.md` |
| 6 | 1310720-1403492 | `Docs/researches/chunks/sources/gaming/proton/fonts/source-han-sans/features.OTC.SC/chunk-210e807deed5-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-210e807deed5-00001-of-00006`

## `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (chunk 1/6)

### Purpose
This is an OpenType Feature File (`.fea`) for Source Han Sans (SC OTC build). It defines font metadata tables plus large GSUB/GPOS behavior across Latin/Greek/Cyrillic/Hangul/Kana/Han, including regional forms and width variants.

### Important symbols and configuration
- `languagesystem` declarations cover `DFLT`, `latn`, `grek`, `cyrl`, `kana`, `hang`, `hani` with language tags like `JAN`, `KOR`, `ZHS`, `ZHT`, `ZHH`.
- Core tables configured in-file:
  - `head`, `hhea`, `name`, `vhea`, `vmtx`, `BASE`, `GDEF`, `OS/2`.
  - `vmtx` and `BASE` show explicit vertical metrics and baseline alignment strategy.
- Feature orchestration:
  - `aalt` references `fwid`, `hwid`, `pwid`, `vert`.
  - `ccmp` combines `std_ccmp`, `jamo_ccmp`, `oldhangul_ccmp_three`, `oldhangul_ccmp_two`.
  - Hangul composition/context shaping via `ljmo`, `vjmo`, `tjmo` lookups.
  - `mark`/`Jip_Comb` anchor positioning classes for combining marks.
  - `liga`, `dlig`, `calt`, `hist`, `ruby` present.
- Very large substitution maps:
  - Width conversion (`fwid`/`hwid`/`pwid`).
  - Regional variant mapping (`lookup cn2jp useExtension`), clearly massive and still mid-stream in this chunk.

### Dependencies
- Depends on OpenType layout engines supporting GSUB/GPOS script/language systems.
- Strongly depends on stable glyph ID space (many rules are raw numeric glyph IDs).
- Likely produced/consumed by AFDKO-style tooling where `.fea` is compiled into GSUB/GPOS tables.

### Integration role
- Acts as the shaping/locale behavior layer for the Source Han Sans SC OTC font used under Proton/game runtime.
- Encodes language-specific glyph selection, Hangul Jamo shaping, ligatures, vertical behavior, and East Asian width behaviors required by multilingual UI/text rendering.

### Risks
- **High brittleness**: numeric-ID substitutions are fragile if glyph ordering changes.
- **Maintenance risk**: giant hand-authored mapping blocks are error-prone (wrong target, omissions, duplicates).
- **Debug complexity**: multiple interacting features (`ccmp` + `ljmo/vjmo/tjmo` + `calt`) make regressions hard to isolate.
- Chunk is partial (ends mid-`cn2jp`), so final feature closure/order validation is not yet possible.

### Study notes
- In later chunks, verify:
  - Completion of `cn2jp` and whether reverse/peer locale lookups exist.
  - Where `vert` and other referenced features are fully defined.
  - Final lookup/feature ordering and script-language scoping conflicts.
  - Any class definitions reused across chunks (`@TJMO`, mark classes, region-specific classes) for consistency.

### Chunk 2: `chunk-210e807deed5-00002-of-00006`

## `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (chunk `00002/00006`)

**Purpose**
- This chunk is a large OpenType GSUB substitution table segment for CJK variant conversion.
- It ends part of `lookup cn2jp;` and starts `lookup cn2kr useExtension { ... }`, indicating CN-form glyphs are remapped to JP/KR-preferred glyph forms.

**Important symbols/configuration**
- Repeated pattern: `substitute \NNNNN by \MMMMM;` (single-glyph substitutions using escaped numeric glyph IDs/CIDs).
- `lookup cn2kr useExtension { ... }`:
  - `cn2kr` is a named lookup for Chinese-to-Korean glyph-form remapping.
  - `useExtension` means GSUB Extension Lookup is used (needed for very large lookup data).
- Many substitutions are near-neighbor CID swaps, but some map to far IDs/private ranges (for example `\58xxx`, `\62xxx`, `\63xxx`), implying curated exceptions/compatibility mappings.

**Dependencies**
- Depends on stable glyph ID/CID ordering in the font source; these rules are ID-based, not semantic names.
- Depends on OpenType GSUB support (including Extension lookups) in shaping/rendering engines.
- Depends on surrounding feature/language wiring (not visible in this chunk) that activates `cn2jp`/`cn2kr` for the right locales.

**Integration role**
- This is core locale-shaping data for Source Han Sans SC OTC build artifacts used in Proton font packaging.
- It ensures region-appropriate Han glyph forms without changing Unicode text, by substituting glyph variants at shaping time.

**Risks**
- Extremely high maintenance risk: massive manual/auto-generated mapping lists are easy to corrupt.
- High regression risk if glyph ordering changes upstream; numeric mappings can silently become wrong.
- Hard to audit by eye; subtle one-off exceptions are difficult to validate.
- Chunk is partial (starts mid-token and ends mid-line), so rule boundaries/completeness cannot be fully confirmed here.

**Study notes**
- Verify where `cn2jp`/`cn2kr` are invoked (likely via locale features such as `locl`, but not shown in this chunk).
- Treat this as generated data; prefer regeneration pipelines over hand edits.
- For future review, diff by lookup name and count rules, then spot-check known contentious ideographs across SC/JP/KR render tests.

### Chunk 3: `chunk-210e807deed5-00003-of-00006`

### `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (chunk `210e807deed5-00003-of-00006`)

**Purpose (in this chunk)**
- Defines large OpenType GSUB substitution tables for region-specific Han variants.
- Finishes `cn2kr` lookup and starts `lookup cn2tw useExtension`, both using thousands of explicit one-to-one glyph remaps (`substitute \A by \B;`).

**Important symbols / configuration**
- `cn2kr` closes in this chunk (`} cn2kr;`), indicating prior rules in earlier chunks.
- `lookup cn2tw useExtension { ... }` begins here.
- `useExtension` is significant: this forces Extension Lookup format to bypass GSUB size limits for very large lookup tables.
- Glyph references are numeric escaped IDs (`\12345`), not human-readable names, so correctness depends on stable CID/glyph ordering.

**Dependencies**
- Depends on OpenType feature compilation tooling (AFDKO-style syntax).
- Depends on the font’s glyph inventory/CID mapping and on higher-level feature wiring that activates `cn2kr`/`cn2tw`.
- Runtime dependency is the shaping/layout engine applying GSUB features in the expected script/language context.

**Integration role**
- This chunk is data-heavy core mapping logic for locale conversion behavior (CN-centric forms mapped to KR/TW forms).
- It is likely part of language-specific typography behavior in Source Han Sans assets used by Proton/gaming packaging.

**Risks / quality concerns**
- Extremely high manual-table risk: typo, duplicate LHS, conflicting remaps, or accidental non-bijective mapping.
- Some entries map to PUA-like/high IDs (`62xxx`, `63xxx`), increasing fragility across font rebuilds.
- Because this chunk starts/ends mid-stream, context-dependent conflicts (ordering/prior lookups) cannot be validated here alone.
- Rule-order sensitivity: earlier substitutions can shadow later expectations.

**Study notes**
- Verify full-file feature blocks to see how `cn2kr`/`cn2tw` are invoked (language system + feature tags).
- Run automated checks for duplicate source glyph IDs and conflicting targets across lookups.
- Diff against upstream Source Han Sans feature files to confirm this is intended vendor patching rather than drift.
- Keep a generated audit table (`source_gid -> target_gid -> Unicode if known`) to make reviews tractable.

### Chunk 4: `chunk-210e807deed5-00004-of-00006`

## CHUNK: `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (bytes 786432–1048576)

**Purpose**
This chunk is a large OpenType GSUB substitution table segment for Chinese locale variants. It finishes part of a `cn2tw` mapping block and begins `lookup cn2hk useExtension { ... }`, indicating per-locale glyph form conversion.

**Important symbols/configuration**
- `substitute \N by \M;`: one-glyph-to-one-glyph remap rules (glyph IDs, not readable names here).
- `lookup cn2hk useExtension { ... }`: Hong Kong-targeted lookup using GSUB extension format (`useExtension`) to hold very large rule sets.
- Presence of IDs like `62xxx`, `63xxx`, `655xx`: likely private/special glyph slots or compatibility placeholders in this font build.
- A few many-to-one mappings appear (for example two different source IDs mapping to one destination), suggesting normalization/unification behavior.

**Dependencies**
- Depends on stable glyph ID ordering in this Source Han Sans SC OTC source.
- Depends on OpenType feature compilation tooling that supports extension lookups.
- Depends on upstream locale feature wiring (likely via `locl`/language-system rules elsewhere in file).

**Integration role**
- Provides the core data used by shaping/layout engines to switch SC glyph forms into TW/HK forms when locale-specific features are activated.
- This is data-heavy infrastructure: correctness here directly affects rendered CJK text appearance in apps/games using the font.

**Risks**
- Extremely high maintenance risk: huge numeric tables are hard to review manually.
- Mapping collisions and accidental wrong targets are easy to introduce.
- Uses many opaque/private IDs, so regressions are difficult to detect without rendering tests.
- Chunk ends mid-statement (`sub...`), so this is only a partial view; final validity depends on adjacent chunks.

**Study notes**
- Treat this as generated/reference mapping data, not hand-edited logic.
- Verify with shaping tests (same text under SC/TW/HK locales) rather than line-by-line inspection.
- Audit for duplicate/conflicting source mappings and unexpected many-to-one conversions when debugging locale rendering issues.

### Chunk 5: `chunk-210e807deed5-00005-of-00006`

### `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (chunk `00005/00006`)

**Purpose**
- This chunk is a large OpenType feature-definition segment focused on:
  - locale-specific glyph substitution (`locl`)
  - vertical typography behavior (`vert`, `vrt2`, `halt`)
  - extensive kerning setup (`kern`)
- It continues a very large substitution map (likely `cn2hk`) and then defines region/script-specific lookup pipelines.

**Important symbols/configuration**
- Massive `substitute \N by \M;` tables, including many mappings to high IDs (`63xxx`, `65xxx`), indicating heavy use of PUA/special glyph slots.
- Locale lookups:
  - `latin_special`, `jpcntwhk_special`, `kr_special`
  - `feature locl` applies combinations across `latn`, `grek`, `cyrl`, `kana`, `hang`, `hani` with languages `JAN`, `KOR`, `ZHS`, `ZHT`, `ZHH`.
- Vertical layout lookups:
  - `vert_all`, `vert_jp`, `vert_cn`, `vert_krcn`, `vert_jpkrtwhk`
  - positioning lookups `vert_combining`, `vert_jamo` (huge explicit positioning list for many glyph IDs)
  - `feature vert` and `feature vrt2` wiring by script/language.
- Horizontal alternates:
  - `feature halt` with width/offset adjustments for many punctuation/phonetic symbols.
- Kerning:
  - Very large `feature kern` with:
    - direct glyph-glyph pairs
    - class definitions (`@MMK_*`) for Cyrillic/Greek/Latin/punctuation
    - class-based pair rules and many exceptions.
  - Embedded comment metadata indicates part of kerning data was exported from SourceSansPro tooling.

**Dependencies and integration role**
- Depends on prior lookup/class definitions from earlier chunks (e.g., `cn2jp`, `cn2kr`, `cn2tw`, glyph classes like `@ToneSpacing`, `@ToneComb`, `@YunMu`, `@MarkComb_Anchor`, `@Yi`, `@bdgh`).
- Integrates as core shaping logic for Source Han Sans in Proton packaging: locale routing + script-aware vertical forms + language-sensitive kerning.

**Risks**
- Extremely high maintenance risk: manual numeric-ID tables are hard to audit and easy to break.
- Ordering risk: lookup order in `locl`/`vert` is critical; reordering can silently alter rendered glyphs.
- PUA-heavy mapping risk: portability and debugging issues across toolchains if glyph inventory changes.
- Data integrity risk: this chunk ends mid-rule (`@MMK_L_LAT_B_UC_LEFT ...`), so validation requires adjacent chunk(s).

**Study notes**
- Treat this file as generated/curated font engineering data, not hand-edited logic.
- For analysis, map numeric glyph IDs back to glyph names via compiled font tables before changing rules.
- Validate any modification with OpenType shaping tests across `JAN/KOR/ZHS/ZHT/ZHH` and vertical text runs.

### Chunk 6: `chunk-210e807deed5-00006-of-00006`

## `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (chunk `00006/00006`)

### Purpose
Tail section of the font feature definition, dominated by:
- Final large `kern` table entries (mostly class-based Latin kerning, then punctuation-to-Latin/Cyrillic/Greek kerning).
- `palt` (proportional alternate width/sidebearing adjustments).
- `vhal` (vertical half-width/advance-related adjustments).
- `vkrn` (vertical kerning pairs).
- `vpal` (vertical proportional adjustments; comment `# VMTXADJUSTED` indicates metric-aware tuning).

### Important symbols/configuration
- `@MMK_L_*` / `@MMK_R_*`: kerning classes (left/right), heavily used for scalable pair definitions.
- `position <left top right bottom>` and pair `position A B value`: OpenType GPOS syntax.
- Escaped numeric glyph references like `\1644`, `\65339`, `\58980`: direct glyph IDs/codepoints; many are fullwidth/vertical/presentation-form ranges and some PUA-like IDs.
- Feature blocks:
  - `feature palt { ... } palt;`
  - `feature vhal { ... } vhal;`
  - `feature vkrn { ... } vkrn;`
  - `feature vpal { ... } vpal;`
- Chunk begins mid-line and mid-`kern` continuation, then closes with `} kern;`.

### Dependencies
- Requires class/group definitions declared earlier in the same file (`@MMK_*` sets).
- Depends on stable glyph mapping/order for numeric glyph references.
- Consumed by OpenType layout engines supporting GPOS and these feature tags (HarfBuzz/DirectWrite/CoreText behavior may differ by feature support level).

### Integration role
- Provides fine typography for mixed-script text (Latin plus Cyrillic/Greek interactions visible here), punctuation spacing, and vertical text behavior.
- `palt`/`vpal`/`vhal`/`vkrn` together tune proportional and vertical layout, likely important for CJK-oriented composition and fullwidth/vertical punctuation handling in Proton’s bundled Source Han Sans variant.

### Risks
- High maintenance risk: very large hand-tuned numeric tables; hard to review semantically.
- Fragility risk if glyph IDs/order change during font rebuilds.
- Feature support variability: some apps ignore `palt`/`vpal`/`vhal`, causing inconsistent rendering.
- Potential overlap/conflict between horizontal kerning and proportional adjustments if shaping stack applies subsets differently.

### Study notes
- Treat this as generated-or-curated data, not logic code; validate by shaping output, not manual inspection alone.
- For auditing, map numeric refs to glyph names via `fonttools/ttx` before editing.
- Regression-test with representative strings across:
  - Latin punctuation pairs,
  - mixed Latin/Cyrillic/Greek,
  - vertical fullwidth punctuation sequences.
- Watch extreme values (e.g., around `-100` to `-170` and large vertical offsets near `-500`) for clipping/overlap regressions.
