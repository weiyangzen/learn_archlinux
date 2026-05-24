# Research: sources/multimedia/ffmpeg/libavcodec/d3d12va_decode.c

Source group: `group-023319-ba8386712cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/cook.c`
- **Purpose:** Full RealAudio G2/Cook audio decoder (mono/stereo/joint/multichannel variants), from packet bytes to `AV_SAMPLE_FMT_FLTP` output.
- **Important symbols/config:** `COOKContext`, `COOKSubpacket`; decode pipeline (`decode_bytes` → gain/envelope/category/vector decode → IMDCT/window/gain → clip). Codec versions: `MONO/STEREO/JOINT_STEREO/MC_COOK`. Uses fixed `SUBBAND_SIZE=20`, up to `MAX_SUBPACKETS=5`.
- **Dependencies:** `AVTX` (IMDCT), `AudioDSP`, VLC builder/bitreader, tables from `cookdata.h`.
- **Integration role:** Registered as `ff_cook_decoder`; consumes RM extradata; parser-independent frame decode via `cook_decode_frame`.
- **Risks:** Complex bitstream math and many fixed-size arrays; malformed extradata/subpacket sizing can trigger invalid-data paths; first two packets intentionally discarded (pipeline delay behavior).
- **Study notes:** Focus on `cook_decode_init()` validation, `mono_decode()`/`joint_decode()` bit allocation logic, and gain/overlap path (`imlt_gain`).

## `sources/multimedia/ffmpeg/libavcodec/cook_parser.c`
- **Purpose:** Lightweight parser that only sets packet duration from Cook extradata.
- **Important symbols/config:** `CookParseContext.duration`; `cook_parse()` reads `AV_RB16(extradata+4) / channels`.
- **Dependencies:** `parser_internal.h`, `AVCodecParserContext`.
- **Integration role:** `ff_cook_parser` returns whole packet unchanged; no splitting/combining.
- **Risks:** Duration stays zero if extradata/channels unavailable; no bitstream validation.
- **Study notes:** This parser exists for timing metadata, not framing.

## `sources/multimedia/ffmpeg/libavcodec/cookdata.h`
- **Purpose:** Static coding tables for Cook decoding.
- **Important symbols/config:** Quantization/dither tables (`quant_centroid_tab`, `dither_tab`), Huffman counts/symbols (`envelope_quant_index_*`, `cvh_*`, `ccpl_*`), coupling maps/scales (`cplband`, `cplscale2..6`).
- **Dependencies:** Consumed heavily by `cook.c`.
- **Integration role:** Data-only header enabling runtime VLC/table init.
- **Risks:** Tight coupling of table dimensions with decode loops; accidental edits can silently corrupt decoding.
- **Study notes:** Treat as spec constants; verify indices in `cook.c` before any modification.

## `sources/multimedia/ffmpeg/libavcodec/copy_block.h`
- **Purpose:** Small inline row-copy helpers for fixed block widths.
- **Important symbols/config:** `copy_block2/4/8/9/16/17`; use `AV_COPY*U` and per-row strides.
- **Dependencies:** `libavutil/intreadwrite.h`.
- **Integration role:** Reusable low-level utility for codecs/motion compensation paths.
- **Risks:** Caller must guarantee valid bounds/stride/height; no internal checks.
- **Study notes:** Width-specialized helpers improve inlining and reduce per-byte copy overhead.

## `sources/multimedia/ffmpeg/libavcodec/cpia.c`
- **Purpose:** Decoder for CPiA webcam video format to `YUV420P`.
- **Important symbols/config:** 64-byte frame header checks (`MAGIC_0/1`, subsampling/order/compression flags), per-line EOL parsing (`0xFD`), keyframe vs delta interpretation.
- **Dependencies:** FFmpeg frame buffer APIs; no external libs.
- **Integration role:** `ff_cpia_decoder`; keeps prior frame via `ff_reget_buffer` for delta updates.
- **Risks:** Limited format support (rejects 4:2:2, UYVY, decimation); line-length and skip codes can desync and set decode error flags.
- **Study notes:** Core logic is scanline packetization + optional run-skip semantics for compressed lines.

