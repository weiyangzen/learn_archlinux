# Research: sources/multimedia/ffmpeg/libavcodec/aacsbr_template.c

Source group: `group-023299-d8d6df4f7d10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/aacsbr.h`
**Purpose**
Public/internal SBR interface for AAC decoder: lifecycle (`init/alloc/close`), bitstream decode (`decode_extension`, USAC decode/config), and synthesis application (`apply`).

**Important symbols/config**
- Offsets: `ENVELOPE_ADJUSTMENT_OFFSET`, `NOISE_FLOOR_OFFSET`.
- VLC table IDs enum (`T_HUFFMAN_*`, `F_HUFFMAN_*`) used by envelope/noise decoders.
- SBR frame class enum: `FIXFIX`, `FIXVAR`, `VARFIX`, `VARVAR`.
- Extension ID: `EXTENSION_ID_PS` (Parametric Stereo).
- Dual entrypoints for float vs fixed (`*_fixed`) including `ff_aac_sbr_apply_fixed`.

**Dependencies**
- `get_bits.h` for bit parsing.
- `aac/aacdec.h` for decoder/channel structs.
- Visibility control via `attributes_internal.h`.

**Integration role**
Defines the contract used by AAC element decode path to parse SBR side data and later apply HF reconstruction to decoded PCM-domain data buffers.

**Risks / notes**
- API has both classic AAC and USAC paths; call-site must pick correctly.
- `void*` L/R in apply APIs hides type safety; compile-time config must match runtime path.

---

### `sources/multimedia/ffmpeg/libavcodec/aacsbr_fixed.c`
**Purpose**
Fixed-point SBR math/processing implementations plus inclusion of shared template logic (`#include "aacsbr_template.c"` with `USE_FIXED=1`).

**Important symbols/config**
- Fixed transcendental helpers: `fixed_log`, `fixed_exp`, `make_bands`.
- Constants for fixed-domain log2 conversions: `CONST_LN2`, `CONST_RECIP_LN2`, `CONST_076923`.
- Core DSP stages implemented here:
  - `sbr_dequant` (envelope/noise dequant + stereo coupling handling).
  - `sbr_hf_inverse_filter` (LPC-like inverse filter coeffs `alpha0/alpha1`).
  - `sbr_chirp` (bandwidth/chirp smoothing from inverse filtering modes).
  - `sbr_gain_calc` (limiter-constrained gain/noise/sinusoid scaling).
  - `sbr_hf_assemble` (final HF assembly with smoothing + noise/sine injection).

**Dependencies**
- AAC/SBR headers: `aac.h`, `sbr.h`, `aacsbr.h`, `aacsbrdata.h`, `aacps.h`, `sbrdsp.h`.
- SoftFloat ops (`av_mul_sf`, `av_div_sf`, etc.), asserts/logging from libavutil.

**Integration role**
Provides fixed-point implementations for algorithmically sensitive SBR stages while reusing template control flow/parsing logic; selected through macro-renamed symbols and function-pointer init.

**Risks / notes**
- File itself warns inverse filter routine is numerically unstable.
- Many overflow/shift guards log and clamp/abort paths; malformed streams can trigger fallback behavior.
- Heavy reliance on SoftFloat exponent/mantissa discipline; easy place for platform-specific regressions.

---

### `sources/multimedia/ffmpeg/libavcodec/aacsbr_template.c`
**Purpose**
Shared SBR decode/apply pipeline template (bitstream parsing, band-table construction, QMF analysis/synthesis, HF generation/mapping/adjustment, final apply). Compiled into fixed/float variants via macros.

**Important symbols/config**
- `ExtChannelElement` embeds `ChannelElement`, predictor state, and `SpectralBandReplication`.
- Context lifecycle:
  - `ff_aac_sbr_ctx_alloc_init` allocates extended element, initializes MDCT/PS/SBRDSP/function pointers.
  - `ff_aac_sbr_ctx_close` releases TX contexts.
- Header/grid parsing:
  - `read_sbr_header`, `read_sbr_grid`, `read_sbr_dtdf`, `read_sbr_invf`,
  - envelope/noise VLC decode: `read_sbr_envelope`, `read_sbr_noise`.
- Frequency tables/reset:
  - `sbr_make_f_master`, `sbr_make_f_derived`, `sbr_make_f_tablelim`, `sbr_hf_calc_npatches`, `sbr_reset`.
- Extension parsing:
  - `read_sbr_extension` handles PS (`EXTENSION_ID_PS`) and reserved fill bits.
- Decode entry:
  - `ff_aac_sbr_decode_extension` for HE-AAC fill element path.
  - USAC decode/config functions compiled only in non-fixed branch (`#if !USE_FIXED`).
- Runtime apply path:
  - `ff_aac_sbr_apply` orchestrates dequant → QMF analysis → HF gen/adjust → PS apply (if present) → QMF synthesis.

**Dependencies**
- AAC tables/types (`aacdec.h`, `aacdec_tab.h`), AVTX transform API, qsort/mem utils, VLC tables from other SBR units, PS and SBRDSP backends.

**Integration role**
This is the subsystem spine: it binds bitstream syntax, stateful SBR context updates, DSP kernels, and AAC channel-element integration.

**Risks / notes**
- Multiple strict bitstream validity checks; errors switch to upsampling-only mode (`sbr_turnoff`), affecting quality but preserving decode continuity.
- State carry-over across frames (`kx/m`, grid/history, `Ypos`) is subtle; ordering bugs can create artifacts.
- Template is macro-driven (`AAC_RENAME`, `USE_FIXED`), so symbol resolution depends on compile setup and include order.

---

### `sources/multimedia/ffmpeg/libavcodec/aacsbrdata.h`
**Purpose**
Static data tables for SBR: sample-rate offsets and QMF window coefficients for downsampled (`ds`) and upsampled (`us`) synthesis/analysis paths.

**Important symbols/config**
- `sbr_offset[6][16]`: start-frequency offsets by SBR sample-rate bands.
- `sbr_qmf_window_ds[320]`: QMF window coefficients for downsampled mode.
- `sbr_qmf_window_us[640]`: QMF window coefficients for full upsample path (with noted symmetry/redundancy).
- Uses `INTFLOAT`/`Q31()` macros for fixed-point representation and alignment directives (`DECLARE_ALIGNED(32, ...)`).

**Dependencies**
- `aac_defines.h` for `INTFLOAT`/Q-format macros.
- `mem_internal.h` for alignment helpers.

**Integration role**
Feeds `sbr_qmf_analysis`/`sbr_qmf_synthesis` windowing and `sbr_make_f_master` offset logic; tables are core to reconstruction quality and filterbank correctness.

**Risks / notes**
- Constant tables are large and precision-sensitive; accidental edits would cause wide audible regressions.
- Alignment and type-width assumptions matter for SIMD/DSP paths.

