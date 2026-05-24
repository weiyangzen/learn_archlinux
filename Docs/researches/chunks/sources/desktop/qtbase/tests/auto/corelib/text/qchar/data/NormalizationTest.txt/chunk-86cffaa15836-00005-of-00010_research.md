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
