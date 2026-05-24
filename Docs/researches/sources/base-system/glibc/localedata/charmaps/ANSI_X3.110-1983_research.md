# Research: sources/base-system/glibc/localedata/charmaps/ANSI_X3.110-1983

Source group: `group-002372-27907035bc69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ANSI_X3.110-1983`
- **Purpose:** Defines ECMA-registered NAPLPS/CSA T500 character set mapping to Unicode for glibc charset conversion.
- **Important symbols/configuration:** Has aliases (`ISO-IR-99`, `CSA_T500-1983`, `NAPLPS`), full C0/C1 controls, many graphic chars, and extensive non-spacing accent lead bytes (`0xC1`–`0xCF`) that compose with following ASCII letters.
- **Dependencies:** Relies on glibc charmap parser semantics for multibyte sequences (`/xc1/x41`) and private placeholders (`<UE00x>`) marked “not a real character.”
- **Integration role:** Used by `localedef`/`iconv` for legacy NAPLPS data and locale charmap compilation.
- **Risks:** Private-use pseudo-chars and compositional sequences can break strict round-trip expectations; ambiguous handling in non-glibc tools.
- **Study notes:** Compare against ISO-IR-103 combining conventions; verify encoder behavior for dead-accent bytes and standalone accent forms.

### `ANSI_X3.4-1968`
- **Purpose:** Canonical ASCII (7-bit) mapping file.
- **Important symbols/configuration:** Many aliases (`ASCII`, `US-ASCII`, `ISO646-US`, etc.); byte range `0x00`–`0x7F` only.
- **Dependencies:** Baseline dependency for many locales and conversions as the reference single-byte subset.
- **Integration role:** Core fallback charset for tooling, locale definitions, and interchange.
- **Risks:** No high-bit characters; any byte `>=0x80` is invalid in strict conversion.
- **Study notes:** Treat as the control reference when auditing ISO-646 variants that swap specific code points.

### `ARMSCII-8`
- **Purpose:** Armenian legacy 8-bit encoding map.
- **Important symbols/configuration:** ASCII-like lower half plus Armenian letters/punctuation in upper half; includes Armenian ligature `U+0587`; several bytes map to punctuation duplicates.
- **Dependencies:** Requires Unicode Armenian block support and glibc charmap parsing.
- **Integration role:** Enables conversion for legacy Armenian text streams/locales.
- **Risks:** Mixed ASCII and Armenian punctuation substitutions can cause visual/semantic drift on round-trip.
- **Study notes:** Validate punctuation bytes (`0xA4`/`0xA5`, etc.) and full Armenian alphabet coverage including apostrophe/sign marks.

### `ASMO_449`
- **Purpose:** Arabic 7-bit encoding (`ARABIC7`/`ISO-IR-89`) mapping.
- **Important symbols/configuration:** ASCII-like skeleton with Arabic letters and diacritics in printable range; Arabic punctuation replaces ASCII comma/semicolon/question mark.
- **Dependencies:** Depends on bidirectional-aware consumers despite being plain byte mapping.
- **Integration role:** Legacy interoperability for old Arabic data and standards-compliant conversion.
- **Risks:** 7-bit constraints and punctuation remaps can corrupt text if treated as plain ASCII.
- **Study notes:** Check how applications disambiguate Arabic punctuation and whether shaping/bidi is handled outside charset conversion.

### `BRF`
- **Purpose:** Braille Ready Format charmap (ASCII bytes mapped to braille patterns).
- **Important symbols/configuration:** Bytes `0x20`–`0x5F` map to Unicode Braille Patterns (`U+2800`…`U+283F`); explicit `WIDTH` marks these as width 1.
- **Dependencies:** Requires Unicode braille block support and terminal/rendering width consistency.
- **Integration role:** Supports conversion between BRF byte files and Unicode braille text.
- **Risks:** If consumers assume ASCII semantics, output becomes unreadable; width/rendering inconsistencies affect layout.
- **Study notes:** Verify dot-pattern correspondence and whether downstream tools preserve fixed-width braille cells.

### `BS_4730`
- **Purpose:** UK ISO-646 variant (`ISO646-GB`/`ISO-IR-4`) mapping.
- **Important symbols/configuration:** Key swaps vs ASCII: `0x23 -> U+00A3` (Pound), `0x7E -> U+203E` (Overline).
- **Dependencies:** ISO-646-family behavior and strict single-byte parser.
- **Integration role:** Preserves UK legacy text fidelity in locale/iconv conversion.
- **Risks:** Silent glyph changes when interpreted as ASCII (notably `#` and `~` positions).
- **Study notes:** Compare directly with ASCII and BS_VIEWDATA for UK-specific legacy differences.

### `BS_VIEWDATA`
- **Purpose:** UK Viewdata/teletext-oriented charmap (`ISO-IR-47`).
- **Important symbols/configuration:** Replaces some ASCII punctuation slots with arrows, fractions, white square, and division sign.
- **Dependencies:** Depends on Unicode symbols coverage and consumer tolerance for non-ASCII semantics in ASCII positions.
- **Integration role:** Conversion for videotex/teletext archival content.
- **Risks:** Strong incompatibility with ASCII assumptions; punctuation bytes may become symbols/arrows.
- **Study notes:** Focus on modified positions `0x5B`–`0x5F`, `0x7B`–`0x7E`.

