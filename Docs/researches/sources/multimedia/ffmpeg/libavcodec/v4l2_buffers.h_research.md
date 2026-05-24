# Research: sources/multimedia/ffmpeg/libavcodec/v4l2_buffers.h

Source group: `group-023387-0965c0018a95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_buffers.c`
- **Purpose:** Core V4L2 buffer bridge between kernel MMAP buffers and FFmpeg `AVFrame`/`AVPacket`, including timestamp/color metadata mapping and buffer lifecycle/refcount handling.
- **Important symbols/config:** `V4L2Buffer`, `v4l2_set_pts()/v4l2_get_pts()`, `v4l2_free_buffer()`, `ff_v4l2_buffer_*` conversion helpers, `USEC_PER_SEC` timebase conversion, per-plane MMAP bookkeeping in `plane_info`.
- **Dependencies:** Linux V4L2 ioctls (`VIDIOC_QUERYBUF`, `VIDIOC_QBUF`), FFmpeg buffer/frame/packet APIs (`av_buffer_create`, `av_frame_unref`, `av_packet_unref`), `V4L2m2mContext` refstruct/atomics/semaphore signaling.
- **Integration role:** Used by `v4l2_context.c` enqueue/dequeue paths to transform driver buffers into codec-visible frames/packets while preserving zero-copy-ish ownership semantics.
- **Risks:** Complex refcounting across planes and reinit/drain paths; potential subtle bugs around `bytesused`/offset math and single-plane special-case pixel layouts; timestamp base mismatch if codec timebases are inconsistent.
- **Study notes:** Trace `v4l2_buf_to_bufref()` -> `v4l2_free_buffer()` for lifetime; verify single-plane NV12/YUV420 pointer arithmetic against driver stride/height behavior.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_buffers.h`
- **Purpose:** Public buffer wrapper/type declarations and buffer conversion API for V4L2 m2m codec modules.
- **Important symbols/config:** `enum V4L2Buffer_status`, `struct V4L2Buffer` (context pointer, `context_ref`, `context_refcount`, `buf`, `planes`, `plane_info`), `ff_v4l2_buffer_*` function prototypes.
- **Dependencies:** `linux/videodev2.h`, FFmpeg `AVFrame`/`AVPacket`, C atomics.
- **Integration role:** Shared contract between `v4l2_context*`, `v4l2_m2m*`, and codec wrapper files.
- **Risks:** API comments contain typos; readers must rely on implementation for exact behavior, especially refcount semantics and enqueue ownership.
- **Study notes:** Treat `context_ref` as critical for safe reinit/unmap synchronization.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_context.c`
- **Purpose:** Manages V4L2 queue contexts (capture/output): format negotiation, buffer allocation/release, enqueue/dequeue loop, stream state, drain/EOS/reinit event handling.
- **Important symbols/config:** `ff_v4l2_context_init/release/set_status/get_format/set_format`, `v4l2_dequeue_v4l2buf()`, `v4l2_handle_event()` (source change/EOS), `v4l2_get_*_format`, `v4l2_get_framesize_compressed()`.
- **Dependencies:** V4L2 ioctls (`REQBUFS`, `DQBUF`, `STREAMON/OFF`, `DQEVENT`, `TRY_FMT`, `S_FMT`), `poll()`, `ff_v4l2_buffer_*`, `ff_v4l2_m2m_codec_reinit()`, codec helpers like `ff_set_dimensions`.
- **Integration role:** Operational center for dataflow between codec wrapper loops (`v4l2_m2m_dec.c`/`enc.c`) and low-level buffer module.
- **Risks:** Single-threaded poll/dequeue scheduling can starve one side if misused; runtime reinit paths are fragile and dependent on driver event correctness; deadlock/drop warnings indicate tight buffer-count constraints.
- **Study notes:** Follow drain logic and `POLLPRI` reinit branch carefully; verify assumptions for multiplanar vs single-planar formatting on target drivers.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_context.h`
- **Purpose:** Defines V4L2 queue context state model and public queue operations.
- **Important symbols/config:** `struct V4L2Context` fields (`type`, `av_pix_fmt`, `av_codec_id`, `format`, `width/height`, `buffers`, `streamon`, `done`), enqueue/dequeue/init/format/status APIs.
- **Dependencies:** FFmpeg codec/pixfmt/frame/rational types, `v4l2_buffers.h`.
- **Integration role:** Shared state container embedded in `V4L2m2mContext` for capture and output sides.
- **Risks:** `done` is terminal-like for context flow; callers must treat EOF/EAGAIN correctly to avoid busy-loop or premature abort.
- **Study notes:** Keep directionality straight: output queue is input to hardware; capture queue is output from hardware.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_fmt.c`
- **Purpose:** Static mapping layer between FFmpeg pixel/codec identifiers and V4L2 fourcc formats.
- **Important symbols/config:** `fmt_map[]`, `ff_v4l2_format_avcodec_to_v4l2()`, `ff_v4l2_format_avfmt_to_v4l2()`, `ff_v4l2_format_v4l2_to_avfmt()`, conditional entries by kernel defines.
- **Dependencies:** V4L2 format constants, FFmpeg `AVPixelFormat`/`AVCodecID`.
- **Integration role:** Used in context format probing/setup and decoder/encoder startup validation.
- **Risks:** First-match linear lookup can hide duplicates/ambiguity; kernel-version-dependent macros change runtime capabilities.
- **Study notes:** For portability debugging, compare compiled `fmt_map` against running kernel driver-reported formats.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_fmt.h`
- **Purpose:** Header for V4L2<->FFmpeg format conversion helpers.
- **Important symbols/config:** Three conversion function prototypes.
- **Dependencies:** `pixfmt.h`, `codec_id.h`.
- **Integration role:** Minimal utility interface used broadly by V4L2 context/m2m wrappers.
- **Risks:** No explicit “not found” enum besides returning `0`/`AV_PIX_FMT_NONE`; callers must validate.
- **Study notes:** Ensure caller-side checks remain strict before issuing `S_FMT`/`TRY_FMT`.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_m2m.c`
- **Purpose:** Lifecycle/orchestration for V4L2 mem2mem context: device probing, context setup, codec init/end, capture reinit workflow.
- **Important symbols/config:** `ff_v4l2_m2m_create_context()`, `ff_v4l2_m2m_codec_init()`, `ff_v4l2_m2m_codec_end()`, `ff_v4l2_m2m_codec_reinit()`, capability checks (`v4l2_mplane_video`, `v4l2_splane_video`).
- **Dependencies:** `/dev/video*` scanning, V4L2 caps/query ioctls, `ff_v4l2_context_*`, refstruct, semaphore/atomic synchronization.
- **Integration role:** Shared substrate for both encoder and decoder wrappers (`v4l2_m2m_dec.c`, `v4l2_m2m_enc.c`).
- **Risks:** Picks first probe-success device (ordering-sensitive); reinit depends on all exported buffer refs being returned; failure paths must preserve fd/context consistency.
- **Study notes:** The refcount+`sem_wait` gate is the key safety mechanism preventing remap while user still holds frame buffers.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_m2m.h`
- **Purpose:** Declares mem2mem context/private structs, option macro, and top-level m2m API.
- **Important symbols/config:** `V4L2m2mContext` (capture/output contexts, `fd`, `reinit`, `draining`, `refcount`, `self_ref`), `V4L2m2mPriv`, `V4L_M2M_DEFAULT_OPTS`.
- **Dependencies:** semaphore, V4L2 headers, `v4l2_context.h`, FFmpeg avcodec.
- **Integration role:** Cross-module contract for V4L2 wrapper implementations and codec registration code.
- **Risks:** Declares `ff_v4l2_m2m_codec_full_reinit()` but not implemented in provided sources; possible dead declaration or external implementation dependency.
- **Study notes:** `container_of` macro is central to deriving parent context from capture/output subcontexts.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_m2m_dec.c`
- **Purpose:** FFmpeg decoder wrapper implementation for V4L2 mem2mem codecs (H264/HEVC/MPEG/VPx/etc.).
- **Important symbols/config:** `v4l2_receive_frame()`, `v4l2_try_start()`, `v4l2_prepare_decoder()`, `v4l2_decode_init/close`, `M2MDEC` macro-generated codec registrations, decoder AVOptions (`num_output_buffers`, `num_capture_buffers`).
- **Dependencies:** `ff_decode_get_packet`, `ff_v4l2_context_enqueue_packet/dequeue_frame`, `VIDIOC_SUBSCRIBE_EVENT`, V4L2 format conversion helpers.
- **Integration role:** Implements FFmpeg `receive_frame` callback and controls queue startup/drain behavior on top of `v4l2_context`.
- **Risks:** Start sequence depends on driver reporting capture format after first input; EAGAIN handling is delicate; crop/selection ioctls may be unsupported or partially effective.
- **Study notes:** Understand control flow around `s->buf_pkt` retention on EAGAIN to avoid packet loss.

