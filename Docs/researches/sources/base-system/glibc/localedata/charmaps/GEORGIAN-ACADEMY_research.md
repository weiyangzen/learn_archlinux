# Research: sources/base-system/glibc/localedata/charmaps/GEORGIAN-ACADEMY

Source group: `group-002375-3f8ecec09efe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `GEORGIAN-ACADEMY`
- **Purpose:** 8-bit Georgian charmap for glibc locale tooling.
- **Important symbols/config:** `<code_set_name> GEORGIAN-ACADEMY`; full ASCII/C0/C1; Georgian letters mapped at `0xC0..0xE6`; `WIDTH` block marks `U+0020..U+00FF` as width 1.
- **Dependencies/integration:** Consumed by `localedef`/locale source processing as a byte↔Unicode mapping table.
- **Risks:** Mixes CP1252-style punctuation and Georgian; Georgian width not explicitly listed in `WIDTH`; round-trip depends on exact byte table.
- **Study notes:** Compare directly with `GEORGIAN-PS` before using in migration or charset detection.

### `GEORGIAN-PS`
- **Purpose:** Alternate Georgian 8-bit mapping (PostScript-oriented variant naming).
- **Important symbols/config:** `<code_set_name> GEORGIAN-PS`; same ASCII/C0/C1 shell as Academy; Georgian block differs in ordering/content (for example `U+10F1/U+10F2` positions, `0xE6` is `U+00E6`).
- **Dependencies/integration:** Same glibc charmap integration path as other `localedata/charmaps/*`.
- **Risks:** Close-but-different mapping from `GEORGIAN-ACADEMY` can silently corrupt text if mislabeled.
- **Study notes:** Treat as a distinct encoding, not an alias.

### `GOST_19768-74`
- **Purpose:** Legacy Cyrillic 8-bit mapping (aliases `ST_SEV_358-88`, `ISO-IR-153`).
- **Important symbols/config:** ASCII base, full C1 controls at `0x80..0x9F`, Cyrillic mostly at `0xB0..0xEF`, `Ё/ё` at `0xA1/0xF1`.
- **Dependencies/integration:** Legacy charset support in glibc locale data.
- **Risks:** Many bytes are intentionally unmapped; encoding coverage is partial.
- **Study notes:** Expect encode/decode failures for unmapped bytes/chars.

### `GREEK-CCITT`
- **Purpose:** 7-bit Greek CCITT/ISO-IR-150 mapping.
- **Important symbols/config:** Greek replaces much of ASCII letter area; includes both sigma and final sigma; no 8-bit extension area.
- **Dependencies/integration:** Used where historical telecommunication/ISO-IR mappings are needed.
- **Risks:** Not ASCII-compatible for letters; identifiers/keywords break if treated as ASCII.
- **Study notes:** Verify exact byte positions before interchange with other Greek 7-bit sets.

### `GREEK7`
- **Purpose:** 7-bit Greek mapping (`ISO-IR-88`).
- **Important symbols/config:** Greek letters overlaid on ASCII letter zones with specific gaps; `0x7E` mapped to `U+203E` (OVERLINE).
- **Dependencies/integration:** Another historical Greek profile in glibc charmaps.
- **Risks:** Near-duplicate of `GREEK-CCITT` but not identical; punctuation/letter position mismatches.
- **Study notes:** Diff against `GREEK-CCITT` and `GREEK7-OLD` before conversion.

### `GREEK7-OLD`
- **Purpose:** Older 7-bit Greek mapping (`ISO-IR-18`) with polytonic marks.
- **Important symbols/config:** Includes polytonic symbols (`U+1FCF`, `U+1FBF`, etc.); Greek small/capital placement differs from modern expectations.
- **Dependencies/integration:** Historical compatibility only.
- **Risks:** High ambiguity and poor modern interoperability; strong risk of mis-decoding.
- **Study notes:** Use only for archival data with confirmed provenance.

### `HP-GREEK8`
- **Purpose:** HP proprietary 8-bit Greek charset.
- **Important symbols/config:** ASCII/C1 base; Greek capitals/smalls and tonos forms in upper half; includes `U+03F3` (Greek yot).
- **Dependencies/integration:** HP legacy data/printer compatibility in glibc charset tables.
- **Risks:** Sparse upper-half assignments and vendor-specific layout.
- **Study notes:** Do not substitute ISO-8859-7 or Windows-1253 blindly.

### `HP-ROMAN8`
- **Purpose:** HP Roman8 (aliases `ROMAN8`, `R8`) Western European charset.
- **Important symbols/config:** Dense Latin diacritics, symbols, fractions; source note references HP LaserJet manual.
- **Dependencies/integration:** Legacy HP text/printer data compatibility.
- **Risks:** Non-ISO quirks (special modifier entries, symbol placements); no euro sign.
- **Study notes:** Baseline for comparing HP regional variants (`ROMAN9`, `TURKISH8`).

### `HP-ROMAN9`
- **Purpose:** HP Roman9 (aliases `ROMAN9`, `R9`) variant of Roman8.
- **Important symbols/config:** Mostly Roman8 with targeted substitutions (for example `U+20A0` at `0xBA` and Turkish letters like `Ğ/ğ`, `İ/ı`, `Ş/ş`).
- **Dependencies/integration:** HP regional compatibility layer.
- **Risks:** Similar name to Roman8 but different byte semantics.
- **Study notes:** Audit every differing codepoint when converting mixed HP corpora.

### `HP-THAI8`
- **Purpose:** HP Thai 8-bit charset (`THAI8` alias).
- **Important symbols/config:** ASCII/C1 lower range, Thai block across `0xA1..0xFB`, Thai digits and Baht sign included.
- **Dependencies/integration:** Legacy HP Thai text support.
- **Risks:** Vendor mapping differs from other Thai encodings (TIS-620/windows-874 style expectations may fail).
- **Study notes:** Confirm byte-level mapping before normalization/collation steps.

### `HP-TURKISH8`
- **Purpose:** HP 8-bit Turkish charset (`TURKISH8` alias).
- **Important symbols/config:** Roman-family base with Turkish-specific letters (`Ğ/ğ`, `İ/ı`, `Ş/ş`) and selected Latin extensions.
- **Dependencies/integration:** HP regional text compatibility.
- **Risks:** Not equivalent to ISO-8859-9; unmapped/sparse upper bytes exist.
- **Study notes:** Case-conversion workflows must honor dotted/dotless I mappings.

### `IBM037`
- **Purpose:** EBCDIC US/Canada code page (`CP037` and EBCDIC aliases).
- **Important symbols/config:** Full EBCDIC control structure; letters/punctuation in EBCDIC positions; extensive Latin-1-ish repertoire.
- **Dependencies/integration:** Mainframe interoperability via glibc charset support.
- **Risks:** Severe ASCII-incompatibility (control bytes/newline/punctuation differ).
- **Study notes:** Treat as structured EBCDIC, not “just another SBCS”.

### `IBM038`
- **Purpose:** International EBCDIC (`EBCDIC-INT`, `CP038`).
- **Important symbols/config:** EBCDIC control framework, smaller printable repertoire than CP037, classic EBCDIC letter blocks.
- **Dependencies/integration:** Legacy international EBCDIC interchange.
- **Risks:** Different invariant set vs CP037/CP1047; silent punctuation drift.
- **Study notes:** Pin exact code page in conversion pipelines.

### `IBM1004`
- **Purpose:** `CP1004` / `OS2LATIN1` 8-bit Latin mapping.
- **Important symbols/config:** ASCII base; CP1252-like punctuation in `0x82..0x9F`; full Latin-1 range in `0xA0..0xFF`.
- **Dependencies/integration:** OS/2 and historical desktop text compatibility.
- **Risks:** Easy confusion with ISO-8859-1 or CP1252; some control slots undefined.
- **Study notes:** Validate smart quote/dash handling in round-trip tests.

### `IBM1026`
- **Purpose:** Turkish EBCDIC code page (`CP1026`).
- **Important symbols/config:** EBCDIC layout plus Turkish letters (`İ/ı`, `Ğ/ğ`, `Ş/ş`) and Western accents.
- **Dependencies/integration:** Mainframe Turkish locale/text conversion support.
- **Risks:** ASCII punctuation and case rules differ; Turkish-specific casing pitfalls.
- **Study notes:** Always couple with locale-aware case mapping tests.

### `IBM1047`
- **Purpose:** Open-systems EBCDIC Latin-1 variant (`IBM-1047`, `CP1047`).
- **Important symbols/config:** Very close to CP037 but with different invariant character placements used by Unix-on-mainframe toolchains.
- **Dependencies/integration:** Critical for z/OS USS and EBCDIC Unix interoperability.
- **Risks:** Subtle CP037 vs CP1047 differences can break source code/text parsing.
- **Study notes:** Compare invariant set (`[]{}^~\` etc.) when debugging mojibake.

### `IBM1124`
- **Purpose:** Cyrillic code page (`CP1124`) with Ukrainian/Belarusian extensions.
- **Important symbols/config:** ASCII lower half; Cyrillic capitals/smalls in upper half; includes `U+0490/U+0491` and `NUMERO SIGN`.
- **Dependencies/integration:** Slavic legacy data conversion.
- **Risks:** `<control>` placeholders hide semantic control names; requires strict table-based conversion.
- **Study notes:** Good candidate for script-specific corpus regression tests.

### `IBM1129`
- **Purpose:** Vietnamese-oriented Latin code page (`CP1129`).
- **Important symbols/config:** Latin-1 core plus Vietnamese letters (`Ă/ă`, `Ơ/ơ`, `Ư/ư`) and combining marks (`U+0300/U+0301/U+0303/U+0309/U+0323`), `₫`.
- **Dependencies/integration:** Legacy Vietnamese data conversion.
- **Risks:** Combining marks in single-byte encoding can create normalization/order issues.
- **Study notes:** Test NFC/NFD behavior after decode.

### `IBM1132`
- **Purpose:** Lao-oriented EBCDIC code page (`CP1132`).
- **Important symbols/config:** EBCDIC control/punctuation skeleton with Lao letters, vowels, tones, digits; has `%IRREVERSIBLE%` mapping at `0x70`.
- **Dependencies/integration:** Legacy Lao mainframe/terminal data support.
- **Risks:** Explicit irreversible mapping means non-bijective round-trip.
- **Study notes:** Document one-way bytes before enabling encode-back workflows.

### `IBM1133`
- **Purpose:** Lao code page (`CP1133`) with ASCII-like base.
- **Important symbols/config:** ASCII lower half; Lao repertoire in upper half; `%IRREVERSIBLE%` entry for `U+006B` at `0xDF`.
- **Dependencies/integration:** Non-EBCDIC Lao legacy support.
- **Risks:** Duplicate/irreversible mappings can lose original byte identity.
- **Study notes:** Distinguish from EBCDIC-style Lao pages (`IBM1132`).

### `IBM1160`
- **Purpose:** Thai-oriented EBCDIC code page (`CP1160`).
- **Important symbols/config:** EBCDIC framework plus Thai block; several `%IRREVERSIBLE%` entries for tone marks duplicated elsewhere.
- **Dependencies/integration:** Thai mainframe data compatibility.
- **Risks:** Non-reversible conversions and duplicated code points.
- **Study notes:** Round-trip tests must include all Thai diacritics/tones.

### `IBM1161`
- **Purpose:** Thai code page (`CP1161`) with ASCII-like base.
- **Important symbols/config:** Thai block in `0xA1..0xFB`, euro at `0xDE`, plus `%IRREVERSIBLE%` duplicated tone-mark mappings.
- **Dependencies/integration:** Thai SBCS legacy interchange.
- **Risks:** One-way bytes and duplicate Thai tone assignments.
- **Study notes:** Compare with `IBM1160`/`IBM1162` before consolidation.

### `IBM1162`
- **Purpose:** File appears intended as IBM1162, but content metadata says `IBM1133` / `CP1133`.
- **Important symbols/config:** Header mismatch (`<code_set_name> IBM1133` in file named `IBM1162`), includes CP1252-style punctuation (`0x80`, `0x85`, `0x91..0x97`) plus Thai block.
- **Dependencies/integration:** Still parsed as a glibc charmap, but identity ambiguity is significant.
- **Risks:** High risk of wrong charset selection, alias confusion, and bad round-trip assumptions.
- **Study notes:** Flag as data-quality anomaly for manual verification against upstream intent.

### `IBM1163`
- **Purpose:** Vietnamese-oriented code page (`CP1163`), close to IBM1129.
- **Important symbols/config:** Latin/Vietnamese set with combining marks and horn letters; euro sign at `0xA4`.
- **Dependencies/integration:** Updated Vietnamese legacy compatibility path in glibc charmaps.
- **Risks:** Composition/normalization complexity due combining marks.
- **Study notes:** Practical diff target: `IBM1129` vs `IBM1163` (currency slot and compatibility behavior).

