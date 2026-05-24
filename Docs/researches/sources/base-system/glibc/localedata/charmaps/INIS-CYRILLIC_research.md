# Research: sources/base-system/glibc/localedata/charmaps/INIS-CYRILLIC

Source group: `group-002378-aac464a71513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/charmaps/IEC_P27-1`
- **Purpose:** 8-bit scientific/technical charset (`ISO-IR-143`) with ASCII + C1 controls + math/logic/Greek-heavy symbols.
- **Key symbols/config:** `<code_set_name> IEC_P27-1`, ECMA-sourced, dense mappings in `0xA0-0xFF` (set theory, arrows, Greek, Hebrew Alef).
- **Dependencies:** glibc charmap parser (`CHARMAP` grammar) and Unicode codepoint mapping.
- **Integration role:** legacy decoding/encoding target for historical technical text data.
- **Risks:** uncommon charset; semantic confusables (multiple approximate-equality symbols), legacy bracket codepoints (`U2329/U232A`).
- **Study notes:** Compare with ISO-8859 families to see how this map prioritizes mathematics over language coverage.

### `sources/base-system/glibc/localedata/charmaps/INIS`
- **Purpose:** INIS basic set (`ISO-IR-49`) for constrained interchange.
- **Key symbols/config:** very sparse printable repertoire; many byte values intentionally unmapped.
- **Dependencies:** ECMA registry mapping as referenced.
- **Integration role:** supports strict legacy datasets that depend on INIS byte semantics.
- **Risks:** data loss when transcoding from richer encodings due to heavy symbol omissions.
- **Study notes:** Useful example of “subset encoding” behavior in locale tooling.

### `sources/base-system/glibc/localedata/charmaps/INIS-8`
- **Purpose:** 8-bit INIS variant (`ISO-IR-50`) with technical glyph substitutions.
- **Key symbols/config:** limited printable slots map to Greek letters, super/subscripts, arrow/integral, and one Katakana (`U30EB`).
- **Dependencies:** ECMA registry; strict charmap parsing.
- **Integration role:** compatibility path for narrow scientific legacy corpora.
- **Risks:** extreme sparsity; many bytes undefined; round-trip conversion is fragile.
- **Study notes:** Demonstrates non-contiguous assignment patterns in legacy standards.

### `sources/base-system/glibc/localedata/charmaps/INIS-CYRILLIC`
- **Purpose:** INIS Cyrillic variant (`ISO-IR-51`) combining Cyrillic, Greek, and math.
- **Key symbols/config:** Cyrillic occupies much of `0x40-0x7E`; punctuation slots repurposed.
- **Dependencies:** ECMA registry mapping.
- **Integration role:** enables decoding of INIS content with Cyrillic script requirements.
- **Risks:** visual confusion vs ASCII due to repurposed code positions.
- **Study notes:** Good case for testing converter correctness on mixed script + symbol maps.

### `sources/base-system/glibc/localedata/charmaps/INVARIANT`
- **Purpose:** ISO-IR-170 “invariant” subset intended to stay stable across code systems.
- **Key symbols/config:** conservative ASCII-like subset; many punctuation characters intentionally absent.
- **Dependencies:** charmap parser only (no external WIDTH block).
- **Integration role:** fallback safe character repertoire for interchange contracts.
- **Risks:** limited expressiveness; easy to break assumptions in software expecting full ASCII punctuation.
- **Study notes:** Useful baseline for “portable character subset” discussions.

