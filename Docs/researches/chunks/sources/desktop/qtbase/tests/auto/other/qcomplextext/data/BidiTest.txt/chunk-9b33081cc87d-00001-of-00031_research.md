### CHUNK Notes: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (bytes 0–262144)

**Purpose**
- This is Unicode’s conformance test data (`BidiTest-10.0.0.txt`) for validating UBA (Unicode Bidirectional Algorithm) implementations.
- It provides expected embedding levels and visual reorder results for many bidi-class sequences, including short exhaustive combinations and known pitfall patterns.

**Important symbols / configuration**
- `@Levels:` expected resolved levels per input token; `x` means level is intentionally unspecified by UBA.
- `@Reorder:` expected visual order (indices of logical input positions), excluding `x`-level items.
- Data line format: `<bidi-class sequence> ; <bitset>`.
- Bitset paragraph settings: `1=auto-LTR`, `2=LTR`, `4=RTL`, combined (for example `7`) to run multiple paragraph modes.
- Frequent bidi classes in this chunk: `L R AL EN AN ES ET CS NSM B S WS ON LRE LRO RLE RLO PDF BN LRI RLI FSI PDI`.
- `#Count:` gives expected number of cases in each block.

**Dependencies**
- Depends on Unicode UBA semantics and Unicode 10.0.0 test definitions.
- Consumed by Qt test logic in `qcomplextext` (parser/runner must interpret directives and compare engine output).

**Integration role**
- Acts as a golden oracle for regression testing Qt text layout/bidi resolution.
- Ensures deterministic checks across paragraph directions, embedding controls, isolates, and neutral/number behavior.

**Risks / caveats**
- Scope limits are explicit: no bidi paired-bracket effects here, single-paragraph assumption, no line-break/L3/L4 behavior coverage.
- Unicode version is dated (10.0.0); newer bidi behavior or classes may need supplementary data.
- Very large combinatorial blocks can mask parser bugs if directive handling (`@...`, `x`, omitted reorder entries) is incorrect.
- This chunk is partial and ends mid-block, so any local analysis is incomplete by design.

**Study notes**
- Start by understanding directive semantics (`@Levels`, `@Reorder`, bitset) before reading case matrices.
- Use `#Count` as sanity checks when validating parser ingestion.
- Treat this file as generated/structured test corpus rather than hand-authored logic.
