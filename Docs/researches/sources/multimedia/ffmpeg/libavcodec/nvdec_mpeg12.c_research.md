# Research: sources/multimedia/ffmpeg/libavcodec/nvdec_mpeg12.c

Source group: `group-023364-d2d34182a761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/notchlc.c`
- **Purpose:** Software decoder for NotchLC video into `AV_PIX_FMT_YUVA444P12`, handling raw, LZF, and custom LZ4-like compressed payloads.
- **Important symbols/config:** `NotchLCContext`; `decode_init`; `lz4_decompress`; `decode_blocks`; `decode_frame`; header tag check `MKBETAG('N','L','C','1')`; format switch (`0` LZF, `1` LZ4-like, `2` appears uncompressed path).
- **Dependencies:** FFmpeg byte/bitstream helpers (`bytestream2`, `get_bits`), buffer APIs (`av_fast_padded_malloc`, `ff_thread_get_buffer`), `ff_lzf_uncompress`, thread/frame decode interfaces.
- **Integration role:** Registered as `ff_notchlc_decoder`; decodes packet payload into Y/U/V/A planes with block-based reconstruction of luma/chroma/alpha.
- **Risks:** Heavy manual offset math and block writes; correctness relies on bitstream invariants (many checks exist, but edge dimension/block alignment assumptions are implicit).
- **Study notes:** Focus on block layout fields (`*_offset`, `*_size`, `data_end`) and how luma/alpha/chroma each use different control streams.

### `sources/multimedia/ffmpeg/libavcodec/null.c`
- **Purpose:** Minimal “null” audio/video codecs for encode/decode paths that consume/produce no media payload.
- **Important symbols/config:** `null_decode` (`got_frame=0`, consume packet), `null_encode` (`got_packet=0`), codec structs `ff_vnull_*`, `ff_anull_*` under `CONFIG_*` guards.
- **Dependencies:** FFmpeg codec registration macros (`FF_CODEC_DECODE_CB`, `FF_CODEC_ENCODE_CB`), component config headers.
- **Integration role:** Useful for testing pipelines, mux/demux behavior, or placeholder codec selection.
- **Risks:** Easy to misuse in production by silently discarding media; behavior is intentionally no-op.
- **Study notes:** `anull` encoder advertises broad sample format support and variable frame size capability.

### `sources/multimedia/ffmpeg/libavcodec/nuv.c`
- **Purpose:** Decoder for NuppelVideo/RTJPEG streams, including LZO-wrapped variants and special frame types (`BLACK`, `COPY_LAST`).
- **Important symbols/config:** `NuvContext`; quant table paths (`get_quant`, `get_quant_quality`); dynamic reinit (`codec_reinit`); main `decode_frame`; `codec_tag` check for secondary RTJPEG frame header.
- **Dependencies:** `libavutil/lzo`, `rtjpeg` decoder helpers, image copy utilities, frame reget/ref APIs.
- **Integration role:** Produces YUV420P frames, manages persistent previous frame state for predictive/copy-last semantics.
- **Risks:** Multiple format/header variants and reinit retry flow increase complexity; malformed headers or size changes can trigger subtle failure paths.
- **Study notes:** Track the `retry` path after size-change reinit and how keyframe/init-frame zeroing is handled.

### `sources/multimedia/ffmpeg/libavcodec/nvdec.c`
- **Purpose:** Shared NVDEC hardware decode backend: device/decoder creation, capability checks, frame-surface management, bitstream/slice submission, and mapped-frame retrieval.
- **Important symbols/config:** `NVDECDecoder`, `NVDECFramePool`; `ff_nvdec_decode_init/uninit`; `ff_nvdec_start_frame(_sep_ref)`; `ff_nvdec_end_frame`; `ff_nvdec_frame_params`; `ff_nvdec_simple_decode_slice`.
- **Dependencies:** CUDA/NVCUVID dynload APIs, `AVHWFramesContext`, FFmpeg refstruct pool, decode private frame hooks.
- **Integration role:** Common core used by per-codec NVDEC hwaccel modules (H.264/HEVC/AV1/VPx/MPEG/VC1/MJPEG).
- **Risks:** CUDA context push/pop correctness is critical; decode surface limits (`<=32` decode surfaces) and unsafe-output behavior can affect stability/perf; memory ownership is nontrivial.
- **Study notes:** Understand `unsafe_output` mode, dummy vs real hwframes contexts, and unmap lifecycle via `frame->buf[1]` callback.

