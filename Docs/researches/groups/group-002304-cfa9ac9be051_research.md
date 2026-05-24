### `sources/base-system/glibc/iconvdata/ibm1025.h`
- **Purpose/role:** Static bidirectional mapping tables for IBM1025 single-byte charset used by glibc `iconv` modules.
- **Key symbols/config/deps:** `to_ucs4[256]`, `from_idx[]` gap ranges, `from_ucs4[]` reverse map; depends on `stdint.h` and `struct gap` contract from the shared 8-bit converter templates.
- **Risks/study notes:** Cyrillic-heavy page (`U+0401..U+045F`, `U+2116`) with non-contiguous reverse ranges; `from_ucs4` contains `0x00` placeholders for unmappable entries, so reverse conversion behavior depends on hole handling in caller.

### `sources/base-system/glibc/iconvdata/ibm1026.c`
- **Purpose/role:** Thin converter definition unit wiring IBM1026 tables into glibc `iconv`.
- **Key symbols/config/deps:** `TABLES <ibm1026.h>`, `CHARSET_NAME "IBM1026//"`, `HAS_HOLES 1`, includes `<8bit-gap.c>`.
- **Risks/study notes:** Correctness is almost entirely data-driven by `ibm1026.h`; wrong `HAS_HOLES` would change failure/mapping semantics for undefined bytes.

### `sources/base-system/glibc/iconvdata/ibm1046.c`
- **Purpose/role:** Registers IBM1046 conversion using shared 8-bit gap converter.
- **Key symbols/config/deps:** `TABLES <ibm1046.h>`, `CHARSET_NAME "IBM1046//"`, `HAS_HOLES 1`, include `<8bit-gap.c>`.
- **Risks/study notes:** Any discrepancy between header table holes and `HAS_HOLES` can break reverse lookup/error behavior.

### `sources/base-system/glibc/iconvdata/ibm1046.h`
- **Purpose/role:** Data tables for IBM1046 ↔ UCS4 conversion.
- **Key symbols/config/deps:** `to_ucs4`, `from_idx`, `from_ucs4`; includes many Arabic letters/presentation forms (`U+FE70..U+FEFC`), Arabic punctuation/digits, and box-drawing symbols.
- **Risks/study notes:** Multiple visually related Arabic forms map distinctly; reverse table includes repeats/`0x00` gaps and requires careful verification against canonical IBM1046 mapping specs.

### `sources/base-system/glibc/iconvdata/ibm1047.c`
- **Purpose/role:** IBM1047 converter binding unit.
- **Key symbols/config/deps:** Includes `<ibm1047.h>` directly, sets `CHARSET_NAME "IBM1047//"`, `HAS_HOLES 1`, and uses `<8bit-generic.c>` (not gap variant).
- **Risks/study notes:** Different template (`8bit-generic.c`) means behavior may differ from gap-based modules; audits should compare template expectations vs header layout.

### `sources/base-system/glibc/iconvdata/ibm1097.c`
- **Purpose/role:** IBM1097 conversion module declaration.
- **Key symbols/config/deps:** `TABLES <ibm1097.h>`, `CHARSET_NAME "IBM1097//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Declared fully defined byte space; missing reverse entries would indicate data corruption rather than expected holes.

### `sources/base-system/glibc/iconvdata/ibm1097.h`
- **Purpose/role:** IBM1097 conversion tables, largely Arabic/Persian-script oriented.
- **Key symbols/config/deps:** Standard trio (`to_ucs4`, `from_idx`, `from_ucs4`); ranges include Arabic block plus presentation forms and some private-use code points (`U+F8F9..U+F8FB`, `U+FBxx`).
- **Risks/study notes:** Presence of contextual/presentation forms and PUA values can create normalization/interoperability issues outside legacy workflows.

### `sources/base-system/glibc/iconvdata/ibm1112.c`
- **Purpose/role:** Binds IBM1112 charset data into glibc `iconv`.
- **Key symbols/config/deps:** `TABLES <ibm1112.h>`, `CHARSET_NAME "IBM1112//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** No-hole declaration implies every byte should map; table audits should focus on linguistic correctness, not missing entries.

### `sources/base-system/glibc/iconvdata/ibm1112.h`
- **Purpose/role:** IBM1112 map tables for extended Latin/East-European repertoire.
- **Key symbols/config/deps:** Uses `to_ucs4`, `from_idx`, `from_ucs4`; includes Baltic/Slavic letters and punctuation like smart quotes.
- **Risks/study notes:** Reverse map has many non-ASCII letters with potential round-trip ambiguity across nearby code pages; regression tests should include locale-specific letters and punctuation.