### `CP10007`
- **Purpose:** Old Mac Cyrillic mapping kept as CP10007.
- **Important symbols/configuration:** ASCII lower half plus Cyrillic block, Serbian/Macedonian extensions, and many typographic/math symbols.
- **Dependencies:** Source comment indicates historical Microsoft compatibility expectations.
- **Integration role:** Needed for legacy Mac Cyrillic documents in iconv/localedef paths.
- **Risks:** Similar but non-identical to Windows/DOS Cyrillic pages; easy mis-decoding with CP1251/CP866 families.
- **Study notes:** Track unique letters and punctuation placements; test round-trip against known MacCyrillic samples.

### `CP1125`
- **Purpose:** DOS-style Cyrillic code page (`RUSCII`/`IBM848`).
- **Important symbols/configuration:** Cyrillic letters, DOS box-drawing region, Ukrainian/Belarusian extras, and technical symbols.
- **Dependencies:** References ICU mapping and DSTU source in header; parser uses standard single-byte semantics.
- **Integration role:** Supports console-era Cyrillic data conversion and locale compatibility.
- **Risks:** High confusion with other DOS Cyrillic pages; box-drawing bytes often differ across pages.
- **Study notes:** Validate line-drawing and Ukrainian-specific letters (`U+0490/U+0491`, `U+0404/U+0454`, etc.).

### `CP1250`
- **Purpose:** Windows Central European charset (`MS-EE`).
- **Important symbols/configuration:** Latin script with diacritics for Central/Eastern Europe, plus Windows punctuation in `0x80`–`0x9F`.
- **Dependencies:** Assumes Windows-125x control-area conventions (printable characters in C1 range).
- **Integration role:** Common legacy source for CE text import/export.
- **Risks:** Misread as ISO-8859-2 causes wrong punctuation/diacritics; undefined C1 gaps can fail strict decoding.
- **Study notes:** Audit `0x80`–`0x9F` behavior and language coverage (Polish/Czech/Slovak/Hungarian, etc.).

### `CP1251`
- **Purpose:** Windows Cyrillic charset (`MS-CYRL`).
- **Important symbols/configuration:** Cyrillic core at `0xC0`–`0xFF`, extra Cyrillic letters and punctuation in `0x80`–`0xBF`.
- **Dependencies:** Windows-125x decoding rules and Unicode Cyrillic block mapping.
- **Integration role:** Primary legacy encoding for many Slavic Cyrillic texts.
- **Risks:** Confusion with KOI8-R/CP866/ISO-8859-5 leads to mojibake.
- **Study notes:** Check Serbian/Ukrainian additions and punctuation bytes in C1 region.

### `CP1252`
- **Purpose:** Windows Western charset (`MS-ANSI`).
- **Important symbols/configuration:** Latin-1-like upper half plus typographic characters in `0x80`–`0x9F` (Euro, smart quotes, ligatures).
- **Dependencies:** Ubiquitous fallback in web/desktop legacy decoding.
- **Integration role:** Critical for recovering mislabeled “ANSI”/Latin-1 files.
- **Risks:** The classic CP1252-vs-ISO-8859-1 ambiguity, especially for smart quotes and Euro.
- **Study notes:** Prioritize detection heuristics around bytes `0x80,0x82-0x9F`.

### `CP1253`
- **Purpose:** Windows Greek charset (`MS-GREEK`).
- **Important symbols/configuration:** Greek alphabet and tonos/dialytika forms plus Windows punctuation area.
- **Dependencies:** Windows-125x conventions; Unicode Greek block support.
- **Integration role:** Conversion path for legacy Greek desktop/web content.
- **Risks:** Missing positions and code-page confusion with ISO-8859-7 can alter punctuation/accents.
- **Study notes:** Verify full tonos coverage and final sigma mapping.

### `CP1254`
- **Purpose:** Windows Turkish charset (`MS-TURK`).
- **Important symbols/configuration:** CP1252-like base with Turkish-specific letters (`İ, ı, Ğ, ğ, Ş, ş`) at key slots.
- **Dependencies:** Windows punctuation conventions in C1 area.
- **Integration role:** Legacy Turkish text compatibility in conversion pipelines.
- **Risks:** Mis-decoding as CP1252 breaks dotted/dotless-I semantics and Turkish casing correctness.
- **Study notes:** Validate bytes for `İ/ı` and `Ş/ş`; these are high-impact for search/sort correctness.

### `CP1255`
- **Purpose:** Windows Hebrew charset (`MS-HEBR`).
- **Important symbols/configuration:** Hebrew letters (`0xE0`–`0xFA`), niqqud and punctuation in `0xC0`–`0xD8`, plus bidi marks (`LRM`,`RLM`).
- **Dependencies:** Requires bidi-aware rendering beyond raw charset conversion.
- **Integration role:** Legacy Hebrew interoperability for documents and UIs.
- **Risks:** Combining marks and bidi controls can be lost or reordered by naive processing; byte `0xFF` appears unmapped here.
- **Study notes:** Test normalization/order stability for niqqud and behavior of `U+200E/U+200F`.

