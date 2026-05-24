# Research: sources/base-system/glibc/localedata/charmaps/IBM1164

Source group: `group-002376-03d685b14e47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### IBM1164
- **Purpose:** EBCDIC Vietnamese-oriented charmap (`CP1164`) for glibc locale/iconv conversion.
- **Important symbols/config:** Uses standard charmap header fields; notable additions include Vietnamese combining marks (`U0300/U0301/U0303/U0309/U0323`), `U20AB` (dong), and `U20AC` (euro).
- **Dependencies/integration:** Consumed by glibc localedata tooling (`localedef`) and iconv charmap generation; interoperates with locales that expect this code set name/alias.
- **Risks/study notes:** Mixing precomposed Latin letters plus combining marks can cause normalization edge cases and round-trip surprises.

### IBM256
- **Purpose:** `EBCDIC-INT1` baseline international EBCDIC map.
- **Important symbols/config:** Full EBCDIC control block with named C1 controls; Latin accented set plus legacy symbols like `U20A7` (peseta), `U2003`, `U2017`.
- **Dependencies/integration:** Source comments point to IBM registry; used as a canonical SBCS mapping for conversion pipelines.
- **Risks/study notes:** Legacy currency/sign repertoire and EBCDIC punctuation layout can break assumptions in ASCII-centric tooling.

### IBM273
- **Purpose:** German/Austrian EBCDIC variant (`CP273`).
- **Important symbols/config:** Retains standard EBCDIC control plane; printable region shifts punctuation and German-relevant letters/signs.
- **Dependencies/integration:** Locale-sensitive conversion for DE-style EBCDIC data interchange.
- **Risks/study notes:** Byte-level differences vs nearby EBCDIC pages (500/285/etc.) make silent mojibake likely if mislabeled.

### IBM274
- **Purpose:** Belgian EBCDIC variant (`EBCDIC-BE`, `CP274`) with reduced mapped repertoire.
- **Important symbols/config:** Standard control range, but printable mappings are sparse/partial compared with “full” EBCDIC pages.
- **Dependencies/integration:** Niche compatibility map for specific IBM terminal/mainframe datasets.
- **Risks/study notes:** Unmapped/omitted byte positions increase failure risk in strict converters and limit round-trip coverage.

### IBM275
- **Purpose:** Brazilian EBCDIC variant (`EBCDIC-BR`, `CP275`).
- **Important symbols/config:** Focused printable set with Portuguese essentials (`ã/õ/ç/é`, etc.) and standard EBCDIC controls.
- **Dependencies/integration:** Used when glibc must decode/encode BR EBCDIC files.
- **Risks/study notes:** Narrow repertoire and different punctuation slots vs CP500/285 can corrupt data if code page is guessed.

### IBM277
- **Purpose:** Danish/Norwegian EBCDIC (`EBCDIC-CP-DK`, `EBCDIC-CP-NO`).
- **Important symbols/config:** Includes Nordic letters (`Å/Æ/Ø` and lowercase forms), with typical EBCDIC control semantics.
- **Dependencies/integration:** Regional SBCS map for Nordic mainframe data.
- **Risks/study notes:** Country-specific glyph placement differs from other Latin EBCDIC pages; verify exact page before conversion.

### IBM278
- **Purpose:** Finnish/Swedish EBCDIC (`CP278`, `EBCDIC-CP-FI`, `EBCDIC-CP-SE`).
- **Important symbols/config:** Nordic letter coverage with standard EBCDIC control block and localized punctuation/currency placements.
- **Dependencies/integration:** Locale/iconv path for FI/SE EBCDIC artifacts.
- **Risks/study notes:** Close-but-not-identical to other Nordic pages (e.g., 277); easy to mis-map Å/Ä/Ö slots.

### IBM280
- **Purpose:** Italian EBCDIC (`CP280`, `EBCDIC-CP-IT`).
- **Important symbols/config:** Italian-friendly accented set and symbol placements, plus full EBCDIC control area.
- **Dependencies/integration:** Used in conversion for IT legacy datasets.
- **Risks/study notes:** Punctuation/diacritic byte positions differ from CP500/284/285; strict labeling is required.

### IBM281
- **Purpose:** Japanese EBCDIC Latin variant (`EBCDIC-JP-E`, `CP281`).
- **Important symbols/config:** Mostly Latin/punctuation map with Japanese-market symbol choices (e.g., yen/pound/overline usage), not kana.
- **Dependencies/integration:** Supports specific JP EBCDIC Latin-text workloads.
- **Risks/study notes:** Often confused with kana page(s) like IBM290; wrong selection destroys Japanese text intent.

### IBM284
- **Purpose:** Spanish EBCDIC (`CP284`, `EBCDIC-CP-ES`).
- **Important symbols/config:** Adds Spanish-relevant letters/symbols (`ñ/Ñ`, inverted punctuation), with EBCDIC controls intact.
- **Dependencies/integration:** ES locale conversion target in glibc.
- **Risks/study notes:** Similarity to other Western EBCDIC pages hides critical byte-level differences.

### IBM285
- **Purpose:** UK EBCDIC (`CP285`, `EBCDIC-CP-GB`).
- **Important symbols/config:** UK-centric placement (notably `£`) alongside common Western accented block.
- **Dependencies/integration:** GB mainframe interoperability in charmap/iconv path.
- **Risks/study notes:** `#/@/£` placement differences vs neighboring pages are common integration failure points.

