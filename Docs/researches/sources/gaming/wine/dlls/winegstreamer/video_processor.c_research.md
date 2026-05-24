# Research: sources/gaming/wine/dlls/winegstreamer/video_processor.c

Source group: `group-019743-04b76cf8ba7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winegstreamer/video_encoder.c`

- **Purpose**: Implements a Media Foundation `IMFTransform` video encoder wrapper (currently H.264-focused) backed by `wg_transform_*` (Wine GStreamer bridge), plus a stubbed `ICodecAPI`.
- **Important symbols/config**
  - `struct video_encoder`: holds MF input/output media types, stream info, attributes, `wg_transform`, and `wg_sample_queue`.
  - `video_encoder_create_input_type()`: derives valid input type from selected output type (frame size/rate/interlace/PAR/range).
  - `transform_SetInputType()` / `transform_SetOutputType()`: validate subtype + required attributes, then (re)bind transform state.
  - `wg_transform_attrs.input_queue_length = 15`.
  - Output buffer size is hardcoded (`output_info.cbSize = 0x3bc400`) with FIXME.
  - `h264_encoder_create()`: checks backend support via `check_video_transform_support()` before constructing transform.
- **Dependencies**
  - MF COM interfaces (`IMFTransform`, `IMFMediaType`, `IMFAttributes`), `ICodecAPI`.
  - Wine GStreamer bridge APIs: `wg_transform_create_mf`, `wg_transform_push_mf`, `wg_transform_read_mf`, queue helpers.
- **Integration role**: MF-facing encoder MFT shim translating MF samples/types into Wine GStreamer transform calls.
- **Risks / gaps**
  - Many IMFTransform methods are `E_NOTIMPL` (`GetInputStatus`, `GetOutputStatus`, events, stream attrs, etc.).
  - Entire `ICodecAPI` surface is stubbed.
  - Hardcoded output `cbSize` can fail for resolutions/bitstreams unlike tested assumptions.
  - `MFT_MESSAGE_*` handling is narrow (drain/flush only).
- **Study notes**
  - Compare with `wg_media_type.c` + `wg_format.c` for subtype/caps correctness.
  - Track TODOs around sequence headers and output sizing for compatibility issues.

---

## `sources/gaming/wine/dlls/winegstreamer/video_processor.c`

- **Purpose**: Implements a video conversion/processing MF transform (`IMFTransform`) using GStreamer via `wg_transform`.
- **Important symbols/config**
  - `input_types[]` / `output_types[]`: supported MF subtypes; output enumeration includes “same as input” at index 0 behavior.
  - `normalize_media_types()`: adds stride/bottom-up normalization and aligns apertures.
  - `try_create_wg_transform()`: recreates transform when input/output/device mode changes.
  - D3D path: `MFT_MESSAGE_SET_D3D_MANAGER` toggles `MFT_OUTPUT_STREAM_PROVIDES_SAMPLES`; allocator via `IMFVideoSampleAllocatorEx`.
  - Attributes set in create: `MF_SA_D3D11_AWARE`, `MF_SA_D3D_AWARE`.
- **Dependencies**
  - MF transform/allocator APIs and Wine GStreamer bridge (`wg_transform_*`, `wg_sample_queue`).
- **Integration role**: Serves as XVP-like conversion MFT between MF clients and Wine’s GStreamer pipeline, including optional sample provisioning for D3D scenarios.
- **Risks / gaps**
  - Multiple methods still `E_NOTIMPL` (input/output stream attrs, stream add/remove, process event, etc.).
  - `GetOutputStatus()` reports sample-ready if output type set; not tied to actual queue readiness.
  - Correctness depends on subtle bottom-up vs D3D manager state and media-type normalization.
- **Study notes**
  - Validate behavior against MF XVP expectations (playback mode flag, provided samples path).
  - Check allocator lifecycle around type changes and D3D manager replacement.

---

## `sources/gaming/wine/dlls/winegstreamer/wg_allocator.c`

- **Purpose**: Custom GStreamer allocator (`WgAllocator`) bridging `wg_sample` memory with GStreamer `GstMemory`, with fallback Unix memory.
- **Important symbols/config**
  - `WgMemory`: tracks optional attached `wg_sample`, optional allocated Unix memory, map info, bytes written.
  - `release_memory_sample()`: waits for sample refcount to drop (`pthread_cond_wait`) before detaching; optionally copies modified data back.
  - `wg_allocator_map/unmap()`: map either sample data or Unix memory; maintains `sample->refcount` synchronization.
  - `wg_allocator_provide_sample()` and `wg_allocator_release_sample()` manage association between incoming sample and allocated memory blocks.
