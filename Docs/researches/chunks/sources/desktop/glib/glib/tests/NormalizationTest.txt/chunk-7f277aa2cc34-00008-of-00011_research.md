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
