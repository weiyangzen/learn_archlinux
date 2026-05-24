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