### `sources/base-system/glibc/localedata/charmaps/ISIRI-3342`
- **Purpose:** Iranian standard encoding (1993) for Persian/Arabic text.
- **Key symbols/config:** ASCII in `0x00-0x7F`; Persian-oriented second half with `ZWNJ/ZWJ`, Persian digits, Arabic letters/diacritics.
- **Dependencies:** standard mapping plus file-specific compatibility notes from authors.
- **Integration role:** legacy Persian data migration and compatibility decoding.
- **Risks:** duplicate Unicode controls mapped at both halves (`0x00..0x1F` and `0x80..0x9F`), compatibility-only mappings, bidi/joining pitfalls.
- **Study notes:** Pay attention to explicit author warning that Persian-side Unicode equivalents are compatibility-oriented.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-1`
- **Purpose:** Latin-1 (`ISO-IR-100`) foundational Western European 8-bit charset.
- **Key symbols/config:** rich alias set (`LATIN1`, `CP819`, etc.); full `0xA0-0xFF` Latin repertoire; includes `WIDTH` table (all printable width 1).
- **Dependencies:** ECMA registry canonical mapping.
- **Integration role:** common legacy default for single-byte Western text.
- **Risks:** confusion with Windows-1252 for `0x80-0x9F`; no Euro sign.
- **Study notes:** reference baseline when comparing later revisions (`ISO-8859-15`).

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-10`
- **Purpose:** Latin-6 for Nordic/Baltic/Sami coverage.
- **Key symbols/config:** aliases `L6/LATIN6`; adds macrons/ogoneks/eng and Nordic-specific letters.
- **Dependencies:** ECMA registry.
- **Integration role:** regional legacy encoding support where Latin-1 is insufficient.
- **Risks:** often misidentified as ISO-8859-1/4; conversion mismatch harms minority-language letters.
- **Study notes:** compare with ISO-8859-4/13 for Baltic overlap and divergences.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-11`
- **Purpose:** Thai single-byte set (8859 family Thai member).
- **Key symbols/config:** Thai letters/digits in upper half; `WIDTH` marks Thai combining marks as zero-width.
- **Dependencies:** glibc width handling is critical for terminal/cell rendering.
- **Integration role:** legacy Thai text decoding and collation pipelines.
- **Risks:** display misalignment if width rules ignored; confusion with TIS-620/Windows-874 behavior.
- **Study notes:** important example of charmap + WIDTH interplay for combining scripts.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-13`
- **Purpose:** Latin-7 for Baltic languages.
- **Key symbols/config:** auto-generated from charDB; includes Baltic letters plus quotation mark variants.
- **Dependencies:** charDB generation provenance noted in header.
- **Integration role:** Baltic legacy text interoperability.
- **Risks:** punctuation differences vs neighboring Latin sets can cause silent mojibake.
- **Study notes:** good to diff against ISO-8859-4 and Windows Baltic code pages.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-14`
- **Purpose:** Latin-8 for Celtic language support.
- **Key symbols/config:** dotted consonants and W/Y diacritic coverage; auto-generated from charDB.
- **Dependencies:** charDB-derived mapping.
- **Integration role:** enables older Gaelic/Welsh text handling.
- **Risks:** very niche usage; toolchains may lack robust test coverage.
- **Study notes:** inspect for language-specific additions not present in Latin-1/15.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-15`
- **Purpose:** Latin-9 update to Latin-1 with Euro-era adjustments.
- **Key symbols/config:** adds `U20AC`, `OE/oe`, `Š/š`, `Ž/ž`, `Ÿ`; auto-generated from charDB.
- **Dependencies:** depends on strict byte substitutions relative to ISO-8859-1.
- **Integration role:** common legacy bridge for Western European text with Euro sign.
- **Risks:** often mislabeled as ISO-8859-1; affected bytes differ and can corrupt text.
- **Study notes:** key migration pair: 8859-1 ↔ 8859-15.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-16`
- **Purpose:** Latin-10 for Southeastern/Central European languages.
- **Key symbols/config:** includes Romanian comma-below letters and Euro sign; aliases include `L10`.
- **Dependencies:** charDB-generated mapping.
- **Integration role:** single-byte support for Romanian and neighboring orthographies.
- **Risks:** historical cedilla/comma-below confusion (`Ș/Ț` variants) in legacy data.
- **Study notes:** validate normalization and font behavior during Unicode conversion.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-2`
- **Purpose:** Latin-2 (Central/Eastern European).
- **Key symbols/config:** ECMA canonical map; dense diacritic coverage for Slavic languages.
- **Dependencies:** registry-based mapping + aliases (`LATIN2`, `L2`).
- **Integration role:** broad legacy CE text compatibility.
- **Risks:** common mix-ups with Windows-1250 and ISO-8859-1.
- **Study notes:** baseline single-byte CE encoding for comparative tests.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-3`
- **Purpose:** Latin-3 (South European/Maltese/Turkish historical).
- **Key symbols/config:** includes dotted/dotless variants and specific H/G/J extensions; some upper-half sparsity.
- **Dependencies:** ECMA registry.
- **Integration role:** legacy niche regional documents.
- **Risks:** sparse adoption; incorrect autodetection likely.
- **Study notes:** inspect undefined/special positions when designing robust fallback behavior.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-4`
- **Purpose:** Latin-4 (Baltic + Greenlandic/Sami elements).
- **Key symbols/config:** includes `ENG`, macron/ogonek set, Baltic letters.
- **Dependencies:** ECMA mapping, aliases `LATIN4/L4`.
- **Integration role:** predecessor to newer Baltic-targeted sets.
- **Risks:** replaced in many environments by ISO-8859-13; interoperability drift.
- **Study notes:** useful to study evolution path from Latin-4 to Latin-7.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-5`
- **Purpose:** Cyrillic single-byte standard.
- **Key symbols/config:** full Cyrillic block plus language-specific variants and `NUMERO SIGN`.
- **Dependencies:** ECMA registry.
- **Integration role:** legacy Cyrillic text and protocol compatibility.
- **Risks:** confusion with KOI8-R/Windows-1251; mixed-corpus decoding errors.
- **Study notes:** conversion tests should include Serbian/Ukrainian-specific letters.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-6`
- **Purpose:** Arabic single-byte standard (basic repertoire).
- **Key symbols/config:** sparse upper half with Arabic letters/diacritics; `WIDTH` marks diacritics (`U064B..U0652`) as zero-width.
- **Dependencies:** ECMA registry + width handling.
- **Integration role:** legacy Arabic data support where no shaping is encoded.
- **Risks:** no contextual shaping in encoding; bidi/rendering must be handled externally.
- **Study notes:** critical distinction between encoded code points and display shaping engine responsibilities.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-7`
- **Purpose:** Greek single-byte standard.
- **Key symbols/config:** Greek alphabet with tonos/dialytika forms; includes Euro and drachma sign.
- **Dependencies:** ECMA mapping, multiple aliases (`GREEK`, `ELOT_928`).
- **Integration role:** legacy Greek text interoperability.
- **Risks:** version-era differences (1987 vs later) can affect expectations.
- **Study notes:** verify accent handling and final sigma behavior after Unicode round-trip.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-8`
- **Purpose:** Hebrew single-byte standard.
- **Key symbols/config:** Hebrew letters mapped in `0xE0-0xFA`; includes `LRM/RLM` with zero width in `WIDTH`.
- **Dependencies:** ECMA registry plus bidi mark width handling.
- **Integration role:** legacy Hebrew (largely visual-order-era) data decoding.
- **Risks:** limited Hebrew punctuation/niqqud; bidi behavior heavily context-dependent.
- **Study notes:** always test with explicit directionality marks and modern Unicode bidi algorithms.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-9`
- **Purpose:** Latin-5 (Turkish-focused update of Latin-1).
- **Key symbols/config:** swaps Icelandic letters for Turkish `Ğ/ğ`, `İ/ı`, `Ş/ş`.
- **Dependencies:** ECMA canonical mapping.
- **Integration role:** legacy Turkish text compatibility.
- **Risks:** mis-decoding as Latin-1 is common and visibly destructive.
- **Study notes:** compare directly with ISO-8859-1 byte differences for migration scripts.

### `sources/base-system/glibc/localedata/charmaps/ISO-8859-9E`
- **Purpose:** Extended Latin-5 style map (version 1.2) for additional Turkic/Caucasus usage.
- **Key symbols/config:** adds letters like schwa/barred-o and extra caron/breve forms; includes Euro.
- **Dependencies:** local file spec (no ECMA alias block shown), charmap parser only.
- **Integration role:** specialized legacy interoperability where standard Latin-5 is insufficient.
- **Risks:** non-mainstream standard; weak external tooling support and detection.
- **Study notes:** treat as custom/extended repertoire; require explicit encoding labels in pipelines.

### `sources/base-system/glibc/localedata/charmaps/ISO-IR-197`
- **Purpose:** Proposed Northern Sami charset (explicitly marked superseded by WS2).
- **Key symbols/config:** CP1252-like punctuation in `0x80-0x9F` plus Sami letters in `0xA1+`; detailed provenance comments.
- **Dependencies:** source URL/author metadata in header; parsed as standard charmap.
- **Integration role:** archival compatibility for historical Sami-encoded material.
- **Risks:** obsolete/superseded status; likely low ecosystem support and ambiguous detection.
- **Study notes:** valuable for historical charset evolution analysis, not for new data production.

