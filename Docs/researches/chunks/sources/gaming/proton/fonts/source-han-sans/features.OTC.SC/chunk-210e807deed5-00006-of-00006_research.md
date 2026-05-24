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
