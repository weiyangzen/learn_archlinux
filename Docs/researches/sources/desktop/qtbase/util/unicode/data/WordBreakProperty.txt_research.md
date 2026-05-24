# Research: sources/desktop/qtbase/util/unicode/data/WordBreakProperty.txt

Source group: `group-017500-d63d11991430`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/unicode/data/WordBreakProperty.txt`

- **Purpose**
  - Unicode UCD data file (WordBreakProperty-17.0.0, dated 2025-06-30) defining `Word_Break` property assignments used by UAX #29 word-boundary segmentation.
  - Declares default behavior via `@missing: 0000..10FFFF; Other`.

- **Important symbols / configuration**
  - Core classes present: `ALetter`, `Hebrew_Letter`, `Numeric`, `Katakana`, `Extend`, `Format`, `ZWJ`, `Regional_Indicator`, `WSegSpace`, `MidLetter`, `MidNum`, `MidNumLet`, `ExtendNumLet`, `CR`, `LF`, `Newline`, plus quote classes (`Double_Quote`, `Single_Quote`).
  - File structure is range-based (`XXXX..YYYY ; Property`) with per-block totals, enabling deterministic table generation.
  - Includes modern Unicode 17 additions (new scripts/ranges) and special-format/control characters relevant to segmentation edge cases.

- **Dependencies**
  - Normatively tied to Unicode Character Database and UAX #29 word-boundary rules.
  - Depends on code that parses Unicode range-property text files; no runtime logic inside this file itself.

- **Integration role**
  - Acts as source-of-truth input for generated Unicode tables in Qt’s Unicode/text stack.
  - Drives behavior for tokenization, cursor movement by word, text selection, and search word-boundary logic across scripts.

- **Risks**
  - Any parser bug (range parsing, comments, hex width, class mapping) can silently corrupt segmentation behavior.
  - Version skew with other Unicode data files can create inconsistent boundary behavior.
  - Misclassification of `Format`/`Extend`/`ZWJ`/`Regional_Indicator` impacts emoji/complex-script word handling and user-visible editing behavior.

- **Study notes**
  - Pay close attention to `ALetter + Mid* + Numeric + ExtendNumLet` interactions; these are the practical boundary hotspots.
  - `Extend` set is very large and cross-script; verify normalization/combining-mark handling assumptions in downstream code.
  - `WSegSpace` and newline classes are explicitly separated from default `Other`, which matters for whitespace-aware tokenization.

---

## FILE: `sources/desktop/qtbase/util/unicode/data/emoji-data.txt`

- **Purpose**
  - Unicode emoji property data file for UTS #51 Version 17.0 (dated 2025-07-25).
  - Defines multiple emoji-related properties used for rendering/segmentation/validation, not just a single emoji list.

- **Important symbols / configuration**
  - Property blocks included:
    - `Emoji` (Total elements: 1438)
    - `Emoji_Presentation` (1219)
    - `Emoji_Modifier` (5; skin tones)
    - `Emoji_Modifier_Base` (134)
    - `Emoji_Component` (146; includes ZWJ, VS16, keycap pieces, tags, RI, hair components)
    - `Extended_Pictographic` (2848)
  - Each entry also carries `E<version>` markers (emoji introduction version), useful for compatibility gating.
  - Explicit default semantics: omitted code points are `No` for each property.

- **Dependencies**
  - Normatively tied to UTS #51 and Unicode property processing.
  - Consumed by Unicode data parsers/generators; relies on robust handling of ranges and reserved code points.

- **Integration role**
  - Feeds Qt Unicode/emoji tables for:
    - Emoji detection and presentation defaults,
    - skin-tone/modifier validation,
    - ZWJ/tag/keycap sequence support,
    - grapheme-cluster behavior via `Extended_Pictographic` interplay.
  - Supports consistent behavior between text layout, input/editing, and potential emoji-aware UI logic.

- **Risks**
  - Confusing `Emoji` vs `Emoji_Presentation` causes wrong default rendering (text vs emoji style).
  - Missing `Extended_Pictographic` updates can break ZWJ sequence segmentation and caret movement behavior.
  - Reserved-codepoint entries in `Extended_Pictographic` are intentional; naive filtering may remove needed forward-compat behavior.
  - Data-version mismatch with grapheme-break/word-break datasets can create subtle cross-feature inconsistencies.

- **Study notes**
  - Treat `Emoji_Component` as sequence-building primitives, not standalone display characters in many cases.
  - Validate downstream handling of VS16 (`FE0F`) and ZWJ (`200D`) together with this file and grapheme-break data.
  - For debugging emoji bugs, compare decisions across `Emoji`, `Emoji_Presentation`, and `Extended_Pictographic` rather than using one property alone.

