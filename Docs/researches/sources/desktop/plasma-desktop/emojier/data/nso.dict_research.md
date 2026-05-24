# Research: sources/desktop/plasma-desktop/emojier/data/nso.dict

Source group: `group-011842-90640f13b1d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/emojier/data/nl.dict`
- **Purpose:** Locale-specific emoji annotation dictionary used by Plasma Emojier when locale resolves to `nl` (or as a generic fallback candidate).
- **Important symbols/config:** Qt-compressed binary (`qCompress`): 4-byte BE uncompressed-size header + zlib payload (`78 9c`).  
  Observed: compressed `78,449` bytes, uncompressed `527,731` bytes, entry count `3,780`.
- **Dependencies:** Loaded via `EmojiDict::load()` (`qUncompress`, `QDataStream` with `Qt_5_15`, LittleEndian) and deserialized into `QList<Emoji>`.
- **Integration role:** Located through `QStandardPaths::locate("plasma/emoji/<locale>.dict")`; merged with other locale/fallback dicts in reverse order, with `en.dict` always included.
- **Risks:** Opaque binary asset; schema tied to reader/writer stream contract. If generation or stream version drifts, load may silently degrade (bad/missing entries).
- **Study notes:** This file appears to be a “full” locale dictionary (same entry count as `no.dict`), likely close to complete CLDR coverage for current generator inputs.

### FILE: `sources/desktop/plasma-desktop/emojier/data/nn.dict`
- **Purpose:** Locale dictionary for `nn` BCP-47 path resolution (`plasma/emoji/nn.dict`).
- **Important symbols/config:** Same binary container pattern (Qt-compressed stream).  
  Observed: compressed `31,418`, uncompressed `237,370`, entry count `1,934`.
- **Dependencies:** Same loader path and `Emoji` deserialization logic as above.
- **Integration role:** Participates in locale chain fallback (e.g., `nn` + possible broader fallback + `en`).
- **Risks:** Much smaller entry count than `nl`/`no`; more reliance on fallback dictionaries for missing descriptions/annotations.
- **Study notes:** Good candidate for coverage-diff checks against `en.dict` when debugging missing localized search terms.

### FILE: `sources/desktop/plasma-desktop/emojier/data/no.dict`
- **Purpose:** Locale dictionary for `no` code.
- **Important symbols/config:** Qt-compressed binary dictionary.  
  Observed: compressed `67,003`, uncompressed `438,994`, entry count `3,780`.
- **Dependencies:** `qUncompress` + `QDataStream` (Qt 5.15, LE), then tone/two-tone post-processing in `EmojiDict::load()`.
- **Integration role:** Used directly when locale maps to `no`; may overlap with/compete against `nn` depending on actual locale and fallback path order.
- **Risks:** Locale overlap/ambiguity (`no` vs `nn`) can produce subtle annotation differences by environment locale; difficult to inspect manually due to binary format.
- **Study notes:** Entry count matches `nl` (high coverage), so this is likely one of the more complete localized datasets.

### FILE: `sources/desktop/plasma-desktop/emojier/data/nso.dict`
- **Purpose:** Locale dictionary for `nso`.
- **Important symbols/config:** Same Qt-compressed format.  
  Observed: compressed `48,175`, uncompressed `394,201`, entry count `2,648`.
- **Dependencies:** Same dictionary reader and merge pipeline.
- **Integration role:** Selected when locale code resolves to `nso`; then merged with fallback language and `en`.
- **Risks:** Mid-sized coverage; potential partial localization requiring fallback text (`fallbackDescription`) from earlier-loaded dict data.
- **Study notes:** Useful for testing mixed-localization behavior where some emoji are localized and some are inherited from fallback dictionaries.

### FILE: `sources/desktop/plasma-desktop/emojier/data/oc.dict`
- **Purpose:** Locale dictionary for `oc`.
- **Important symbols/config:** Same Qt-compressed container.  
  Observed: compressed `6,198`, uncompressed `25,963`, entry count `496`.
- **Dependencies:** Same loader; relies heavily on merge semantics and fallback logic.
- **Integration role:** Very sparse locale data layer; primarily acts as overrides on top of broader fallback + `en.dict`.
- **Risks:** High fallback dependency; localized search quality may vary significantly because most entries likely come from fallback dictionaries.
- **Study notes:** Good stress case for verifying deterministic override behavior (`replaceEmoji`) and ensuring `en.dict` fallback remains present.

