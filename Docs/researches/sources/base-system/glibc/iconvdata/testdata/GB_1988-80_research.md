# Research: sources/base-system/glibc/iconvdata/testdata/GB_1988-80

Source group: `group-002317-9d90b64d8162`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/testdata/GBK`
- **Purpose:** GBK-encoded source corpus used as iconv test input bytes.
- **Important symbols/config:** Starts with ASCII, then large GBK double-byte space; many cells render as `�` in UTF-8 viewers, and some explicit marker tokens appear (`A8BC`, `A8BF`, `A989`…`A995`, `FE50`…`FEA0`).
- **Integration/risks/study notes:** Paired with `GBK..UTF8`; high risk of misreading because this file is byte-oriented and display-dependent. Validate with hex/byte-level tools when analyzing failures.

### `sources/base-system/glibc/iconvdata/testdata/GBK..UTF8`
- **Purpose:** Expected UTF-8 decode result for the `GBK` byte corpus.
- **Important symbols/config:** Contains very broad Unicode coverage (CJK ideographs, punctuation, fullwidth forms, kana, Greek/Cyrillic/Arabic/Hebrew, symbols, etc.) plus placeholder-like entries matching GBK extension slots.
- **Integration/risks/study notes:** Used as oracle for GBK→UTF-8 conversion; any delta indicates mapping/regression drift in GBK gconv tables.

### `sources/base-system/glibc/iconvdata/testdata/GB_1988-80`
- **Purpose:** Input bytes for GB 1988-80 (7-bit/ASCII-like) compatibility test.
- **Important symbols/config:** Pure printable ASCII layout.
- **Integration/risks/study notes:** Paired with `GB_1988-80..UTF8`; confirms legacy PRC variant behavior, not just plain ASCII assumptions.

### `sources/base-system/glibc/iconvdata/testdata/GB_1988-80..UTF8`
- **Purpose:** UTF-8 expected output for GB_1988-80 input.
- **Important symbols/config:** Notable remaps include `¥` where ASCII has `$`, and overline `‾` where ASCII often has `~`.
- **Integration/risks/study notes:** Catches subtle national variant differences that break financial/text rendering if treated as strict US-ASCII.

---

### `sources/base-system/glibc/iconvdata/testdata/IBM1008`
- **Purpose:** Raw IBM1008 test bytes (single-byte Arabic-oriented code page).
- **Important symbols/config:** C0/C1 + ASCII region followed by non-ASCII bytes that display as replacement chars in UTF-8 contexts.
- **Integration/risks/study notes:** Pair with `IBM1008..UTF8`; investigate at byte level when iconv mismatches occur.

### `sources/base-system/glibc/iconvdata/testdata/IBM1008..UTF8`
- **Purpose:** UTF-8 decode oracle for IBM1008.
- **Important symbols/config:** Includes Arabic punctuation, Arabic-Indic digits, and Arabic presentation forms.
- **Integration/risks/study notes:** Verifies shaping-form codepoint mapping in the table (not contextual shaping logic).

### `sources/base-system/glibc/iconvdata/testdata/IBM1025`
- **Purpose:** Raw IBM1025 input corpus.
- **Important symbols/config:** EBCDIC-like byte layout; in UTF-8 view many bytes appear as `�`.
- **Integration/risks/study notes:** Works with `IBM1025..UTF8`; primary use is stability/regression checks for Cyrillic-oriented IBM mapping.

### `sources/base-system/glibc/iconvdata/testdata/IBM1025..UTF8`
- **Purpose:** Expected UTF-8 output for IBM1025 corpus.
- **Important symbols/config:** Mix of control chars, punctuation, and Cyrillic letters; output block appears duplicated in snippet.
- **Integration/risks/study notes:** Duplication suggests full-table coverage dump style; compare exact byte-for-byte, not visual normalization.

### `sources/base-system/glibc/iconvdata/testdata/IBM1046`
- **Purpose:** Raw IBM1046 byte test file.
- **Important symbols/config:** ASCII-like lead, then non-ASCII bytes displayed as replacement characters.
- **Integration/risks/study notes:** Pair with `IBM1046..UTF8`; display alone is insufficient to debug.

### `sources/base-system/glibc/iconvdata/testdata/IBM1046..UTF8`
- **Purpose:** UTF-8 expected result for IBM1046 conversion.
- **Important symbols/config:** Arabic letters/punctuation plus box-drawing and Arabic presentation forms.
- **Integration/risks/study notes:** Tests mixed-script/codepage behavior and compatibility glyph slots in one table.

---

### `sources/base-system/glibc/iconvdata/testdata/IBM1097`
- **Purpose:** Raw IBM1097 bytes for conversion tests.
- **Important symbols/config:** Byte-dump style with `@`/`%` separators in snippet (viewer artifact), not human-readable text.
- **Integration/risks/study notes:** Must be interpreted as encoded bytes; pair with `IBM1097..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1097..UTF8`
- **Purpose:** Expected UTF-8 mapping of IBM1097 input.
- **Important symbols/config:** Arabic script with Persian/Urdu extensions and Arabic/Persian digits.
- **Integration/risks/study notes:** Useful for verifying right code page variant selection among similar Arabic encodings.

### `sources/base-system/glibc/iconvdata/testdata/IBM1112`
- **Purpose:** Raw IBM1112 byte corpus.
- **Important symbols/config:** EBCDIC-like dump format with many non-UTF-8 bytes.
- **Integration/risks/study notes:** Paired oracle is `IBM1112..UTF8`; needed for Baltic/Latin variant regressions.

### `sources/base-system/glibc/iconvdata/testdata/IBM1112..UTF8`
- **Purpose:** UTF-8 expected output for IBM1112.
- **Important symbols/config:** Latin letters with Baltic/diacritic coverage (`ā`, `ž`, `Ķ`, `ļ`, etc.) plus typographic symbols.
- **Integration/risks/study notes:** Checks diacritic-specific mappings that often regress in table refactors.

### `sources/base-system/glibc/iconvdata/testdata/IBM1122`
- **Purpose:** Raw IBM1122 input bytes.
- **Important symbols/config:** Non-UTF-8 byte table in EBCDIC-style dump.
- **Integration/risks/study notes:** Use with `IBM1122..UTF8`; ensures another regional Latin mapping path remains stable.

### `sources/base-system/glibc/iconvdata/testdata/IBM1122..UTF8`
- **Purpose:** Expected Unicode output for IBM1122.
- **Important symbols/config:** Western/Latin accented set with punctuation and currency/symbol swaps.
- **Integration/risks/study notes:** Key for distinguishing close IBM EBCDIC variants differing only in several punctuation/letter slots.

### `sources/base-system/glibc/iconvdata/testdata/IBM1123`
- **Purpose:** Raw IBM1123 bytes.
- **Important symbols/config:** EBCDIC-style binary text with many replacement-rendered bytes.
- **Integration/risks/study notes:** Pair with `IBM1123..UTF8`; represents Cyrillic mapping regression coverage.

### `sources/base-system/glibc/iconvdata/testdata/IBM1123..UTF8`
- **Purpose:** UTF-8 oracle for IBM1123.
- **Important symbols/config:** Cyrillic block including uppercase/lowercase and extended letters (`ё`, `є`, `і`, etc.).
- **Integration/risks/study notes:** Confirms exact code-point placement for each Cyrillic letter, not merely approximate transliteration.

### `sources/base-system/glibc/iconvdata/testdata/IBM1124`
- **Purpose:** Raw IBM1124 test bytes.
- **Important symbols/config:** Single-byte table; non-ASCII portion unreadable in plain UTF-8 view.
- **Integration/risks/study notes:** Pair with `IBM1124..UTF8` to validate decode tables.

### `sources/base-system/glibc/iconvdata/testdata/IBM1124..UTF8`
- **Purpose:** Expected decode result for IBM1124.
- **Important symbols/config:** Full Cyrillic alphabet + extras (`№`, `Ё/ё`, Ukrainian/Belarusian letters).
- **Integration/risks/study notes:** Important for multilingual Slavic compatibility in legacy interchange.

### `sources/base-system/glibc/iconvdata/testdata/IBM1129`
- **Purpose:** Raw IBM1129 input corpus.
- **Important symbols/config:** Byte table with non-UTF-8 tail.
- **Integration/risks/study notes:** Paired with `IBM1129..UTF8`; used for Vietnamese Latin table checks.

### `sources/base-system/glibc/iconvdata/testdata/IBM1129..UTF8`
- **Purpose:** UTF-8 expected output for IBM1129.
- **Important symbols/config:** Vietnamese precomposed letters and combining marks, including `Ơ/ơ`, `Ư/ư`, tone marks, and `₫`.
- **Integration/risks/study notes:** High-value for accent/tonal correctness where similar Latin code pages differ.

### `sources/base-system/glibc/iconvdata/testdata/IBM1130`
- **Purpose:** Raw IBM1130 bytes.
- **Important symbols/config:** EBCDIC-style binary dump format.
- **Integration/risks/study notes:** Pair with `IBM1130..UTF8`; variant close to Vietnamese-capable mappings.

### `sources/base-system/glibc/iconvdata/testdata/IBM1130..UTF8`
- **Purpose:** Unicode oracle for IBM1130.
- **Important symbols/config:** Similar Vietnamese repertoire with `€` present in symbol area.
- **Integration/risks/study notes:** Distinguishes euro-enabled variant from non-euro predecessors.

---

### `sources/base-system/glibc/iconvdata/testdata/IBM1132`
- **Purpose:** Raw IBM1132 bytes.
- **Important symbols/config:** ASCII front + unreadable high-byte segment.
- **Integration/risks/study notes:** Pair with `IBM1132..UTF8`; used for Lao mapping validation.

### `sources/base-system/glibc/iconvdata/testdata/IBM1132..UTF8`
- **Purpose:** Expected UTF-8 decode for IBM1132.
- **Important symbols/config:** Lao script letters/vowels/tones and Lao digits.
- **Integration/risks/study notes:** Ensures full-script coverage, including combining marks and numeric block.

### `sources/base-system/glibc/iconvdata/testdata/IBM1133`
- **Purpose:** Raw IBM1133 test bytes.
- **Important symbols/config:** Single-byte corpus with non-ASCII rendered as `�`.
- **Integration/risks/study notes:** Pair with `IBM1133..UTF8`; another Lao mapping variant check.

### `sources/base-system/glibc/iconvdata/testdata/IBM1133..UTF8`
- **Purpose:** UTF-8 oracle for IBM1133.
- **Important symbols/config:** Lao alphabet and digits plus a few currency/sign symbols.
- **Integration/risks/study notes:** Confirms differences versus IBM1132 (layout and symbol slots).

### `sources/base-system/glibc/iconvdata/testdata/IBM1137`
- **Purpose:** Raw IBM1137 encoded bytes.
- **Important symbols/config:** EBCDIC-style raw dump with non-UTF-8 bytes.
- **Integration/risks/study notes:** Pair with `IBM1137..UTF8`; expected to cover Indic script mapping.

### `sources/base-system/glibc/iconvdata/testdata/IBM1137..UTF8`
- **Purpose:** Expected Unicode output for IBM1137.
- **Important symbols/config:** Devanagari letters, matras, nukta/virama marks, and Devanagari digits.
- **Integration/risks/study notes:** Critical for combining-mark placement and canonical code-point assignment.

---

### `sources/base-system/glibc/iconvdata/testdata/IBM1140`
- **Purpose:** Raw IBM1140 bytes (EBCDIC variant).
- **Important symbols/config:** Non-UTF-8 view appears as control-like dump.
- **Integration/risks/study notes:** Pair with `IBM1140..UTF8`; euro-enabled counterpart of older EBCDIC Latin set.

### `sources/base-system/glibc/iconvdata/testdata/IBM1140..UTF8`
- **Purpose:** UTF-8 decode oracle for IBM1140.
- **Important symbols/config:** Western Latin repertoire, punctuation, and explicit `€`.
- **Integration/risks/study notes:** Used to detect euro retrofit regressions in EBCDIC tables.

### `sources/base-system/glibc/iconvdata/testdata/IBM1141`
- **Purpose:** Raw IBM1141 bytes.
- **Important symbols/config:** EBCDIC-style dump.
- **Integration/risks/study notes:** Pair with `IBM1141..UTF8`; national variant of euro-enabled EBCDIC set.

### `sources/base-system/glibc/iconvdata/testdata/IBM1141..UTF8`
- **Purpose:** Expected UTF-8 output for IBM1141.
- **Important symbols/config:** Latin letters with locale-specific punctuation/placement and `€`.
- **Integration/risks/study notes:** Small symbol-position changes vs neighboring 114x pages are the main regression surface.

### `sources/base-system/glibc/iconvdata/testdata/IBM1142`
- **Purpose:** Raw IBM1142 bytes.
- **Important symbols/config:** Non-human-readable high-byte region in UTF-8 viewer.
- **Integration/risks/study notes:** Paired with `IBM1142..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1142..UTF8`
- **Purpose:** UTF-8 oracle for IBM1142.
- **Important symbols/config:** Latin extended characters and `€`, with national punctuation placement.
- **Integration/risks/study notes:** Verifies Denmark/Norway-like variant distinctions in legacy EBCDIC pipelines.

### `sources/base-system/glibc/iconvdata/testdata/IBM1143`
- **Purpose:** Raw IBM1143 corpus.
- **Important symbols/config:** EBCDIC byte dump style.
- **Integration/risks/study notes:** Pair with `IBM1143..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1143..UTF8`
- **Purpose:** Expected decode for IBM1143.
- **Important symbols/config:** Latin accented set with `€`; layout close to sibling 114x pages.
- **Integration/risks/study notes:** Useful for catching off-by-one or copied-table mistakes across regional variants.

### `sources/base-system/glibc/iconvdata/testdata/IBM1144`
- **Purpose:** Raw IBM1144 bytes.
- **Important symbols/config:** EBCDIC-style non-UTF-8 content.
- **Integration/risks/study notes:** Pair with `IBM1144..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1144..UTF8`
- **Purpose:** UTF-8 expected output for IBM1144.
- **Important symbols/config:** Italian-oriented punctuation/currency distribution with `€`.
- **Integration/risks/study notes:** Locale punctuation slots are key risk points.

### `sources/base-system/glibc/iconvdata/testdata/IBM1145`
- **Purpose:** Raw IBM1145 bytes.
- **Important symbols/config:** Non-ASCII bytes appear as replacement chars.
- **Integration/risks/study notes:** Pair with `IBM1145..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1145..UTF8`
- **Purpose:** UTF-8 oracle for IBM1145.
- **Important symbols/config:** Latin set with Spanish-oriented punctuation plus `€`.
- **Integration/risks/study notes:** Distinguishes symbol placements (`¡`, `¿`, brackets, currency) from nearby code pages.

### `sources/base-system/glibc/iconvdata/testdata/IBM1146`
- **Purpose:** Raw IBM1146 byte corpus.
- **Important symbols/config:** EBCDIC-style binary dump.
- **Integration/risks/study notes:** Pair with `IBM1146..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1146..UTF8`
- **Purpose:** Expected decode for IBM1146.
- **Important symbols/config:** Latin repertoire with UK-style `£` handling and `€`.
- **Integration/risks/study notes:** Confirms currency and punctuation slots after euro transition.

### `sources/base-system/glibc/iconvdata/testdata/IBM1147`
- **Purpose:** Raw IBM1147 bytes.
- **Important symbols/config:** Non-UTF-8 dump representation.
- **Integration/risks/study notes:** Pair with `IBM1147..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1147..UTF8`
- **Purpose:** UTF-8 expected output for IBM1147.
- **Important symbols/config:** French-leaning Latin assignments and `€`.
- **Integration/risks/study notes:** Bracket/accent positions differ from other 114x files; easy source of subtle bugs.

### `sources/base-system/glibc/iconvdata/testdata/IBM1148`
- **Purpose:** Raw IBM1148 bytes.
- **Important symbols/config:** EBCDIC raw-byte layout.
- **Integration/risks/study notes:** Pair with `IBM1148..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1148..UTF8`
- **Purpose:** UTF-8 oracle for IBM1148.
- **Important symbols/config:** Multilingual Latin with `€`; resembles CECP-style family.
- **Integration/risks/study notes:** Used as baseline euro-enabled variant in many conversions.

### `sources/base-system/glibc/iconvdata/testdata/IBM1149`
- **Purpose:** Raw IBM1149 bytes.
- **Important symbols/config:** EBCDIC-style non-readable high-byte region.
- **Integration/risks/study notes:** Pair with `IBM1149..UTF8`.

### `sources/base-system/glibc/iconvdata/testdata/IBM1149..UTF8`
- **Purpose:** UTF-8 expected output for IBM1149.
- **Important symbols/config:** Icelandic/Nordic-like letters (`Þ`, `Ð`, `þ`, etc.) and `€`.
- **Integration/risks/study notes:** Prevents confusion with adjacent Latin pages lacking thorn/eth placements.

---

### `sources/base-system/glibc/iconvdata/testdata/IBM1153`
- **Purpose:** Raw IBM1153 bytes.
- **Important symbols/config:** EBCDIC-style dump with many non-printables.
- **Integration/risks/study notes:** Pair with `IBM1153..UTF8`; Central European variant with euro.

### `sources/base-system/glibc/iconvdata/testdata/IBM1153..UTF8`
- **Purpose:** UTF-8 decode oracle for IBM1153.
- **Important symbols/config:** Rich Central European diacritics (`ą`, `č`, `ľ`, `ř`, `ž`, etc.) plus `€`.
- **Integration/risks/study notes:** High sensitivity to exact precomposed code points.

### `sources/base-system/glibc/iconvdata/testdata/IBM1154`
- **Purpose:** Raw IBM1154 bytes.
- **Important symbols/config:** EBCDIC raw dump.
- **Integration/risks/study notes:** Pair with `IBM1154..UTF8`; Cyrillic euro-enabled variant.

### `sources/base-system/glibc/iconvdata/testdata/IBM1154..UTF8`
- **Purpose:** UTF-8 expected output for IBM1154.
- **Important symbols/config:** Cyrillic set with extended East Slavic letters and `€`.
- **Integration/risks/study notes:** Checks euro replacement while preserving legacy Cyrillic slots.

### `sources/base-system/glibc/iconvdata/testdata/IBM1155`
- **Purpose:** Raw IBM1155 bytes.
- **Important symbols/config:** Non-UTF-8 EBCDIC dump.
- **Integration/risks/study notes:** Pair with `IBM1155..UTF8`; Turkish-focused Latin set.

### `sources/base-system/glibc/iconvdata/testdata/IBM1155..UTF8`
- **Purpose:** UTF-8 oracle for IBM1155.
- **Important symbols/config:** Turkish letters (`Ğ/ğ`, `İ/ı`, `Ş/ş`) and `€`.
- **Integration/risks/study notes:** Dotless/dotted I mappings are especially failure-prone.

### `sources/base-system/glibc/iconvdata/testdata/IBM1156`
- **Purpose:** Raw IBM1156 bytes.
- **Important symbols/config:** EBCDIC-style binary corpus.
- **Integration/risks/study notes:** Pair with `IBM1156..UTF8`; Baltic/diacritic variant with euro.

### `sources/base-system/glibc/iconvdata/testdata/IBM1156..UTF8`
- **Purpose:** UTF-8 expected output for IBM1156.
- **Important symbols/config:** Baltic letters and punctuation; nearly same repertoire pattern as IBM1112 but euro-enabled.
- **Integration/risks/study notes:** Good regression target for “same table + euro swap” mistakes.

### `sources/base-system/glibc/iconvdata/testdata/IBM1157`
- **Purpose:** Raw IBM1157 bytes.
- **Important symbols/config:** EBCDIC dump.
- **Integration/risks/study notes:** Pair with `IBM1157..UTF8`; another Central European euro update.

### `sources/base-system/glibc/iconvdata/testdata/IBM1157..UTF8`
- **Purpose:** UTF-8 decode oracle for IBM1157.
- **Important symbols/config:** Diacritic-rich Central European set (`š`, `ž`, etc.) plus `€`.
- **Integration/risks/study notes:** Slot differences vs IBM1153/1156 matter more than script family similarity.

### `sources/base-system/glibc/iconvdata/testdata/IBM1158`
- **Purpose:** Raw IBM1158 bytes.
- **Important symbols/config:** EBCDIC-style raw bytes.
- **Integration/risks/study notes:** Pair with `IBM1158..UTF8`; Cyrillic euro-enabled variant.

### `sources/base-system/glibc/iconvdata/testdata/IBM1158..UTF8`
- **Purpose:** UTF-8 expected output for IBM1158.
- **Important symbols/config:** Same broad Cyrillic block pattern as IBM1154 with `€`.
- **Integration/risks/study notes:** Confirms consistency across closely related Cyrillic EBCDIC updates.

### `sources/base-system/glibc/iconvdata/testdata/IBM1160`
- **Purpose:** Raw IBM1160 test bytes.
- **Important symbols/config:** Byte-dump with many non-printables/replacement chars in UTF-8 view.
- **Integration/risks/study notes:** Pair with `IBM1160..UTF8`; Thai EBCDIC-style mapping coverage.

### `sources/base-system/glibc/iconvdata/testdata/IBM1160..UTF8`
- **Purpose:** UTF-8 oracle for IBM1160.
- **Important symbols/config:** Thai consonants/vowels/tones, Thai digits, and symbols including `€`.
- **Integration/risks/study notes:** Tests both Thai shaping-relevant codepoints and legacy control/symbol placements.

### `sources/base-system/glibc/iconvdata/testdata/IBM1161`
- **Purpose:** Raw IBM1161 bytes.
- **Important symbols/config:** ASCII lead plus Thai high-byte region.
- **Integration/risks/study notes:** Pair with `IBM1161..UTF8`; appears non-EBCDIC single-byte Thai variant.

### `sources/base-system/glibc/iconvdata/testdata/IBM1161..UTF8`
- **Purpose:** Expected decode for IBM1161.
- **Important symbols/config:** Thai block with digits and a few trailing symbols (`¢`, `¬`, `¦`, NBSP).
- **Integration/risks/study notes:** Useful to compare with IBM1160/1162 differences in control and punctuation zones.

### `sources/base-system/glibc/iconvdata/testdata/IBM1162`
- **Purpose:** Raw IBM1162 bytes.
- **Important symbols/config:** Byte table with unreadable high bytes in direct UTF-8 display.
- **Integration/risks/study notes:** Pair with `IBM1162..UTF8`; Thai code page variant with Windows-like punctuation coverage.

### `sources/base-system/glibc/iconvdata/testdata/IBM1162..UTF8`
- **Purpose:** UTF-8 expected output for IBM1162.
- **Important symbols/config:** Thai block plus C1-area punctuation (`…`, smart quotes, dashes, bullets).
- **Integration/risks/study notes:** Important for compatibility with text produced by GUI/office stacks.

### `sources/base-system/glibc/iconvdata/testdata/IBM1163`
- **Purpose:** Raw IBM1163 bytes.
- **Important symbols/config:** Standard 8-bit corpus with non-ASCII half opaque in UTF-8 view.
- **Integration/risks/study notes:** Pair with `IBM1163..UTF8`; Vietnamese Latin variant.

### `sources/base-system/glibc/iconvdata/testdata/IBM1163..UTF8`
- **Purpose:** UTF-8 oracle for IBM1163.
- **Important symbols/config:** Vietnamese letters/marks and `₫`; very close to IBM1129 family.
- **Integration/risks/study notes:** Good cross-check for alias/variant handling in converter tables.

### `sources/base-system/glibc/iconvdata/testdata/IBM1164`
- **Purpose:** Raw IBM1164 bytes.
- **Important symbols/config:** EBCDIC-like raw dump format.
- **Integration/risks/study notes:** Pair with `IBM1164..UTF8`; Vietnamese euro-enabled EBCDIC-style mapping.

### `sources/base-system/glibc/iconvdata/testdata/IBM1164..UTF8`
- **Purpose:** UTF-8 expected output for IBM1164.
- **Important symbols/config:** Vietnamese repertoire + `€`, in EBCDIC symbol layout.
- **Integration/risks/study notes:** Differentiates euro/non-euro Vietnamese mappings and EBCDIC vs ASCII-family slotting.

### `sources/base-system/glibc/iconvdata/testdata/IBM1166`
- **Purpose:** Raw IBM1166 bytes.
- **Important symbols/config:** EBCDIC-style byte dump.
- **Integration/risks/study notes:** Pair with `IBM1166..UTF8`; Cyrillic with Kazakh extensions.

### `sources/base-system/glibc/iconvdata/testdata/IBM1166..UTF8`
- **Purpose:** UTF-8 decode oracle for IBM1166.
- **Important symbols/config:** Cyrillic core plus Kazakh-specific letters (`ә`, `ғ`, `қ`, `ң`, `ө`, `ұ`, `ү`, `һ`) and `€`.
- **Integration/risks/study notes:** Essential for non-Russian Cyrillic interoperability in legacy systems.

### `sources/base-system/glibc/iconvdata/testdata/IBM1167`
- **Purpose:** Raw IBM1167 byte corpus.
- **Important symbols/config:** ASCII lead + opaque high-byte zone.
- **Integration/risks/study notes:** Pair with `IBM1167..UTF8`; visually resembles DOS-style Cyrillic table.

### `sources/base-system/glibc/iconvdata/testdata/IBM1167..UTF8`
- **Purpose:** Expected UTF-8 for IBM1167.
- **Important symbols/config:** Box-drawing characters, block elements, and Cyrillic letters (including Ukrainian set features).
- **Integration/risks/study notes:** Validates legacy terminal/text-UI round-trips where line-drawing chars matter.

### `sources/base-system/glibc/iconvdata/testdata/IBM12712`
- **Purpose:** Raw IBM12712 input bytes.
- **Important symbols/config:** EBCDIC-like dump; many non-ASCII bytes not directly readable.
- **Integration/risks/study notes:** Pair with `IBM12712..UTF8`; likely Hebrew-oriented mapping.

### `sources/base-system/glibc/iconvdata/testdata/IBM12712..UTF8`
- **Purpose:** UTF-8 expected output for IBM12712.
- **Important symbols/config:** Hebrew alphabet, Hebrew punctuation/marks, and bidi control chars (`LRM/RLM/LRE/RLE/PDF`-type controls).
- **Integration/risks/study notes:** Bidi controls are high-risk in display/debug pipelines; keep byte-accurate comparisons and avoid normalization during test tooling.

