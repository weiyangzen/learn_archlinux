# Research: sources/desktop/kwin/autotests/data/Framework 13.icc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/kwin/autotests/data/Framework 13.icc`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/kwin/autotests/data/Framework 13.icc/chunk-08ebb9606016-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/kwin/autotests/data/Framework 13.icc/chunk-08ebb9606016-00002-of-00003_research.md` |
| 3 | 524288-583156 | `Docs/researches/chunks/sources/desktop/kwin/autotests/data/Framework 13.icc/chunk-08ebb9606016-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-08ebb9606016-00001-of-00003`

## Chunk Research Notes — `sources/desktop/kwin/autotests/data/Framework 13.icc` (bytes `0–262144`)

- **Purpose:** Binary ICC display profile fixture for KWin autotests. It represents a real calibrated monitor profile (DisplayCAL/Argyll-generated) rather than a minimal synthetic sample.
- **What this chunk contains:** ICC header + full tag table + textual description blocks + large portions of LUT payloads (`mft2`), including full `A2B0`, full `A2B1`, and partial `B2A1`.

- **Important symbols/configuration (from parsed header/tag table):**
- Profile size in header: `0x0008E5F4` (`583156` bytes), so this chunk is partial.
- CMM/profile identifiers: `argl`, profile class `mntr`, color space `RGB `, PCS `XYZ `, `acsp`, platform `*nix`, creator/manufacturer `DCAL`.
- Datetime fields decode to `2024-10-07 20:36:54`.
- Tag count: `0x16` (`22`) entries.
- Core tags present: `desc`, `cprt`, `dmdd`, `lumi`, `wtpt`, `bkpt`, `arts`, `rXYZ`, `gXYZ`, `bXYZ`, `rTRC`, `gTRC`, `bTRC`, `A2B0`, `A2B1`, `B2A1`, `B2A0`, `targ`, `DevD`, `CIED`, `chrm`, `meta`.
- Embedded text seen: profile description (`Monitor 1 #1 2024-10-07 20-34 M XYZLUT+MTX`), copyright/tool string, and monitor output name (`eDP-1`).

- **Dependencies/format assumptions:**
- ICC v2-style structure with standard header + tag table layout.
- Uses LUT-based transform tags (`A2B*`/`B2A*`) and tone curves (`*TRC`), so test consumers must support matrix+LUT monitor profiles, not just simple matrix/TRC-only profiles.
- Includes private/vendor-ish metadata tags (`targ`, `DevD`, `CIED`, `meta`) commonly emitted by calibration toolchains.

- **Integration role in repo:**
- Serves as a heavyweight real-world profile fixture under `kwin/autotests/data` to exercise ICC parsing and color-transform handling paths (large payloads, many tags, nontrivial LUT data).

- **Risks / test fragility points:**
- **Opaque binary fixture:** hard to review diffs; accidental regeneration can silently change behavior.
- **Large LUT payloads:** can increase test I/O and parse time.
- **Partial-chunk visibility:** tag payloads near file end (`targ`/`DevD`/`CIED`/`meta`) are outside this chunk, so end-of-file integrity can’t be fully validated from this slice alone.
- **Toolchain coupling:** profile content reflects DisplayCAL/Argyll conventions; parser behavior may differ across CMS implementations.

- **Study notes:**
- This chunk is enough to map profile structure and major transform tags.
- For complete reverse mapping, continue with later chunks to inspect full `B2A1` tail and end-of-file tags at offsets around `0x8B1F4+`.

### Chunk 2: `chunk-08ebb9606016-00002-of-00003`

### CHUNK Notes: `sources/desktop/kwin/autotests/data/Framework 13.icc` (bytes `262144–524288`)

**Purpose (inferred)**  
This is a mid-file binary segment of an ICC color profile used as autotest fixture data for KWin color-management paths.