- **Dependencies**
  - GStreamer allocator/memory APIs, Wine list utilities, `wg_sample` ABI/refcount semantics, pthread primitives.
- **Integration role**: Enables zero/low-copy exchange between Wine sample abstraction and GStreamer element memory flow.
- **Risks / gaps**
  - Concurrency complexity: refcount/condvar coordination must match all map/unmap paths to avoid stalls/leaks.
  - Data-copy-back on release (`memory->written`) can be expensive and correctness-sensitive.
  - Uses manual list tracking; misuse can leave orphaned sample references.
- **Study notes**
  - Inspect callers of `provide_sample/release_sample` to confirm pairing guarantees.
  - Stress-test map/unmap with concurrent flush/release scenarios.

---

## `sources/gaming/wine/dlls/winegstreamer/wg_format.c`

- **Purpose**: Converts between `GstCaps` and internal `wg_format` structs; includes codec-specific mapping logic (audio/video compressed + raw).
- **Important symbols/config**
  - `wg_format_from_caps()` dispatches by caps name (`audio/x-raw`, `video/x-raw`, `audio/mpeg`, `video/x-h264`, etc.).
  - `wg_format_to_caps()` inverse dispatcher by `WG_MAJOR_TYPE_*`.
  - H.264 helpers map profile/level strings to `eAVEncH264*` enums and back.
  - `wg_channel_mask_from_gst()` enforces WinMM speaker-order constraints.
  - `wg_format_compare()` intentionally ignores FPS for several video types.
- **Dependencies**
  - GStreamer audio/video/tag structures; Windows codec enums (`codecapi.h`, `dshow.h`).
- **Integration role**: Shared normalization layer used by parser/transform/muxer flows for capability negotiation and format identity checks.
- **Risks / gaps**
  - `wg_format_compare()` is not implemented for multiple compressed types (returns false with FIXME), which can impact caps-accept logic.
  - Partial profile/level handling and limited subtype coverage may reject valid streams.
  - Strict assumptions (e.g., H.264 requires `byte-stream`) can reduce compatibility.
- **Study notes**
  - High-value target: extend compare support for compressed formats.
  - Audit round-trip fidelity (`from_caps` -> `to_caps`) for codec_data fields.

---

## `sources/gaming/wine/dlls/winegstreamer/wg_media_type.c`

- **Purpose**: Converts between MF-style binary media type payloads (`WAVEFORMATEX`, `MFVIDEOFORMAT`, etc.) and `GstCaps`.
- **Important symbols/config**
  - `caps_from_media_type()` / `caps_to_media_type()` are the main bidirectional entry points.
  - Audio paths handle extensible/non-extensible wave formats and encoded formats (MPEG/AAC/WMA).
  - Video paths map raw formats + encoded subtypes (Cinepak/H264/WMV/Indeo/MPEG1 payload).
  - `init_mf_video_format_from_gst_caps()` aligns dimensions by `video_plane_align` and sets apertures.
- **Dependencies**
  - MF headers/types (`mfapi`, `wmcodecdsp`), D3D format IDs, GStreamer caps/buffer APIs.
- **Integration role**: Binary interop boundary between Windows media type contracts and GStreamer caps negotiation.
- **Risks / gaps**
  - Many unsupported subtype paths only log `GST_FIXME`; conversion can fail with `STATUS_UNSUCCESSFUL`.
  - Buffer sizing strictness (`STATUS_BUFFER_TOO_SMALL`) requires callers to handle retry correctly.
  - Alignment/aperture rewriting can subtly change effective frame dimensions.
- **Study notes**
  - Cross-check with `wg_format.c` to avoid divergent codec mapping behavior.
  - Verify encoded video/audio subtype handling coverage against real app traces.

---

## `sources/gaming/wine/dlls/winegstreamer/wg_muxer.c`

- **Purpose**: Backend muxer service that autoplugs parser(s) and muxer element(s), accepting per-stream samples and producing muxed output buffers.
- **Important symbols/config**
  - `struct wg_muxer` with container bin, selected muxer, sink pad, output queue, EOS/offset state, stream list.
  - `wg_muxer_add_stream()`: creates source pad per stream, optional parser insertion.
  - `muxer_find_muxer()`: scans muxer factories and validates sink caps compatibility across all streams.
  - `wg_muxer_push_sample()`: copies `wg_sample` bytes to `GstBuffer`, sets PTS/duration/flags, pushes on stream pad.
  - `wg_muxer_read_data()`: drains output queue in chunked reads; preserves first-read offset.
