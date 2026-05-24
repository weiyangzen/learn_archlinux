# Research: sources/multimedia/ffmpeg/libavcodec/jpeg2000htdec.h

Source group: `group-023346-8c2b648edca3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000dec.c`

- **Purpose**: Main JPEG 2000 decoder implementation (raw codestream + JP2 container path), from marker parsing through tier-2 packet parsing, tier-1/HT block decoding dispatch, inverse DWT/MCT, and frame write-out.
- **Important symbols/config**:
  - Marker/container constants (`JP2_*`, marker switch in `jpeg2000_read_main_headers`).
  - Core parsers: `get_siz`, `get_cod/get_coc`, `get_qcd/get_qcc`, `get_poc`, `get_sot`, `get_ppm/get_ppt`, `get_cap` (HTJ2K capabilities).
  - Packet/tile flow: `init_tile` → `jpeg2000_decode_packets[_po_iteration]` → `tile_codeblocks` → `jpeg2000_decode_tile`.
  - Option: `reduction_factor` (`lowres` AVOption), validated against resolution levels.
- **Dependencies**:
  - Internal JPEG2000 types/helpers from `jpeg2000.h`, context in `jpeg2000dec.h`.
  - DSP/MCT from `jpeg2000dsp.*`, DWT from `jpeg2000dwt.*`, HT block decoder from `jpeg2000htdec.*`.
  - FFmpeg core decode/thread APIs (`ff_thread_get_buffer`, `execute2`, `bytestream2`, pixfmt descriptors).
- **Integration role**: Registered as `ff_jpeg2000_decoder` codec; acts as the orchestrator across header parsing, packet parsing, component reconstruction, and AVFrame population.
- **Risks / fragile areas**:
  - Extremely complex packet-header parsing (especially HT mixed/placeholder pass logic) with many branches and state transitions.
  - Heavy dynamic allocation/reallocation for codeblock segment buffers; malformed streams can stress bounds paths.
  - Numerous `PATCHWELCOME` exits for unsupported spec corners (large components, some HT/POC forms, precision limits).
  - Marker-order and tile-part interactions (`PPM/PPT`, `SOP/EPH`) are strict and easy regression points.
- **Study notes**:
  - Read in pipeline order: `jpeg2000_decode_frame` → `jpeg2000_read_main_headers` → `jpeg2000_read_bitstream_packets` → `tile_codeblocks`/`write_frame_*`.
  - HT behavior gates are split between `get_cap`, `init_tile`, and packet decode paths; trace `cblk->modes`, `ht_plhd`, `pass_lengths`.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000dec.h`

- **Purpose**: Public internal header for JPEG2000 decoder context/state structures used by decoder and HT module.
- **Important symbols/config**:
  - `Jpeg2000POCEntry/Jpeg2000POC` for progression-order changes.
  - `Jpeg2000TilePart`, `Jpeg2000Tile` (tile-part streams, packed headers, per-tile coding/quant styles).
  - `Jpeg2000DecoderContext` fields for geometry, components, palette/cdef, HT flags (`Ccap15_*`, `HT_B`), and `reduction_factor`.
- **Dependencies**: Includes `bytestream.h`, `jpeg2000.h`, `jpeg2000dsp.h`.
- **Integration role**: Shared contract between main decoder (`jpeg2000dec.c`) and HT decoder (`jpeg2000htdec.c`).
- **Risks**:
  - Fixed-size component arrays (`[4]`) intentionally limit supported component count.
  - Multiple parallel stream contexts (`g`, `packed_headers_stream`, per-tile-part contexts) require careful state ownership.
- **Study notes**: Track lifetime/reset of each field in `jpeg2000_dec_cleanup` to understand reuse safety across frames.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000dsp.c`

- **Purpose**: Implements inverse multi-component transform (MCT) kernels for JPEG2000 (ICT float/int and RCT int).
- **Important symbols/config**:
  - `ff_jpeg2000_f_ict_params`, `i_ict_params`.
  - `ict_float`, `ict_int`, `rct_int`.
  - `ff_jpeg2000dsp_init` dispatches default and optional arch-optimized overrides.
- **Dependencies**: `jpeg2000dsp.h`, build-time arch flags (`ARCH_RISCV`, `ARCH_X86`, `HAVE_X86ASM`).
- **Integration role**: Called by `mct_decode()` in `jpeg2000dec.c` after inverse DWT.
- **Risks**:
  - Integer approximations can diverge from float path slightly; bitexact expectations matter.
  - Arch overrides may differ subtly from C behavior if not validated.