## `sources/multimedia/ffmpeg/libavcodec/cri.c`
- **Purpose:** Cintel RAW image decoder (Bayer 10/12/16-bit), including optional JPEG-tiled compressed variant.
- **Important symbols/config:** Chunk key parser (`key,length` blocks), `color_model`→Bayer pixel format mapping, `unpack_10bit()`, compressed mode uses embedded MJPEG decoder and 4 tile sizes (`tile_size[4]`).
- **Dependencies:** Internal MJPEG codec context, bytestream/get_bits, frame side-data display matrix.
- **Integration role:** `ff_cri_decoder`; outputs single Bayer frame, attaches h/v flip as display matrix side data.
- **Risks:** Strict key/length validation; malformed tile sizes or MJPEG tile mismatch aborts or soft-fails depending on `err_recognition`.
- **Study notes:** Two decode paths: raw bitpacked unpack vs JPEG tile reconstruction into quadrant layout.

## `sources/multimedia/ffmpeg/libavcodec/cri_parser.c`
- **Purpose:** Parser to recover CRI frame boundaries from chunked stream.
- **Important symbols/config:** `CRIParser` state machine with `ParseContext.state64`; magic `KEY` and chunk length skip logic; uses `ff_combine_frame`.
- **Dependencies:** parser core (`parser_internal.h`), byte-swap helpers.
- **Integration role:** `ff_cri_parser` emits complete CRI unit and sets frame metadata (`I`/key/duration=1).
- **Risks:** Boundary detection depends on chunk cadence/count heuristics; malformed chunk lengths can delay sync.
- **Study notes:** Understand `skip_bytes/read_bytes/count/chunk` interplay for robust stream splitting.

## `sources/multimedia/ffmpeg/libavcodec/cscd.c`
- **Purpose:** CamStudio decoder with LZO or zlib decompression and key/delta frame reconstruction.
- **Important symbols/config:** `CamStudioContext` buffers; compression selector from header byte; keyframe copies full frame, non-key adds delta (`add_frame_default`).
- **Dependencies:** `libavutil/lzo`, optional `zlib`, FF frame APIs.
- **Integration role:** `ff_cscd_decoder`; outputs RGB555/BGR24/BGR0 depending on bit depth.
- **Risks:** Strict decompressed-size checks with historical `bugdelta` workaround; build without zlib disables one mode.
- **Study notes:** Pixel storage is bottom-up; decode path flips scanlines while applying absolute or delta data.

## `sources/multimedia/ffmpeg/libavcodec/cuviddec.c`
- **Purpose:** NVIDIA CUVID/NVDEC hardware decoder wrapper for multiple codecs (H264/HEVC/VP9/AV1/etc.).
- **Important symbols/config:** `CuvidContext`; parser callbacks (`cuvid_handle_video_sequence/decode/display`), surface/fifo management, deinterlace modes/options (`deint`, `drop_second_field`), crop/resize expressions, capability probing (`cuvidGetDecoderCaps`).
- **Dependencies:** CUDA/NVDEC dynlink loaders, FF HW contexts (`AV_PIX_FMT_CUDA`), codec-specific BSFs for Annex B conversion.
- **Integration role:** Defines multiple `*_cuvid` decoders via macro; drives parser+decoder callbacks, outputs CUDA or transferred SW frames.
- **Risks:** High complexity around dynamic reinit, timestamp handling, flush/drain behavior, and queue fullness; driver/version capability differences can fail late.
- **Study notes:** Trace critical path: init capability check → parser callbacks enqueue frames → `cuvid_output_frame` map/copy/unmap and timestamp/deinterlace adjustments.

## `sources/multimedia/ffmpeg/libavcodec/cyuv.c`
- **Purpose:** Decoder for Creative YUV (`CYUV`) and AURA variant.
- **Important symbols/config:** Width must be multiple of 4; supports two packet forms: predictive YUV411 tables stream or raw UYVY-like payload (`rawsize` path).
- **Dependencies:** Basic FF frame APIs; no external libs.
- **Integration role:** Registers `ff_cyuv_decoder` and `ff_aura_decoder` (conditional build flags).
- **Risks:** Buffer-size-based format inference is strict; malformed streams can cause invalid-data early return.
- **Study notes:** Predictive path uses nibble-coded deltas and per-line predictor reset for Y/U/V.

