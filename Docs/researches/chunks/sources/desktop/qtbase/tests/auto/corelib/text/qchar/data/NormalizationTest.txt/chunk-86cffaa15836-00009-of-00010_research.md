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
