# Research: sources/desktop/glib/glib/tests/NormalizationTest.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/glib/glib/tests/NormalizationTest.txt`
Chunk count: 11

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00001-of-00011_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00002-of-00011_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00003-of-00011_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00004-of-00011_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00005-of-00011_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00006-of-00011_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00007-of-00011_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00008-of-00011_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00009-of-00011_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00010-of-00011_research.md` |
| 11 | 2621440-2827429 | `Docs/researches/chunks/sources/desktop/glib/glib/tests/NormalizationTest.txt/chunk-7f277aa2cc34-00011-of-00011_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7f277aa2cc34-00001-of-00011`

### `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `chunk-7f277aa2cc34-00001-of-00011`)

- **Purpose**
  - Canonical Unicode normalization conformance dataset (`NormalizationTest-17.0.0.txt`, dated **2025-06-30**), used to verify `NFC/NFD/NFKC/NFKD` behavior against Unicode-defined expected outputs.

- **Important symbols / configuration**
  - File format is semicolon-separated 5 columns: `source; NFC; NFD; NFKC; NFKD`.
  - Comment lines start with `#`.
  - Section markers: `@Part0` (“Specific cases”) and `@Part1` (“Character by character test”).
  - Conformance invariants are explicitly listed at top (idempotence and cross-form equivalence rules).

- **Dependencies**
  - Depends on Unicode Character Database semantics and normalization rules (header references UAX/UTR docs via TR44).
  - Consumed by a test parser/harness that must interpret hex code point sequences, comments, and section markers correctly.

- **Integration role**
  - Acts as golden test vectors for normalization implementation correctness.
  - Covers canonical composition/decomposition and compatibility mappings across many scripts and symbol blocks.

- **Risks / pitfalls**
  - Very large data volume: test runtime and parser performance/memory sensitivity.
  - Parsing fragility: strict semicolon column count, whitespace-separated code points, and marker/comment handling.
  - Version drift risk: Unicode updates can legitimately change expected mappings.
  - This chunk ends mid-record (`AC8C;...`), so chunk-local processing must not assume complete final line/context.

- **Study notes**
  - `@Part0` stresses edge cases: combining mark order, reorder classes, overlay marks (`0334`), ligatures, Hangul composition boundaries, and script-specific complexities (Hebrew, Arabic, Indic, Japanese).
  - `@Part1` systematically enumerates per-code-point mappings, heavily exercising compatibility decompositions (circled numbers, unit symbols, radicals, era names, Roman numerals, etc.).
  - High-value focus areas for review: canonical ordering, Hangul algorithmic decomposition/composition, and compatibility-only transformations in `NFKC/NFKD`.

### Chunk 2: `chunk-7f277aa2cc34-00002-of-00011`

## `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `00002/00011`)

### Purpose
This chunk is a large **test-vector table** for Unicode normalization, focused almost entirely on **Hangul syllables**.  
It provides expected normalized forms used to verify normalization correctness.

### Important symbols / format
- Each record is semicolon-delimited with 5 normalization columns plus a comment:
  - `source; NFC; NFD; NFKC; NFKD; # (...) NAME`
- In this Hangul region, the pattern is consistent:
  - `source == NFC == NFKC` (precomposed Hangul syllable)
  - `NFD == NFKD` (decomposed Jamo sequence, e.g. `1100 1166 11A8`)
- Comments include readable glyphs and Unicode names, e.g. `HANGUL SYLLABLE ...`.
- Code point progression is mostly contiguous and systematic (e.g. ranges around `AC8D` through `B5ED` in this chunk).

### Dependencies
- Depends on Unicode normalization semantics (canonical/compatibility decomposition rules).
- Consumed by GLib normalization tests (data fixture role), so parser expectations are strict:
  - semicolon field count/order
  - valid hex code points
  - UTF-8 text integrity

### Integration role
- Acts as authoritative expected-output data for regression testing normalization behavior (especially Hangul algorithmic decomposition/composition).
- This section specifically stress-tests dense Hangul blocks, not mixed-script edge cases.

