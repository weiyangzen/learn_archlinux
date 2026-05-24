## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ucd-table.hh` (chunk `d8bfd75798af-00002-of-00002`)

- **Purpose**
  - This chunk is the generated data/lookup core for HarfBuzz Unicode Character Database access.
  - It stores compressed property tables and exposes tiny inline decoders for key Unicode properties.

- **Important symbols/config**
  - Large generated arrays:
    - `_hb_ucd_u8[]`, `_hb_ucd_u16[]`, `_hb_ucd_i16[]`
  - Property lookup helpers:
    - `_hb_ucd_gc(unsigned u)` → General Category code (`uint8_t`)
    - `_hb_ucd_ccc(unsigned u)` → Canonical Combining Class (`uint8_t`)
    - `_hb_ucd_bmg(unsigned u)` → Bidi Mirroring Glyph delta/index (`int16_t`)
    - `_hb_ucd_sc(unsigned u)` → Script code (`uint8_t`)
    - `_hb_ucd_dm(unsigned u)` → Decomposition mapping index/value (`uint16_t`)
    - `_hb_ucd_b4(...)` → nibble unpack helper
  - `packtab` comments document the multistage compression shape used by each lookup.
  - There are two generated table/layout branches (`#else` section shown), each with different array sizes/base offsets and slightly different range guards (e.g., `u<1114110u` vs `u<1114112u`).

- **Dependencies**
  - Uses fixed-width integer types (`<stdint.h>`).
  - No runtime external dependency; all data is embedded in this header.
  - Depends on surrounding compile-time macros (not visible in this chunk) to pick the table/layout branch.

- **Integration role**
  - This header is a hot-path Unicode property backend consumed by HarfBuzz shaping/classification code.
  - Callers pass a codepoint; these functions decode compressed tables in O(1) with very low branching.

- **Risks**
  - High fragility if manually edited: offsets and stage indices are tightly coupled to generated tables.
  - Branch-specific constants must stay in sync with the chosen generated arrays; mismatch causes silent wrong property results.
  - Off-by-one/range-guard issues around Unicode max values are subtle and correctness-critical.
  - As header `static inline`, code size/perf tradeoffs depend on compiler inlining decisions.

- **Study notes**
  - Treat this file as **generated artifact**, not hand-maintained logic.
  - To understand behavior, trace one function end-to-end with a sample codepoint and follow each stage index.
  - Best review target is the table generator/update pipeline and Unicode version source, not this emitted blob.
  - For debugging property mismatches, compare outputs of `_hb_ucd_gc/_sc/_ccc/_dm` against authoritative Unicode data for edge codepoints (plane boundaries, unassigned ranges, mirrored characters).
