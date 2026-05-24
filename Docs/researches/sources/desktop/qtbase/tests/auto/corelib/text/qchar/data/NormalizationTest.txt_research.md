# Research: sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt`
Chunk count: 10

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00001-of-00010_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00002-of-00010_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00003-of-00010_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00004-of-00010_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00005-of-00010_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00006-of-00010_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00007-of-00010_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00008-of-00010_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00009-of-00010_research.md` |
| 10 | 2359296-2462423 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt/chunk-86cffaa15836-00010-of-00010_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-86cffaa15836-00001-of-00010`

### `NormalizationTest.txt` (chunk `86cffaa15836-00001-of-00010`)
- **Purpose**: Canonical Unicode normalization conformance dataset (`NormalizationTest-8.0.0.txt`, dated 2015-02-13) used to verify that normalization implementations produce correct `NFC`, `NFD`, `NFKC`, and `NFKD` outputs.
- **Format/Symbols**:
  - 5 semicolon-delimited columns: `source; NFC; NFD; NFKC; NFKD`.
  - Control markers: `@Part0` (special/edge cases), `@Part1` (character-by-character test corpus).
  - Comment lines (`#`) include explicit invariants and character names.
- **Core conformance rules encoded here**:
  - Idempotence and cross-form equivalence for all 4 normalization forms.
  - Extra rule for unlisted assigned code points: they must normalize to themselves in all forms.
- **What this chunk contains**:
  - Header with formal invariants.
  - `@Part0` examples stressing combining-mark reordering/composition (Latin + Hebrew samples).
  - Large `@Part1` segment spanning many scripts and compatibility mappings (Latin, Greek, Cyrillic, Arabic, Indic, Tibetan, CJK/Kangxi radicals, Japanese kana, Hangul Jamo/syllables), up through early Hangul syllables (`AC00` onward, ending here at `ACBA`).
- **Dependencies**:
  - Unicode Character Database rules referenced in header (`tr44`) and normalization algorithm behavior.
  - Test harness must parse hex code point sequences, semicolons, markers, and comments exactly.
- **Integration role in Qt**:
  - Serves as authoritative fixture data for `qtbase/tests/auto/corelib/text/qchar` normalization tests; harness likely iterates rows and asserts each column relationship against Qt normalization functions.
- **Risks/maintenance concerns**:
  - Version is fixed to Unicode 8.0.0; behavior differences can appear if runtime normalization tables are newer.
  - Parser fragility risk (marker handling, whitespace, empty fields/comments).
  - Compatibility mappings (`NFKC/NFKD`) can fold semantic distinctions; tests must compare expected forms, not semantic equivalence.
  - File is very large; inefficient parsing can slow CI.
- **Study notes**:
  - Treat `Part0` as edge-case regression set (ordering/composition pathologies).
  - Treat `Part1` as broad coverage baseline; use for targeted failure triage by script/range.
  - For debugging, first isolate failure by form (`NFC/NFD/NFKC/NFKD`), then inspect whether it is composition, decomposition, reorder, or compatibility-folding related.

### Chunk 2: `chunk-86cffaa15836-00002-of-00010`

### `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `86cffaa15836-00002-of-00010`)

**Purpose**
- This chunk is test data for Unicode normalization behavior, specifically dense Hangul coverage.
- It validates equivalence between precomposed Hangul syllables (e.g. `ACBB`) and decomposed Jamo sequences (e.g. `1100 1167 11BA`).

**Important symbols / structure**
- Records are semicolon-separated with 5 normalization fields plus a trailing comment.
- Observed pattern in this chunk: for Hangul syllables, fields 1/2/4 are usually identical precomposed forms, and fields 3/5 are decomposed Jamo.
- Comments include readable glyphs and names like `HANGUL SYLLABLE GYEOS`.
- Codepoint ranges here progress through large contiguous Hangul blocks (starting around `ACBB`, extending into `B61B` in this slice), with systematic variation of:
  - choseong (`1100`, `1101`, `1102`, `1103`, `1104`, …),
  - jungseong (`1167`..`1175`, etc.),
  - jongseong (`11A8`..`11C2`).

