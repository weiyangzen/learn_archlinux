# Research: sources/multimedia/ffmpeg/libavcodec/dirac_dwt_template.c

Source group: `group-023323-fff80fcd3ba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/decode.c`
- **Purpose:** Central libavcodec decode pipeline glue: packet intake, optional BSF chain, frame retrieval, frame property/side-data propagation, hwaccel setup, buffer allocation, subtitle decode support, draining/flush lifecycle.
- **Important symbols/config:**
  - `DecodeContext` extends `AVCodecInternal` state (PTS correction, draining flags/errors, side-data preference mask, optional `CONFIG_LIBLCEVC_DEC` state).
  - Send/receive API core: `avcodec_send_packet()`, `ff_decode_receive_frame()`, `decode_receive_frame_internal()`, `ff_decode_get_packet()`.
  - Frame metadata and side-data mapping: `ff_decode_frame_props*()`, `side_data_map()`, `ff_frame_new_side_data*()`, mastering/content-light helpers.
  - HW path: `ff_get_format()`, `hwaccel_init()`, `ff_decode_get_hw_frames_ctx()`, `avcodec_get_hw_frames_parameters()`.
  - Subtitle path: `avcodec_decode_subtitle2()`, `recode_subtitle()` (`CONFIG_ICONV` gated), UTF-8 validation.
- **Dependencies:** heavy use of `libavutil` (frame, hwcontext, imgutils, metadata/exif, channel layout, refstruct), threading helpers, BSF API, codec internals, optional LCMS2/ICONV/LCEVC.
- **Integration role:** Shared infrastructure used by many concrete decoders (simple decode callback and receive_frame-style decoders), parser-to-frame metadata bridge, and hwaccel negotiation boundary between codec/user callbacks.
- **Risks/edge cases:**
  - Side-data preference mask is `uint64_t` (hard cap of 64 frame side-data IDs).
  - Draining loops can misbehave with buggy decoders; code guards with max draining errors.
  - Partial packet consumption and timestamp correction can produce subtle A/V sync issues if decoder callbacks violate contracts.
  - EXIF/displaymatrix and cropping reconciliation can override/strip data depending on precedence rules.
  - Multiple compile-time feature gates (`CONFIG_*`) change behavior materially.
- **Study notes:** Read alongside `avcodec.c`/`avcodec_send_packet` docs; trace call flow for one video decoder and one audio decoder; pay attention to callback contracts (`FF_CODEC_CB_TYPE_*`, `FF_CODEC_CAP_SETS_*`).

## `sources/multimedia/ffmpeg/libavcodec/decode.h`
- **Purpose:** Public/internal declarations for generic decode helpers used by decoders.
- **Important symbols/config:**
  - `FrameDecodeData` attached via `AVFrame.private_ref` for deferred post-processing and hwaccel per-frame private hooks.
  - APIs for packet fetch, frame property filling, hw frames ctx setup, buffer helpers, side-data creation with precedence checks, EXIF attach helpers.
- **Dependencies:** `AVFrame`, `AVHWDeviceType`, `AVCodecContext`, side-data and metadata structs.
- **Integration role:** Contract header between generic decode core and codec implementations.
- **Risks:** Misusing `FrameDecodeData` lifetime/callback assumptions (callback cannot depend on mutable `AVCodecContext` state).
- **Study notes:** Map each declaration back to implementation in `decode.c` for behavior details and error semantics.

## `sources/multimedia/ffmpeg/libavcodec/decode_bsf.h`
- **Purpose:** Tiny helper for decoders using BSFs that may rewrite extradata.
- **Important symbols/config:** `ff_decode_get_extradata()` reads `avctx->internal->bsf->par_out->{extradata,size}`.
- **Dependencies:** Internal `bsf` is assumed always present (null BSF inserted if none requested).
- **Integration role:** Lets decoders consume post-BSF extradata without duplicating plumbing.
- **Risks:** Assumes `avctx->internal->bsf` initialized; calling too early would be unsafe.
- **Study notes:** Cross-check with `decode_bsfs_init()` in `decode.c`.

