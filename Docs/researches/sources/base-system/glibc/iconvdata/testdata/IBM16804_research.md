# Research: sources/base-system/glibc/iconvdata/testdata/IBM16804

Source group: `group-002323-9d4677a9c7de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM1399..UTF8`
- **Purpose:** Expected UTF-8 output fixture for `IBM1399 -> UTF8` conversion in iconv regression tests.
- **Important content/config:** Extremely broad repertoire: C0/C1 controls, half/full-width forms, kana, hiragana/katakana, large kanji coverage, Greek/Cyrillic, symbols, box drawing, private-use blocks, and combining-mark sequences.
- **Dependencies:** Used by `run-iconv-test.sh` when validating `testdata/IBM1399` against target `UTF8`; converter is `ibm1399.c` (implemented via shared `ibm1364.c` logic and `ibm1399.h` tables).
- **Integration role:** Golden reference for forward mapping correctness and for round-trip checks through UTF-8.
- **Risks:** High maintenance burden; visually similar glyphs and compatibility ideographs can hide mapping regressions.
- **Study notes:** Treat as canonical expected output, not hand-edit material; compare byte-for-byte.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM16804`
- **Purpose:** Source test corpus encoded in IBM16804.
- **Important content/config:** Byte-heavy fixture with many placeholder/unprintable regions in rendered form; converter metadata indicates **holes** (`HAS_HOLES=1`).
- **Dependencies:** Consumed by `run-iconv-test.sh`; mapped by `ibm16804.c` + `ibm16804.h` + generic `8bit-gap.c`.
- **Integration role:** Exercises decoder/encoder behavior on valid/undefined byte positions.
- **Risks:** Rendered text is lossy for review; raw-byte integrity is what matters.
- **Study notes:** Validate with hex/byte tools when investigating failures.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM16804..UTF8`
- **Purpose:** Expected UTF-8 result for `IBM16804 -> UTF8`.
- **Important content/config:** Arabic-script-oriented mapping (letters, presentation forms, tatweel/marks, Arabic-Indic digits, punctuation), plus controls and spacing variants.
- **Dependencies:** Paired with `testdata/IBM16804` in iconv tests.
- **Integration role:** Forward-conversion oracle and round-trip anchor.
- **Risks:** Bidi controls/format chars are invisible and easy to break accidentally.
- **Study notes:** Keep normalization assumptions out; this fixture encodes exact compatibility/form choices.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4517`
- **Purpose:** Source corpus for IBM4517.
- **Important content/config:** Mostly single-byte table coverage with many undefined/placeholder slots; `HAS_HOLES=1`.
- **Dependencies:** `ibm4517.c`/`ibm4517.h` + `8bit-gap.c`, checked by `run-iconv-test.sh`.
- **Integration role:** Verifies handling of mapped vs unmapped byte positions.
- **Risks:** Placeholder rendering (`�`) obscures actual byte semantics.
- **Study notes:** Assume byte completeness testing, not linguistic readability.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4517..UTF8`
- **Purpose:** Expected UTF-8 output for IBM4517.
- **Important content/config:** Arabic-script conversion set with contextual forms and some control/format characters; visually includes replacement-like artifacts where mapping is non-textual.
- **Dependencies:** Forward-check target for `IBM4517 -> UTF8`.
- **Integration role:** Golden output for table correctness and reversibility checks.
- **Risks:** Mixed invisible/control glyphs can cause false “looks fine” reviews.
- **Study notes:** Compare bytes, not rendered terminal output.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4899`
- **Purpose:** Source corpus for IBM4899.
- **Important content/config:** Byte-pattern fixture with many unmapped/undefined render positions; `HAS_HOLES=1`.
- **Dependencies:** `ibm4899.c`/`ibm4899.h` + `8bit-gap.c`.
- **Integration role:** Exercises charmap edge cases in conversion pipeline.
- **Risks:** Human inspection is weak due opaque rendering.
- **Study notes:** Track with converter tables and diff tools rather than visual scan.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4899..UTF8`
- **Purpose:** Expected UTF-8 output for IBM4899.
- **Important content/config:** Hebrew-centric set (letters incl. finals), shekel/euro signs, bidi embedding/override marks, punctuation.
- **Dependencies:** Used in `run-iconv-test.sh` for `IBM4899 -> UTF8`.
- **Integration role:** Ensures right-to-left and control-code mappings are stable.
- **Risks:** Bidi marks are invisible and can alter display without byte changes being obvious.
- **Study notes:** When debugging, inspect Unicode code points explicitly.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4909`
- **Purpose:** Source corpus for IBM4909.
- **Important content/config:** 8-bit corpus with notable undefined regions; `HAS_HOLES=1`.
- **Dependencies:** `ibm4909.c`/`ibm4909.h` + `8bit-gap.c`.
- **Integration role:** Coverage for decoder behavior across full byte range.
- **Risks:** Apparent plain ASCII region may hide critical high-byte cases.
- **Study notes:** Focus on high-byte mapping transitions.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4909..UTF8`
- **Purpose:** Expected UTF-8 output for IBM4909.
- **Important content/config:** Full Greek set (uppercase/lowercase, tonos/dialytika variants), punctuation, currency/symbols.
- **Dependencies:** Paired with IBM4909 source file for forward verification.
- **Integration role:** Golden target for Greek codepage behavior.
- **Risks:** Confusions between visually similar Greek/Latin forms.
- **Study notes:** Validate by code point, not glyph appearance.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4971`
- **Purpose:** Source corpus for IBM4971.
- **Important content/config:** 8-bit corpus with holes (`HAS_HOLES=1`), formatted similarly to other sparse codepages.
- **Dependencies:** `ibm4971.c`/`ibm4971.h` + `8bit-gap.c`.
- **Integration role:** Table-driven conversion regression coverage.
- **Risks:** Undefined bytes and fallback behavior can diverge silently.
- **Study notes:** Keep fixture and generated table output synchronized conceptually.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM4971..UTF8`
- **Purpose:** Expected UTF-8 output for IBM4971.
- **Important content/config:** Greek-focused mapping with punctuation/currency and extended variants.
- **Dependencies:** Used as expected result in iconv forward tests.
- **Integration role:** Detects accidental table drift.
- **Risks:** Compatibility punctuation substitutions (`-`, `―`, apostrophes) are easy regression points.
- **Study notes:** Pay attention to exact punctuation code points.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM5347`
- **Purpose:** Source corpus for IBM5347.
- **Important content/config:** Full 256-byte single-byte table (`HAS_HOLES=0`), though rendered output still shows non-printables as placeholders.
- **Dependencies:** `ibm5347.c`/`ibm5347.h` + `8bit-gap.c`.
- **Integration role:** Tests complete-byte-table mapping behavior.
- **Risks:** Full table means any single-entry regression affects deterministic round-trip guarantees.
- **Study notes:** Good candidate for automated full-table diffing.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM5347..UTF8`
- **Purpose:** Expected UTF-8 output for IBM5347.
- **Important content/config:** Cyrillic-oriented mapping (upper/lowercase + punctuation/symbol block).
- **Dependencies:** Expected output for `IBM5347 -> UTF8`.
- **Integration role:** Canonical forward map fixture.
- **Risks:** Apostrophe/quote variants and similar Cyrillic/Latin glyphs can mask changes.
- **Study notes:** Compare Unicode scalars in failures.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM803`
- **Purpose:** Source corpus for IBM803.
- **Important content/config:** Sparse 8-bit table input (`HAS_HOLES=1`).
- **Dependencies:** `ibm803.c`/`ibm803.h` + `8bit-gap.c`.
- **Integration role:** Hebrew mapping regression source.
- **Risks:** Missing-byte handling may differ by converter path if tables drift.
- **Study notes:** Pair analysis with `IBM803..UTF8` rather than raw rendering.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM803..UTF8`
- **Purpose:** Expected UTF-8 output for IBM803.
- **Important content/config:** Hebrew letters/finals and basic punctuation/currency; simpler than IBM4899 (fewer bidi controls/specials visible).
- **Dependencies:** Used by test runner for forward compare.
- **Integration role:** Golden fixture for baseline Hebrew page.
- **Risks:** Confusion with IBM4899 behavior differences.
- **Study notes:** Useful for comparing legacy Hebrew codepage variants.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM856`
- **Purpose:** Source corpus for IBM856.
- **Important content/config:** 8-bit source with holes (`HAS_HOLES=1`), DOS-style legacy page layout.
- **Dependencies:** `ibm856.c`/`ibm856.h`.
- **Integration role:** Input for Hebrew DOS-page regression checks.
- **Risks:** Visual placeholder output hides box-drawing vs letter mappings.
- **Study notes:** Expect mixed script + pseudographics in UTF-8 result.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM856..UTF8`
- **Purpose:** Expected UTF-8 output for IBM856.
- **Important content/config:** Hebrew letters plus block/box-drawing characters and legacy symbols.
- **Dependencies:** Compared by `run-iconv-test.sh`.
- **Integration role:** Ensures pseudographics are preserved, not remapped incorrectly.
- **Risks:** Terminal fonts can mislead on box-drawing correctness.
- **Study notes:** Verify code points of line-drawing chars precisely.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM901`
- **Purpose:** Source corpus for IBM901.
- **Important content/config:** Full-table single-byte source (`HAS_HOLES=0`).
- **Dependencies:** `ibm901.c`/`ibm901.h`.
- **Integration role:** Baltic/Latin extended conversion tests.
- **Risks:** Many diacritics create high chance of near-miss substitutions.
- **Study notes:** Use with `IBM901..UTF8` as definitive map.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM901..UTF8`
- **Purpose:** Expected UTF-8 output for IBM901.
- **Important content/config:** Latin letters with Baltic diacritics, punctuation quotes, currency symbols.
- **Dependencies:** Expected forward output for IBM901.
- **Integration role:** Verifies full 256-entry deterministic mapping.
- **Risks:** Typography-style quote chars (`”`, `“`, `’`) often regress.
- **Study notes:** Track locale-specific letters (`Ą Į Ū…`) carefully.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM902`
- **Purpose:** Source corpus for IBM902.
- **Important content/config:** Full 8-bit source (`HAS_HOLES=0`).
- **Dependencies:** `ibm902.c`/`ibm902.h`.
- **Integration role:** Latin codepage validation.
- **Risks:** Similar but not identical to other ISO-8859-like sets.
- **Study notes:** Distinguish from IBM922/901 mappings.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM902..UTF8`
- **Purpose:** Expected UTF-8 output for IBM902.
- **Important content/config:** Mostly ISO-8859-2-like Latin repertoire plus Š/Ž variants and full punctuation/currency block.
- **Dependencies:** Forward-result fixture for IBM902.
- **Integration role:** Regression oracle for Central European mapping.
- **Risks:** Cross-page confusion (IBM902 vs IBM922) in maintenance.
- **Study notes:** Useful baseline for “all-bytes-defined” single-byte converters.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM9030`
- **Purpose:** Source corpus for IBM9030.
- **Important content/config:** Full table (`HAS_HOLES=0`) raw test bytes.
- **Dependencies:** `ibm9030.c`/`ibm9030.h` via `8bit-gap.c`.
- **Integration role:** Thai codepage source fixture.
- **Risks:** Thai combining/ordering nuances not visible in raw file.
- **Study notes:** Analyze with corresponding UTF-8 fixture for semantics.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM9030..UTF8`
- **Purpose:** Expected UTF-8 output for IBM9030.
- **Important content/config:** Thai script letters, marks, Thai digits, punctuation, currency; includes some special spacing/control code points.
- **Dependencies:** Compared in forward conversion tests.
- **Integration role:** Canonical expected mapping for IBM9030.
- **Risks:** Combining marks and non-spacing characters are error-prone.
- **Study notes:** Validate sequence order, not just glyph display.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM9066`
- **Purpose:** Source corpus for IBM9066.
- **Important content/config:** Sparse source (`HAS_HOLES=1`) with visible blank runs indicating undefined slots.
- **Dependencies:** `ibm9066.c`/`ibm9066.h`.
- **Integration role:** Thai-variant regression input.
- **Risks:** Undefined-byte behavior can differ from IBM9030.
- **Study notes:** Compare direct diffs between IBM9030/9066 outputs for variant analysis.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM9066..UTF8`
- **Purpose:** Expected UTF-8 output for IBM9066.
- **Important content/config:** Thai repertoire with controls and symbols; mapping order differs from IBM9030 in control region handling.
- **Dependencies:** Used as golden output for IBM9066 forward conversion.
- **Integration role:** Detects converter/table regression in Thai variant.
- **Risks:** Invisible control differences can pass casual review.
- **Study notes:** Include C0/C1 comparison when debugging.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM921`
- **Purpose:** Source corpus for IBM921.
- **Important content/config:** Full single-byte table (`HAS_HOLES=0`).
- **Dependencies:** `ibm921.c`/`ibm921.h`.
- **Integration role:** Baltic/Latin conversion source.
- **Risks:** Near overlap with IBM901 can cause mistaken fixture swaps.
- **Study notes:** Verify charset name strictly in tests.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM921..UTF8`
- **Purpose:** Expected UTF-8 output for IBM921.
- **Important content/config:** Same visible mapping profile as IBM901 UTF-8 fixture (Baltic diacritics + punctuation block).
- **Dependencies:** Forward-compare target.
- **Integration role:** Ensures IBM921 implementation remains byte-identical to its intended mapping table.
- **Risks:** Duplicate-looking fixtures can hide accidental cross-link errors.
- **Study notes:** Keep file pairing explicit in test manifests.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM922`
- **Purpose:** Source corpus for IBM922.
- **Important content/config:** Full table (`HAS_HOLES=0`), classic 8-bit layout.
- **Dependencies:** `ibm922.c`/`ibm922.h`.
- **Integration role:** Central/Eastern European mapping source.
- **Risks:** Easy to conflate with IBM902 due similar Latin blocks.
- **Study notes:** Use output file for definitive distinctions.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM922..UTF8`
- **Purpose:** Expected UTF-8 output for IBM922.
- **Important content/config:** Full Latin-extended mapping with Š/Ž and full punctuation/currency set; no holes.
- **Dependencies:** Used in forward `cmp` by test runner.
- **Integration role:** Golden 1:1 map for full 256-byte codepage.
- **Risks:** Single-character drift breaks deterministic round-trip.
- **Study notes:** Good reference for full-table 8-bit converter behavior.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM930`
- **Purpose:** Source test corpus for IBM930.
- **Important content/config:** Very large, stateful EBCDIC Japanese byte stream; includes shift/control behavior and many multibyte regions (rendered as opaque `�@` patterns in text view).
- **Dependencies:** `ibm930.c` (stateful SI/SO logic, SBCS+DBCS tables) and `ibm930.h`; exercised by `run-iconv-test.sh`.
- **Integration role:** Stress fixture for stateful decoder/encoder correctness, not just static table mapping.
- **Risks:** Editing or line-ending changes can corrupt state transitions; text rendering is not trustworthy.
- **Study notes:** Treat as binary test asset; inspect with hex and state-machine-aware tooling.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM930..UTF8`
- **Purpose:** Expected UTF-8 output for IBM930.
- **Important content/config:** Huge mixed repertoire: ASCII/control placeholders, kana, extensive CJK ideographs, Greek/Cyrillic, symbols, box drawing, private-use planes; reflects stateful CP930 coverage.
- **Dependencies:** Forward oracle for `IBM930 -> UTF8`.
- **Integration role:** Validates both mapping tables and state transitions (SI/SO boundaries) indirectly through expected text stream.
- **Risks:** Contains many compatibility forms and private-use points; tiny drift is hard to detect visually.
- **Study notes:** Use byte-level `cmp` as intended; avoid normalization/filtering in analysis tools.

### FILE: `sources/base-system/glibc/iconvdata/testdata/IBM932`
- **Purpose:** Source corpus for IBM932.
- **Important content/config:** Large byte corpus for mixed single/double-byte Japanese codepage (rendered mostly opaque as `�` sequences); designed to cover broad table space.
- **Dependencies:** `ibm932.c`/`ibm932.h` with SBCS+DBCS lookup paths and special reverse-mapping handling; used by iconv test runner.
- **Integration role:** Input side of regression tests for CP932-like behavior, including many edge mappings.
- **Risks:** Human-readable inspection is poor; accidental transcoding/encoding changes can invalidate fixture.
- **Study notes:** Keep as raw bytes; investigate via converter tables and binary diffs.