### `sources/multimedia/ffmpeg/libavcodec/v4l2_m2m_enc.c`
- **Purpose:** FFmpeg encoder wrapper implementation for V4L2 mem2mem (MPEG4/H263/H264/HEVC/VP8).
- **Important symbols/config:** `v4l2_prepare_encoder()`, extended control helpers (`v4l2_set_ext_ctrl`, `v4l2_get_ext_ctrl`), profile mapping helpers, `v4l2_receive_packet()`, encoder AVOptions and defaults.
- **Dependencies:** MPEG V4L2 controls (`V4L2_CID_MPEG_VIDEO_*`), `ff_encode_get_frame`, queue APIs from `v4l2_context`, format map validation.
- **Integration role:** Sets device controls from `AVCodecContext`, drives frame enqueue + packet dequeue lifecycle, registers codec wrappers.
- **Risks:** Many controls are optional/driver-specific (silent fallback to warnings); explicit lack of b-frame DTS/PTS support triggers patchwelcome error; pixel-format mismatch hard-fails init.
- **Study notes:** Investigate per-driver control acceptance; profile/QP mapping and RC behavior may vary significantly by hardware.

### `sources/multimedia/ffmpeg/libavcodec/vaapi_av1.c`
- **Purpose:** AV1 VAAPI hardware decode backend: builds AV1 VA picture/slice parameter buffers and handles film grain dual-surface/reference behavior.
- **Important symbols/config:** `VAAPIAV1DecContext`, `ref_tab[]`, `tmp_frame`, `vaapi_av1_start_frame()`, `vaapi_av1_decode_slice()`, `vaapi_av1_end_frame()`, exported `ff_av1_vaapi_hwaccel`.
- **Dependencies:** AV1 decoder internals (`AV1DecContext`, raw headers), VAAPI decode utilities (`ff_vaapi_decode_*`), thread buffer allocation.
- **Integration role:** Codec-specific layer on top of generic VAAPI decode framework (`vaapi_decode.c`), translating AV1 syntax/state into VA driver structures.
- **Risks:** Very high field-mapping density; film grain path introduces extra surface/reference complexity; incorrect reference table updates can cause temporal corruption.
- **Study notes:** Validate `apply_grain` branch behavior and `refresh_frame_flags` handling when debugging AV1 artifacts.

