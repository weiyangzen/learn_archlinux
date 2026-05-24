# Research: sources/multimedia/ffmpeg/libavcodec/metasound_data.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/metasound_data.h`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/metasound_data.h/chunk-0b832883a744-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/metasound_data.h/chunk-0b832883a744-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/metasound_data.h/chunk-0b832883a744-00003-of-00004_research.md` |
| 4 | 786432-920659 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/metasound_data.h/chunk-0b832883a744-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0b832883a744-00001-of-00004`

### Chunk: `sources/multimedia/ffmpeg/libavcodec/metasound_data.h` (partial)

**Purpose**
- Data-only header for FFmpeg’s MetaSound decoder (`libavcodec`), containing large `static const int16_t` lookup/codebook tables used during decode.
- No executable logic in this chunk; it is a coefficient repository.

**Important symbols / configuration visible in this chunk**
- Include guard: `AVCODEC_METASOUND_DATA_H`.
- Dependency include: `#include "twinvq.h"`.
- Large families of tables, e.g.:
  - `cb0806sl0`, `cb0806sl1`, `cb0806ss0`, `cb0806ss1`, `cb0806sm0`, `cb0806sm1`
  - `cb0808l0/l1`, `cb0808s0/s1`, `cb0808m0/m1`, `cb0808sl0/sl1`, `cb0808ss0/ss1`, `cb0808sm0/sm1`
  - `cb1110l0/l1`, `cb1110s0/s1`, `cb1110m0/m1`, `cb1110sl0` (and likely more after chunk end)
- Naming strongly suggests codec mode/group + table class + bank index (`0/1`), with exact ordering significant to consumers.
- Recurrent boundary-like values (notably `8192`/`-8192`) indicate fixed-point encoded coefficients.

**Dependencies**
- `int16_t` typing and TwinVQ-related structures/macros are expected from FFmpeg/TwinVQ headers.
- Runtime dependency is inverse: decoder code depends on these arrays’ exact content, shape, and symbol names.

**Integration role**
- Acts as static decode model data for MetaSound/TwinVQ path.
- Decoder implementation likely selects among these tables by bitstream mode/profile and performs vector/codebook reconstruction.

**Risks**
- High fragility: single-value edits can silently degrade audio quality or break bit-exact behavior.
- Potential tight coupling risk: if consumer code assumes specific table lengths/layouts, mismatch causes OOB or decode corruption.
- Build/runtime footprint: very large readonly data increases object size and cache pressure.
- Maintainability risk: table meaning is opaque without external spec or generator provenance.

**Study notes**
- Next step for understanding should be cross-reference usage sites (`metasound`/`twinvq` decoder source) to map each prefix/suffix to decode stage.
- Verify whether table sizes are hardcoded in consuming code; add/check static assertions if available.
- Preserve verbatim data and ordering; if regeneration is needed, require deterministic source + checksum validation.

### Chunk 2: `chunk-0b832883a744-00002-of-00004`

### Chunk Notes — `sources/multimedia/ffmpeg/libavcodec/metasound_data.h` (bytes 262144–524288)

**Purpose**
- This chunk is a **data-only segment** of the MetaSound decoder tables: many `static const int16_t` arrays with names like `cb1110*`, `cb1616*`, `cb2224*`, `cb4432*`.
- It appears to store large, precomputed **codebook/vector coefficient data** used by runtime decode paths (likely vector quantization / transform reconstruction).

**Important symbols / structure**
- Repeated naming pattern:
  - Prefix families: `cb1110`, `cb1616`, `cb2224`, `cb4432`
  - Variants: `l`, `s`, `m`, `sl`, `ss`, `sm`
  - Bank suffixes: `0` / `1`
- Example symbols in this chunk:
  - `cb1110sl1`, `cb1110ss0`, `cb1110ss1`, `cb1110sm0`, `cb1110sm1`
  - `cb1616l0`, `cb1616l1`, `cb1616s0`, `cb1616s1`, `cb1616m0`, `cb1616m1`, `cb1616sl0`, `cb1616sl1`, `cb1616ss0`, `cb1616ss1`, `cb1616sm0`, `cb1616sm1`
  - `cb2224l0`, `cb2224l1`, `cb2224s0`, `cb2224s1`, `cb2224m0`, `cb2224m1`, `cb2224sl0`, `cb2224sl1`, `cb2224ss0`, `cb2224ss1`, `cb2224sm0`, `cb2224sm1`
  - `cb4432l0` begins near the end of this chunk.
- Values are signed 16-bit coefficients; many are clustered small, with occasional high-magnitude values (including `8192` and nearby), suggesting normalization/scaling anchors.

**Dependencies**
- Direct: `int16_t` type (`stdint.h` / FFmpeg’s integer typedef context).
- Indirect: decoder logic elsewhere in `libavcodec` that selects and indexes these arrays.

**Integration role**
- These tables are likely indexed by mode/profile/block-type decisions in MetaSound decode functions.
- Header inclusion enables zero-runtime-generation of codebooks and deterministic decode behavior.

**Risks**
- **Silent decode regressions** if values/order change (no local logic here to catch semantic corruption).
- **Indexing safety is external**: out-of-range indexing bugs would occur in consuming code, not in this header.
- Large static tables increase binary/data footprint; copy/paste or formatting edits are high-risk.

