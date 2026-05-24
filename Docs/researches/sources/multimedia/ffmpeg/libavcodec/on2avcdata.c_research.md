# Research: sources/multimedia/ffmpeg/libavcodec/on2avcdata.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/on2avcdata.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/on2avcdata.c/chunk-e5becd0079e0-00001-of-00002_research.md` |
| 2 | 262144-410485 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/on2avcdata.c/chunk-e5becd0079e0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e5becd0079e0-00001-of-00002`

## `sources/multimedia/ffmpeg/libavcodec/on2avcdata.c` (chunk `00001/00002`)

- **Purpose**
  - Static data blob for the FFmpeg On2 AVC decoder: scalefactor-band layouts, Huffman/codebook metadata, MDCT windows, and transform/filter coefficient tables.
  - This chunk is data-only (no functions), meant to be indexed by decode logic elsewhere.

- **Important symbols/config**
  - `on2avc_swb_start_*` arrays: scalefactor band start indices for long/short blocks and mode-specific variants (`mode_4/5/6` for 40k/44k profiles).
  - `ff_on2avc_modes_40`, `ff_on2avc_modes_44` (`On2AVCMode[8]`): per-mode descriptors (`grouping`, `num_swb`, `swb_start` pointer).
  - Scalefactor diff Huffman tables:
    - `ff_on2avc_scale_diff_syms`
    - `ff_on2avc_scale_diff_bits`
  - Codebook sizing macros:
    - `ON2AVC_CB_1_2_CODES` … `ON2AVC_CB_15_CODES`
  - Main codebook data:
    - `ff_on2avc_cb_lens[]` (code lengths; very large, segmented by codebook comments)
    - `ff_on2avc_cb_syms[]` (packed symbol values)
    - `ff_on2avc_cb_elems[]` (element count per codebook)
  - Window tables:
    - `ff_on2avc_window_long_32000[1024]`
    - `ff_on2avc_window_long_24000[1024]`
    - `ff_on2avc_window_short[128]`
  - Transform/filter tables:
    - `ff_on2avc_tab_10_*`, `ff_on2avc_tab_20_*`, `ff_on2avc_tab_40_*`, `ff_on2avc_tab_84_*`
    - grouped pointer tables: `ff_on2avc_tabs_4_10_*`, `ff_on2avc_tabs_9_20_*`, `ff_on2avc_tabs_19_40_*`
    - large internal `tabs_*` matrices used to expose per-bank pointers.

- **Dependencies**
  - Includes `on2avcdata.h` for type/constant declarations (`On2AVCMode`, `ON2AVC_SCALE_DIFFS`, exported symbol declarations).
  - Uses fixed-width integer types and floating-point constants expected by libavcodec decode routines.

- **Integration role**
  - Decoder-side entropy decode uses `*_bits`, `*_syms`, and codebook lengths/counts.
  - Spectral band parsing and block mode handling use `ff_on2avc_modes_*` + `swb_start` tables.
  - IMDCT/windowing and post-filter/transforms use long/short windows and `tab_*` coefficient sets.
  - Pointer indirection tables (`ff_on2avc_tabs_*`) let runtime pick one sub-table by mode/index without copying data.

- **Risks / maintenance concerns**
  - High risk of silent regressions from any manual edit: array lengths/order must match hardcoded codebook counts and decoder expectations.
  - `ff_on2avc_cb_lens` / `ff_on2avc_cb_syms` are huge and index-sensitive; off-by-one or reformat corruption would break bitstream decode.
  - Floating-point table precision/layout matters for output parity; accidental rounding/format changes can alter decoded audio.
  - Memory footprint is large; these are static const, so placement and linkage consistency matter for build size/startup behavior.

- **Study notes**
  - Treat this as a generated/authoritative table source, not hand-maintained logic.
  - Verify consistency via:
    - codebook segment lengths vs `ON2AVC_CB_*` macros,
    - `ff_on2avc_cb_elems[]` mapping order (15 codebooks),
    - mode table entries vs referenced `swb_start` array lengths.
  - This chunk ends mid-file (`tabs_20_84` region continues), so full table completeness must be checked against chunk `00002/00002`.

### Chunk 2: `chunk-e5becd0079e0-00002-of-00002`

### CHUNK Notes — `sources/multimedia/ffmpeg/libavcodec/on2avcdata.c` (chunk `...00002-of-00002`)

**Purpose**
- This chunk is a **data-only tail section** for On2 AVC in FFmpeg: large, precomputed numeric tables (`double`/`float`) used by decode math (likely transform/filter/windowing steps).
- No control flow or algorithms appear here; runtime behavior depends on consumers elsewhere in `libavcodec`.

**Important symbols / structure**
- `tabs_20_84[...]` (continued in this chunk): large coefficient matrix-like data blob.
- `ff_on2avc_tabs_20_84_1[20]`, `..._2[20]`, `..._3[20]`, `..._4[20]`:
  - Four pointer banks, each mapping 20 entries into contiguous slices of `tabs_20_84` (`[0..19]`, `[20..39]`, `[40..59]`, `[60..79]`).
  - This is a stable indirection layout for grouped table access.
- `ff_on2avc_ctab_1[2048]`, `ff_on2avc_ctab_2[2048]`, `ff_on2avc_ctab_3[2048]`, `ff_on2avc_ctab_4[2048]`:
  - Four large float tables with structured numeric patterns (including near-zero tails and values near ±2), consistent with precomputed transform/kernel constants.

**Dependencies**
- Compile-time: plain C types (`float`, `double`) and constant storage only.
- Link/runtime: external On2 AVC decode paths must reference these symbols with matching expected dimensions and indexing contracts.
- The pointer arrays explicitly depend on the underlying `tabs_20_84` layout staying unchanged.

**Integration role**
- Acts as a **shared constant backend** for the On2 AVC decoder implementation.
- Splitting into grouped pointer arrays suggests consumer code selects one of several coefficient families without recomputing tables.
- `ctab_*` arrays likely provide fixed-size transform helper data reused per block/frame.

**Risks**
- **High fragility to manual edits**: one changed literal or reordered row can silently degrade decode quality.
- **Index-coupling risk**: consumers likely assume hardcoded sizes (`20`, `2048`, and `tabs_20_84` segment boundaries).
- **Precision drift risk** if converted/reformatted (e.g., accidental type change, truncation, locale-based formatting).
- Large static tables increase binary/data footprint; cache behavior may matter in hot decode loops.

**Study notes**
- Treat this file as generated/reference data, not hand-tuned logic.
- When auditing correctness, prioritize:
  1. Symbol sizes and row counts,
  2. Exact ordering of `tabs_20_84` rows used by each `ff_on2avc_tabs_20_84_*`,
  3. Consumer index ranges in decoder code.
- Useful next cross-reference targets: On2 AVC decoder source that indexes `ff_on2avc_tabs_20_84_*` and `ff_on2avc_ctab_*` to confirm semantic mapping.