## `sources/multimedia/ffmpeg/libavcodec/defs.h`
- **Purpose:** Global codec constants/types: error-recognition flags, compliance levels, profile/level IDs, discard policy, common structs.
- **Important symbols/config:**
  - `AV_INPUT_BUFFER_PADDING_SIZE` safety padding requirement.
  - `AV_EF_*` error handling flags and `FF_COMPLIANCE_*`.
  - Broad profile constants (AAC/H264/HEVC/AV1/etc.), `AVDiscard`, `AVFieldOrder`.
  - Utility structs like `AVCPBProperties`, `AVProducerReferenceTime`, `AVRTCPSenderReport`.
- **Dependencies:** Baseline libavcodec public API.
- **Integration role:** Shared definitions consumed by decoders/encoders/parsers and users.
- **Risks:** ABI-sensitive constants; changing values breaks compatibility.
- **Study notes:** Treat as reference header; not algorithmic code.

## `sources/multimedia/ffmpeg/libavcodec/dfa.c`
- **Purpose:** Decoder for Chronomaster DFA video (paletted format with chunk-based frame updates).
- **Important symbols/config:**
  - `DfaContext` with persistent palette and frame buffer.
  - Chunk decoders (`COPY`, `TSW1`, `BDLT`, `WDLT`, `TDLT`, `DSW1`, `BLCK`, `DDS1`) selected by chunk type table.
  - Uses `ff_get_buffer()` and outputs `AV_PIX_FMT_PAL8`.
- **Dependencies:** bytestream reader, image utils, back-reference copy helper, decode core.
- **Integration role:** Legacy game/video codec plugging into generic decode callback path.
- **Risks:** Complex bounds checks in custom chunk routines; malformed streams can hit invalid-data paths frequently.
- **Study notes:** Verify chunk semantics against format docs; inspect version-dependent pixel reordering (`extradata == 0x100`).

## `sources/multimedia/ffmpeg/libavcodec/dfpwmdec.c`
- **Purpose:** DFPWM1a audio decoder.
- **Important symbols/config:**
  - `DFPWMState` (`fq/q/s/lt`) and `au_decompress()` bit-level state machine.
  - Outputs `AV_SAMPLE_FMT_U8`, 8-bit raw samples.
  - `nb_samples = packet->size * 8 / channels`.
- **Dependencies:** generic decode buffer path (`ff_get_buffer()`), codec internals.
- **Integration role:** Simple audio decode callback for DFPWM streams.
- **Risks:** Non-byte-aligned channel/sample combinations rejected (`AVERROR_PATCHWELCOME`); state continuity across packets is required.
- **Study notes:** Compare against reference algorithm comments (public-domain source link in file).

## `sources/multimedia/ffmpeg/libavcodec/dfpwmenc.c`
- **Purpose:** DFPWM1a audio encoder counterpart.
- **Important symbols/config:**
  - `au_compress()` mirrors decoder state updates.
  - Sets `bits_per_coded_sample = 1`; computes `pad_samples` so samples*channels align to 8 bits.
  - Uses `ff_get_encode_buffer()` and outputs packed bits.
- **Dependencies:** encode core (`encode.h`, `internal.h`), codec caps.
- **Integration role:** Pairs with decoder for round-trip DFPWM support.
- **Risks:** Frame size/padding assumptions; odd channel counts rely on pad logic correctness.
- **Study notes:** Validate round-trip behavior with decoder stateful paths.

## `sources/multimedia/ffmpeg/libavcodec/dirac.c`
- **Purpose:** Dirac sequence header parser implementation (`CONFIG_DIRAC_PARSE` gated).
- **Important symbols/config:**
  - Preset tables for source params, frame rates, aspect ratios, pixel ranges, color presets, pix_fmt mapping.
  - `parse_source_parameters()` parses optional overrides using interleaved Exp-Golomb.
  - `av_dirac_parse_sequence_header()` allocates/fills `AVDiracSeqHeader`.
