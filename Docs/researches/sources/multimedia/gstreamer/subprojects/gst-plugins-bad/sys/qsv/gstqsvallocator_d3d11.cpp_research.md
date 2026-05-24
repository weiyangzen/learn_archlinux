# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvallocator_d3d11.cpp

Source group: `group-024589-c3c56b845013`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvallocator.cpp`
- **Purpose:** Core QSV allocator bridge between oneVPL `mfxFrameAllocator` callbacks and GStreamer buffers/frames, with reusable `GstQsvFrame` miniobjects.
- **Important symbols/config:** `GstQsvFrame`, `GstQsvAllocatorPrivate`, `gst_qsv_allocator_alloc/lock/unlock/get_hdl/free`, `gst_qsv_allocator_acquire_frame`, `gst_qsv_allocator_download_frame`, `extra_alloc_size`, `dummy_alloc`, `GST_MAP_QSV`.
- **Dependencies:** GStreamer core/video/buffer-pool APIs, oneVPL `mfxFrame*`, platform allocators via virtual methods.
- **Integration role:** Shared infrastructure used by encoder/decoder and platform allocators (D3D11/VA) for memory wrapping, upload/download, and surface handle export.
- **Risks:** Format-specific pointer setup in `lock()` is fragile; `Y412/BGRA64` branch appears suspicious (`ptr->Y` arithmetic after setting `ptr->U`). `GetHDL` maps/unmaps immediately (comment notes lifetime mismatch). Dummy/cached response path must stay in sync with decoder expectations.
- **Study notes:** Key lifecycle pattern is “dummy `GstQsvFrame` preallocation + late buffer attachment + queue reuse”; understand `dispose` hook (`gst_qsv_frame_dispose`) for recycling behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvallocator.h`
- **Purpose:** Public/semipublic API and type definitions for QSV allocator/frame abstraction.
- **Important symbols/config:** `GstQsvMemoryType` bitflags, `GST_QSV_MEM_TYPE_IS_SYSTEM/VIDEO`, class virtuals `alloc/upload/download`, helper APIs (`acquire_frame`, `download_frame`, allocator handle/cache/options).
- **Dependencies:** GObject/GStreamer type system, oneVPL `mfx.h`, `gstqsvutils.h`.
- **Integration role:** Contract layer used by encoder/decoder base classes and backend-specific allocators.
- **Risks:** Bitflag combinations are flexible; invalid combinations rely on runtime checks.
- **Study notes:** C++ operators for `GstQsvMemoryType` ease flag composition in `.cpp` files.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvallocator_d3d11.cpp`
- **Purpose:** Windows D3D11 specialization of allocator class for QSV video-memory allocations and fast upload/download.
- **Important symbols/config:** `GstQsvD3D11Allocator`, overrides `alloc/upload/download`, `gst_qsv_frame_copy_d3d11`, optional D3D12 import (`d3d12_import_allowed`), fence-based sync for shared resources.
- **Dependencies:** GStreamer D3D11 APIs, optional D3D12 APIs, WRL COM helpers, oneVPL.
- **Integration role:** Enables zero-copy or GPU-copy paths when input/output buffers are D3D11-compatible; falls back to CPU copy when needed.
- **Risks:** Cross-device handling depends on LUID/shared-resource path; sync failures break copy path. Complex map/copy/handle logic is platform-sensitive.
- **Study notes:** Decision tree in `upload()` is central: same-device wrap, same-adapter shared copy, else sysmem copy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvallocator_d3d11.h`
- **Purpose:** D3D11 allocator type declaration and constructor/options API.
- **Important symbols/config:** `GST_TYPE_QSV_D3D11_ALLOCATOR`, `gst_qsv_d3d11_allocator_new`, `gst_qsv_d3d11_allocator_set_d3d12_import_allowed`.
- **Dependencies:** GStreamer D3D11 headers + base allocator header.
- **Integration role:** Factory/access point used by encoder/decoder on Windows.
- **Risks:** None in header itself; behavior controlled by `.cpp`.
- **Study notes:** D3D12 interop flag is runtime-configurable, not compile-time only.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvallocator_va.cpp`
- **Purpose:** VA backend allocator subclass for Linux path.
- **Important symbols/config:** `GstQsvVaAllocator`, upload override implemented, `alloc` and `download` currently return unsupported/not implemented.
- **Dependencies:** GStreamer VA APIs, base allocator framework.
- **Integration role:** Partial VA bridge; currently mainly upload-side wrapping/copy helper.
- **Risks:** Missing `alloc`/`download` means limited Linux video-memory functionality and potential fallback-heavy behavior.
- **Study notes:** Upload path can passthrough VA surface if same display; otherwise CPU plane copy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvallocator_va.h`
- **Purpose:** VA allocator type declaration and constructor API.
- **Important symbols/config:** `GST_TYPE_QSV_VA_ALLOCATOR`, `gst_qsv_va_allocator_new`.
- **Dependencies:** GStreamer VA + base allocator header.
- **Integration role:** Linux allocator instantiation entry point.
- **Risks:** Reflects backend incompleteness from `.cpp`.
- **Study notes:** Minimal API surface; backend behavior is intentionally hidden behind base class virtuals.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvav1enc.cpp`
- **Purpose:** AV1 encoder element implementation on top of `GstQsvEncoder`.
- **Important symbols/config:** Properties (`qp-i`, `qp-p`, `gop-size`, `ref-frames`, `bitrate`, `max-bitrate`, `rate-control`), ext buffers (`mfxExtAV1ResolutionParam`, `mfxExtAV1BitstreamParam`), dynamic per-device type registration.
- **Dependencies:** Base encoder class, oneVPL AV1 encode APIs, platform memory caps (D3D11/D3D12/VA).
- **Integration role:** Codec-specific subclass wiring caps, format setup, output state/tags, and runtime reconfigure policy.
- **Risks:** Rate-control support is assumed beyond probed subset (TODO). Reconfigure path for AV1 bitrate relies on reset behavior without explicit reset-option query support.
- **Study notes:** Registration probes supported formats/resolution via `MFXVideoENCODE_Query`; emitted sink caps are device-dependent and include memory-feature variants.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvav1enc.h`
- **Purpose:** AV1 encoder registration function declaration.
- **Important symbols/config:** `gst_qsv_av1_enc_register(..., d3d12_interop)`.
- **Dependencies:** GStreamer core/video, base encoder header.
- **Integration role:** Plugin init hook for creating one or more AV1 encoder element types per detected implementation.
- **Risks:** None in header.
- **Study notes:** `d3d12_interop` plumbs capability from plugin/device discovery into element class data.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvdecoder.cpp`
- **Purpose:** Base QSV video decoder framework (`GstVideoDecoder` subclass) handling session/device setup, decode loop, surface/task management, negotiation, and output.
- **Important symbols/config:** `GstQsvDecoderPrivate`, surface/task pools, `gst_qsv_decoder_decode_frame`, `gst_qsv_decoder_finish_frame`, platform open paths, `use_video_memory`, `have_video_meta`, `GST_QSV_DECODER_FLOW_NEW_SEQUENCE`.
- **Dependencies:** oneVPL decode APIs (`MFXVideoDECODE`), base allocator, D3D11 or VA context helpers.
- **Integration role:** Shared execution engine used by codec-specific decoders (e.g., H.264) via `set_format`/`process_input` hooks.
- **Risks:** Multiple “magic number” retry loops; timing-sensitive behavior under device busy. Linux video-memory output path is marked TODO, limiting parity with Windows. Complex frame matching by PTS may mis-associate in edge cases.
- **Study notes:** Critical design: QSV surface pool owns `mfxMemId`/`GstQsvFrame`; internal buffer pool attaches concrete `GstBuffer` only when a free surface is selected.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvdecoder.h`
- **Purpose:** Base decoder public class/ABI definition and subclass hook contract.
- **Important symbols/config:** `GstQsvDecoderClass` fields (`codec_id`, `impl_index`, device identifiers), hooks `set_format` and `process_input`.
- **Dependencies:** GStreamer video decoder APIs, oneVPL types, qsv utils.
- **Integration role:** Common superclass interface for per-codec decoders and dynamic per-device registration data.
- **Risks:** Hook misuse can break base assumptions (e.g., packetization, header parsing behavior).
- **Study notes:** `GstQsvDecoderClassData` is registration-time carrier for caps/device metadata.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvencoder.cpp`
- **Purpose:** Base QSV video encoder framework (`GstVideoEncoder` subclass) with async task pipeline, session lifecycle, allocator/pool integration, and platform context handling.
- **Important symbols/config:** `GstQsvEncoderPrivate`, surface/task pools + free/pending queues, `gst_qsv_encoder_init_encode_session`, `gst_qsv_encoder_encode_frame`, `gst_qsv_encoder_finish_frame`, reconfigure/reset path, properties `target-usage` and `low-latency`.
- **Dependencies:** oneVPL encode APIs (`MFXVideoENCODE`), base allocator + D3D11/VA backends, optional D3D12 interop.
- **Integration role:** Shared encode engine for codec-specific encoders (AV1/H264/H265/etc.) through virtual hooks (`set_format`, `set_output_state`, payload/output customization, reconfigure checks).
- **Risks:** Surface-pool growth fallback can hide upstream bottlenecks; busy-wait retries and queue timing can affect latency. Reset path depends on driver support and may fall back to full reinit.
- **Study notes:** Core performance pattern is deferred sync: enqueue async jobs, only sync when pending queue reaches task capacity or during drain.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvencoder.h`
- **Purpose:** Base encoder type definitions, enums, and subclass vtable contract.
- **Important symbols/config:** `GstQsvEncoderReconfigure`, `GstQsvEncoderClass` hooks (`set_format`, `set_output_state`, `attach_payload`, `create_output_buffer`, `check_reconfigure`), `d3d12_interop` class flag.
- **Dependencies:** GStreamer video encoder APIs, oneVPL types.
- **Integration role:** ABI boundary for all QSV encoder subclasses.
- **Risks:** Contract relies on subclass correctness for `mfxVideoParam`/extra-buffer setup.
- **Study notes:** `GST_TYPE_QSV_CODING_OPTION` enum is shared property type for codec options.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh264dec.cpp`
- **Purpose:** H.264 decoder subclass implementing codec-specific parsing/preprocessing and registration on top of base decoder.
- **Important symbols/config:** `GstQsvH264Dec`, parser state (`GstH264NalParser`), packetized AVC/AVC3 handling, SPS/PPS caches, `gst_qsv_h264_dec_process_input` converting AVCC NAL units to Annex-B.
- **Dependencies:** GStreamer H264 codecparser, base QSV decoder, oneVPL query for capability probing.
- **Integration role:** Supplies base decoder with normalized input stream and per-device caps/element registration.
- **Risks:** Codec-data management and NAL rewriting must stay consistent across sequence changes; malformed codec_data can cause fallback/parse failures.
- **Study notes:** When `need_codec_data` is true, cached SPS/PPS are prepended if absent in current AU, ensuring decoder initialization robustness.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh264dec.h`
- **Purpose:** H.264 decoder registration API declaration.
- **Important symbols/config:** `gst_qsv_h264_dec_register`.
- **Dependencies:** GStreamer core/video, base decoder header.
- **Integration role:** Plugin startup entry for dynamic type creation per implementation/device.
- **Risks:** None in header.
- **Study notes:** Mirrors the project’s pattern of per-codec registration helpers feeding shared base classes.