- **Dependencies**
  - GStreamer bin/element/pad/event APIs, Wine list utilities, internal `wg_format_to_caps`.
- **Integration role**: Containerization stage in Wine media pipeline for muxing multiple encoded streams to target output format.
- **Risks / gaps**
  - Returns `STATUS_NO_MEMORY` when output queue is empty in `read_data` (semantic mismatch: empty != OOM).
  - Uses blocking EOS wait with condvar; fragile if EOS event flow breaks.
  - Heavy copy path (`sample` -> new `GstBuffer`) may hurt throughput for large streams.
- **Study notes**
  - Review error/status conventions expected by caller side for queue-empty behavior.
  - Test multi-stream timestamp ordering and offset handling under fragmented outputs.

---

## `sources/gaming/wine/dlls/winegstreamer/wg_parser.c`

- **Purpose**: Core parser/demux/decode backend exposing Wine unixlib entrypoints for stream discovery, pull/push I/O, buffer delivery, seek/QoS, tags, and duration.
- **Important symbols/config**
  - `struct wg_parser`: owns decodebin container, source pad callbacks, stream array, sync primitives, read request bridge, and small input cache (4×512 KiB chunks).
  - Stream model (`struct wg_parser_stream`): per-stream sink pad, optional per-stream decodebin/post-processing chain, queueing state, tags/duration.
  - Uses decodebin callbacks (`pad-added`, `autoplug-select/query/continue`, `no-more-pads`) to build runtime graph.
  - Input path supports both pull (`getrange`) and push thread mode; read requests are handed to frontend via `wg_parser_get_next_read_offset`/`wg_parser_push_data`.
  - Buffer arbitration can return earliest-PTS sample across streams when no stream specified.
  - Exposes unixlib tables plus WOW64 thunk wrappers for pointer-width translation.
- **Dependencies**
  - GStreamer core/audio/video/tag/decodebin APIs; Wine unixlib ABI; `wg_format` conversion helpers.
- **Integration role**: Main demux/decode bridge between Windows-side readers (DirectShow/MF style consumers) and GStreamer graph execution.
- **Risks / gaps**
  - High threading complexity (multiple condvars + callbacks + push thread) increases deadlock/race risk.
  - Duration acquisition is heuristic and timing-sensitive; comments acknowledge unstable upstream behavior.
  - Caps acceptance relies on `wg_format_compare()` limitations for compressed formats.
  - Cache logic is optimized for 64-bit/non-large requests; behavior differs on 32-bit path.
- **Study notes**
  - Focus review on lifecycle transitions (`connect/disconnect/flush/seek`) and buffer ownership rules.
  - Correlate autoplug filtering decisions with real-world codec/plugin compatibility issues.

---

## `sources/gaming/wine/dlls/winegstreamer/wg_sample.c`

- **Purpose**: Unified sample abstraction (`wg_sample`) across MF (`IMFSample`), Quartz (`IMediaSample`), and DMO (`IMediaBuffer`) plus queue management and transform I/O adapters.
- **Important symbols/config**
  - `wg_sample_create_mf/quartz/dmo()` + type-specific destroy ops.
  - MF path prefers `IMF2DBuffer2_Lock2DSize` for performant 2D buffers; carries stride.
  - `wg_sample_queue` uses `CRITICAL_SECTION` + list + refcount-aware flush semantics.
  - Adapter helpers:
    - `wg_transform_push_mf/read_mf`
    - `wg_transform_push_quartz/read_quartz`
    - `wg_transform_push_dmo/read_dmo`
  - Metadata mapping includes PTS/duration/sync/discontinuity flags between APIs.
- **Dependencies**
  - MF/Quartz/DMO COM APIs, internal `wg_transform_*` calls, Wine list/debug utilities.
- **Integration role**: Data-plane glue translating buffer/time/flag semantics between Windows media APIs and Wine GStreamer transform backend.
- **Risks / gaps**
  - Lifetime correctness depends on `refcount` discipline; code warns on release while in use.
  - 2D stride/sample-size handling is subtle (`mf_sample_size` expected in some paths).
  - Queue flush timing and concurrent append/flush interactions are non-trivial.
- **Study notes**
  - Validate all callers supply/consume `wg_sample.refcount` contract correctly.
  - Investigate edge cases where transform returns stream changes or incomplete outputs with retained timestamps.

