# Research: sources/multimedia/ffmpeg/libavcodec/dct32_template.c

Source group: `group-023322-341c10a303a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcaadpcm.c`
- **Purpose:** Implements DTS core ADPCM encoder-side analysis and residual quantization path per subband.
- **Important symbols/config:** `find_best_filter()`, `apply_filter()`, `ff_dcaadpcm_subband_analysis()`, `ff_dcaadpcm_do_real()`, `DCA_ADPCM_COEFFS=4`, `DCA_ADPCM_VQCODEBOOK_SZ=4096`; uses 10 dB-ish gain threshold (`pg < 10` reject ADPCM).
- **Dependencies:** `ff_dca_adpcm_vb` (codebook from `dcadata.h`), fixed-point helpers in `dcamath.h`/`mathops.h`, `ff_dca_core_dequantize()` from core encoder path, allocator APIs.
- **Integration role:** Called by `dcaenc.c` to decide per-band prediction mode, encode ADPCM residuals, and maintain predictor history across frames.
- **Risks:** Fixed-point scaling/shift choices are delicate (`shift_bits`, `norm__`, clipping); threshold marked TODO (tuning-sensitive quality/bitrate tradeoff); history handling errors can cause frame-to-frame artifacts.
- **Study notes:** Trace `subband_analysis -> prediction_mode -> quantize_adpcm_subband -> do_real`; verify how `diff_peak_cb` propagates into scale-factor selection.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcaadpcm.h`
- **Purpose:** Public ADPCM encoder interface + inline predictor.
- **Important symbols/config:** `DCAADPCMEncContext{ void *private_data; }`, `ff_dcaadpcm_predict()` (4-tap reverse-history LPC, `norm13`, `clip23`), init/free and analysis/encode function declarations.
- **Dependencies:** `dcamath.h`, `dcadata.h` for predictor codebook, `dcaenc.h` for `softfloat`.
- **Integration role:** Bridge between general encoder (`dcaenc.c`) and ADPCM implementation details.
- **Risks:** Predictor depends on valid `pred_vq_index` and history layout (`input[DCA_ADPCM_COEFFS-1-i]`); misuse can silently corrupt residual coding.
- **Study notes:** Predictor output is 23-bit clipped fixed-point, matching downstream quantization assumptions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcadata.h`
- **Purpose:** Central declaration hub for DTS static tables/constants used by decoder/encoder.
- **Important symbols/config:** ADPCM constants (`DCA_ADPCM_COEFFS`, `DCA_ADPCM_VQCODEBOOK_SZ`), codebook arrays, FIR/LFE tables, scale-factor and quantization tables, channel/routing maps.
- **Dependencies:** `dcahuff.h` for codebook-count macros.
- **Integration role:** Shared ABI-like table contract across core/exss/xll/lbr, DSP, ADPCM, and encoder logic.
- **Risks:** Table size/index mismatches are catastrophic; many callers assume exact dimensions.
- **Study notes:** Treat as authoritative metadata for DTS math/table-driven behavior; cross-check indices in call sites before refactors.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcadct.c`
- **Purpose:** Integer IMDCT-half implementations for DTS synthesis (32 and 64 point paths).
- **Important symbols/config:** `imdct_half_32()`, `imdct_half_64()`, staged butterflies (`sum_*`, `dct_*`, `mod_*`), clipping via `clip23`, scaling by dynamic `shift`.
- **Dependencies:** `dcamath.h` fixed-point helpers; interface in `dcadct.h`.
- **Integration role:** Backend for fixed-point synthesis filters via `DCADCTContext` in DTS DSP path.
- **Risks:** High fixed-point complexity, many hardcoded cosine tables; overflow/rounding regressions can be audible and hard to localize.
- **Study notes:** Compare stage structure between 32/64 variants; both follow similar decomposition with different twiddle tables.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcadct.h`
- **Purpose:** Declares DCA DCT context and init routine.
- **Important symbols/config:** `DCADCTContext` with function pointer array `imdct_half[2]` (32/64 variants), `ff_dcadct_init()`.
- **Dependencies:** `libavutil/attributes.h` for `av_cold`.
- **Integration role:** Small indirection layer allowing platform-independent call sites and potential optimized replacements.
- **Risks:** Wrong index use (`0` vs `1`) would select wrong transform size.
- **Study notes:** Keep mapping consistent with caller expectations in synth filter code.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcadec.c`
- **Purpose:** Top-level DTS decoder codec wrapper: packet parsing, stream-component orchestration, output mode options.
- **Important symbols/config:** `ff_dca_set_channel_layout()`, stereo downmix helpers, `dcadec_decode_frame()`, options `core_only`, `channel_order`, `downmix`.
- **Dependencies:** Core/EXSS/XLL/LBR modules, syncword converter, libavutil channel/thread APIs, DSP contexts.
- **Integration role:** Coordinates parse/filter pipeline and fallback policy (e.g., XLL->core fallback), exposes FFmpeg codec entry `ff_dca_decoder`.
- **Risks:** Complex conditional flow around mixed core+extensions; recovery flags (`DCA_PACKET_RECOVERY/RESIDUAL`) are stateful and seek-sensitive.
- **Study notes:** For debugging decode decisions, follow `s->packet` bitmask evolution through parse and filter branches.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcadec.h`
- **Purpose:** Shared DTS decoder context/types/helpers.
- **Important symbols/config:** `DCAContext` aggregation of core/exss/xll/lbr + DSP + packet flags; inline `ff_dca_check_crc()` and `ff_dca_seek_bits()`.
- **Dependencies:** CRC/bitreader headers, per-component DTS headers.
- **Integration role:** Contract between high-level decoder and sub-decoders/utilities.
- **Risks:** Inline helpers enforce strict bit alignment/range; invalid caller positions return errors and can desync parse flow.
- **Study notes:** Packet flags are semantically important for recovery logic across frames.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcadsp.c`
- **Purpose:** C fallback implementations for DTS DSP primitives (subband decode/synthesis, LFE filtering, downmix/decorrelation, LBR helpers).
- **Important symbols/config:** `decode_hf_c`, `decode_joint_c`, `sub_qmf*_{float,fixed}`, `lfe_fir*`, `assemble_freq_bands_c`, `lbr_bank_c`, init dispatcher `ff_dcadsp_init()`.
- **Dependencies:** `dcamath.h`, synth filter interfaces, platform init hooks (`aarch64`, `x86`).
- **Integration role:** Baseline implementations assigned into `DCADSPContext`; arch-specific code may override.
- **Risks:** Many pointer/stride assumptions; subtle precedence expression in `decode_hf_c` rounding (`coeff[j] * scale + (1<<3) >> 4`) deserves scrutiny.
- **Study notes:** Useful as readable reference when auditing SIMD variants.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcadsp.h`
- **Purpose:** Function-pointer vtable for DTS DSP operations.
- **Important symbols/config:** `DCADSPContext` with decode, QMF synthesis, LFE, downmix, band-assembly, LBR/IIR callbacks; init prototypes.
- **Dependencies:** `libavutil/tx.h`, `dcadct.h`, `synth_filter.h`.
- **Integration role:** Abstraction boundary enabling generic decoder code with optimized per-arch kernels.
- **Risks:** Signature mismatches across implementations can compile but misbehave at runtime if not consistent.
- **Study notes:** Map each pointer to `dcadsp.c` C impl first, then inspect arch overrides.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcaenc.c`
- **Purpose:** DTS core encoder implementation including psychoacoustics, subband transform, bit allocation, quantization, optional ADPCM.
- **Important symbols/config:** `DCAEncContext`, `encode_init/encode_frame`, `subband_transform`, `calc_masking`, `assign_bits`, VLC table builders, ADPCM flow, frame/header writers; option `dca_adpcm`.
- **Dependencies:** ADPCM module, core dequant helpers, static tables from `dcaenc.h`/`dcadata.h`/`dcahuff.c`, MDCT (`av_tx`), bit writer.
- **Integration role:** Produces DTS core bitstream (`ff_dca_encoder`) for supported sample rates/layouts.
- **Risks:** Very stateful fixed-point pipeline; history and predictor-buffer management are artifact-prone; bit-budget search (`assign_bits`) is heuristic and sensitive.
- **Study notes:** End-to-end path is `transform -> masking -> optional ADPCM analysis -> bit assign -> quantize -> write headers/data`; verify consumed-bit accounting when modifying entropy decisions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcaenc.h`
- **Purpose:** Encoder-local static tables/constants and quantization helper.
- **Important symbols/config:** `softfloat`, `sample_rates`, `bitstream_sfreq`, psychoacoustic band tables (`fc`, `erb`), inverse step/scalefactor tables, `bit_consumption`, channel reorder maps, `quantize_value()`.
- **Dependencies:** `dcamath.h` for fixed-point multiply.
- **Integration role:** Parameter backbone for encoder math and bitstream mapping.
- **Risks:** Table correctness is critical; any mismatch with decoder expectations breaks conformance or quality.
- **Study notes:** `quantize_value` assumes positive `quant.e` and consistent fixed-point scale from caller.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcahuff.c`
- **Purpose:** Defines DTS VLC source tables and initializes runtime VLC decode tables.
- **Important symbols/config:** Massive `ff_dca_vlc_src_tables`, `ff_dca_bitalloc_sizes/offsets`, global VLC objects, `ff_dca_init_vlcs()` macros `DCA_INIT_VLC` and `LBR_INIT_VLC`.
- **Dependencies:** `dcahuff.h`, `dcadata.h`, `ff_vlc_init_from_lengths`.
- **Integration role:** Shared entropy-decode infrastructure used by DTS core and LBR parsing.
- **Risks:** Static table memory budget (`dca_table[30218]`) and offset tracking must remain exact; overlong/LE flags vary by table class.
- **Study notes:** Initialization order consumes source table sequentially; edits require careful recount of code counts.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcahuff.h`
- **Purpose:** Public declarations/macros for DTS Huffman/VLC structures.
- **Important symbols/config:** Codebook counts (`DCA_CODE_BOOKS`, `DCA_NUM_BITALLOC_CODES`), VLC bit-width constants, extern VLC/table declarations, `ff_dca_init_vlcs()`.
- **Dependencies:** `vlc.h`, `attributes.h`.
- **Integration role:** Compile-time contract between table generator (`dcahuff.c`) and users (decoder/encoder).
- **Risks:** Macro constants directly size loops/arrays elsewhere; inconsistencies propagate widely.
- **Study notes:** Useful entry point to understand which VLC families exist (bitalloc, scales, LBR residual/TNL, etc.).