### `sources/multimedia/ffmpeg/libavcodec/vaapi_decode.c`
- **Purpose:** Generic VAAPI decode infrastructure: parameter/slice buffer lifecycle, decode issue/cancel, profile/config negotiation, frame-context format selection.
- **Important symbols/config:** `ff_vaapi_decode_make_param_buffer`, `ff_vaapi_decode_make_slice_buffer`, `ff_vaapi_decode_issue/cancel`, `vaapi_decode_make_config()`, `ff_vaapi_decode_init/uninit`, profile/format maps.
- **Dependencies:** libva (`vaCreateBuffer`, `vaRenderPicture`, `vaCreateConfig`, `vaCreateContext`), FFmpeg hwframe/device APIs, codec profile tables.
- **Integration role:** Common runtime used by codec-specific VAAPI decoders (AV1/HEVC/etc.) to avoid duplicating VA setup and submit logic.
- **Risks:** Driver-quirk branches around buffer destruction are easy to regress; profile mismatch handling can fail init unless explicit mismatch flag is set; constraints enforcement can reject streams with unsupported dimensions/formats.
- **Study notes:** Track config/profile matching and `frames->initial_pool_size` heuristics when analyzing startup failures or starvation.

### `sources/multimedia/ffmpeg/libavcodec/vaapi_decode.h`
- **Purpose:** Public structs/APIs for VAAPI decode backend integration.
- **Important symbols/config:** `ff_vaapi_get_surface_id()`, `VAAPIDecodePicture`, `VAAPIDecodeContext`, decode buffer/init/uninit/frame-param function prototypes.
- **Dependencies:** libva headers and FFmpeg hwcontext/frame APIs.
- **Integration role:** Shared interface used by codec-specific hwaccel files (`vaapi_av1.c` etc.).
- **Risks:** Surface ID extraction assumes VAAPI frame layout in `data[3]`; misuse with wrong pixel format/device type is unsafe.
- **Study notes:** `VAAPIDecodePicture` owns transient VA buffers per frame submission; always reset via issue/cancel paths.