### `sources/base-system/glibc/iconvdata/ibm1122.c`
- **Purpose/role:** Converter wrapper for IBM1122.
- **Key symbols/config/deps:** `TABLES <ibm1122.h>`, `CHARSET_NAME "IBM1122//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Full mapping expected; operational bugs typically come from wrong table data, not template logic.

### `sources/base-system/glibc/iconvdata/ibm1122.h`
- **Purpose/role:** IBM1122 mapping data (Latin repertoire with locale-specific swaps).
- **Key symbols/config/deps:** Standard mapping arrays; `from_idx` includes sparse extension ranges and `U+203E`, plus many accented letters and symbols.
- **Risks/study notes:** `from_ucs4` has `0x00` placeholders despite `HAS_HOLES 0` in wrapper, indicating reverse-only gaps/aliases that deserve focused round-trip tests.

### `sources/base-system/glibc/iconvdata/ibm1123.c`
- **Purpose/role:** IBM1123 converter registration unit.
- **Key symbols/config/deps:** `TABLES <ibm1123.h>`, `CHARSET_NAME "IBM1123//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Mismatch risk mainly between wrapper flags and header reverse gaps.

### `sources/base-system/glibc/iconvdata/ibm1123.h`
- **Purpose/role:** IBM1123 (Cyrillic) conversion tables.
- **Key symbols/config/deps:** Includes `U+0401..U+045F`, plus `U+0490/U+0491` and `U+2116`; uses gap-indexed reverse ranges.
- **Risks/study notes:** Similar to IBM1025 but with additional glyphs; verify compatibility boundaries when migrating between close Cyrillic IBM pages.

### `sources/base-system/glibc/iconvdata/ibm1124.c`
- **Purpose/role:** Wrapper module for IBM1124 conversion.
- **Key symbols/config/deps:** `TABLES <ibm1124.h>`, `CHARSET_NAME "IBM1124//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** As a full-map page, data drift in header is the primary risk.

### `sources/base-system/glibc/iconvdata/ibm1124.h`
- **Purpose/role:** IBM1124 mapping table with full 0x00–0xFF definitions.
- **Key symbols/config/deps:** `to_ucs4` maps low bytes mostly identity/control, high bytes to Cyrillic and a few symbols; reverse via `from_idx`/`from_ucs4`.
- **Risks/study notes:** This table is structurally cleaner than many EBCDIC pages; use as a baseline when comparing Cyrillic Euro/non-Euro variants.

### `sources/base-system/glibc/iconvdata/ibm1129.c`
- **Purpose/role:** IBM1129 converter binding.
- **Key symbols/config/deps:** `TABLES <ibm1129.h>`, `CHARSET_NAME "IBM1129//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Locale-heavy charset; regression coverage should include combining marks and precomposed forms.

### `sources/base-system/glibc/iconvdata/ibm1129.h`
- **Purpose/role:** IBM1129 data tables (Latin + Vietnamese-related repertoire).
- **Key symbols/config/deps:** Contains precomposed Latin letters plus combining marks (`U+0300`, `U+0301`, `U+0303`, `U+0309`, `U+0323`) and dong sign `U+20AB`.
- **Risks/study notes:** Combining marks in a single-byte page are unusual and can cause normalization surprises; test canonical-equivalence behavior in downstream software.

### `sources/base-system/glibc/iconvdata/ibm1130.c`
- **Purpose/role:** Converter wrapper for IBM1130.
- **Key symbols/config/deps:** `TABLES <ibm1130.h>`, `CHARSET_NAME "IBM1130//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Similar risk profile to IBM1129; differences are byte placements.

### `sources/base-system/glibc/iconvdata/ibm1130.h`
- **Purpose/role:** IBM1130 mapping tables (another Vietnamese-capable layout).
- **Key symbols/config/deps:** Same pattern arrays; includes combining marks and `U+20AB`, but byte assignments differ from IBM1129.
- **Risks/study notes:** Cross-page confusion with IBM1129 is likely; conversion tests must use exact code-page name, not “close enough” assumptions.

### `sources/base-system/glibc/iconvdata/ibm1132.c`
- **Purpose/role:** IBM1132 wrapper module.
- **Key symbols/config/deps:** `TABLES <ibm1132.h>`, `CHARSET_NAME "IBM1132//"`, `HAS_HOLES 1`, include `<8bit-gap.c>`.
- **Risks/study notes:** Hole-enabled page; undefined bytes should be validated for proper `iconv` error path behavior.

### `sources/base-system/glibc/iconvdata/ibm1132.h`
- **Purpose/role:** IBM1132 mapping table with Lao script content.
- **Key symbols/config/deps:** `to_ucs4` includes many `U+0E8x..U+0EDx` code points and visible missing slots; reverse map compacted through broad Lao ranges.
- **Risks/study notes:** Sparse byte definitions plus script-specific letters/digits increase chance of invalid-byte handling bugs and uneven round-tripping.

### `sources/base-system/glibc/iconvdata/ibm1133.c`
- **Purpose/role:** IBM1133 converter wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1133.h>`, `CHARSET_NAME "IBM1133//"`, `HAS_HOLES 1`, include `<8bit-gap.c>`.
- **Risks/study notes:** Same wrapper semantics as IBM1132, with distinct byte mapping data in header.