**Important symbols / configuration seen in this chunk**  
- Binary ICC payload with large monotonic numeric ramps and dense lookup-table-like blocks.
- Visible type signature `mft2` appears in this range, which is an ICC LUT tag type (`lut16Type`) marker.
- Repeated structured sequences suggest CLUT + per-channel curve data rather than metadata text.

**Dependencies**  
- Requires an ICC parser/CMS implementation (likely via system color stack, e.g., LittleCMS-like behavior) in the KWin test path.
- Consumed as opaque binary test input; no source-level symbol references inside this file.

**Integration role in repo/tests**  
- Acts as deterministic test fixture input for profile parsing and/or color transform generation.
- This chunk likely contributes the heavy transform tables used to validate nonlinear color conversion behavior.

**Risks / maintenance concerns**  
- Opaque binary content makes review difficult; accidental corruption is hard to spot in diffs.
- Endianness/offset sensitivity: small byte shifts can invalidate tag offsets or LUT interpretation.
- Large LUT-heavy segments can increase test I/O/memory cost.

**Study notes / next inspection steps**  
- Dump full profile structure with `iccdump`, `exiftool`, or LittleCMS tools to map exact tag offsets crossing this chunk.
- Correlate with chunk 1 and 3 to confirm header/tag table vs. table payload boundaries.
- If tests fail, first verify file integrity (size/hash) before debugging parser logic.

### Chunk 3: `chunk-08ebb9606016-00003-of-00003`

## `sources/desktop/kwin/autotests/data/Framework 13.icc` (chunk `08ebb9606016-00003-of-00003`)

- **Purpose**
  - Binary ICC display profile fixture used by KWin autotests (likely for color-management parsing/transform tests).
  - This tail chunk includes both opaque LUT data and embedded Argyll/DisplayCAL calibration metadata.

- **Important symbols/configuration seen in this chunk**
  - Embedded CGATS-like text block (`CTI3`) with measurement setup:
    - `DEVICE_CLASS "DISPLAY"`, `COLOR_REP "RGB_XYZ"`, `OBSERVER "1931_2"`.
    - `NUMBER_OF_SETS 175` with `RGB_R RGB_G RGB_B -> XYZ_X XYZ_Y XYZ_Z` samples.
    - `TARGET_INSTRUMENT "X-Rite i1 DisplayPro, ColorMunki Display"`.
    - `LUMINANCE_XYZ_CDM2 "356.401019 394.203537 413.147580"`.
    - `NORMALIZED_TO_Y_100 "YES"`.
  - Argyll colprof args embedded:
    - `-qm -aX -bn ... DisplayCAL 3.9.12 and Argyll CMS 2.3.1`.
  - ICC tag-like structures near end:
    - `chrm` (chromaticity-related tag data),
    - `dict` containing key/value metadata such as:
      - `CMF_product=DisplayCAL`,
      - `CMF_version=3.9.12`,
      - `DATA_source=calib`,
      - accuracy metrics (`dE76 avg/max/rms`),
      - gamut metrics (`volume`, coverage for `srgb`, `adobe-rgb`, `dci-p3`).

- **Dependencies**
  - Any consumer must parse ICC binary correctly (likely LittleCMS/Qt/colord/KWin color pipeline).
  - Tests depending on this file rely on stable binary bytes, not just textual metadata.

- **Integration role**
  - Serves as a realistic, measured monitor profile sample for test coverage of:
    - ICC tag parsing,
    - matrix/LUT behavior,
    - metadata extraction paths.

- **Risks**
  - Binary fixture is fragile: accidental re-save/normalization can corrupt offsets/tag tables.
  - Large opaque numeric blocks make diffs/reviews hard; subtle corruption may pass casual review.
  - Embedded generated metadata (tool/version/date) may cause fixture churn if regenerated.

- **Study notes**
  - This is a **partial view (final chunk)**, so full ICC header/tag directory relationships are not fully visible here.
  - For deeper analysis, inspect with ICC tools (`iccdump`, `exiftool`, `profileinfo`) and compare parsed tags against this embedded `CTI3`/`dict` content.
