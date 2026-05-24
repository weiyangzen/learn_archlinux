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
