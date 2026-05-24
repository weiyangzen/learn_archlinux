### CHUNK: `sources/desktop/gtk/testsuite/gtk/compose/large` (bytes 524288–786432)

- **Purpose**
  - This chunk is a dense section of a large Compose-table test fixture: key-sequence rules mapped to single Unicode outputs.
  - It appears designed to stress GTK compose parsing/lookup with very large rule counts and many non-BMP characters.

- **Important symbols/configuration**
  - Rule format is consistent: ``<Cancel> <k1> <k2> : "X"``.
  - `"<Cancel>"` is the fixed lead keysym in this region; the next two keysyms vary across `0-9` and `a-z` (base36-like space).
  - Right-hand side is a quoted single Unicode scalar (many historic/script-plane code points).
  - Chunk starts mid-stream (leading garbled `�"`), indicating partial-byte extraction, not file corruption in itself.

- **Dependencies**
  - Depends on GTK/XKB-style compose parsing semantics (keysym tokenization, sequence matching, quoted UTF-8 output decoding).
  - Implicit dependency on stable Unicode handling for supplementary planes.

- **Integration role**
  - Serves as data input for tests in `testsuite/gtk/compose`, likely validating:
    - parser correctness on huge files,
    - deterministic compose-sequence lookup,
    - handling of wide Unicode range outputs.

- **Risks / edge cases**
  - Large-table performance/memory pressure in parser and matcher.
  - UTF-8 boundary/decoding issues with high-plane code points.
  - Potential key-sequence collision/override behavior if duplicate sequences exist elsewhere in file.
  - Locale/font/display differences can hide issues if tests only assert rendered output instead of codepoint equality.

- **Study notes**
  - Sequence space looks systematic (base36 progression), suggesting generated rather than hand-authored content.
  - Output codepoints generally increase through many script blocks with occasional jumps; discontinuities are expected where Unicode ranges are sparse/reserved.
  - For verification, inspect adjacent chunks for header/comments/generator hints and any duplicate-rule handling expectations.