**Dependencies**
- Depends on normalization parser/runner in Qt `qchar` auto-tests.
- Semantics depend on Unicode normalization rules and Hangul composition/decomposition algorithm support in core text code.

**Integration role**
- Acts as authoritative regression corpus for NFC/NFD/NFKC/NFKD behavior in Qt text normalization.
- This segment stresses algorithmic Hangul handling rather than sparse edge-case samples, helping catch off-by-one/range bugs.

**Risks**
- High-volume, generated-style data: manual edits are error-prone and hard to review.
- Parser fragility risk if tooling assumes fixed spacing/comment format.
- Since this is a partial chunk, no visibility here into file headers/version metadata that may constrain interpretation.

**Study notes**
- Verify parser mapping of the 5 columns before using this data for custom tooling.
- For debugging failures, reduce to one failing line and confirm expected precomposed↔decomposed pair.
- When updating Unicode data, recheck Hangul block continuity and that all jongseong permutations remain covered.

### Chunk 3: `chunk-86cffaa15836-00003-of-00010`

## Chunk Notes: `NormalizationTest.txt` (bytes `524288-786432`)

### Purpose
This chunk is part of Unicode normalization conformance test data used by Qt’s `qchar` tests. It provides expected normalization outputs for a large contiguous block of **Hangul syllables**.

### Important Symbols / Data Shape
- Each record follows the standard `NormalizationTest.txt` 5-field format:
  - `c1;c2;c3;c4;c5; # ...`
- In this Hangul-heavy region, patterns are mostly:
  - `c1 == c2 == c4` (precomposed Hangul syllable)
  - `c3 == c5` (decomposed Jamo sequence like `110x 116x [11xx]`)
- Comments label codepoint and name, e.g. `HANGUL SYLLABLE ...`.
- Coverage in this slice advances through many syllable series (e.g. `DD*`, `R*`, `M*`, `B*`, `BB*`), showing algorithmic enumeration of Hangul combinations.