### `sources/base-system/glibc/iconvdata/ibm1133.h`
- **Purpose/role:** IBM1133 mapping table (Lao-related variant with different layout strategy).
- **Key symbols/config/deps:** Fully explicit arrays with large identity/control zone plus Lao block mapped at higher bytes; reverse map includes many direct identity entries.
- **Risks/study notes:** Coexistence of identity zones and sparse script zones can hide subtle mistakes in reverse indexing; test both ASCII-like and Lao ranges.

### `sources/base-system/glibc/iconvdata/ibm1137.c`
- **Purpose/role:** IBM1137 conversion wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1137.h>`, `CHARSET_NAME "IBM1137//"`, `HAS_HOLES 1`, include `<8bit-gap.c>`.
- **Risks/study notes:** Hole-aware config is important because script table is sparse in places.

### `sources/base-system/glibc/iconvdata/ibm1137.h`
- **Purpose/role:** IBM1137 mapping data centered on Devanagari.
- **Key symbols/config/deps:** Includes Devanagari letters/signs (`U+0901..U+0970`) plus ZWNJ/ZWJ (`U+200C/U+200D`), with gap-based reverse indexing.
- **Risks/study notes:** Complex script signs and join controls are sensitive to text rendering pipelines; round-trip conversion is not enough to guarantee visual/linguistic correctness.

### `sources/base-system/glibc/iconvdata/ibm1140.c`
- **Purpose/role:** Wrapper for IBM1140 (Euro-updated EBCDIC family member).
- **Key symbols/config/deps:** `TABLES <ibm1140.h>`, `CHARSET_NAME "IBM1140//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Euro variants are usually near-clones of older pages; byte-level diffing against base page is the fastest validation method.

### `sources/base-system/glibc/iconvdata/ibm1140.h`
- **Purpose/role:** IBM1140 full mapping tables (Latin EBCDIC with Euro).
- **Key symbols/config/deps:** Standard arrays; high-byte map includes `U+20AC`, with dense Latin-1 coverage.
- **Risks/study notes:** Main operational risk is confusing IBM1140 with similar 114x variants where a few national characters differ.

### `sources/base-system/glibc/iconvdata/ibm1141.c`
- **Purpose/role:** IBM1141 converter module glue.
- **Key symbols/config/deps:** `TABLES <ibm1141.h>`, `CHARSET_NAME "IBM1141//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** National variant differences are subtle; wrapper itself is straightforward.

### `sources/base-system/glibc/iconvdata/ibm1141.h`
- **Purpose/role:** IBM1141 mapping tables (Euro + locale-specific Latin swaps).
- **Key symbols/config/deps:** Dense map with `U+20AC`; several punctuation/diacritic positions differ from IBM1140.
- **Risks/study notes:** Locale-specific symbol placements (`@`, brackets, umlaut-related letters) are easy to mis-assume from neighboring pages.

### `sources/base-system/glibc/iconvdata/ibm1142.c`
- **Purpose/role:** IBM1142 wrapper definition.
- **Key symbols/config/deps:** `TABLES <ibm1142.h>`, `CHARSET_NAME "IBM1142//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Correct page selection at runtime is critical because wrappers are structurally identical across 114x family.

### `sources/base-system/glibc/iconvdata/ibm1142.h`
- **Purpose/role:** IBM1142 mapping data (Euro variant with regional substitutions).
- **Key symbols/config/deps:** Uses standard map arrays and includes `U+20AC`; compares closely with other 114x but with unique bracket/symbol placements.
- **Risks/study notes:** Inter-page migration can silently alter punctuation/letter bytes while still producing valid Unicode.

### `sources/base-system/glibc/iconvdata/ibm1143.c`
- **Purpose/role:** IBM1143 converter wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1143.h>`, `CHARSET_NAME "IBM1143//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** No custom logic; quality depends on header data and alias resolution in iconv registry.

