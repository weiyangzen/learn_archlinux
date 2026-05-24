# Research: sources/multimedia/ffmpeg/libavcodec/qpel_template.c

Source group: `group-023370-62e854ac9405`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/qdmc.c`
- **Purpose:** Decoder for QDesign Music Codec 1 (`AV_CODEC_ID_QDMC`), reconstructing audio from noise bands + sinusoidal tones in frequency domain, then inverse FFT to PCM16.
- **Important symbols/config:** `QDMCContext`, `QDMCTone`, static Huffman tables (`qdmc_hufftab`, `huff_sizes/bits`), `amplitude_tab`, `qdmc_nodes`; frame sizing from sample rate (`frame_bits` 11/12/13), 32 subframes/frame.
- **Dependencies:** FFmpeg bitstream/bytestream helpers, VLC builder (`ff_vlc_init_from_lengths`), transform API (`av_tx_init`, `itx_fn`), threading one-time init (`ff_thread_once`), channel layout APIs.
- **Integration role:** Parses codec extradata (`frma/QDMC`, `QDCA`), validates checksum blocks, decodes one packet into one audio frame, flush resets overlap/add state; exported as `ff_qdmc_decoder`.
- **Risks:** Complex stateful decode path (tone buffers, overlap buffer rotation), many bitstream-derived indices/lengths, checksum gate may reject malformed streams hard; heavy reliance on fixed-size internal arrays.
- **Study notes:** Follow flow `qdmc_decode_init -> decode_frame -> read_noise_data/read_wave_data -> add_noise/add_waves -> IFFT -> overlap-add`; this is the core algorithm map.

### `sources/multimedia/ffmpeg/libavcodec/qdrw.c`
- **Purpose:** Decoder for Apple QuickDraw/PICT (`AV_CODEC_ID_QDRAW`) handling opcode-driven packed image records.
- **Important symbols/config:** Opcode enum (`PACKBITSRECT`, `DIRECTBITSRECT`, etc.), `check_header()` version detection, per-format RLE routines (`decode_rle_bpp2/4`, `decode_rle16`, generic `decode_rle`), palette parser.
- **Dependencies:** Bytestream reader, FFmpeg frame allocation/dimension helpers, pixel formats (`PAL8`, `RGB555`, `RGB24`, `ARGB`).
- **Integration role:** Scans opcode stream, allocates frame once pixel block found, decodes packed payload, emits warnings for trailing/missing EOP; exported as `ff_qdraw_decoder`.
- **Risks:** Partial feature coverage (`version 1`, region masks, unsupported pack types return `PATCHWELCOME`), many legacy format branches, potential malformed-stream edge cases in line RLE accounting.
- **Study notes:** Separate PACKBITS (indexed/555) vs DIRECTBITS (direct RGB/ARGB) paths first; that split explains most conditional logic.

### `sources/multimedia/ffmpeg/libavcodec/qoadec.c`
- **Purpose:** Decoder for Quite OK Audio (`AV_CODEC_ID_QOA`) using per-channel LMS prediction + 3-bit residuals packed in 64-bit slices.
- **Important symbols/config:** `QOA_SLICE_LEN=20`, `QOA_LMS_LEN=4`, `QOAChannel` history/weights, `qoa_dequant_tab`, `qoa_lms_predict/update`.
- **Dependencies:** Bytestream, bit math/sign extension, channel layout APIs, sample clipping helpers.
- **Integration role:** Reads compact frame header (channels/rate/samples/frame_size), restores LMS state, decodes channel-interleaved slices to `S16`; exported as `ff_qoa_decoder`.
- **Risks:** Trust boundary on packet size/frame_size consistency; channel count up to 256 supported structurally but large counts stress state arrays and packet validation paths.
- **Study notes:** The decode loop is straightforward: `predicted + dequantized -> clipped sample -> LMS update`; understanding that makes format behavior clear.

### `sources/multimedia/ffmpeg/libavcodec/qoi.h`
- **Purpose:** Shared constants/macros for QOI encoder/decoder/parser.
- **Important symbols/config:** Opcode constants (`QOI_OP_*`), mask `QOI_MASK_2`, hash macro `QOI_COLOR_HASH(px)`.
- **Dependencies:** None beyond C preprocessor.
- **Integration role:** Included by `qoidec.c` and `qoienc.c` to keep opcode semantics aligned.
- **Risks:** Hash/index behavior is format-critical; any mismatch across encoder/decoder would break roundtrip.
- **Study notes:** This file is the canonical opcode map for QOI implementation in this directory.

### `sources/multimedia/ffmpeg/libavcodec/qoi_parser.c`
- **Purpose:** Packet parser for QOI bitstreams, finding frame boundary using the 8-byte end marker tail (tracked via `state64`).
- **Important symbols/config:** `QOIParseContext` embedding `ParseContext`; `qoi_parse()` with `PARSER_FLAG_COMPLETE_FRAMES` fast path.
- **Dependencies:** FFmpeg parser framework (`ff_combine_frame`, `ff_parse_close`).
- **Integration role:** Ensures demuxed chunks are combined into whole QOI frames before decode.
- **Risks:** End-marker scanning via rolling `state64 == 0x01` is simple and could be sensitive to malformed/embedded patterns.
- **Study notes:** Small but important: parser correctness directly impacts decoder packet assumptions.

### `sources/multimedia/ffmpeg/libavcodec/qoidec.c`
- **Purpose:** QOI image decoder (`AV_CODEC_ID_QOI`) producing `RGB24` or `RGBA`.
- **Important symbols/config:** Local 64-entry color index cache, running pixel `px`, run-length counter, opcode dispatch using `QOI_OP_*`.
- **Dependencies:** Bytestream reader, thread buffer allocation (`ff_thread_get_buffer`), `qoi.h` opcodes/hash.
- **Integration role:** Parses QOI header (size/channels/colorspace), decodes pixel stream linearly, supports frame-thread decode capability; exported as `ff_qoi_decoder`.
- **Risks:** Minimal structural validation beyond packet size/header fields; decode loop stops when remaining bytes <=4, so truncated/corrupt tails can produce partial decode behavior.
- **Study notes:** Compare opcode handling against `qoienc.c` for symmetry; that catches most logic regressions quickly.

### `sources/multimedia/ffmpeg/libavcodec/qoienc.c`
- **Purpose:** QOI image encoder from `RGB24`/`RGBA`.
- **Important symbols/config:** Output bound `width*height*(channels+1)+14+8`, run encoding max 62, index/hash reuse, DIFF/LUMA/RGB/RGBA decision tree.
- **Dependencies:** Packet allocation, bytestream writer, `qoi.h`.
- **Integration role:** Emits complete QOI payload including header and `0x0000000000000001` end marker; exported as `ff_qoi_encoder`.
- **Risks:** Compression choice order affects size but not validity; assumes contiguous per-line pixel access with given `linesize`.
- **Study notes:** Good reference implementation for QOI opcode preference strategy (run -> index -> diff/luma -> raw).

### `sources/multimedia/ffmpeg/libavcodec/qpeg.c`
- **Purpose:** Decoder for Q-team QPEG paletted video with intra and inter(delta/motion) modes.
- **Important symbols/config:** `QpegContext` with reference frame + palette, `qpeg_decode_intra`, `qpeg_decode_inter`, motion block size tables (`qpeg_table_h/w`), delta flag.
- **Dependencies:** Bytestream API, palette helper (`ff_copy_palette`), frame reference management (`av_frame_replace`).
- **Integration role:** Decodes packet to PAL8 frame, updates reference frame for P-frames, initializes palette from extradata on flush/init; exported as `ff_qpeg_decoder`.
- **Risks:** Legacy custom bitstream with many variable-length control codes; motion compensation bounds checked but malformed streams can still trigger noisy error paths.
- **Study notes:** Inter path is bottom-up scan with optional motion escapes; mentally model `filled/height` cursor movement to understand correctness.

### `sources/multimedia/ffmpeg/libavcodec/qpel_template.c`
- **Purpose:** Macro template generating pixel blend primitives for quarter-pel interpolation (`pixels*_l2/l4`, with/without rounding).
- **Important symbols/config:** `PIXOP2` macro family; operators `op_avg` and `op_put`; 8-bit packed arithmetic on `uint32_t`.
- **Dependencies:** Expected inclusion context provides helpers (`rnd_avg32`, `no_rnd_avg32`, `AV_RN32`, base put/avg funcs).
- **Integration role:** Included by DSP C implementations (not standalone), reducing duplication across put/avg variants.
- **Risks:** Macro-heavy code is hard to audit; assumptions are 8-bit oriented (`FIXME HIGH BIT DEPTH` comments).
- **Study notes:** Treat this as codegen template, not callable module; read expansions in `qpeldsp.c`.

### `sources/multimedia/ffmpeg/libavcodec/qpeldsp.c`
- **Purpose:** Core C quarter-pel motion-compensation DSP for MPEG-4 style interpolation (8x8/16x16, all quarter positions).
- **Important symbols/config:** Massive `QPEL_MC` macro emits `put/avg/put_no_rnd` families (`mc00..mc33`), lowpass kernels, old compatibility funcs (`*_old_c`), optional DIRAC wrappers.
- **Dependencies:** `copy_block.h`, `pel_template.c`, `hpel_template.c`, `qpel_template.c`, crop table (`ff_crop_tab`), arch-specific init hooks.
- **Integration role:** Initializes `QpelDSPContext` function tables in `ff_qpeldsp_init`; hot path for motion compensation in multiple decoders.
- **Risks:** Performance-critical and branchless arithmetic-heavy; subtle rounding differences (`put` vs `put_no_rnd`) affect bit-exactness.
- **Study notes:** Start from `ff_qpeldsp_init` table wiring, then inspect one representative kernel (e.g., `qpel8_mc11_c`) before tackling macro set.

### `sources/multimedia/ffmpeg/libavcodec/qpeldsp.h`
- **Purpose:** Public/internal interface for quarter-pel DSP context and function declarations.
- **Important symbols/config:** `QpelDSPContext` with 3 tables (`put/avg/put_no_rnd`), `qpel_mc_func` signature, declarations for C and arch init.
- **Dependencies:** Standard integer headers; consumed by codec/DSP modules.
- **Integration role:** Contract layer used by decoders needing sub-pixel MC.
- **Risks:** API stability matters; table index semantics must match `qpeldsp.c` initializer ordering.
- **Study notes:** The `DEF_OLD_QPEL` declarations show retained legacy entry points still linked elsewhere.

### `sources/multimedia/ffmpeg/libavcodec/qsv.c`
- **Purpose:** Shared Intel QSV/MediaSDK/oneVPL utilities for encoders/decoders: session setup, format mapping, allocator callbacks, plugin loading, error translation.
- **Important symbols/config:** Compile-time gates (`QSV_ONEVPL`, `QSV_HAVE_OPAQUE`, Linux VA handle path), `qsv_errors` map, `ff_qsv_*` API functions, `QSVMid` creation/setup, frame allocator callbacks (`Alloc/Lock/Unlock/GetHDL/Free`).
- **Dependencies:** Intel MFX headers, FFmpeg hwcontext QSV/VAAPI, buffer/refstruct APIs, platform-specific handles.
- **Integration role:** Backbone utility file used by codec-specific QSV paths (`qsvdec.c`, encoders); normalizes session creation across external/internal/device/frames contexts.
- **Risks:** Cross-platform/runtime matrix is complex; oneVPL vs legacy MediaSDK divergence and plugin/handle behavior can fail at runtime with hardware/driver mismatches.
- **Study notes:** Trace lifecycle: `ff_qsv_init_*session*` -> optional allocator install -> decode/encode usage -> `ff_qsv_close_internal_session`.

### `sources/multimedia/ffmpeg/libavcodec/qsv.h`
- **Purpose:** Public API struct for users to pass QSV settings via `AVCodecContext.hwaccel_context`.
- **Important symbols/config:** `AVQSVContext` fields for `session`, `iopattern`, ext buffers, opaque allocation knobs/output surfaces.
- **Dependencies:** `mfxvideo.h`, `AVBufferRef`.
- **Integration role:** User-facing bridge between application and libavcodec QSV wrappers.
- **Risks:** Opaque allocation fields are legacy-sensitive (`must be zero for oneVPL >=2.0`); misuse can break initialization.
- **Study notes:** Distinguish caller-owned fields vs libavcodec-populated return fields (`opaque_surfaces`, updated counts/types).

### `sources/multimedia/ffmpeg/libavcodec/qsv_api.c`
- **Purpose:** Tiny public allocator for `AVQSVContext`.
- **Important symbols/config:** `av_qsv_alloc_context()` returns zeroed struct when `CONFIG_QSV`, else `NULL`.
- **Dependencies:** Build config + `av_mallocz`.
- **Integration role:** Stable API entry point for applications configuring QSV.
- **Risks:** Minimal; behavior differs by build-time QSV enablement.
- **Study notes:** Useful check when debugging “QSV unavailable” in custom builds.

### `sources/multimedia/ffmpeg/libavcodec/qsv_internal.h`
- **Purpose:** Internal shared definitions/macros/types for QSV implementation files.
- **Important symbols/config:** Version macros (`QSV_VERSION_ATLEAST`, `QSV_ONEVPL`), limits (`QSV_MAX_*`), structs (`QSVMid`, `QSVFrame`, `QSVSession`, `QSVFramesContext`), Linux VA session-handle conditional.
- **Dependencies:** MFX, AVFrame/hwcontext headers, build config.
- **Integration role:** Central internal contract between `qsv.c`, `qsvdec.c`, and QSV encoders.
- **Risks:** Macro/version gating errors can cause compile/runtime feature skew.
- **Study notes:** Keep this header aligned with runtime expectations from oneVPL/MediaSDK transitions.

### `sources/multimedia/ffmpeg/libavcodec/qsvdec.c`
- **Purpose:** Codec-independent QSV hardware decoder wrapper (H264/HEVC/VP9/AV1/etc.) handling packet buffering, async decode, reinit, frame export.
- **Important symbols/config:** `QSVContext`, `QSVDecContext`, async FIFO of `QSVAsyncFrame`, timestamp conversion macros (`PTS_TO_MFX_PTS`), options (`async_depth`, `gpu_copy`, HEVC plugin controls), decoder-defining macros.
- **Dependencies:** QSV core helpers (`qsv.c`), MFX decode API, FFmpeg hwframe/hwdevice/frame side-data APIs, FIFO utilities.
- **Integration role:** Registers multiple `*_qsv` decoders; orchestrates session selection, DecodeHeader/init, async `DecodeFrameAsync` + sync/export, packet queueing and flush/reinit.
- **Risks:** Stateful async pipeline is complex (queued surfaces, zero-consume guard, reinit path); incorrect packet consumption or side-data export gating can cause stalls or metadata loss.
- **Study notes:** High-value path to study is `qsv_decode_frame -> qsv_process_data -> qsv_decode`; that covers queueing, init, decode, and output synchronization.

