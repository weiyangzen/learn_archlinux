## `sources/desktop/gtk/gtk/emoji/th.data` (chunk `chunk-829cb2dfdf99-00002-of-00002`)

### Purpose
This chunk is part of GTK’s Thai (`th`) emoji metadata blob, used for localized emoji naming and keyword search. It appears to power Thai-language lookup in an emoji picker/search UI.

### Important symbols/configuration observed
- Content is **NUL-separated UTF-8 strings** with mixed English + Thai terms.
- This portion covers many emoji groups:
  - tools/weapons/medical (`hammer`, `syringe`, `pill`, etc.)
  - facilities/signage (`restroom`, `no entry`, `passport control`, etc.)
  - arrows/media controls (`play`, `pause`, directional arrows)
  - religion/zodiac/math/symbols
  - geometric colored shapes
  - flags (country flags and GB subdivisions like `gbeng`, `gbsct`, `gbwls`)
- The tail of the chunk contains long sequences of numeric-looking binary data, likely **offset/index tables** for fast lookup rather than plain text content.

### Dependencies
- Depends on GTK emoji-search/chooser code that knows this binary format.
- Semantically depends on Unicode emoji set + locale annotations (likely CLDR-derived).
- Must stay structurally aligned with sibling locale blobs (other `*.data` files).

### Integration role
Acts as a locale data asset loaded at runtime for Thai emoji search/matching (name + aliases/keywords), not as executable logic.

### Risks
- Manual edits are high-risk: offset/index corruption can break parsing/search.
- Thai localization quality issues (typos/inconsistent transliteration) directly hurt search recall.
- Region/political naming in flag labels can become outdated or sensitive.
- Encoding/normalization mistakes (Thai combining marks) may cause non-matches.

### Study notes
- Treat this as generated binary resource unless generator pipeline says otherwise.
- To understand format, diff against another locale file and map record boundaries + index tables.
- Add/verify validation for UTF-8 integrity, offset bounds, and duplicate/conflicting keywords before regeneration.