### `sources/multimedia/ffmpeg/libavcodec/vaapi_encode.c`
- **Purpose:** Generic VAAPI encode engine: config/profile/entrypoint selection, RC/GOP/slice/tile/ROI setup, VA buffer submission, async wait/output packet extraction, resource lifecycle.
- **Important symbols/config:** `ff_vaapi_encode_init/close/receive_packet`, `vaapi_encode_issue/output/wait`, RC mode selection (`vaapi_encode_init_rate_control`), slice/tile setup, packed header handling, output buffer pool via refstruct.
- **Dependencies:** libva encode APIs, FFmpeg HW base encode framework, AVOptions/state from codec-specific frontends.
- **Integration role:** Shared backend for multiple VAAPI encoders; codec-specific modules supply profile tables and parameter writers through `VAAPIEncodeType` hooks.
- **Risks:** Highly stateful and branch-heavy; compatibility depends on VA version and driver attributes; async path (`vaSyncBuffer`) and packed-header behavior are common failure surfaces; resource cleanup must match partial-submit states.
- **Study notes:** For debugging, follow one picture through `init -> issue -> wait -> output -> free`, and correlate with driver-reported supported attributes.

### `sources/multimedia/ffmpeg/libavcodec/vaapi_encode.h`
- **Purpose:** Type system and contracts for generic VAAPI encoding backend and codec-specific hook implementations.
- **Important symbols/config:** `VAAPIEncodeContext`, `VAAPIEncodePicture`, `VAAPIEncodeSlice`, `VAAPIEncodeType`, RC enums/mode descriptors, option macros (`VAAPI_ENCODE_COMMON_OPTIONS`, `VAAPI_ENCODE_RC_OPTIONS`).
- **Dependencies:** libva, FFmpeg hwcontext/hwconfig/hw-base-encode APIs.
- **Integration role:** Defines extension points that codec-specific VAAPI encoder files implement while reusing generic `vaapi_encode.c`.
- **Risks:** Many fields must be initialized in strict order before `ff_vaapi_encode_init()`; misconfigured hook sizes/types can cause runtime memory/layout bugs.
- **Study notes:** Treat `VAAPIEncodeType` as the ABI between generic engine and codec-specific logic; verify structure sizes and header type constants carefully.

