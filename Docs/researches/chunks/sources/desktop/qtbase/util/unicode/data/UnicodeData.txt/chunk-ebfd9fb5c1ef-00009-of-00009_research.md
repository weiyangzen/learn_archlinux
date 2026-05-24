## CHUNK Notes: `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk-ebfd9fb5c1ef-00009-of-00009)

### Purpose
This final chunk contains late-plane Unicode Character Database (UCD) entries used as canonical source data for Qt Unicode tables. It covers many Supplemental Symbols, Emoji-era additions, CJK extensions/compatibility ideographs, tag characters, variation selectors, and private-use ranges.

### Important symbols and configuration signals
- Record format is standard `UnicodeData.txt` semicolon fields: code point, name, general category, combining class, bidi class, decomposition, numeric values, etc.
- Heavily represented categories/classes here:
  - `So`, `Sm` (symbols)
  - `Lo` (letter/ideograph)
  - `Cf` (format controls, e.g., tag chars)
  - `Mn` (nonspacing marks, variation selectors)
  - `Nd` (digits: segmented digits `1FBF0..1FBF9`)
  - `Co` (private use)
- Uses explicit block range markers with `<..., First>` / `<..., Last>` for large ideograph/private-use spans.

### Notable content in this chunk
- Large sets of modern symbol/emoji-like code points (arrows, geometric symbols, hearts, hands, objects, animals, etc.) in `1F7xx`–`1FAxx`.
- Block Elements / Symbols for Legacy Computing additions (`1FB00+`), including sextants, shaded blocks, line/box composites.
- CJK ranges and compatibility mappings:
  - Extensions `B/C/D/E/F/I/G/H/J` range markers.
  - `2F800..2FA1D` compatibility ideographs with decomposition mappings to base ideographs.
- Special-purpose controls:
  - Tag characters `E0001`, `E0020..E007F` (`Cf`, `BN`).
  - Variation Selectors-17..256 `E0100..E01EF` (`Mn`, `NSM`).
- Private-use planes:
  - Plane 15 `F0000..FFFFD`
  - Plane 16 `100000..10FFFD`

### Dependencies and integration role
- Depends on Unicode UCD semantics (field order, category meanings, range marker conventions).
- Feeds Qt unicode-data generation/parsing utilities that build runtime lookup tables for:
  - character classification,
  - bidi behavior,
  - decomposition/normalization-related metadata,
  - coverage for supplementary planes and emoji-era code points.

### Risks / gotchas
- Chunk begins with an apparently truncated line (`ASTERISK;So;...`) lacking a code point; as chunked input, first line may be boundary-damaged and must not be treated as standalone truth without neighboring bytes.
- Range markers (`First/Last`) require parser expansion logic; treating them as normal singleton code points causes coverage holes.
- `Cf` tag characters and `Mn` variation selectors are invisible/control-like and easy to mishandle in rendering, normalization, or tokenization.
- Compatibility ideograph decomposition mappings are numerous; incorrect handling can affect canonicalization and search/equality behavior.

### Study notes
- Verify parser behavior for:
  - supplementary planes (`> U+FFFF`),
  - range expansion,
  - decomposition field parsing,
  - bidi class preservation (`ON/L/BN/NSM/EN`).
- For debugging Unicode regressions, this chunk is the critical tail containing many modern additions and special control ranges that often trigger edge cases.