**Study notes**
- Next step: inspect the MetaSound decoder source that references `cb*` symbols to map:
  - which mode uses which family (`1110/1616/2224/4432`)
  - expected vector lengths and table counts per symbol.
- Add/verify guard tests (or decode-reference vectors) around codebook selection paths, since this file itself is pure constants.

### Chunk 3: `chunk-0b832883a744-00003-of-00004`

## CHUNK Notes: `sources/multimedia/ffmpeg/libavcodec/metasound_data.h` (chunk `00003/00004`)

### Purpose
This chunk is a **data-table segment** of MetaSound codec constants: large `static const int16_t` arrays used as fixed codebooks/quantization lookup data during decode/encode paths. No control logic appears here.

### Important Symbols / Configuration
The chunk contains many table families, including:

- `cb4432*` variants (`l1`, `s0`, `s1`, `m0`, `m1`)
- `cb4440*` variants (`sl0/sl1`, `ss0/ss1`, `sm0/sm1`)
- `cb4448*` variants (`sl0/sl1`, `ss0/ss1`, `sm0/sm1`)
- `fcb8*`, `fcb11*`, `fcb16*`, `fcb22*` with suffixes like `l`, `s`, `m`, `sl`, `ss`, `sm`

Observed naming suggests grouped codebooks by mode/profile and possibly block size or band class (inferred from prefixes/suffixes and numeric families).

### Dependencies
- Direct type dependency: `int16_t` (standard fixed-width integer definitions).
- Runtime dependency: decoder/encoder code in MetaSound implementation that indexes these exact tables by mode/state.

### Integration Role
These arrays are likely consumed by MetaSound decode stages as deterministic lookup sources. They are effectively part of the codec spec implementation: changing values changes decoded output/bitstream behavior.

### Risks
- **Indexing safety risk**: table consumers must match exact expected lengths/order.
- **Data integrity risk**: single-value corruption causes audible artifacts or decode mismatch.
- **Maintenance risk**: naming is dense and easy to misuse without explicit mapping docs.
- **Footprint/perf tradeoff**: large static tables increase binary/data size but avoid runtime generation.

### Study Notes
- This is a **middle chunk**, so declarations are incomplete in isolation (some tables begin/end outside this slice).
- One visible pattern to verify later: some families appear paired (`*0/*1`) and mode-suffixed (`l/s/m/sl/ss/sm`), implying multi-stage or channel/state-specific lookup sets.
- Follow-up reading target should be the MetaSound codec logic file(s) that reference these symbols to map each family to decode steps and expected dimensions.

### Chunk 4: `chunk-0b832883a744-00004-of-00004`

## `sources/multimedia/ffmpeg/libavcodec/metasound_data.h` (chunk `00004/00004`)

- **Purpose:** Final data segment of MetaSound/TwinVQ decoder tables. It mostly defines static quantization/codebook data and mode descriptors used to decode different MetaSound profiles.

- **Important symbols/configuration:**
  - Large `int16_t` vector/codebook arrays: `fcb44sl`, `fcb44ss`, `fcb44sm`, `shape8`, `shape8s`, `shape11`, `shape11s`, `shape16`, `shape16s`, `shape22`, `shape22s`, `shape44s`.
  - Bark-band tables (`uint16_t`): `bark_tab_*` for multiple resolutions/profiles (`8/11/16/22/44`, normal and `s` variants).
  - Alias macros showing intentional reuse:
    - `#define bark_tab_m22_512 bark_tab_m44_512`
    - `#define bark_tab_s22_128 bark_tab_s44_128`
  - Mode descriptors (`TwinVQModeTab`): `metasound_mode0806`, `0806s`, `0808`, `0808s`, `1110`, `1110s`, `1616`, `1616s`, `2224`, `2224s`, `4432`, `4440`, `4448`.
  - Each mode binds:
    - band tables (`bark_tab_*`)
    - fine codebooks (`fcb*`)
    - codebook sets (`cb*`)
    - LSP tables (`ff_metasound_lsp*`)
    - shape table (`shape*`)
    - frame/block parameters (integers in the struct initializer).

- **Dependencies visible in this chunk:**
  - `TwinVQModeTab` type definition (from related codec headers/sources).
  - External tables/symbols defined elsewhere in this header or companion files: `fcb8*`, `fcb11*`, `fcb16*`, `fcb22*`, `cb*`, `ff_metasound_lsp*`.
  - Consuming decoder logic must index/select these mode tables by bitstream mode.

- **Integration role:**
  - This chunk is the lookup/config backend for mode-specific decode behavior.
  - Decoder runtime likely uses one `metasound_mode*` entry to configure bark partitioning, vector quantization codebooks, and spectral shaping for a given stream mode.

- **Risks / maintenance concerns:**
  - High risk of silent regressions if table ordering or sizes drift from decoder expectations.
  - Many “magic-number” initializers; hard to validate without reference vectors/spec.
  - Large static data footprint and cache pressure.
  - Alias macros create coupling across modes; modifying one shared table can affect another mode unexpectedly.

- **Study notes:**
  - Treat this as reference data, not algorithmic logic.
  - To understand behavior, pair this file with the mode-selection/decode path that consumes `TwinVQModeTab`.
  - Validate any edits with bit-exact decode tests across all listed modes, especially `s` variants and shared bark tables.