### `sources/base-system/glibc/iconvdata/ibm1143.h`
- **Purpose/role:** IBM1143 mapping table (another national EBCDIC Euro variant).
- **Key symbols/config/deps:** `to_ucs4`/`from_idx`/`from_ucs4` with `U+20AC` and Latin repertoire.
- **Risks/study notes:** Near-duplicate structure to IBM1142/1141; verify exact differences with script-assisted diffs, not visual scanning.

### `sources/base-system/glibc/iconvdata/ibm1144.c`
- **Purpose/role:** IBM1144 wrapper module.
- **Key symbols/config/deps:** `TABLES <ibm1144.h>`, `CHARSET_NAME "IBM1144//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Low implementation risk; high risk of wrong charset choice by callers.

### `sources/base-system/glibc/iconvdata/ibm1144.h`
- **Purpose/role:** IBM1144 data tables with Euro support.
- **Key symbols/config/deps:** Standard 256-entry forward/reverse mappings; includes `U+20AC`.
- **Risks/study notes:** National-character relocations are significant for legacy data; add corpus tests from target locale before page substitution.

### `sources/base-system/glibc/iconvdata/ibm1145.c`
- **Purpose/role:** IBM1145 converter registration wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1145.h>`, `CHARSET_NAME "IBM1145//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Template-driven behavior; correctness bound to mapping table consistency.

### `sources/base-system/glibc/iconvdata/ibm1145.h`
- **Purpose/role:** IBM1145 Euro-variant mapping data.
- **Key symbols/config/deps:** Standard mapping arrays, Euro at one mapped byte, locale-specific Latin symbol positions.
- **Risks/study notes:** Very similar to IBM114x neighbors; mistaken substitutions can preserve readability but corrupt byte-for-byte round trips.

### `sources/base-system/glibc/iconvdata/ibm1146.c`
- **Purpose/role:** IBM1146 converter wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1146.h>`, `CHARSET_NAME "IBM1146//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Standard risks for data-only wrappers.

### `sources/base-system/glibc/iconvdata/ibm1146.h`
- **Purpose/role:** IBM1146 mapping tables (Euro-enabled national EBCDIC layout).
- **Key symbols/config/deps:** Dense Latin mapping with `U+20AC`, standard reverse gap table.
- **Risks/study notes:** Byte placements for symbols like brackets/tilde vary from adjacent pages; watch for configuration drift.

### `sources/base-system/glibc/iconvdata/ibm1147.c`
- **Purpose/role:** IBM1147 converter binding.
- **Key symbols/config/deps:** `TABLES <ibm1147.h>`, `CHARSET_NAME "IBM1147//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Module relies entirely on table data; no algorithmic complexity here.

### `sources/base-system/glibc/iconvdata/ibm1147.h`
- **Purpose/role:** IBM1147 mapping table with Euro replacement.
- **Key symbols/config/deps:** Standard arrays and `U+20AC`; frequent relocations of punctuation and locale-specific letters.
- **Risks/study notes:** Reverse map contains aliases/overlaps typical of EBCDIC pages; test round-trip and selected one-way conversions.

### `sources/base-system/glibc/iconvdata/ibm1148.c`
- **Purpose/role:** IBM1148 converter wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1148.h>`, `CHARSET_NAME "IBM1148//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Same generic wrapper pattern as other 114x files.

### `sources/base-system/glibc/iconvdata/ibm1148.h`
- **Purpose/role:** IBM1148 Euro-page mapping data.
- **Key symbols/config/deps:** `to_ucs4` and reverse tables include Latin-1 style repertoire plus Euro code point.
- **Risks/study notes:** Similar appearance to IBM1140 can mask meaningful regional differences in a few code positions.

### `sources/base-system/glibc/iconvdata/ibm1149.c`
- **Purpose/role:** IBM1149 wrapper module.
- **Key symbols/config/deps:** `TABLES <ibm1149.h>`, `CHARSET_NAME "IBM1149//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** As above, data correctness is key.

### `sources/base-system/glibc/iconvdata/ibm1149.h`
- **Purpose/role:** IBM1149 mapping tables (Euro + Latin/Nordic-ish variant placements).
- **Key symbols/config/deps:** Standard forward/reverse arrays with `U+20AC`; includes distinct placements for `Þ/þ`, `Æ/æ`, `Ð/ð`, etc.
- **Risks/study notes:** National letters differ sharply from nearby pages; mislabeling can corrupt names/words even when ASCII stays intact.

### `sources/base-system/glibc/iconvdata/ibm1153.c`
- **Purpose/role:** IBM1153 converter wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1153.h>`, `CHARSET_NAME "IBM1153//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Wrapper is routine; validation target is table fidelity.

### `sources/base-system/glibc/iconvdata/ibm1153.h`
- **Purpose/role:** IBM1153 mapping tables for Central/Eastern European Latin repertoire.
- **Key symbols/config/deps:** Includes many diacritic letters (`U+0100..U+017E`) and combining-ish modifier symbols (`U+02C7`, `U+02D8..U+02DD`) plus Euro.
- **Risks/study notes:** High density of similar accented characters raises confusion risk; use language-specific golden text for tests, not synthetic alphabets only.

### `sources/base-system/glibc/iconvdata/ibm1154.c`
- **Purpose/role:** IBM1154 wrapper module.
- **Key symbols/config/deps:** `TABLES <ibm1154.h>`, `CHARSET_NAME "IBM1154//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Euro-Cyrillic variant; wrapper itself straightforward.