### Risks
- High sensitivity to formatting errors (delimiter count, missing fields, bad hex).
- Chunk ends mid-line (`... # (뗭; 뗭; �`), so this view is **boundary-truncated**; don’t treat that as file corruption without checking adjacent chunks.
- Manual edits are risky due to volume and repetitive structure; small mistakes are hard to spot.

### Study notes
- Useful for validating understanding of Hangul algorithmic normalization:
  - precomposed syllable ↔ Jamo triplets (`L V [T]`).
- In this region, compatibility normalization does not diverge from canonical normalization for Hangul entries.
- Good candidate for automated lint/check scripts (field-count + hex validation) if doing repository-wide data integrity checks.

### Chunk 3: `chunk-7f277aa2cc34-00003-of-00011`

### `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `chunk-7f277aa2cc34-00003-of-00011`)

**Purpose**
- This chunk is test data for Unicode normalization conformance, focused on Hangul syllables.
- It validates that precomposed Hangul syllables normalize to expected NFC/NFD/NFKC/NFKD forms.

**Important symbols / structure**
- Each record follows the standard 5-column normalization format:  
  `c1;c2;c3;c4;c5; # comment`
- In this region, rows are mostly:
  - `c1 == c2 == c4`: precomposed Hangul syllable (e.g., `B610` 또)
  - `c3 == c5`: decomposed Jamo sequence (e.g., `1104 1169 ...`)
- The chunk spans many contiguous Hangul code points (roughly `U+B5EE` onward), covering syllable families for leading Jamo like `1104` (ᄄ), `1105` (ᄅ), `1106` (ᄆ), `1107` (ᄇ), `1108` (ᄈ).

**Dependencies**
- Depends on Unicode normalization rules (especially algorithmic Hangul composition/decomposition).
- Consumed by GLib normalization test code (parser/executor in the test suite), not standalone logic.

**Integration role**
- Acts as a canonical oracle dataset for regression tests of GLib’s UTF-8 normalization behavior.
- Ensures Hangul handling remains correct across code changes.

**Risks / caveats**
- This chunk begins and ends mid-line (byte-sliced chunk), so local parsing of the chunk alone can appear malformed.
- Some visible glyph inconsistencies are likely extraction/rendering artifacts; trust hex code points over rendered glyphs.
- Manual edits are high risk due to dense, sequential, machine-generated structure.

**Study notes**
- Treat this as generated conformance data, not hand-maintained text.
- If validating integrity, check:
  - monotonic code point progression,
  - per-row 5-field normalization invariants,
  - Hangul decomposition consistency with Unicode’s algorithmic formula.

### Chunk 4: `chunk-7f277aa2cc34-00004-of-00011`

## CHUNK: `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk-7f277aa2cc34-00004-of-00011)

- **Purpose**
  - This chunk is test data for Unicode normalization conformance, specifically Hangul syllables.
  - It provides expected mappings across normalization forms (NFC/NFD/NFKC/NFKD) for many precomposed Korean syllables.

- **Important symbols / structure**
  - Line format follows the standard 5-field normalization test pattern:  
    `c1;c2;c3;c4;c5; # comment`
  - In this chunk, examples are mostly:
    - `c1 == c2 == c4` (precomposed Hangul syllable code point)
    - `c3 == c5` (decomposed Jamo sequence, e.g. `1108 1169 11B7`)
  - Comments include human-readable Hangul names (e.g., `HANGUL SYLLABLE ...`), useful for debugging failures.
  - Codepoint ranges in this segment move through Hangul blocks (e.g., starting around `BF50`) and iterate systematically over jongseong variants (`11A8`..`11C2`).

- **Dependencies**
  - Depends on Unicode normalization semantics (especially canonical Hangul composition/decomposition rules).
  - Consumed by GLib test code that parses this file and validates normalization outputs.

- **Integration role**
  - Acts as an oracle dataset for regression/conformance tests of GLib normalization behavior.
  - Ensures GLib’s normalization implementation stays aligned with Unicode data-driven expectations, especially for algorithmic Hangul cases.

- **Risks / edge cases**
  - This is a partial chunk; the last line is truncated (`C8B5...`), so chunk-local parsing is incomplete by itself.
  - Any parser bug in handling semicolon fields, hex sequences, or comments can create false failures.
  - Hangul is algorithmic; incorrect implementation may still pass some scripts but fail broad ranges like this one.

