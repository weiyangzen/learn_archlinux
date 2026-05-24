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