### `CP1256`
- **Purpose:** Windows Arabic charset (`MS-ARAB`) with multilingual additions.
- **Important symbols/configuration:** Arabic letters/harakat plus Persian/Urdu extensions (`پ چ ژ گ`, etc.), bidi controls, and some Latin letters in upper half.
- **Dependencies:** Requires bidi and shaping at render layer; charset map alone is code-point mapping.
- **Integration role:** Broad legacy Arabic-script compatibility across mixed-language data.
- **Risks:** Mixed Latin/Arabic upper-half bytes and joining controls (`ZWNJ/ZWJ`) can cause subtle text corruption if filtered.
- **Study notes:** Verify language-extension letters and control-character preservation in sanitization pipelines.

### `CP1257`
- **Purpose:** Windows Baltic charset (`WINBALTRIM`).
- **Important symbols/configuration:** Baltic diacritics (Lithuanian/Latvian/Estonian support), Windows punctuation zone, and tone marks.
- **Dependencies:** Windows-125x C1 printable conventions.
- **Integration role:** Legacy Baltic text conversion in desktop/web archives.
- **Risks:** Confusion with ISO-8859-13/CP775 can shift diacritics and punctuation.
- **Study notes:** Check placement of ogonek/macron/caron letters and shared punctuation slots.

### `CP1258`
- **Purpose:** Windows Vietnamese charset (auto-generated mapping).
- **Important symbols/configuration:** Uses combining diacritics as standalone bytes (`U+0300`, `U+0301`, `U+0303`, `U+0309`, `U+0323`) plus Latin base letters and horn letters.
- **Dependencies:** Strong dependency on Unicode normalization/rendering; precomposed vs combining behavior matters.
- **Integration role:** Converts legacy Vietnamese Windows text while preserving combining-accent strategy.
- **Risks:** Normalization/ordering bugs can break round-trip or search equality; systems expecting precomposed characters may fail.
- **Study notes:** Explicitly test NFC/NFD transitions after decode/encode cycles.

### `CP737`
- **Purpose:** DOS Greek code page mapping (Microsoft source).
- **Important symbols/configuration:** Greek letters plus DOS box-drawing/block graphics and math symbols.
- **Dependencies:** Source references Microsoft mapping file; relies on single-byte console-era conventions.
- **Integration role:** Supports old DOS Greek content and terminal art.
- **Risks:** Easily confused with CP869 or Windows Greek pages; graphical bytes are non-portable.
- **Study notes:** Validate both alphabet and box-drawing bytes for TUI artifacts.

### `CP770`
- **Purpose:** DOS Baltic/Cyrillic hybrid legacy page.
- **Important symbols/configuration:** Latin Baltic diacritics in upper area, Cyrillic blocks, and box-drawing region.
- **Dependencies:** Pure single-byte mapping; width section forces printable bytes width 1.
- **Integration role:** Backward compatibility for legacy regional DOS data.
- **Risks:** Rare/obsolete page with high misidentification risk against CP775/CP866-like sets.
- **Study notes:** Identify distinguishing bytes (Baltic letters + Cyrillic coexistence) for charset detection.

### `CP771`
- **Purpose:** DOS code page with Cyrillic core and Baltic Latin additions.
- **Important symbols/configuration:** Upper half splits across Cyrillic letters, box-drawing, and Lithuanian/Latvian characters; includes width table.
- **Dependencies:** DOS renderer assumptions for line art.
- **Integration role:** Niche legacy conversion support where mixed scripts were stored in one page.
- **Risks:** Mixed-script layout makes autodetection fragile; wrong page yields heavy corruption.
- **Study notes:** Compare delta against CP770/CP772 on `0xDC`–`0xFD` region.

### `CP772`
- **Purpose:** DOS page combining Cyrillic with Baltic Latin and box-drawing.
- **Important symbols/configuration:** Similar structural layout to CP771 but different assignments in `0xB5`–`0xD8` and high bytes; width table included.
- **Dependencies:** Console code-page heritage and fixed-width line-art expectations.
- **Integration role:** Maintains compatibility for specific legacy Baltic/Cyrillic DOS datasets.
- **Risks:** Near-neighbor pages (`CP771`,`CP773`) are easy to confuse; line-art and letters both affected.
- **Study notes:** Build byte-diff tables among 771/772/773 for reliable forensic decoding.

### `CP773`
- **Purpose:** DOS Baltic page with some Greek/math symbols and box-drawing.
- **Important symbols/configuration:** Baltic diacritics and punctuation in upper half; retains DOS graphics block; width table present.
- **Dependencies:** DOS-era single-byte conventions and fixed-width terminal behavior.
- **Integration role:** Conversion path for Baltic DOS texts and UI-art files.
- **Risks:** Confusion with other Baltic pages (`CP775`, `CP770` series) causes widespread mojibake.
- **Study notes:** Distinguish by specific bytes for `Ą/ą`, `Č/č`, `Ž/ž`, and quote/sign placements.