- **Study notes**
  - The dataset is highly regular; use it to verify invariants:
    - precomposed syllable stays stable under NFC/NFKC,
    - decomposes to Jamo under NFD/NFKD.
  - Good target for spotting off-by-one errors in Hangul syllable math and trailing consonant handling.

### Chunk 5: `chunk-7f277aa2cc34-00005-of-00011`

### `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `7f277aa2cc34-00005-of-00011`)

- **Purpose**
  - This chunk is normalization conformance data for Hangul, used to verify Unicode normalization behavior (canonical decomposition/composition stability).
  - It enumerates many precomposed Hangul syllables (`U+C8..` through `U+D2..` in this slice) with their Jamo decomposition.

- **Important symbols / structure**
  - Records are semicolon-separated with 5 normalization fields, consistent with Unicode NormalizationTest layout (`c1;c2;c3;c4;c5`) plus a comment.
  - In this Hangul-heavy region, patterns are mostly:
    - `c1 == c2 == c4` (precomposed syllable),
    - `c3 == c5` (canonical Jamo sequence like `110C 116C 11A8`).
  - Comments include readable glyph/name hints like `# ... HANGUL SYLLABLE ...`; authoritative values are the hex codepoint fields.

- **Dependencies**
  - Data format depends on Unicode normalization test conventions (UAX #15 test-vector style).
  - Runtime dependency is the GLib test parser/executor that reads this file and checks NFC/NFD/NFKC/NFKD expectations.

- **Integration role**
  - Acts as a golden test corpus for GLib Unicode normalization code paths.
  - This specific chunk stresses Korean Hangul algorithmic normalization across many leading consonant/vowel/final consonant combinations.

- **Risks / caveats**
  - The chunk begins and ends mid-line (`4; # ...` at start, truncated final line), so apparent malformed lines here are chunk-boundary artifacts, not necessarily file defects.
  - Editing by hand is high-risk: a single codepoint/semicolon error can silently invalidate many conformance checks.
  - Occasional apparent glyph/comment oddities should be treated cautiously; test logic should trust hex fields over rendered glyphs.

- **Study notes**
  - Hangul normalization here is largely algorithmic and regular; useful for validating both decomposition (LV/LVT → Jamo) and recomposition.
  - For analysis/debugging, focus on hex triplets (`L V [T]`) rather than romanized comment names.
  - If investigating failures, first confirm parser behavior on partial/truncated input vs full file ingestion.

### Chunk 6: `chunk-7f277aa2cc34-00006-of-00011`

## `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `7f277aa2cc34-00006-of-00011`)

- **Purpose**
  - This chunk is test-vector data for Unicode normalization conformance in GLib. Each line encodes expected normalization relationships for one code point/sequence.

- **Key structure / symbols**
  - Semicolon-delimited 5-field format consistent with Unicode `NormalizationTest.txt` style: input plus expected normalized forms (commonly used to validate NFC/NFD/NFKC/NFKD behavior).
  - Trailing comments provide rendered glyphs and Unicode names, which make spot-checking human-readable.
  - This segment spans:
    - Large **Hangul syllable** ranges (e.g., `D219`…`D7A3`) with algorithmic decompositions to Jamo (e.g., `1110 116D 11B0`).
    - **CJK Compatibility Ideographs** (`F900`+), mapping compatibility code points to unified ideographs.
    - **Alphabetic/Script presentation forms** (Latin ligatures `FB00`+, Hebrew presentation forms, Arabic presentation forms/ligatures `FB50`+ / `FC00`+ / `FD00`+).

- **Dependencies**
  - Depends on GLib’s Unicode normalization engine and Unicode data tables being aligned to the same Unicode version as this test file.
  - Depends on parser logic that correctly interprets multi-code-point fields and hex codepoint sequences.

- **Integration role**
  - Acts as authoritative golden data for normalization tests; failures here usually indicate regressions in decomposition/composition rules, compatibility mappings, or version skew in Unicode tables.

- **Risks / pitfalls**
  - High sensitivity to Unicode-version drift: updating normalization tables without updating this file (or vice versa) will cause broad failures.
  - Presentation-form and compatibility mappings are dense and easy to mishandle if parser/tokenization is wrong.
  - One visible anomaly in the provided snippet (`D78D` comment glyphs appear inconsistent) may indicate copy/extraction artifact; worth verifying against the canonical source before treating as a real defect.

- **Study notes**
  - Validate invariants by family:
    - Hangul precomposed ↔ Jamo decomposition.
    - Compatibility ideograph → canonical unified ideograph stability.
    - Ligature/presentation forms → compatibility decomposition behavior.
  - If debugging failures, first isolate whether they are parser issues, Unicode table version mismatch, or actual normalization logic bugs.

### Chunk 7: `chunk-7f277aa2cc34-00007-of-00011`

### `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `00007/00011`)

**Purpose**
- This chunk is a large conformance corpus for Unicode normalization behavior, not executable code.
- It validates decomposition/composition and canonical ordering across many compatibility blocks and combining-mark edge cases.

**Important symbols / structure**
- Record format is `field1;field2;field3;field4;field5; # comment`.
- In this file family, the 5 fields are the expected normalization-equivalent forms used by test harnesses (source + normalized targets).
- `@Part2 # Canonical Order Test` marks a section switch from compatibility mappings to combining-mark reordering stress tests.
- This chunk heavily covers:
  - Arabic presentation/ligature forms (`FDxx`, `FExx`).
  - Fullwidth/halfwidth compatibility chars (`FFxx`, `FFE*`).
  - Math alphanumeric symbols (`1D400+` ranges).
  - Arabic Mathematical Alphabetic Symbols (`1EE00+`).
  - Enclosed/squared symbols (`1F100+`, `1F200+`).
  - CJK compatibility ideographs (`2F800+`).
  - Canonical-order permutations with dense combining-mark stacks after `@Part2`.

**Dependencies**
- Depends on Unicode normalization data/model (canonical decomposition, compatibility decomposition, combining classes).
- Consumed by GLib’s normalization test runner/parser (must handle comments, section markers, BMP + supplementary code points).

**Integration role**
- Acts as a golden oracle for GLib text normalization regressions.
- Ensures `NFC/NFD/NFKC/NFKD`-equivalent outputs remain correct across scripts and symbol families, including non-Latin and astral planes.

**Risks**
- Very sensitive to Unicode-version drift; updates can legitimately change expected rows.
- Parser fragility risk: very long lines, huge code point values, and dense combining sequences.
- High risk of false failures if UTF-8 decoding, code-point tokenization, or combining-class sorting is off by one rule.
- Chunk is truncated mid-record at the end (`0061 059A 0316 1DFA ...`), so this view is incomplete by design.

**Study notes**
- Treat this as data-driven spec input, not hand-authored logic.
- For debugging failures, map failing row to:
  1. decomposition rule,
  2. canonical combining class ordering,
  3. recomposition eligibility.
- The `@Part2` cases are especially useful for diagnosing canonical-order bugs that pass simpler Latin-only tests.

### Chunk 8: `chunk-7f277aa2cc34-00008-of-00011`

### `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `00008/00011`)

- **Purpose**
  - This chunk is normalization conformance data: each line gives one test vector with multiple equivalent forms and expected normalization outputs.
  - It stress-tests canonical ordering and compatibility behavior for dense combining-mark stacks, especially across mixed scripts.

- **Important symbols / structure**
  - Each record has **5 semicolon-separated fields** plus a comment. In this file format, those fields are the canonical test tuple used by Unicode normalization conformance suites.
  - The comment includes rendered sequences and code point names, which makes debugging failed cases practical.
  - This chunk heavily uses patterns like `0061 ... 0062` (`a ... b`) with many combining marks inserted/reordered.

- **What this chunk specifically covers**
  - Large runs of combining marks with reordering pressure (`0315`, `0300`, `0316`, `1DFA`, etc.).
  - Cross-script mark interactions: Hebrew (`05xx`), Arabic (`06xx/08xx`), Syriac (`07xx`), Samaritan (`08xx`), N’Ko (`07E*`), Mandaic (`085*`), plus newer/supplementary marks (e.g., `16FF0`, `1D16D`).
  - Cases where some forms compose (e.g., `0061 + 0323 -> 1EA1`) while others remain decomposed due to ordering/class constraints.

- **Dependencies**
  - Depends on Unicode normalization rules/data (canonical combining classes, decomposition/composition mappings, exclusion rules).
  - Depends on correct UTF-8/Unicode scalar handling for BMP + non-BMP code points.

- **Integration role**
  - Serves as ground-truth input for GLib normalization tests (verifying normalization APIs against Unicode conformance vectors).
  - Protects against regressions in ordering, composition, and script-mixing behavior when Unicode tables or normalization code are updated.

- **Risks / failure modes**
  - Mis-parsing semicolon fields or comments can invalidate expected outputs silently.
  - Incorrect combining-class sorting logic causes subtle failures in mixed-mark stacks.
  - Non-BMP handling bugs (surrogates/UTF-16 assumptions) can break cases containing `1D16D`, `16FF0`, etc.
  - Over-normalizing or under-normalizing compatibility-related forms can create NFC/NFKC mismatches.

- **Study notes**
  - Treat each line as a **5-way normalization invariant** rather than a simple input/output pair.
  - Prioritize debugging by comparing failing code points’ combining classes and composition opportunities.
  - This chunk is especially useful for validating edge behavior in multilingual text pipelines, not just Latin-centric paths.

### Chunk 9: `chunk-7f277aa2cc34-00009-of-00011`

## `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `00009/00011`)

**Purpose**
- This chunk is dense Unicode normalization test data: semicolon-separated normalization forms plus a trailing human-readable comment.
- It stress-tests canonical ordering and normalization stability for long sequences of combining marks across many scripts.

**Important symbols / configuration in this chunk**
- Repeated 5-field line shape: `src; col2; col3; col4; col5; # (...)`.
- The data appears to follow the standard normalization-test pattern (canonical/compatibility forms), with permutations that should normalize to identical results.
- Heavy use of combining classes and edge marks, e.g.:
  - Accent/ordering anchors: `0315`, `0300`, `0316`, `1DFA`.
  - Cross-script marks: Hebrew (`05AE`, `059A`), Devanagari (`093C`, `094D`), Katakana voiced mark (`3099`), Vedic/Tibetan/Lao/Thai/Myanmar/Cyrillic combining ranges, newer combining marks (`1ABx`, `1ACx`, `1DEx`, `20Dx`, `2DEx`), and non-BMP marks like `16FF0`.
- Many paired lines swap combining-mark order to verify canonical reordering behavior.

**Dependencies**
- Depends on Unicode normalization rules and combining-class tables for the Unicode version used by GLib.
- Depends on the test harness/parser correctly splitting semicolon columns and ignoring/parsing comments safely.

**Integration role**
- Serves as a large golden corpus for GLib normalization tests.
- Validates that normalization implementation handles:
  - cross-script combining sequences,
  - high/rare code points,
  - reorder-equivalent inputs producing stable normalized outputs.

**Risks / failure modes**
- Unicode-version drift: new/changed combining properties can invalidate expected outputs.
- Parser fragility due to huge file size and very long lines.
- Subtle regressions if implementation mishandles non-BMP code points or combining-class sorting.
- False confidence if tests only check equality but miss malformed parsing or truncation.

**Study notes**
- For analysis, treat this chunk as “stress vectors for canonical ordering,” not language semantics.
- Focus on repeated motifs:
  - same code points in different orders,
  - identical expected normalized columns across permutations,
  - script-mixing designed to force strict combining-class behavior.
- If debugging failures, first inspect combining class ordering and Unicode data version alignment.

### Chunk 10: `chunk-7f277aa2cc34-00010-of-00011`

## CHUNK Notes: `sources/desktop/glib/glib/tests/NormalizationTest.txt` (bytes `2359296-2621440`)

- **Purpose**
  - This chunk is normalization conformance data (not executable code) used to verify Unicode normalization behavior on hard edge cases.
  - It stress-tests **combining mark reordering** and **canonical composition/decomposition** across many scripts and planes.

- **Important symbols / structure**
  - Each row follows the standard 5-field normalization test shape (`c1;c2;c3;c4;c5; # ...`), with code points plus a human-readable comment.
  - Repeated anchor patterns in this chunk:
    - `0315 0300 05AE` (comma-above-right + grave + Hebrew accent zinor) and variants.
    - `059A 0316 1DFA` (Hebrew yetiv + grave-below + dot-below-left) and variants.
    - Ordering permutations around the same marks (same set, different sequence) to verify canonical ordering stability.
    - Cases with precomposed `00E0` (`à`) vs decomposed `0061 0300`.
  - Heavy coverage of newer/rare combining marks and script-specific signs (e.g., musical, Glagolitic combining letters, Kharoshthi, Sogdian, Tai Yo, Wancho, Nag Mundari, etc.), including many non-BMP code points.

- **Dependencies**
  - Consumed by GLib normalization tests (the parser/harness that reads `NormalizationTest.txt`).
  - Depends on Unicode normalization rules and combining class data baked into GLib’s Unicode tables.

- **Integration role**
  - Acts as a canonical upstream-style dataset that validates `NFC/NFD/NFKC/NFKD` behavior end-to-end.
  - Protects against regressions when Unicode tables or normalization logic are updated.

- **Risks / gotchas**
  - **Parser correctness risk**: must handle non-BMP code points and long lines safely.
  - **Version drift risk**: if Unicode data in GLib lags this file’s version, expected results can mismatch.
  - **False debugging signals**: visual glyph rendering is unreliable here; correctness must be codepoint-based.

- **Study notes**
  - Treat this as a **data-driven conformance matrix**, not handwritten scenario tests.
  - When triaging failures, compare by:
    1. canonical ordering (combining class sort),
    2. composition opportunities (e.g., `a + grave -> à`),
    3. normalization form-specific expectations (`NFC/NFD/NFKC/NFKD`).
  - The repeated swapped-order pairs are intentional and are the key signal for ordering correctness.

### Chunk 11: `chunk-7f277aa2cc34-00011-of-00011`

## `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `...00011-of-00011`)

### Purpose
This final chunk is normalization conformance data, not executable code. It stress-tests Unicode normalization behavior in edge-heavy areas: combining-mark reordering, canonical composition/decomposition closure, and chained composites near the end of the file.

### Important symbols / structure
- Data lines use **5 semicolon-separated fields** plus a comment with glyphs/names (the standard normalization test layout).
- Section markers in this chunk:
  - `@Part3 # PRI #29 Test`
  - `@Part4 # Canonical closures (excluding Hangul)`
  - `@Part5 # Chained primary composites`
  - `# EOF`
- Coverage highlights in this chunk:
  - Complex combining-mark order cases mixing scripts (Hebrew, Adlam, Mende Kikakui, etc.).
  - Script-specific vowel-sign composition/decomposition (e.g., Tulu-Tigalari, Gurung Khema, Kirat Rai).
  - Large Greek polytonic canonical-closure matrix (many equivalent decomposition/composition paths).
  - Musical symbol combining flags (`1D16E..1D172`) and Hebrew presentation-form closure checks.

### Dependencies
- Depends on Unicode normalization rules/tables (canonical combining classes, decomposition mappings, composition exclusions) used by GLib’s normalization implementation.
- Consumed by GLib test harness that parses this file and validates normalization outputs per field.

### Integration role
- Acts as the authoritative regression corpus for Unicode normalization correctness.
- This chunk specifically closes out high-complexity equivalence classes and chained composition cases that catch subtle algorithmic regressions.

### Risks
- **Unicode version drift:** if GLib tables and this test file are out of sync, failures can be noisy or misleading.
- **Parser fragility:** very long lines, non-BMP code points, and multi-mark sequences can break simplistic parsers.
- **False confidence risk:** passing common Latin cases is insufficient; these tail sections are where rare-script and closure bugs surface.

### Study notes
- Read by section intent (`Part3` reorder stress, `Part4` closure completeness, `Part5` chained composition behavior).
- For debugging failures, compare failing row across all 5 fields and inspect combining class order before/after normalization.
- Prioritize failures in new-script blocks (Gurung Khema/Kirat Rai/Tulu-Tigalari), since they often reveal table-update or composition-chain bugs.