## `sources/multimedia/ffmpeg/libavcodec/d3d11va.c`
- **Purpose:** Minimal public allocator for `AVD3D11VAContext`.
- **Important symbols/config:** `av_d3d11va_alloc_context()` zero-allocates and initializes `context_mutex` to `INVALID_HANDLE_VALUE`.
- **Dependencies:** Built only with `CONFIG_D3D11VA`; stub returns `NULL` otherwise.
- **Integration role:** Public API convenience for applications providing D3D11 hwaccel context.
- **Risks:** None substantial; caller owns full object setup and lifetime.
- **Study notes:** This is API plumbing, not decode logic.

## `sources/multimedia/ffmpeg/libavcodec/d3d11va.h`
- **Purpose:** Public D3D11VA hwaccel context definition.
- **Important symbols/config:** `AVD3D11VAContext` fields (`decoder`, `video_context`, `cfg`, `surface[]`, `workaround`, `context_mutex`); `_WIN32_WINNT >= 0x0602`.
- **Dependencies:** Windows `d3d11.h`.
- **Integration role:** Contract between app and FFmpeg hwaccel internals via `AVCodecContext.hwaccel_context`.
- **Risks:** Misconfigured surfaces/context from callers can break decode pipeline externally.
- **Study notes:** Focus on ownership/threading around `video_context` and `context_mutex`.

## `sources/multimedia/ffmpeg/libavcodec/d3d12va_av1.c`
- **Purpose:** AV1-specific D3D12 hwaccel frontend built on common D3D12 decode backend.
- **Important symbols/config:** `AV1DecodePictureContext` with `DXVA_PicParams_AV1`, tile metadata (`MAX_TILES=256`), temporary bitstream accumulation for tile groups.
- **Dependencies:** AV1 decoder internals (`AV1DecContext`), DXVA AV1 helpers, `ff_d3d12va_common_end_frame`.
- **Integration role:** Implements AV1 hwaccel callbacks (`start_frame/decode_slice/end_frame`) and registers `ff_av1_d3d12va_hwaccel`.
- **Risks:** Tile count/group handling must match parser state; bad checks (e.g., tile/bitstream size assumptions) can reject valid edge cases.
- **Study notes:** Key handoff is `update_input_arguments()` writing bitstream + `DXVA_Tile_AV1` control data to D3D12 input args.

## `sources/multimedia/ffmpeg/libavcodec/d3d12va_decode.c`
- **Purpose:** Common D3D12 video decode runtime: decoder/heap creation, command submission, synchronization, reference-frame resource handling.
- **Important symbols/config:** `D3D12VADecodeContext` helpers: command allocator/upload-buffer reuse queue, fence sync, `ff_d3d12va_common_end_frame()`, reference-only allocation path for devices that require it.
- **Dependencies:** D3D12 interfaces, FF HW frames context, FIFO utilities, DXVA internals.
- **Integration role:** Shared backend called by codec-specific D3D12 hwaccels (AV1 and others).
- **Risks:** GPU synchronization/resource-state transitions are failure-prone; incorrect reference mapping or barrier state can cause device errors/hangs.
- **Study notes:** Study lifecycle: `ff_d3d12va_decode_init` → per-frame `ff_d3d12va_common_end_frame` → `ff_d3d12va_decode_uninit`, especially fence/allocator reuse correctness.

## `sources/multimedia/ffmpeg/libavcodec/d3d12va_decode.h`
- **Purpose:** Internal header defining D3D12 decode context and shared API.
- **Important symbols/config:** `D3D12VADecodeContext` fields (decoder objects, queues, refs, sync, reference-only maps), macros (`D3D12VA_DECODE_CONTEXT`, async depth), shared function declarations.
- **Dependencies:** FF hwcontext APIs and D3D12 headers.
- **Integration role:** Contract between codec-specific D3D12 hwaccel modules and common backend.
- **Risks:** Struct is central; field misuse across modules can cause subtle lifetime/threading bugs.
- **Study notes:** Use this as the map for ownership and per-frame state flow when reading `d3d12va_decode.c` and codec-specific files.