- **Study notes**: Compare `ict_int` math with spec/bitexact tests when debugging color shifts.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000dsp.h`

- **Purpose**: Declares JPEG2000 DSP context and MCT init functions.
- **Important symbols/config**:
  - `Jpeg2000DSPContext` with `mct_decode[FF_DWT_NB]` function pointers.
  - External `ff_jpeg2000_f_ict_params`.
- **Dependencies**: `jpeg2000dwt.h` for `FF_DWT_*` enum values.
- **Integration role**: Thin interface layer used by decoder core and arch-specific implementations.
- **Risks**: Function-pointer table must stay aligned with DWT enum ordering.
- **Study notes**: Any new DWT type needs coordinated updates here and in init callsites.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000dwt.c`

- **Purpose**: Core 5/3 and 9/7 DWT encode/decode (float and integerized 9/7) using lifting steps and symmetric extension.
- **Important symbols/config**:
  - Lifting constants (`F_LFTG_*`, `I_LFTG_*`, `I_PRESHIFT` usage).
  - 1D kernels (`sd_*`, `sr_*`) and 2D wrappers (`dwt_encode*`, `dwt_decode*`).
  - Lifecycle API: `ff_jpeg2000_dwt_init`, `ff_dwt_encode`, `ff_dwt_decode`, `ff_dwt_destroy`.
- **Dependencies**: `jpeg2000dwt.h`, `libavutil/mem.h`, error/macros helpers.
- **Integration role**: Called per component in JPEG2000 decode/encode paths; decoder uses inverse functions after dequantization.
- **Risks**:
  - Boundary extension logic is sensitive to off-by-one and small-dimension edge cases.
  - Integer 9/7 path relies on preshift/scaling to avoid overflow; precision tradeoffs are deliberate.
- **Study notes**: For debugging artifacts, inspect line-buffer sizing and `mod` parity handling from `ff_jpeg2000_dwt_init`.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000dwt.h`

- **Purpose**: DWT API/types/constants header.
- **Important symbols/config**:
  - `enum DWTType` (`FF_DWT97`, `FF_DWT53`, `FF_DWT97_INT`).
  - `DWTContext` storage for per-level sizes/parity and temp line buffers.
  - Public init/encode/decode/destroy prototypes.
- **Dependencies**: Standard integer types.
- **Integration role**: Shared by JPEG2000 core and DSP code.
- **Risks**: Misconfigured `decomp_levels`/border dimensions can break buffer assumptions downstream.
- **Study notes**: `FF_DWT_MAX_DECLVLS` and `I_PRESHIFT` are central constraints for precision and memory sizing.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000htdec.c`

- **Purpose**: HTJ2K (Part 15) codeblock decoder implementation; handles HT cleanup, significance propagation, and magnitude refinement segments.
- **Important symbols/config**:
  - State structs `StateVars`, `MelDecoderState`; bit-buffer refill/unstuffing routines.
  - VLC decode tables `dec_cxt_vlc_table0/1`.
  - Main entry: `ff_jpeg2000_decode_htj2k`.
  - Segment decoders: `jpeg2000_decode_ht_cleanup_segment`, `jpeg2000_decode_sigprop_segment`, `jpeg2000_decode_magref_segment`.
- **Dependencies**: `jpeg2000htdec.h`, `jpeg2000.h`, `jpeg2000dec.h`, FFmpeg utilities/macros.
- **Integration role**: Invoked from `tile_codeblocks()` when codeblock style indicates HT coding.
- **Risks**:
  - Very high algorithmic complexity and spec-tight bit semantics (stuffing, forward/backward bitstreams, placeholder pass accounting).
  - Large static VLC tables are correctness-critical; corruption or mismatch is catastrophic.
  - Several explicit precision/unsupported guards (`PATCHWELCOME`) indicate incomplete corner coverage.
