# Research: sources/desktop/qtbase/util/unicode/data/LineBreak.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/util/unicode/data/LineBreak.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/LineBreak.txt/chunk-4f96b00478ab-00001-of-00002_research.md` |
| 2 | 262144-263180 | `Docs/researches/chunks/sources/desktop/qtbase/util/unicode/data/LineBreak.txt/chunk-4f96b00478ab-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4f96b00478ab-00001-of-00002`

## `sources/desktop/qtbase/util/unicode/data/LineBreak.txt` (chunk `00001/00002`, bytes `0-262144`)

- **Purpose**: Normative Unicode Character Database input (`LineBreak-17.0.0.txt`, dated 2025-07-29) mapping code points/ranges to `Line_Break` classes used by the Unicode Line Breaking Algorithm (UAX #14).
- **Important symbols/configuration**:
  - Data format: `codepoint_or_range ; Line_Break_Class # metadata`.
  - Explicit global default: `@missing: 0000..10FFFF; XX`.
  - Documented default overrides for unassigned ranges (notably many CJK/plane ranges default to `ID`, and `20A0..20CF` defaults to `PR`).
  - Class families visible in this chunk include control/spacing classes (`BK`, `CR`, `LF`, `SP`, `ZW`, `ZWJ`, `WJ`, `GL`, `CM`) and language/script-specific classes (`JL/JV/JT`, `H2/H3`, `SA`, `CJ`, `ID`, `RI`, `EB/EM`, etc.).
- **Dependencies**:
  - Semantics depend on UAX #14 (line-breaking rules) and UAX #44/UCD file conventions.
  - Practically consumed by parser/generator code in Qt’s Unicode tooling pipeline (inference from file location under `qtbase/util/unicode/data`).
- **Integration role**:
  - Source-of-truth table for generating runtime line-break property tables used by text layout and wrapping logic.
  - A versioned Unicode data input; behavior changes when this file version changes.
- **Risks / gotchas**:
  - **Chunk is incomplete**: ends mid-file at `2EBF0..2EE5D`; remaining assignments are in next chunk.
  - **Parser robustness**: whitespace/comment formatting is not perfectly uniform (e.g., `200D ; ZWJ# Cf`), so strict tokenizers can break.
  - **Enum drift risk**: class `HH` appears in assignments in this chunk; consumers must not hard-code an outdated class set.
  - **Version-sync risk**: if code/rules are older than Unicode 17 data, line-break behavior mismatches are likely.
- **Study notes**:
  - This file is exhaustive and range-heavy; table compression during codegen is essential.
  - Emoji-related classes (`EB`, `EM`, `RI`) and East Asian classes (`ID`, `CJ`, fullwidth/halfwidth blocks) are major behavior drivers for modern UI text.
  - Hangul syllable ranges are systematically mapped with `H2/H3` patterns, indicating algorithm-aware categorization rather than per-character hand curation.

### Chunk 2: `chunk-4f96b00478ab-00002-of-00002`

### CHUNK Notes: `LineBreak.txt` (supplementary-plane tail)
File: [sources/desktop/qtbase/util/unicode/data/LineBreak.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/util/unicode/data/LineBreak.txt)

**Purpose**
- This chunk defines Unicode line-break classes for high code points near the end of the table, especially CJK Extension ranges, tag/variation selector code points, and private-use planes.

**Important symbols / configuration**
- Format is `codepoint-or-range ; LB_CLASS # metadata`.
- `ID` (Ideographic): assigned to large CJK ranges, including many currently reserved `Cn` slots in those blocks.
- `CM` (Combining Mark): used for `E0001` (LANGUAGE TAG), `E0020..E007F` (tag chars), `E0100..E01EF` (variation selectors).
- `XX` (Unknown): used for private-use planes `F0000..FFFFD` and `100000..10FFFD`.

**Dependencies**
- Data-driven dependency on Unicode Line Break property definitions (UAX #14 style data format/classes).
- Consumed by Qt Unicode tooling/code generation under `qtbase/util/unicode` to produce runtime line-breaking behavior.

**Integration role**
- Acts as a terminal segment of the line-break property map for supplementary planes.
- Ensures East Asian ideographs in very high ranges are treated as ideographic for wrapping, while private-use stays unknown-class.

**Risks**
- Unicode-version drift: future Unicode releases may reassign currently reserved ranges; stale data can cause incorrect wrapping.
- Misclassification impact is broad because ranges are large (thousands of code points), so one class error affects many characters.
- `XX` handling depends on algorithm fallback in downstream implementation; behavior can differ if fallback rules change.

**Study notes**
- Notable policy choice: reserved CJK slots are proactively marked `ID`, likely for forward-compatible East Asian wrapping behavior.
- Tag/variation-selector ranges being `CM` means they should attach to a base character in line-breaking decisions rather than forming standalone break opportunities.