### Dependencies
- Depends on Unicode normalization definitions (UAX #15) and canonical Hangul decomposition/composition rules.
- Consumed by Qt normalization test logic that parses semicolon-separated codepoint sequences.

### Integration Role
- Acts as a golden-reference corpus for regression testing `QChar`/Unicode normalization behavior.
- Validates that Qt normalization matches Unicode reference outputs for NFC/NFD/NFKC/NFKD-equivalent columns.

### Risks / Quality Concerns
- Extremely high risk of human-edit mistakes; this data should be treated as generated/reference, not manually curated.
- Chunk begins/ends mid-stream and appears to include boundary artifacts:
  - Starts with `LABLE DDOLB` (likely partial/cut text).
  - Ends with a truncated final line (`BF7E...`), indicating this is not a complete logical segment.
- A few visible comment glyph mismatches in the snippet may be copy/extraction artifacts; verify against source file bytes before concluding file corruption.
- Any editor auto-normalization or encoding conversion could silently break test intent.

### Study Notes
- This chunk is a good example of Hangul normalization invariants:
  - Precomposed syllables remain stable under composed forms.
  - Decomposed forms are deterministic `L + V (+ T)` Jamo sequences.
- For parser validation, check:
  - Exactly 5 semicolon fields per logical line.
  - Hex-token parsing with optional multi-codepoint sequences.
  - Comment stripping after `#` without affecting field parsing.

### Chunk 4: `chunk-86cffaa15836-00004-of-00010`

### `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `chunk-86cffaa15836-00004-of-00010`)

- **Purpose**: This chunk is normalization conformance data, used as test vectors for Unicode normalization behavior in Qt’s `qchar` text tests.
- **Observed structure**: Lines follow the standard 5-field semicolon format used by Unicode NormalizationTest files (source + normalized/decomposed forms), with trailing comments naming each code point (for example, `HANGUL SYLLABLE ...`).
- **Chunk scope**: This segment is dominated by precomposed Hangul syllables and their Jamo decompositions, roughly spanning code points around `BF7F` through `C8E3` (from `BBWAE...` into `JYO...` ranges).
- **Important symbols/data patterns**:  
  - Precomposed Hangul syllable code points (`U+AC00`-style blocks).  
  - Decomposition sequences using Jamo (`1100`/`116x`/`11xx` ranges).  
  - For these Hangul rows, composed forms and compatibility-composed forms appear identical, while decomposition fields show explicit Jamo sequences.
- **Dependencies**: Consumed by Qt’s normalization test harness under `qtbase/tests/auto/corelib/text/qchar`; behavior depends on parser correctness for this line format and Unicode normalization logic in Qt corelib.
- **Integration role**: Provides exhaustive, deterministic regression coverage so normalization code changes can be validated against Unicode conformance data, especially for algorithmic Hangul composition/decomposition.
- **Risks / caveats**:  
  - Chunk starts mid-line with corrupted-looking prefix (`��...`), consistent with byte-sliced chunking rather than source corruption in the full file.  
  - Misparsing semicolon fields or comment handling would silently invalidate test coverage.  
  - Any Unicode-version mismatch between data and implementation can cause broad false failures.
- **Study notes**: For Hangul entries here, focus on verifying round-trip invariants (compose/decompose/recompose) and confirming the parser handles very large, repetitive ranges efficiently without truncation or off-by-one errors.

### Chunk 5: `chunk-86cffaa15836-00005-of-00010`

### CHUNK Notes — `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `86cffaa15836-00005-of-00010`)

- **Purpose (in this chunk):** Data-driven normalization conformance cases for a large contiguous Hangul range, validating precomposed syllables against decomposed Jamo sequences.
- **What is visible:** Lines are semicolon-delimited records with 5 codepoint fields plus a comment (`# ... HANGUL SYLLABLE ...`). This chunk spans mostly `U+C8E4` through about `U+D247`, covering many `J*`, `C*`, `K*`, `T*` Hangul syllables.
- **Important symbols/patterns:**
  - Field pattern appears as `X;X;L V [T];X;L V [T]` for Hangul (e.g., `C8FC;C8FC;110C 116E;C8FC;110C 116E`).
  - `110x/111x` = choseong (initial consonant), `116x/117x` = jungseong (vowel), `11Ax..11Cx` = jongseong (final consonant).
  - Comments provide human-readable syllable names and romanized tags (`JYONG`, `JJWEO`, `KYO`, etc.).
- **Normalization behavior represented:** For these Hangul entries, canonical and compatibility-composed forms are identical to the source code point, while decomposed forms expand to Jamo triples/doubles (algorithmic Hangul decomposition coverage).
- **Dependencies:** Consumed by Qt Core text normalization tests (qchar/corelib test harness parser) and indirectly validates Qt’s Unicode normalization implementation against Unicode test vectors.
- **Integration role in repo:** Acts as authoritative test data, not executable logic. Changes here directly alter normalization regression coverage.
- **Risks / gotchas:**
  - Extremely high-volume, machine-generated style: manual edits are error-prone.
  - Parser fragility risk if delimiters/comments/hex formatting are altered.
  - Chunk boundaries show partial context (`GS` at start, truncated last line), so interpretation must avoid assumptions about missing header rules outside this slice.
- **Study notes:**
  - When debugging Hangul normalization failures, map failing syllable to its `L V T` components from column 3/5.
  - Verify whether a failure is in composition (expecting single syllable) vs decomposition (expecting Jamo sequence).
  - Keep this file synchronized with the Unicode normalization test version used by the rest of the test pipeline.

### Chunk 6: `chunk-86cffaa15836-00006-of-00010`

## Chunk Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk-86cffaa15836-00006-of-00010)

### Purpose
This chunk is conformance test data for Unicode normalization in Qt (`qchar` text tests).  
It enumerates code-point mappings across normalization forms (canonical + compatibility), used to verify that Qt’s normalization behavior matches Unicode rules.

### Important symbols / configuration
- Record format is 5 semicolon-separated fields plus comment:
  `c1;c2;c3;c4;c5; # (...) NAME`
- In this chunk, data heavily covers:
  - **Hangul syllables** (`U+D247..U+D7A3`): precomposed syllables mapped to Jamo sequences (e.g., `1110 116F ...`) in decomposition columns.
  - **CJK Compatibility Ideographs** (`U+F900..U+FAxx`): compatibility chars mapped to unified ideographs.
  - **Presentation/Ligature blocks**:
    - Latin ligatures (`FB00..FB06`)
    - Hebrew presentation forms (`FB1D..FB4F`)
    - Arabic presentation forms/ligatures (`FB50..FDC3...` in this partial chunk)
- Comments include human-readable glyphs and Unicode names; useful for manual diff/debug.

### Dependencies
- Depends on Unicode normalization definitions and decomposition mappings for the Unicode version bundled with this Qt snapshot.
- Consumed by Qt autotests under `corelib/text/qchar`; parser/test logic must correctly read semicolon-delimited hex sequences and multi-code-point decompositions.

### Integration role
- Serves as a **golden corpus** for normalization regressions.
- Validates behavior across scripts where normalization is tricky: Hangul algorithmic decomposition, compatibility ideographs, and Arabic/Hebrew presentation forms.

### Risks / edge cases
- Very large generated dataset: easy to break if edited manually.
- Parsing is strict: malformed delimiters/hex tokens can invalidate broad portions of tests.
- This is a **partial chunk** ending mid-entry (`FDC3...`), so local reasoning must avoid assumptions about following lines.
- One visible anomaly to double-check in upstream full file: line near `D78D` comment appears visually inconsistent in the pasted chunk (likely copy/paste/render artifact, but worth verifying against source file).

### Study notes
- For Hangul lines, pattern is highly regular and algorithmic; ideal for verifying canonical decomposition/composition invariants.
- For compatibility/presentation forms (CJK, Hebrew, Arabic), decomposition pressure is mostly in compatibility forms, making this section key for NFK* behavior validation.

### Chunk 7: `chunk-86cffaa15836-00007-of-00010`

## `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `00007/00010`)

**Purpose**
- This chunk is normalization test data (not executable code) used to validate Unicode normalization behavior in Qt text handling.
- It heavily exercises **compatibility decomposition/recomposition** and then switches to **canonical combining mark ordering** tests (`@Part2 # Canonical Order Test`).

**Important symbols / structure**
- Record shape is `C1;C2;C3;C4;C5; # comment`, matching Unicode NormalizationTest conventions.
- The first large block in this chunk covers compatibility-heavy characters:
  - Arabic presentation forms and ligatures (`FDF*`, `FE7*`…).
  - Vertical/small/fullwidth/halfwidth compatibility forms (`FE10..`, `FF00..`).
  - Mathematical alphanumeric symbols (`1D400+` ranges) mapping to base Latin/Greek/digits.
  - Enclosed/alternative symbols and CJK compatibility ideographs (`1F1xx`, `2F8xx..2FA1D`).
- `@Part2` starts canonical-order vectors with dense combining-mark permutations (e.g., Hebrew accents, Tibetan signs, overlay marks), intended to verify reordering by combining class.

**Dependencies**
- Depends on Unicode normalization data model and combining-class rules from UCD/UAX #15.
- Test harness must correctly parse:
  - Semicolon-delimited fields.
  - Hex code point sequences (including supplementary plane code points).
  - Inline comments and section markers like `@Part2`.

**Integration role**
- Serves as a golden corpus for `qchar`/normalization unit tests in QtBase.
- Ensures normalization APIs produce expected NFC/NFD/NFKC/NFKD outputs across edge scripts and compatibility mappings.

**Risks / gotchas**
- High risk of parser or normalization regressions with:
  - Astral characters and long multi-codepoint decompositions.
  - Compatibility-only mappings (especially fullwidth/math alphabets/CJK compatibility ideographs).
  - Combining-mark canonical reordering with repeated/near-equal classes.
- Chunk boundaries are mid-file and mid-line (starts/ends truncated), so analysis must not assume local completeness.

**Study notes**
- Treat this as authoritative data-driven behavior, not logic.
- For debugging failures, isolate by section:
  1. compatibility mappings (pre-`@Part2`)
  2. canonical ordering (`@Part2`)  
- Verify test code preserves field ordering semantics and does not normalize comments/whitespace during parse.

### Chunk 8: `chunk-86cffaa15836-00008-of-00010`

## CHUNK `chunk-86cffaa15836-00008-of-00010` — `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt`

### Purpose
This chunk is dense **normalization conformance data** for Qt’s text core tests.  
It stresses canonical/compatibility normalization behavior on long combining-mark sequences, especially tricky **reordering by combining class** and interactions across many scripts.

### Important symbols / structure
- Each test line uses the standard 5-field normalization test pattern:
  `source; field2; field3; field4; field5; # comment`
  (used to verify NFC/NFD/NFKC/NFKD invariants).
- Repeated motifs:
  - Base letters around combining stacks (`0061 ... 0062` = `a...b`).
  - Frequent anchors: `0315`, `0300`, `05AE`, `059A`, `0316`, `302A`.
  - Precomposed checks (e.g., `00E0`, `00E1`, `00E4`) validate compose/decompose correctness.
- This slice heavily covers combining marks from:
  - Hebrew (`0591..05C7`, `FB1E`)
  - Arabic and Arabic Extended (`0610..08FF`)
  - Syriac (`0711..074A`)
  - Samaritan (`0816..082D`)
  - Mandaic (`0859..085B`)
  - Devanagari/Bengali/Gurmukhi/Gujarati/Oriya/Kannada/Malayalam/Tamil virama/nukta sets
  - Tibetan (`0F18..0FC6`)
  - Thai/Lao tone/vowel marks
  - Myanmar (`1037`, `1039`, `103A`, `108D`)
  - Ethiopic combining marks (`135D..135F`)
  - Musical symbol combining mark (`1D16D`, non-BMP)

### Dependencies
- Depends on Unicode normalization semantics:
  - decomposition mappings
  - canonical combining class (CCC) ordering
  - composition exclusions/compatibility mappings
- Consumed by Qt normalization test code in the `qchar` autotest pipeline (parser + normalization implementation).

### Integration role
- Serves as a **reference oracle**: expected normalized outputs for pathological sequences.
- Protects against regressions when updating:
  - Unicode data tables
  - normalization code paths in QtCore (`QChar`/`QString` normalization behavior).

### Risks / failure modes
- **Unicode-version drift**: stale tables vs test data can cause widespread failures.
- **Incorrect CCC reordering** across mixed scripts (many examples intentionally cross script boundaries).
- **Non-BMP handling risk** (`1D16D`) if code incorrectly iterates UTF-16 code units.
- Parser robustness: huge file/very long repetitive data; fragile split/comment handling would misread cases.
- False assumptions that marks are script-local; this corpus explicitly tests global canonical ordering.

### Study notes
- Treat this as generated/spec-derived data, not hand-maintained logic.
- For debugging failures:
  1. isolate failing line’s code points,
  2. inspect CCC values + decomposition mappings,
  3. compare each normalization form output stepwise.
- This chunk is a partial window; conclusions are limited to this region’s emphasis on combining-mark reorder/composition stress tests.

### Chunk 9: `chunk-86cffaa15836-00009-of-00010`

## `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `chunk-86cffaa15836-00009-of-00010`)

- **Purpose**
  - This chunk is conformance test data for Unicode normalization behavior (canonical ordering, canonical composition, and stability) used by Qt text normalization tests.
  - It stress-tests dense sequences of combining marks across many scripts, including BMP and non-BMP code points.

- **Important symbols / structure**
  - Each record follows the standard 5-column `NormalizationTest.txt` form: `c1;c2;c3;c4;c5; # comment`.
  - The visible patterns repeatedly verify:
    - Canonical reordering of combining marks by combining class.
    - Canonical composition (e.g., `0061 0300` becoming `00E0` in composed forms).
    - Equivalent outputs from differently ordered inputs.
  - Frequent mark families in this chunk:
    - Core accents used as anchors: `0315`, `0300`, `05AE`, `059A`, `0316`, `302A`, `3099`, `093C`, `0334`.
    - Large ranges of script-specific combining signs (Tai Tham, Balinese, Vedic, Cyrillic combining letters, etc.).
    - Half/ligature/enclosing overlays (`FE20`–`FE2F`, `20D0`–`20F0`).
    - Virama/joiner-like marks from many scripts (e.g., Kharoshthi, Brahmi, Sharada, Meetei Mayek, etc.).

- **Dependencies**
  - Depends on Unicode normalization data semantics: decomposition mappings, canonical combining classes, composition exclusions, and normalization algorithm rules.
  - Consumed by Qt’s `qchar`/core text normalization test harness (data-driven test input, not executable code itself).

- **Integration role**
  - Acts as a high-coverage fixture to detect regressions in Qt normalization for multilingual edge cases, especially cross-script combining interactions and non-BMP handling.
  - Complements algorithmic tests by providing authoritative expected outputs per sequence.

- **Risks / fragility**
  - Chunk is a partial slice (starts/ends mid-content), so standalone parsing is unsafe without full-file context.
  - Very long combining sequences can expose parser, UTF-16 indexing, surrogate handling, and performance issues.
  - Any Unicode version bump can invalidate expectations if data isn’t updated in lockstep with normalization tables.

- **Study notes**
  - Focus review on invariants: `NFC/NFD/NFKC/NFKD` relationships and repeated “swapped input, same normalized output” pairs.
  - This slice is heavily biased toward combining-mark ordering and composition stress, not general prose/script coverage.

### Chunk 10: `chunk-86cffaa15836-00010-of-00010`

## CHUNK Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `86cffaa15836-00010-of-00010`)

- **Purpose**
  - This tail chunk is a Unicode normalization conformance dataset segment, not executable code.
  - It stress-tests normalization with dense multi-mark sequences, especially rare combining marks and cross-script combinations.
  - It includes the `@Part3 # PRI #29 Test` section and reaches `# EOF`, so this is the file-ending portion.

- **Important symbols / configuration in this chunk**
  - Each test row uses **5 semicolon-separated fields** (`c1..c5` pattern used by NormalizationTest files), followed by a descriptive `# (...)` comment.
  - Frequent pattern: reordered combining marks around `0061` (`a`) and `0062` (`b`) to validate canonical ordering/composition stability.
  - Visible section marker: `@Part3 # PRI #29 Test` (historical normalization edge-case block).
  - Representative codepoint families exercised here:
    - Grantha combining signs (`11366..11374`)
    - Tirhuta/Siddham/Modi/Takri/Ahom virama/nukta marks
    - Bassa Vah tones (`16AF0..16AF4`)
    - Pahawh Hmong combining marks (`16B30..16B36`)
    - Musical combining marks (`1D165..1D1AD`) and Greek musical combining signs (`1D242..1D244`)
    - Mende Kikakui combining numbers (`1E8D0..1E8D6`)
    - Large Hangul coverage (precomposed syllables vs decomposed Jamo with `0334`)

- **Dependencies**
  - Depends on correct Unicode normalization tables/algorithms in the consumer:
    - Canonical combining class ordering
    - Canonical decomposition/composition
    - Compatibility mappings (for KC/KD columns)
  - Requires parser support for comments, directives (`@Part3`), and non-BMP code points.

- **Integration role**
  - Serves as golden input data for Qt Core text normalization tests (qchar test data path indicates fixture role).
  - This final chunk contributes high-entropy edge cases that catch regressions in combining-mark reorder/composition logic across scripts.

- **Risks**
  - **Unicode version drift**: if runtime tables differ from file version, false failures are likely.
  - **Non-BMP handling bugs**: many marks are outside BMP; UTF-16 surrogate handling must be correct.
  - **Ordering corner cases**: many rows rely on subtle combining-class reorder behavior.
  - **Chunk-boundary caveat**: this chunk starts mid-context (first token appears clipped), so standalone interpretation of very first line is incomplete.

- **Study notes**
  - Many adjacent line pairs are “same marks, different initial order” to verify identical normalized outcomes.
  - Rows with precomposed Latin (`00E0`) confirm expected composition in NFC/NFKC versus decomposed forms in NFD/NFKD.
  - Part3 entries heavily use `0334` (COMBINING TILDE OVERLAY) with script-specific vowel signs/Jamo to probe historically tricky composition boundaries.
