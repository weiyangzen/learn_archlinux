# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ucd-table.hh

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ucd-table.hh`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ucd-table.hh/chunk-d8bfd75798af-00001-of-00002_research.md` |
| 2 | 262144-420557 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ucd-table.hh/chunk-d8bfd75798af-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d8bfd75798af-00001-of-00002`

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ucd-table.hh` (chunk 1/2)

- **Purpose**
  - Generated Unicode Character Database lookup tables for HarfBuzz.
  - Encodes Unicode 17.0.0 property data in compressed arrays for fast runtime lookup (general category, combining class, script, decomposition/composition-related mappings, mirrored-glyph deltas).

- **Important symbols / configuration in this chunk**
  - Generation provenance in header comment:
    - `gen-ucd-table.py ucd.nounihan.grouped.xml hb-script-list.h`
    - Unicode version: `17.0.0`.
  - Major static maps:
    - `_hb_ucd_sc_map[176]`: compact script-id → `hb_script_t` mapping (`HB_SCRIPT_*` values).
    - `_hb_ucd_dm1_p0_map`, `_hb_ucd_dm1_p2_map`: decomposition-related index/value tables.
    - `_hb_ucd_dm2_u32_map`, `_hb_ucd_dm2_u64_map`: encoded 3-codepoint mappings via `HB_CODEPOINT_ENCODE3_*` macros.
    - Large packed property payloads: `_hb_ucd_u8`, `_hb_ucd_u16`, `_hb_ucd_i16`.
  - Inline lookup helpers (performance-critical):
    - `_hb_ucd_gc(unsigned u)` — general category.
    - `_hb_ucd_ccc(unsigned u)` — canonical combining class.
    - `_hb_ucd_bmg(unsigned u)` — bidi mirror glyph delta/index via `_hb_ucd_i16`.
    - `_hb_ucd_sc(unsigned u)` — script code.
    - `_hb_ucd_dm(unsigned u)` — decomposition mapping index/value.
    - `_hb_ucd_b4(...)` nibble extractor helper.
  - Compile-time branching:
    - `#ifndef HB_OPTIMIZE_SIZE` path includes larger/faster tables.
    - `#elif !defined(HB_NO_UCD_UNASSIGNED)` alternate table set begins in this chunk (continues in chunk 2).

- **Dependencies**
  - Internal HarfBuzz header: `hb.hh`.
  - `<stdint.h>`.
  - HarfBuzz enums/macros/types: `hb_script_t`, `HB_SCRIPT_*`, `HB_CODEPOINT_ENCODE3`, `HB_CODEPOINT_ENCODE3_11_7_14`.

- **Integration role**
  - Core data source for HarfBuzz Unicode property queries used during shaping/normalization-related decisions.
  - This is vendored in Qt’s `qtbase` 3rdparty HarfBuzz copy, so Qt text shaping behavior inherits these tables directly.

- **Risks / maintenance concerns**
  - **Do not hand-edit**: generated offsets/packing are brittle; manual changes risk silent property corruption.
  - Unicode-version skew risk: behavior differences if code assumes another UCD version.
  - Macro/config path divergence (`HB_OPTIMIZE_SIZE`, `HB_NO_UCD_UNASSIGNED`) can produce different memory/perf/coverage characteristics.
  - Boundary guards (`u<... ? ... : default`) are safety-critical; changing packing constants can cause misindexing.

- **Study notes**
  - Treat this file as a compiled data artifact; understand/modify via generator scripts, not direct edits.
  - To debug a property result, trace the corresponding inline function’s pack-table index chain and bounds fallback.
  - Need chunk 2 to fully review the alternate (`HB_NO_UCD_UNASSIGNED`) branch completion and closing declarations.

### Chunk 2: `chunk-d8bfd75798af-00002-of-00002`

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