- **Dependencies:** bitreader, golomb, MPEG frame-rate table, pixel format metadata.
- **Integration role:** Shared parser utility for Dirac demux/codec setup.
- **Risks:** Many bounds/enum checks; wrong defaults or index handling would corrupt downstream format negotiation.
- **Study notes:** Follow code comments referencing Dirac spec sections; confirm picture coding mode constraints (currently expects field mode value per implementation check).

## `sources/multimedia/ffmpeg/libavcodec/dirac.h`
- **Purpose:** Dirac public/internal interface definitions.
- **Important symbols/config:**
  - Parse code enum (`DiracParseCodes`), `MAX_DWT_LEVELS`.
  - `AVDiracSeqHeader` struct fields for geometry/timing/color/pix_fmt/version/bit depth.
  - `av_dirac_parse_sequence_header()` declaration.
- **Dependencies:** rational/pixfmt/color enums from libavutil.
- **Integration role:** Data contract between Dirac parser and consumers.
- **Risks:** Struct layout/API stability expectations.
- **Study notes:** Use with `dirac.c` to understand fill semantics.

## `sources/multimedia/ffmpeg/libavcodec/dirac_arith.c`
- **Purpose:** Dirac arithmetic decoder initialization/data tables.
- **Important symbols/config:**
  - Static probability table `dirac_prob[256]`.
  - `ff_dirac_next_ctx[]` context transition table.
  - `ff_dirac_prob_branchless` precomputed for branchless probability updates.
  - `ff_dirac_init_arith_decoder()` initializes range coder state and contexts.
- **Dependencies:** `get_bits`, bytestream alignment/skipping.
- **Integration role:** Backend entropy decoding support for Dirac bitstream tools.
- **Risks:** Overread behavior intentionally fills with 1-bits; misuse of length/bit alignment can desync decoder.
- **Study notes:** Read with inline decoding ops in `dirac_arith.h`.

## `sources/multimedia/ffmpeg/libavcodec/dirac_arith.h`
- **Purpose:** Inline arithmetic decode engine for Dirac.
- **Important symbols/config:**
  - Context enum and alias macros for context reuse.
  - `DiracArith` state struct.
  - Inline core ops: `renorm()`, `refill()`, `dirac_get_arith_bit/uint/int()`.
- **Dependencies:** architecture-specific fast paths (x86 cmov/asm, CLZ), bytestream/get_bits.
- **Integration role:** Performance-critical entropy decode primitives used in Dirac decoding path.
- **Risks:** Highly sensitive arithmetic/state logic; overflow/overread error propagation via `c->error`.
- **Study notes:** Compare x86 asm and C path equivalence; inspect context update formula using `ff_dirac_prob_branchless`.

## `sources/multimedia/ffmpeg/libavcodec/dirac_dwt.c`
- **Purpose:** Entry points for inverse wavelet transform setup and sliced execution.
- **Important symbols/config:**
  - Template-expanded implementations for 8/10/12-bit via `dirac_dwt_template.c`.
  - `ff_spatial_idwt_init()` wires buffers and picks bit-depth/type init.
  - Optional x86 specialization hook.
  - `ff_spatial_idwt_slice2()` progresses per decomposition level up to requested line.
- **Dependencies:** DWT structs/types from `dirac_dwt.h`, arch config.
- **Integration role:** Shared IDWT reconstruction block for Dirac family codecs.
- **Risks:** Unsupported bit depth logs warning; wrong decomposition/support assumptions can corrupt output.
- **Study notes:** Understand incremental slice compose behavior before modifying threading/scheduling.