## FILE: `sources/multimedia/ffmpeg/libavcodec/dcamath.h`
- **Purpose:** Fixed-point utility primitives used across DTS code.
- **Important symbols/config:** `norm__`, `mul__`, specialized `norm13/16/20/21/23`, `mul15/16/17/22/23/31/32`, `clip23`.
- **Dependencies:** `libavutil/common.h`, `intmath.h`.
- **Integration role:** Standardizes rounding/scaling semantics in transform, quantization, and filtering code.
- **Risks:** Behavior when `bits<=0` or on borderline overflows is foundational; changing rounding affects bit-exactness.
- **Study notes:** Most DTS “magic shifts” resolve through these helpers; audit callers for expected Q-format.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dct.h`
- **Purpose:** Declarations for JPEG-style reverse DCT/idct helper functions.
- **Important symbols/config:** `ff_j_rev_dct*`, `ff_jref_idct_put/add`.
- **Dependencies:** stdint/ptrdiff only.
- **Integration role:** Generic codec transform header; not specific to DTS path in this work item.
- **Risks:** None apparent here (declarations only).
- **Study notes:** Kept for broader libavcodec transform API surface.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dct32.h`
- **Purpose:** API for 32-point DCT float/fixed variants.
- **Important symbols/config:** `ff_dct32_float`, `ff_dct32_fixed`.
- **Dependencies:** none beyond C declarations.
- **Integration role:** Shared transform primitive used by multiple codecs that need 32-point cosine transform.
- **Risks:** None in header.
- **Study notes:** Implementations generated from single template for consistency.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dct32_fixed.c`
- **Purpose:** Instantiates fixed-point 32-point DCT by including template.
- **Important symbols/config:** `#define DCT32_FLOAT 0` then include `dct32_template.c`.
- **Dependencies:** Template file.
- **Integration role:** Builds integer version without code duplication.
- **Risks:** Template changes affect both fixed and float outputs; fixed path especially sensitive to scaling constants.
- **Study notes:** Inspect generated behavior via template macros, not this wrapper.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dct32_float.c`
- **Purpose:** Instantiates float 32-point DCT from same template.
- **Important symbols/config:** `#define DCT32_FLOAT 1` + template include.
- **Dependencies:** Template file.
- **Integration role:** Provides floating-point variant for codecs/paths preferring float math.
- **Risks:** Same shared-template coupling as fixed variant.
- **Study notes:** Good for cross-validating fixed output trends against float reference.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dct32_template.c`
- **Purpose:** Shared macro-driven implementation of 32-point DCT (float/fixed).
- **Important symbols/config:** `dct32()` core, butterfly macros `BF/BF0/BF1/BF2`, cosine constants `COS*`, mode-dependent macros (`MULH3`, `FIXHR`).
- **Dependencies:** `dct32.h`, `mathops.h`, `libavutil/internal.h`.
- **Integration role:** Single-source algorithm for both precision modes; reduces divergence.
- **Risks:** Macro-heavy flow is hard to maintain; fixed-point scaling constants and output ordering are easy regression points.
- **Study notes:** Output permutation is explicit at end (`out[0], out[16], ...`); verify this mapping before reuse.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dctref.c`
- **Purpose:** Double-precision 8x8 DCT/IDCT reference implementation (clarity over speed).
- **Important symbols/config:** global `coefficients[64]`, `ff_ref_dct_init()`, `ff_ref_fdct()`, `ff_ref_idct()`.
- **Dependencies:** libavutil math constants/functions.
- **Integration role:** Reference correctness baseline and potential test oracle.
- **Risks:** Slow by design; uses floating-point rounding heuristics (`floor(tmp + 0.5...)`) not meant for bit-exact optimized paths.
- **Study notes:** Matrix-multiply style implementation is useful for validating optimized transform kernels.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dctref.h`
- **Purpose:** Header for reference DCT API.
- **Important symbols/config:** declarations for init/fdct/idct.
- **Dependencies:** none significant.
- **Integration role:** Exposes reference transform to tests/tools/other modules.
- **Risks:** None in header.
- **Study notes:** Ensure `ff_ref_dct_init()` called before using transform functions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/dds.c`
- **Purpose:** Decoder for DDS image format, including DXT/BCn block decode, raw/paletted modes, and vendor-specific postprocessing/swizzles.
- **Important symbols/config:** `DDSContext`, `parse_pixel_format()`, `dds_decode()`, `run_postproc()`, `DDSPostProc`/`DDSDXGIFormat` enums, `ff_dds_decoder`.
- **Dependencies:** `texturedsp` block decoders, bytestream readers, image utilities, FFmpeg frame allocation/threading helpers.
- **Integration role:** Parses DDS headers, maps pixel format/FourCC/DXGI, dispatches texture decompression and optional channel-space fixups.
- **Risks:** Large format matrix and many special cases (GIMP tags, swizzle aliases, DX10 extension); malformed input checks are present but complexity raises edge-case risk.
- **Study notes:** Debug order is `header -> pixel-format parse -> decode path (compressed/raw/palette) -> postproc`; swizzle and normal-map conversions are common interoperability hotspots.

