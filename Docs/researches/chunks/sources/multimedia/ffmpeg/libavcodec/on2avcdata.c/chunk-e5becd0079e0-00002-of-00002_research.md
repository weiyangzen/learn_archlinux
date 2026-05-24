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
