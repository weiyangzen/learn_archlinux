# Research: sources/gaming/proton/fonts/source-han-sans/SourceHanSans_CN_sequences.txt

Source group: `group-017941-442720428334`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/fonts/source-han-sans/LICENSE.txt`
- **Purpose**: Defines legal terms for Source Han Sans under SIL Open Font License 1.1, with Adobe copyright/trademark notice and reserved font name (`Source`).
- **Important symbols/configuration**: OFL clauses on redistribution/modification, `Reserved Font Name` restriction, mandatory license preservation for font software, no standalone font sales.
- **Dependencies**: Governs all accompanying font/source/build/doc artifacts marked as Font Software.
- **Integration role**: Compliance anchor for bundling Source Han Sans in Proton/game font stacks; determines what downstream packaging and renaming is allowed.
- **Risks**: Repackaging modified fonts without renaming (when required), missing license text in redistributed bundles, or relicensing attempts would violate terms.
- **Study notes**: Distinguish “font files must remain OFL” vs “documents created with fonts are not forced under OFL.”

### `sources/gaming/proton/fonts/source-han-sans/SourceHanSans_CN_sequences.txt`
- **Purpose**: Maps Simplified Chinese UVS/SVS sequences to CID glyph IDs for Source Han Sans CN.
- **Important symbols/configuration**: Line format is `base_codepoint variation_selector; class; CID+NNNN`; includes Unicode 6.3 and 12.0 standardized variants; selectors include `FE00/FE01`.
- **Dependencies**: Requires OpenType/CFF pipeline that supports Unicode variation sequences (typically cmap format 14 + shaping/rasterizer support).
- **Integration role**: Ensures region-correct glyph form selection for punctuation and Han variants in Chinese text rendering.
- **Risks**: If engine ignores UVS, fallback glyph forms may be wrong; CID mismatches across font revisions can break intended variant mapping.
- **Study notes**: Small focused file compared to KR; mostly punctuation + selected ideograph variants.

### `sources/gaming/proton/fonts/source-han-sans/SourceHanSans_KR_sequences.txt`
- **Purpose**: Provides Korean-specific ideographic variation mappings, including custom `KRName IVSes` and standardized Unicode SVSes.
- **Important symbols/configuration**: Two mapping domains:
  - `KRName` entries with selectors like `E010x` (IVD/private registry style usage).
  - `Standardized_Variants` with `FE00/FE01/FE02`.
  - Target glyphs are expressed as `CID+NNNN`.
- **Dependencies**: Depends on Unicode variation selector handling, IVD/UVS-aware text engines, and consistent CID inventory in KR font build.
- **Integration role**: Critical for correct Korean Hanja glyph disambiguation and locale-appropriate glyph presentation in CJK-heavy game/UI text.
- **Risks**: Largest mapping surface here; higher maintenance risk when updating glyph set/version. Unsupported IVS in runtime leads to silent rendering drift.
- **Study notes**: Presence of both KRName and standard SVS indicates mixed standards path; check how Proton runtime/fontconfig stack handles `E0100+` selectors.

### `sources/gaming/proton/fonts/source-han-sans/cidfontinfo.OTC.K`
- **Purpose**: Build/config metadata for Korean Source Han Sans CID font in OTC workflow.
- **Important symbols/configuration**: `FontName=SourceHanSansK-Regular`, `FamilyName=Source Han Sans Korean`, `version=2.004`, `Layout=AI0-SourceHanSans`, `FSType=0` (installable embedding), style flags all non-bold/non-italic/non-serif.
- **Dependencies**: Consumed by Adobe FDK/AFDKO-style CID/OpenType build process and naming-table generation.
- **Integration role**: Establishes canonical naming/metrics/legal metadata for KR font binary consumed by apps/games.
- **Risks**: Typos in naming/flags propagate to OS font menus, style linking, or embedding behavior; metadata skew across regions can cause inconsistent font fallback.
- **Study notes**: `Ordering=Identity` and `Supplement=0` imply identity CMap organization typical for modern CID-keyed OTF pipelines.

### `sources/gaming/proton/fonts/source-han-sans/cidfontinfo.OTC.SC`
- **Purpose**: Build/config metadata for Simplified Chinese Source Han Sans CID font in OTC workflow.
- **Important symbols/configuration**: Mirrors KR structure with SC naming: `FontName=SourceHanSansSC-Regular`, `FamilyName=Source Han Sans Simplified Chinese`, version/style/legal fields aligned (`2.004`, `FSType=0`, Adobe copyright/trademark).
- **Dependencies**: Same CID/OpenType toolchain dependency as OTC.K; likely paired with SC-specific glyph/CMap/sequences assets.
- **Integration role**: Defines identity and embedding/style metadata for SC font artifact used in Proton text rendering/fallback.
- **Risks**: Cross-file inconsistency (SC vs KR metadata drift) can produce platform-specific font selection anomalies.
- **Study notes**: Near-template parity with OTC.K suggests controlled regional variants mainly differ by glyph coverage/mappings, not global font policy fields.

