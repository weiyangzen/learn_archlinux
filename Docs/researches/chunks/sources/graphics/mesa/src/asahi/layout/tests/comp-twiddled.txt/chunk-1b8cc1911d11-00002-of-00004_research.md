### `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt` (chunk `chunk-1b8cc1911d11-00002-of-00004`)

- **Purpose**: This chunk is a large golden-data table for twiddled layout tests. Each row maps a format + dimension/config tuple to a hex expected value (likely computed layout metadata such as offset/size/stride-related result).

- **Important symbols/configuration**:
  - Formats present heavily in this chunk: `PIPE_FORMAT_R8G8B8A8_UNORM`, `PIPE_FORMAT_R8G8_UNORM`, `PIPE_FORMAT_R8_UNORM`, `PIPE_FORMAT_S8_UINT`.
  - Row shape is consistently 6 fields: `{ format, x, y, p4, p5, 0x... }`.
  - `x/y` include many boundary-focused values: exact powers of two and `±1` cases (`31/32/33`, `63/64/65`, …, `4095/4096/4097`).
  - `p5` grows like a level/exponent class (`5..13`), and `p4` varies (often `1..4` or `1..2`) depending on format block.

- **Dependencies**:
  - Depends on Gallium format enums (`PIPE_FORMAT_*` naming).
  - Consumed by Asahi layout test infrastructure (path indicates `layout/tests`; this file is data, not logic).

- **Integration role**:
  - Acts as regression oracle for layout/addressing behavior across many formats and edge dimensions.
  - Guards correctness around twiddled-layout boundary transitions and NPOT-to-POT rounding behavior.

- **Risks / quality concerns**:
  - Extremely large hand-maintained table is error-prone and hard to review.
  - Duplicate-looking rows appear (e.g., repeated tuples around `256x256` in earlier part), which may be intentional but are easy to desync.
  - Meaning of columns is implicit; without schema comments/parsing code, misinterpretation risk is high.

- **Study notes**:
  - Verify semantics of columns `p4/p5` in the parser/generator before editing.
  - Check monotonic and boundary-jump behavior of final hex values per format block.
  - Compare scaling across formats (`R8` vs `R8G8` vs `R8G8B8A8`) to confirm expected byte/block proportionality.
  - Prefer regenerating from source-of-truth generator rather than manual edits.
