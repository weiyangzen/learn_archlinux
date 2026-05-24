# Research: sources/multimedia/ffmpeg/libavcodec/opus/tab.h

Source group: `group-023458-c74510c045c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/opus/tab.c`

**Purpose**
- Defines the Opus codec’s large constant table set used by FFmpeg’s SILK and CELT paths (probability CDFs, codebooks, pitch/LTP tables, allocation/cap tables, windows, and postfilter/deemphasis constants).
- Acts as data-only implementation backing extern declarations in `tab.h`.

**Important symbols / configuration**
- SILK entropy/CDF model families: `ff_silk_model_*` (frame type, gain, LSF, pitch, pulse/excitation, LTP, LBRR, etc.).
- SILK reconstruction/codebook helpers: `ff_silk_lsf_*`, `ff_silk_cosine`, `ff_silk_pitch_*`, `ff_silk_ltp_filter*_taps`, `ff_silk_quant_offset`.
- CELT band/bit allocation and energy modeling: `ff_celt_freq_*`, `ff_celt_static_alloc`, `ff_celt_static_caps`, `ff_celt_coarse_energy_dist`, `ff_celt_cache_*`.
- CELT PVQ combinatorics table: private `celt_pvq_u[]` and exported row index table `ff_celt_pvq_u_row`.
- Aligned SIMD-friendly tables via `DECLARE_ALIGNED`: `ff_celt_window_padded`, `ff_opus_deemph_weights`.
- Opus deemphasis constant choice is explicitly documented (`CELT_EMPH_COEFF 0.8500061035`) for RFC6716 compliance behavior.

**Dependencies**
- Includes `tab.h` for declarations/contracts.
- Includes `libavutil/mem_internal.h` for alignment helpers/macros used in table declarations.
- Indirectly coupled to Opus decoder/parser modules that consume these exact table shapes and indices.

**Integration role**
- Central shared data source for Opus decoding logic; avoids recomputation and keeps bitstream decoding behavior deterministic.
- Supports both SILK (speech-focused) and CELT (MDCT/music-focused) branches in hybrid Opus frames.

**Risks**
- High regression risk from any table edit: even single-value changes can break bit-exact decoding or quality.
- Array dimension/index coupling is strict; mismatches with consumer code can cause OOB access.
- Large static data footprint and cache effects are fixed tradeoffs.
- Alignment assumptions matter for optimized paths; changing declaration style may hurt SIMD correctness/perf.

**Study notes**
- Treat this file as spec-encoded constants rather than algorithmic code.
- Best reading strategy: map table groups to RFC6716 sections and corresponding decoder call sites.
- Verify consumer expectations for table lengths/strides before any refactor.

---

## `sources/multimedia/ffmpeg/libavcodec/opus/tab.h`

**Purpose**
- Public internal header exposing Opus table symbols to the FFmpeg Opus codec implementation.
- Defines the ABI-like contract (names, types, dimensions) for constants implemented in `tab.c` (and at least one elsewhere).

**Important symbols / configuration**
- Declares all SILK/CELT table externs grouped by function (entropy models, pitch/LTP, LSF, windows, allocation, PVQ).
- Alias macros reuse tables for equivalent models:
  - `ff_silk_model_pitch_lowbits_nb` -> `ff_silk_model_lcg_seed`
  - `ff_silk_model_pitch_lowbits_wb` -> `ff_silk_model_gain_lowbits`
  - `ff_celt_model_energy_small` -> `ff_celt_model_tapset`
  - `ff_celt_window` -> `ff_celt_window_padded + 8`
- Visibility control via `FF_VISIBILITY_PUSH_HIDDEN` / `POP` to keep symbols internal to codec linkage scope.

**Dependencies**
- `<stdint.h>` for fixed-width types.
- `libavutil/attributes_internal.h` for FFmpeg visibility/alignment-related attributes/macros used in declarations.

**Integration role**
- Single include point for Opus table consumers across decoder modules; enforces consistent prototypes and dimensions.
- Encodes cross-module data-sharing without duplicating constants.

**Risks**
- Header/data drift risk: declaration dimension/type changes must stay synchronized with `tab.c`.
- `ff_opus_frame_duration[32]` is declared here but not present in provided `tab.c`; definition must exist elsewhere or link will fail.
- Macro aliases can obscure provenance during debugging if not tracked carefully.

**Study notes**
- Use this header as the index to table families, then jump to `tab.c` for concrete values.
- When auditing bugs, first validate that consumer index ranges match declared dimensions here.

