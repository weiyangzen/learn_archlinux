# Research: sources/multimedia/ffmpeg/libavcodec/twinvq_data.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/twinvq_data.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/twinvq_data.h/chunk-1823f5e0ce2b-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/twinvq_data.h/chunk-1823f5e0ce2b-00002-of-00003_research.md` |
| 3 | 524288-638384 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/twinvq_data.h/chunk-1823f5e0ce2b-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1823f5e0ce2b-00001-of-00003`

## CHUNK Notes — `sources/multimedia/ffmpeg/libavcodec/twinvq_data.h` (part 1/3)

### Purpose
This header is a **data blob** for FFmpeg’s TwinVQ decoder: bark-scale partition tables plus large quantization/codebook tables used during bitstream decode and spectral reconstruction.

### Important Symbols / Configuration
- `bark_tab_*` (`uint16_t` arrays): per-profile bark-band bucket sizes.
  - Naming pattern encodes mode/rate and FFT/window scale, e.g. `bark_tab_l22_1024`, `bark_tab_s44_128`.
  - File comment defines intended cumulative property of bark bins (nonstandard bark function).
- `struct twinvq_data` and static instance `tab`:
  - Contains many fixed tables (`fcb*`, `cb*`, `shape*`, `lsp*`).
  - Early comment explicitly says struct packaging allows direct indexing like `tab.fcb0808l[get_bits(...)]` while reducing malformed-input segfault risk.
- Data types:
  - Mostly `int16_t` quantized entries; some `float` (`lsp22_2`).

### Dependencies
- Only standard headers here: `<stddef.h>`, `<stdint.h>`.
- Functional dependency is external: decode logic (likely in TwinVQ decoder C file) must interpret table naming/layout correctly.

### Integration Role
- Acts as a **static lookup backend** for TwinVQ decode stages (vector/codebook decode, shape/gain/LSP-related reconstruction).
- The naming families (`cb0808*`, `cb1108*`, `cb1110*`, `cb1616*`, `cb2220*`, etc.) imply profile/stage-specific table selection logic in decoder code.

### Risks / Maintenance Concerns
- **Binary/data size pressure:** very large static tables in a header.
- **Inclusion discipline risk:** because data are `static const` in a header, including this header in multiple translation units duplicates storage (internal linkage copies).
- **Indexing fragility:** decoder bit-width/index calculations must match table sizes exactly; malformed streams or logic regressions could still cause OOB if guards are wrong.
- **Numeric edge handling:** presence of extrema (`-32768`, `32767`) means downstream scaling/accumulation must avoid overflow/clipping artifacts.

### Study Notes
- Treat this file as specification-grade constants, not algorithm logic.
- Useful reverse-map for reading decoder code:
  - `l/m/s` likely mode classes (long/medium/short).
  - `08/11/16/22/44` likely rate/profile buckets.
  - suffixes like `64/128/256/512/1024/2048` map to transform/window granularity.
- This chunk is partial (1/3): initializer for `tab` is mid-stream and truncated, so full table coverage and any trailing declarations are not visible here.

### Chunk 2: `chunk-1823f5e0ce2b-00002-of-00003`

## CHUNK: `sources/multimedia/ffmpeg/libavcodec/twinvq_data.h` (262144–524288)

### Purpose
This chunk is a pure static-data segment of TwinVQ decoder codebooks inside `tab` (the large `static const struct twinvq_data`). It contains no logic; it supplies quantization/codebook vectors used by runtime decode paths in `twinvqdec.c` for specific mode tuples (notably 22k and 44k families, plus shared FCB tables).

### Important symbols/configuration in this chunk
The chunk covers these initialized arrays (partial-to-full depending on offsets shown):

- `cb2220s0`, `cb2220s1`, `cb2220m0`, `cb2220m1`, `cb2220l0`, `cb2220l1`
- `cb2224s0`, `cb2224s1`, `cb2224m0`, `cb2224m1`, `cb2224l0`, `cb2224l1`
- `cb2232s0`, `cb2232s1`, `cb2232m0`, `cb2232m1`, `cb2232l0`, `cb2232l1`
- `cb4440s0`, `cb4440s1`, `cb4440m0`, `cb4440m1`, `cb4440l0`, `cb4440l1`
- `cb4448s0`, `cb4448s1`, `cb4448m0`, `cb4448m1`, `cb4448l0`, `cb4448l1`
- `fcb08l`, `fcb11l`, `fcb16l`, `fcb22l_1` (and corresponding `m/s` variants begin/continue in this region)

All are `int16_t` tables; values are signed fixed-point-like coefficients used by bark-envelope and spectrum reconstruction.  
In `twinvqdec.c`, these are selected via `TwinVQModeTab` entries for:

- `mode_22_20` → `fcb22*_1 + cb2220*`
- `mode_22_24` → `fcb22*_1 + cb2224*`
- `mode_22_32` → `fcb22*_2 + cb2232*` (this chunk includes the `cb2232*` part)
- `mode_44_40` → `fcb44* + cb4440*`
- `mode_44_48` → `fcb44* + cb4448*`

### Dependencies
- Type dependency: `<stdint.h>` (`int16_t`).
- Structural dependency: field order/sizes from `struct twinvq_data` in same header.
- Consumer dependency: `twinvqdec.c` mode tables reference these arrays by pointer (`tab.cb...`, `tab.fcb...`).
- Algorithm dependency: decode bit-widths and `cb_len_read` in mode tables must match exact table geometry/content.

### Integration role
This chunk is the data backbone for TwinVQ vector quantization at multiple bitrate/sample-rate modes. Decoder bitstream parsing yields indices; those indices dereference these tables to reconstruct bark envelopes/spectral components. Correct decode quality and bitstream compatibility rely on exact byte-for-byte values.

### Risks
- High regression risk if edited manually: one changed coefficient can subtly degrade decode quality without immediate crashes.
- Size/layout coupling risk: changing field sizes/order in `twinvq_data` would misalign all following designated initializers.
- Portability/perf risk is low (const static data), but binary size/cache footprint is significant.
- Fuzz/safety note: file comment indicates struct-based packing is intended to reduce malformed-bitstream segfault exposure via bounded array access patterns.

### Study notes
- Read this as generated/reference codec data, not maintainable hand-tuned logic.
- To understand effect, inspect `TwinVQModeTab` mapping in `twinvqdec.c` first, then trace where `cb0/cb1/bark_cb` pointers are dereferenced during frame reconstruction.
- Verification for any modification should be perceptual/bit-exact decode comparison, not unit tests alone.

### Chunk 3: `chunk-1823f5e0ce2b-00003-of-00003`

## `sources/multimedia/ffmpeg/libavcodec/twinvq_data.h` (chunk 3/3)

### Purpose
This chunk is the tail of TwinVQ decoder static data tables. It contains large, compile-time codebooks and lookup masks used by libavcodec’s TwinVQ path, plus final table wiring (`tabs[]`) that maps mode/index values to bitmask tables.

### Important symbols/configuration
- Large signed integer codebook arrays (continuations and full blocks), including:
  - `.fcb22l_2`, `.fcb22m_2`, `.fcb22s_2`
  - `.fcb44l`, `.fcb44m`, `.fcb44s`
  - `.shape08`, `.shape11`, `.shape16`, `.shape22_1`, `.shape22_2`, `.shape44`
- `lsp22_2`:
  - `float` table with many 16-value groups, then trailing correction-like values and constants.
  - Likely used for LSP/LPC spectral parameter reconstruction in a specific TwinVQ mode.
- Binary pattern tables:
  - `tab7` (35 columns), `tab8` (5), `tab9` (45), `tab10` (25), `tab11` (55), `tab12` (15)
  - Each row is a fixed 0/1 pattern.
- Dispatch table:
  - `tabs[]` entries `{ size, tab_ptr }` mapping IDs to one of the tab* matrices (or `{0, NULL}` for index 0).

### Dependencies
- Uses fixed-width integer types (`uint8_t`) and C aggregate initializers.
- Depends on surrounding declarations in this header (the designated `.fcb...`/`.shape...` fields imply a struct initialized earlier in the file).
- Consumed by TwinVQ decoder logic in libavcodec (outside this chunk).

### Integration role
- This file is data-only; no runtime logic here.
- Decoder code uses these constants for deterministic reconstruction/quantization behavior.
- `tabs[]` provides an indirection layer so decoder logic can select a bit-pattern table by index instead of hardcoding each table.

### Risks
- High fragility: any accidental value change can silently degrade decode quality.
- Index safety: consumers must strictly validate indices and row/column bounds for `tabs[]` and `tab*`.
- Maintenance risk: numeric blobs are difficult to review; regression impact is hard to localize without bit-exact tests.
- Size/cache impact: large static tables increase binary/data footprint.

### Study notes
- Treat this header as reference codec data, not algorithm code.
- To understand semantics, trace where `tabs[]` and `lsp22_2` are read in TwinVQ decode functions.
- For validation work, prioritize bit-exact decode tests and checksums on these tables before/after edits.