### IBM290
- **Purpose:** Japanese kana EBCDIC (`CP290`, `EBCDIC-JP-KANA`).
- **Important symbols/config:** Mixes ASCII-like symbols with Katakana set, voiced/semi-voiced marks, and prolonged sound mark.
- **Dependencies/integration:** Required for single-byte kana legacy data conversion.
- **Risks/study notes:** Contains presentation-era character choices; modern Unicode normalization and transliteration require care.

### IBM297
- **Purpose:** French EBCDIC (`CP297`, `EBCDIC-CP-FR`).
- **Important symbols/config:** French accented repertoire and localized punctuation/currency placements over standard EBCDIC controls.
- **Dependencies/integration:** FR legacy data decode/encode path.
- **Risks/study notes:** Byte conflicts with CP500/285-style pages can silently alter accents and punctuation.

### IBM420
- **Purpose:** Arabic EBCDIC (`CP420`, `EBCDIC-CP-AR1`).
- **Important symbols/config:** Includes Arabic letters plus many Arabic Presentation Forms (`FE..`) and lam-alef ligatures (`FEF5`..`FEFC`), plus Arabic-Indic digits.
- **Dependencies/integration:** Needed for legacy Arabic EBCDIC text where shaping forms are encoded directly.
- **Risks/study notes:** Presentation-form encoding is fragile in modern Unicode workflows (normalization, shaping engines, bidi handling).

### IBM423
- **Purpose:** Greek EBCDIC (`CP423`, `EBCDIC-CP-GR`).
- **Important symbols/config:** Upper/lower Greek alphabet plus tonos/dialytika variants intermixed with Latin and symbols.
- **Dependencies/integration:** Greek mainframe interoperability for SBCS text.
- **Risks/study notes:** Tonos/dialytika coverage is nontrivial; verify round-trip behavior for polytonic-like edge cases.

### IBM424
- **Purpose:** Hebrew EBCDIC (`CP424`, `EBCDIC-CP-HE`).
- **Important symbols/config:** Hebrew alphabet (including final forms) mapped into printable EBCDIC slots; mixed with Latin/symbol bytes.
- **Dependencies/integration:** Legacy Hebrew data conversion path.
- **Risks/study notes:** RTL/bidi behavior is outside charmap itself; conversions can be byte-correct but visually wrong without bidi-aware rendering.

### IBM437
- **Purpose:** Original DOS/OEM US code page (`CP437`).
- **Important symbols/config:** ASCII base + extended block with box-drawing, block elements, Greek/math symbols.
- **Dependencies/integration:** Common fallback for old DOS assets, firmware text UIs, and art files.
- **Risks/study notes:** High mojibake risk when interpreted as Latin-1/Windows-1252/UTF-8; box-drawing fidelity depends on font support.

### IBM500
- **Purpose:** General Western EBCDIC (`CP500`, BE/CH aliases).
- **Important symbols/config:** Full control-plane mapping and broad Latin accented set; acts as a common “base” Western EBCDIC repertoire.
- **Dependencies/integration:** Frequent default in IBM host conversion stacks.
- **Risks/study notes:** Looks similar to CP037/285/etc. but punctuation and national character slots differ.

### IBM850
- **Purpose:** DOS multilingual Latin code page (`CP850`).
- **Important symbols/config:** ASCII + extended Latin accents, line-drawing, and symbol/math set; more Western-European coverage than CP437.
- **Dependencies/integration:** Used for DOS-era Western Europe text and terminal compatibility.
- **Risks/study notes:** Confusion with CP437 is common; same bytes can map to different glyphs in upper half.

### IBM851
- **Purpose:** DOS Greek code page (`CP851`).
- **Important symbols/config:** Combines CP437-style graphics with extensive Greek uppercase/lowercase and tonos variants.
- **Dependencies/integration:** Legacy Greek DOS conversion support.
- **Risks/study notes:** Incomplete compatibility with modern Greek orthography expectations; verify tonos/dialytika round-trip.

### IBM852
- **Purpose:** DOS Central/Eastern European Latin (`CP852`).
- **Important symbols/config:** Supports many CE diacritics (Polish/Czech/Slovak/Hungarian/Croatian-related letters) plus DOS box-drawing.
- **Dependencies/integration:** Essential for legacy CE text files and console data.
- **Risks/study notes:** Often confused with Windows-1250; upper-half bytes differ significantly.

### IBM855
- **Purpose:** DOS Cyrillic code page (`CP855`).
- **Important symbols/config:** Cyrillic uppercase/lowercase coverage mixed with DOS graphics and symbols.
- **Dependencies/integration:** Legacy Cyrillic DOS/mainframe interchange scenarios.
- **Risks/study notes:** Competes with other Cyrillic pages (866, KOI8 variants, 1251); misdetection is common.

### IBM856
- **Purpose:** DOS Hebrew code page (`CP856`) with partial sparse mapping.
- **Important symbols/config:** ASCII base, Hebrew letter block in `0x80` range, many gaps/undefined positions, DOS graphics subset.
- **Dependencies/integration:** Niche compatibility for old Hebrew DOS data.
- **Risks/study notes:** Sparse table and unusual control mappings make strict conversion/error handling important; expect undefined-byte failures.

