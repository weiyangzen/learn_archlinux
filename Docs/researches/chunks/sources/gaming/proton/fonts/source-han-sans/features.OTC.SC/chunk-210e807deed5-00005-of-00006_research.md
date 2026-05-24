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