### `sources/multimedia/ffmpeg/libavcodec/nvdec.h`
- **Purpose:** Public internal header defining NVDEC shared context/frame structures and helper API for codec-specific hwaccel modules.
- **Important symbols/config:** `NVDECAPI_CHECK_VERSION`; `NVDEC_HAVE_422_SUPPORT`; `NVDECFrame`; `NVDECContext`; exported `ff_nvdec_*` functions.
- **Dependencies:** CUDA dynlink loader types (`CUVIDPICPARAMS`), AVBuffer/AVFrame APIs.
- **Integration role:** Contract layer between codec-specific `nvdec_*.c` files and core `nvdec.c`.
- **Risks:** Compile-time SDK version macros gate feature fields; build/runtime mismatches can change behavior.
- **Study notes:** `supports_444` and slice/bitstream buffers are per-frame decode state shared across all codec adapters.

### `sources/multimedia/ffmpeg/libavcodec/nvdec_av1.c`
- **Purpose:** AV1-specific NVDEC hwaccel adapter mapping FFmpeg AV1 parser state to `CUVIDAV1PICPARAMS`.
- **Important symbols/config:** `get_bit_depth_from_seq`; `nvdec_av1_start_frame`; tile/slice handling in `nvdec_av1_decode_slice`; film-grain handling via `apply_grain`.
- **Dependencies:** `av1dec.h` raw sequence/frame structures, shared NVDEC helpers from `nvdec.c/h`.
- **Integration role:** Fills codec-specific picture params and tile offsets, then uses shared NVDEC submission/retrieval path.
- **Risks:** Large field mapping surface; correctness depends on strict alignment with AV1 bitstream parser semantics and tile group boundaries.
- **Study notes:** Separate-ref surface logic (`ff_nvdec_start_frame_sep_ref`) is used to support film-grain workflows.

### `sources/multimedia/ffmpeg/libavcodec/nvdec_h264.c`
- **Purpose:** H.264-specific NVDEC hwaccel adapter.
- **Important symbols/config:** `dpb_add`; `nvdec_h264_start_frame`; `nvdec_h264_decode_slice` (prepends start code); `nvdec_h264_frame_params`.
- **Dependencies:** `h264dec.h` SPS/PPS/slice structures and DPB state, shared NVDEC API.
- **Integration role:** Converts FFmpeg H.264 decode context into `CUVIDH264PICPARAMS` plus DPB list for hardware decode.
- **Risks:** DPB and field-picture bookkeeping must match codec state; slice aggregation assumes Annex-B style start-code insertion is accepted by NVDEC.
- **Study notes:** `pp->intra_pic_flag` is updated based on observed slice type, not only frame header defaults.

### `sources/multimedia/ffmpeg/libavcodec/nvdec_hevc.c`
- **Purpose:** HEVC-specific NVDEC hwaccel adapter with broad SPS/PPS/RPS/scaling-list mapping.
- **Important symbols/config:** `dpb_add`; `fill_scaling_lists`; `nvdec_hevc_start_frame`; `nvdec_hevc_decode_slice`; profile gate in `nvdec_hevc_decode_init`.
- **Dependencies:** HEVC decoder internals (`hevcdec.h`, scan tables), shared NVDEC APIs.
- **Integration role:** Populates `CUVIDHEVCPICPARAMS`, reference sets, tiles, range-extension fields, then delegates submission to shared backend.
- **Risks:** Very dense parameter mapping and many SDK-version-guarded fields; tile/reference-count bounds checks are present but this remains high-complexity code.
- **Study notes:** `supports_444=1` is explicitly enabled here, affecting downstream output format selection in shared frame params.

### `sources/multimedia/ffmpeg/libavcodec/nvdec_mjpeg.c`
- **Purpose:** MJPEG-specific NVDEC hwaccel glue.
- **Important symbols/config:** `nvdec_mjpeg_start_frame` sets basic `CUVIDPICPARAMS`; `decode_slice` is a no-op because full payload is passed in start-frame via `ff_nvdec_simple_decode_slice`.
- **Dependencies:** MJPEG decoder context (`mjpegdec.h`) and shared NVDEC utilities.
- **Integration role:** Lightweight adapter that mostly delegates to common NVDEC slice/end-frame flow.
- **Risks:** Minimal logic here; correctness mostly depends on shared core and upstream MJPEG parser framing.
- **Study notes:** DPB requirement is 1 frame only (`nvdec_mjpeg_frame_params`).

### `sources/multimedia/ffmpeg/libavcodec/nvdec_mpeg12.c`
- **Purpose:** MPEG-1/2 NVDEC hwaccel adapter.
- **Important symbols/config:** `nvdec_mpeg12_start_frame`; fills `CUVIDMPEG2PICPARAMS` including quant matrices and forward/backward refs; dual registrations for MPEG1 and MPEG2 under config guards.
- **Dependencies:** `mpegvideo` context structures and shared NVDEC functions.
- **Integration role:** Bridges classic MPEG picture structure/state into NVDEC picture params; uses simple slice submit/end helpers.
- **Risks:** Field structure and ref-index correctness are essential for interlaced and B-frame decoding.
- **Study notes:** Uses IDCT permutation when exporting quant matrices to hardware layout.