## `sources/multimedia/ffmpeg/libavcodec/dirac_dwt.h`
- **Purpose:** DWT type/system definitions and function declarations for Dirac/Snow transforms.
- **Important symbols/config:**
  - `DWTContext`, `DWTPlane`, compose function typedefs.
  - `enum dwt_type` includes Dirac and Snow variants.
  - Macros for lifting-step compose formulas.
- **Dependencies:** low-level integer buffer conventions and SIMD-shared formulas.
- **Integration role:** Interface and math macro layer for template/x86 IDWT implementations.
- **Risks:** Macro arithmetic relies on exact integer widths/sign behavior.
- **Study notes:** Useful as formula index when reading template code.

## `sources/multimedia/ffmpeg/libavcodec/dirac_dwt_template.c`
- **Purpose:** Macro-templated IDWT implementation instantiated for 8/10/12-bit paths.
- **Important symbols/config:**
  - `RENAME()/TYPE` template mechanism.
  - Horizontal/vertical compose kernels per wavelet family (LeGall 5/3, DD9/7, DD13/7, Haar0/1, Fidelity, Daub9/7).
  - Initialization for per-level compose state and edge handling (mirror/clip).
  - `spatial_idwt_init` chooses compose function pointers and support window.
- **Dependencies:** compose macros from `dirac_dwt.h`, clip/mirror helpers.
- **Integration role:** Core pixel reconstruction logic behind `ff_spatial_idwt_*`.
- **Risks:** Edge extension and pointer arithmetic are subtle; off-by-one bugs would be catastrophic but hard to detect.
- **Study notes:** Trace one transform end-to-end (e.g., Dirac 5/3) with small dimensions.

## `sources/multimedia/ffmpeg/libavcodec/dirac_parser.c`
- **Purpose:** Parser for Dirac elementary stream units and frame boundary reconstruction.
- **Important symbols/config:**
  - `DiracParseContext` keeps sync state, rolling buffer, parse-unit assembly state.
  - `find_frame_end()` searches `BBCD` parse-info prefix and header completeness.
  - `unpack_parse_unit()` validates parse code and offsets.
  - `dirac_combine_frame()` concatenates units, filters false positives, derives pts/dts/pict_type heuristics.
- **Dependencies:** parser framework (`parser_internal.h`), endian reads, dynamic reallocation.
- **Integration role:** Converts bytestream chunks into complete Dirac access units for decoder.
- **Risks:** False sync patterns in entropy-coded payload; parser mitigates with offset-consistency checks but complexity is high.
- **Study notes:** Focus on `prev_pu_offset/next_pu_offset` consistency logic and overread buffer management.

## `sources/multimedia/ffmpeg/libavcodec/dirac_vlc.c`
- **Purpose:** Table-driven Dirac Golomb/VLC reader optimized via precomputed per-byte LUT.
- **Important symbols/config:**
  - `LUTState` encodes multi-symbol decode effects for one byte and next-state transition.
  - Huge static `dirac_golomb_lut[1024]`.
  - `ff_dirac_golomb_read_16bit()` / `_32bit()` decode into coefficient buffers using shared macro `PROCESS_VALS`.
- **Dependencies:** internal memory alignment macros, header declarations.
- **Integration role:** Fast coefficient decode utility for Dirac decoding stages.
- **Risks:** LUT correctness is critical; a single wrong state entry breaks decode silently or with corruption.
- **Study notes:** Validate reader behavior on short/truncated input; observe flush and fallback coefficient emission path.

## `sources/multimedia/ffmpeg/libavcodec/dirac_vlc.h`
- **Purpose:** Declarations for Dirac Golomb LUT readers.
- **Important symbols/config:** `ff_dirac_golomb_read_16bit()` and `_32bit()` signatures.
- **Dependencies:** none beyond stdint.
- **Integration role:** Small interface boundary for callers needing fast Golomb decode.
- **Risks:** Caller must provide correct output buffer typing/size via `uint8_t*` cast contract.
- **Study notes:** Cross-reference with `dirac_vlc.c` for return semantics (decoded count via residual).