- **Study notes**: Start from `ff_jpeg2000_decode_htj2k` and map each stream (`Dcup`, `Dref`, MEL/VLC/MagSgn) to spec sections in comments.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeg2000htdec.h`

- **Purpose**: HTJ2K decoder interface declaration.
- **Important symbols/config**: Prototype for `ff_jpeg2000_decode_htj2k(...)`.
- **Dependencies**: Includes `jpeg2000dec.h` for shared structs.
- **Integration role**: Bridge between JPEG2000 main decoder and HT block decoder implementation.
- **Risks**: Signature stability is important; many callsite assumptions on width/height/`M_b`/ROI semantics.
- **Study notes**: Treat as ABI contract inside `libavcodec` JPEG2000 subsystem.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpegls.c`

- **Purpose**: JPEG-LS shared state/parameter logic used by decoder (and potentially encoder-side code paths elsewhere).
- **Important symbols/config**:
  - `ff_jpegls_init_state` initializes adaptive arrays (`A/B/C/N`, run index, limits/range/qbpp).
  - `ff_jpegls_reset_coding_parameters` computes/defaults thresholds `T1/T2/T3`, `reset`, based on `maxval`, `bpp`, `near`.
  - Internal `iso_clip` helper.
- **Dependencies**: `jpegls.h`, `libavutil` math/log internals.
- **Integration role**: Provides baseline JPEG-LS parameter machinery consumed by `jpeglsdec.c`.
- **Risks**:
  - Threshold derivation is spec-sensitive; wrong clips break compatibility.
  - Uses stateful adaptive arrays; improper reset timing can desync decoding.
- **Study notes**: Keep the relationship `near/maxval/bpp -> range/qbpp/limit` in mind before stepping into line decode logic.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpegls.h`

- **Purpose**: JPEG-LS state struct and inline helper logic for quantization and adaptive updates.
- **Important symbols/config**:
  - `JLSState` fields (`T1..T3`, `A/B/C/N`, `limit/reset`, `near/twonear`, run indices).
  - Inlines: `ff_jpegls_quantize`, `ff_jpegls_downscale_state`, `ff_jpegls_update_state_regular`.
  - Access macros `R/W` for 8/16-bit sample buffer reads/writes.
- **Dependencies**: `libavutil/common.h`; undefines Windows `near` macro collision.
- **Integration role**: Core logic used directly by `jpeglsdec.c` hot paths.
- **Risks**:
  - Update function has overflow guards; callers must handle sentinel error.
  - Macros `R/W` assume caller-provided `bits` correctness.
- **Study notes**: Quantization bins (`-4..4`) are central to context selection and prediction path behavior.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeglsdec.c`

- **Purpose**: JPEG-LS decoder implementation integrated into MJPEG decode framework.
- **Important symbols/config**:
  - LSE parser: `ff_jpegls_decode_lse` (coding params, palette modes).
  - Golomb decode helpers: `ls_get_code_regular`, `ls_get_code_runterm`.
  - Scanline decode: `ls_decode_line`; full picture: `ff_jpegls_decode_picture`.
  - Codec registration: `ff_jpegls_decoder`.
- **Dependencies**:
  - MJPEG infrastructure (`mjpegdec.h`, restart handling, scan params).
  - Bit/golomb readers (`get_bits`, `golomb`), `jpegls.*` state logic.
- **Integration role**: Concrete AVCodec decoder for `AV_CODEC_ID_JPEGLS`; reuses MJPEG parser/container machinery.
- **Risks**:
  - Complex run/regular mode switching and restart interactions can desync bitstream state on malformed input.
  - Partial feature support (`sample interleaving`, `>8-bit palette`, some transforms) returns `PATCHWELCOME`.
  - Shift/point-transform handling can overflow if parameters are inconsistent; guarded but worth fuzz attention.
- **Study notes**:
  - Decode flow: parameter init/validation → per-line decode by ILV mode → optional color transform reversal → bit-depth normalization.
  - Good debug hooks already exist via `FF_DEBUG_PICT_INFO`.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/jpeglsdec.h`

- **Purpose**: JPEG-LS decoder interface header.
- **Important symbols/config**: Declares `ff_jpegls_decode_lse` and `ff_jpegls_decode_picture`.
- **Dependencies**: `mjpeg.h`, `mjpegdec.h` (tight coupling with MJPEG decode context).
- **Integration role**: Exposes JPEG-LS-specific decode entry points to MJPEG decoder code paths.
- **Risks**: Minimal by itself; mostly contract surface over `MJpegDecodeContext`.
- **Study notes**: Useful as entry-map for where JPEG-LS hooks into the broader MJPEG decoder stack.