### `sources/multimedia/ffmpeg/libavcodec/nvdec_mpeg4.c`
- **Purpose:** MPEG-4 Part 2 (and H.263 short header mode) NVDEC hwaccel adapter.
- **Important symbols/config:** `nvdec_mpeg4_start_frame`; maps VOL/VOP fields into `CUVIDMPEG4PICPARAMS`; `gmc_enabled` handling; full frame buffer passed in start-frame.
- **Dependencies:** `mpeg4videodec` internals and shared NVDEC APIs.
- **Integration role:** Hardware decode parameterization for MPEG-4 ASP-style streams.
- **Risks:** Legacy bitstream feature combinations (sprite/GMC/interlacing) may be fragile across drivers.
- **Study notes:** `decode_slice` no-op mirrors MJPEG pattern because start-frame already forwards buffer.

### `sources/multimedia/ffmpeg/libavcodec/nvdec_vc1.c`
- **Purpose:** VC-1/WMV3 NVDEC hwaccel adapter.
- **Important symbols/config:** `nvdec_vc1_start_frame`; `nvdec_vc1_decode_slice` marker insertion logic (`FRAME/FIELD/SLICE` codes); shared frame params.
- **Dependencies:** `vc1.h` decode context, shared NVDEC utilities.
- **Integration role:** Converts VC-1 parser state to CUDA pic params and constructs acceptable bitstream by injecting start markers when absent.
- **Risks:** Marker insertion rules vary by profile/field mode; wrong marker decisions can break decode.
- **Study notes:** WMV3 variant reuses VC1 start-frame but simpler slice path (`ff_nvdec_simple_decode_slice`).

### `sources/multimedia/ffmpeg/libavcodec/nvdec_vp8.c`
- **Purpose:** VP8 NVDEC hwaccel adapter.
- **Important symbols/config:** `safe_get_ref_idx`; `nvdec_vp8_start_frame` mapping of header/segmentation flags and 3 reference slots.
- **Dependencies:** VP8 decoder state (`vp8.h`) and shared NVDEC start/end/slice helpers.
- **Integration role:** Supplies `CUVIDVP8PICPARAMS`; bitstream submission is delegated to generic simple-slice path.
- **Risks:** Reference index validity must track VP8 ref buffer lifecycle exactly.
- **Study notes:** Uses explicit union/struct brace initializer style for older compiler compatibility.

### `sources/multimedia/ffmpeg/libavcodec/nvdec_vp9.c`
- **Purpose:** VP9 NVDEC hwaccel adapter.
- **Important symbols/config:** `nvdec_vp9_start_frame`; maps profile, refs, segmentation, loopfilter, tile layout, color space, and bit depth into `CUVIDVP9PICPARAMS`.
- **Dependencies:** VP9 shared decode state (`vp9shared.h`), pixel descriptor APIs, shared NVDEC core.
- **Integration role:** Codec-specific param translation for NVDEC VP9 decode.
- **Risks:** Extensive field mapping and color/chroma interpretation; depends on consistent parser state and `sw_pix_fmt`.
- **Study notes:** Color space conversion is explicit and may differ from stream metadata when `avctx->colorspace` is unspecified.

### `sources/multimedia/ffmpeg/libavcodec/nvenc.c`
- **Purpose:** Shared NVENC encode backend for H.264/HEVC/AV1, covering device/session setup, capability checks, rate control, codec config, surface management, frame upload, encode submit, and packet retrieval.
- **Important symbols/config:** `ff_nvenc_encode_init/close/flush/receive_packet`; `nvenc_load_libraries`; `nvenc_setup_device`; `nvenc_setup_encoder`; `nvenc_setup_*_config`; `nvenc_setup_rate_control`; `nvenc_send_frame`; extensive `NVENC_HAVE_*` compile-time feature gates.
- **Dependencies:** CUDA and NVENC dynload APIs, FFmpeg hwcontext/frame/packet/side-data APIs, codec-specific headers (`hevc/sei`, AV1 metadata, A53, mastering display, stereo3d).
- **Integration role:** Central implementation used by codec wrappers to expose NVENC encoding with many FFmpeg options and hardware-frame pathways (CUDA/D3D11/system memory).
- **Risks:** Very high complexity and many conditional code paths by SDK/driver/build flags; queueing/reorder/timestamp logic and resource registration/unmapping are error-prone areas.
- **Study notes:** Read in passes: 1) init/capability flow, 2) rate control and preset mapping, 3) per-codec config, 4) surface/input/output pipeline and timestamp/SEI handling.