### `sources/base-system/glibc/iconvdata/ibm1154.h`
- **Purpose/role:** IBM1154 table data (Cyrillic family with Euro update).
- **Key symbols/config/deps:** Similar to IBM1025/1123 style Cyrillic map with added `U+20AC`; reverse ranges include `U+0401..U+045F`, `U+2116`.
- **Risks/study notes:** Small delta vs non-Euro predecessor can produce silent monetary-symbol corruption if wrong page is used.

### `sources/base-system/glibc/iconvdata/ibm1155.c`
- **Purpose/role:** IBM1155 converter wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1155.h>`, `CHARSET_NAME "IBM1155//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Identical wrapper pattern; table is the only variable.

### `sources/base-system/glibc/iconvdata/ibm1155.h`
- **Purpose/role:** IBM1155 mapping tables (Turkish-focused Latin variant with Euro).
- **Key symbols/config/deps:** Includes Turkish-specific letters (`İ/ı`, `Ş/ş`, `Ğ/ğ`) and `U+20AC`.
- **Risks/study notes:** Turkish casing-sensitive letters are a common failure point in legacy conversions; verify with locale-aware casefold/collation scenarios.

### `sources/base-system/glibc/iconvdata/ibm1156.c`
- **Purpose/role:** IBM1156 wrapper module.
- **Key symbols/config/deps:** `TABLES <ibm1156.h>`, `CHARSET_NAME "IBM1156//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Data-only behavior; low code complexity.

### `sources/base-system/glibc/iconvdata/ibm1156.h`
- **Purpose/role:** IBM1156 mapping tables (Baltic/East-European set with Euro).
- **Key symbols/config/deps:** Latin extended letters similar to IBM1112 family plus `U+20AC`; uses sparse `from_idx` ranges for non-ASCII blocks.
- **Risks/study notes:** Very close to related pages; incorrect page aliasing causes subtle accent corruption rather than hard failures.

### `sources/base-system/glibc/iconvdata/ibm1157.c`
- **Purpose/role:** IBM1157 wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1157.h>`, `CHARSET_NAME "IBM1157//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Standard wrapper risks only.

### `sources/base-system/glibc/iconvdata/ibm1157.h`
- **Purpose/role:** IBM1157 mapping data (another Euro + regional Latin arrangement).
- **Key symbols/config/deps:** Includes `U+20AC` and locale-specific symbol relocation (`@`, brackets, tildes, accented letters) with full 256-byte mapping.
- **Risks/study notes:** Byte positions differ from IBM1156/114x despite similar character inventory; migration needs explicit per-byte diff validation.

### `sources/base-system/glibc/iconvdata/ibm1158.c`
- **Purpose/role:** IBM1158 converter wrapper.
- **Key symbols/config/deps:** `TABLES <ibm1158.h>`, `CHARSET_NAME "IBM1158//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Same template-driven pattern.

### `sources/base-system/glibc/iconvdata/ibm1158.h`
- **Purpose/role:** IBM1158 mapping table (Cyrillic + Euro variant).
- **Key symbols/config/deps:** Similar core to IBM1123/1154 with `U+0490/U+0491`, `U+2116`, and `U+20AC`; reverse map uses segmented gaps.
- **Risks/study notes:** Distinguish carefully from non-Euro Cyrillic pages to avoid monetary-symbol mismatch and potential alias confusion.

### `sources/base-system/glibc/iconvdata/ibm1160.c`
- **Purpose/role:** Wrapper unit registering IBM1160 charset converter.
- **Key symbols/config/deps:** `TABLES <ibm1160.h>`, `CHARSET_NAME "IBM1160//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Risks/study notes:** Header contents were not included in this work item, so only wrapper-level assessment is possible; next step is reviewing `ibm1160.h` for script coverage and reverse-map integrity.
