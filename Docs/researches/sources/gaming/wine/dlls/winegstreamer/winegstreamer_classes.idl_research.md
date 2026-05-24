# Research: sources/gaming/wine/dlls/winegstreamer/winegstreamer_classes.idl

Source group: `group-019744-fb7bf7cc4a39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winegstreamer/wg_transform.c`
- **Purpose**
  - Implements a Wine-internal GStreamer transform backend (`wg_transform`) that bridges MF/DMO-style sample push/pull semantics to a manually-driven GStreamer pipeline.
  - Adds a custom `winegstreamerstepper` element to hold parser outputs and release at most one buffer per manual step, improving controlled draining and pacing.
- **Important symbols/config**
  - `struct wg_transform`: central state (caps, queues, allocator, segment, drain state, timestamp offset, input/output video info).
  - `align_video_info_planes()`: critical video-plane alignment/stride/padding logic, including MF aperture handling, bottom-up buffers, and NV12 special-case workaround.
  - `WgVideoBufferPool` + `wg_video_buffer_pool_create()`: custom pool that forces video meta + alignment and allocator wiring.
  - Pipeline construction: `transform_create_decoder_elements()`, `transform_create_converter_elements()`, `transform_create_encoder_element()`.
  - Data path APIs: `wg_transform_push_data()`, `wg_transform_read_data()`, `wg_transform_drain()`, `wg_transform_flush()`, `wg_transform_set_output_type()`.
  - Caps/negotiation handling: `caps_strip_fields()`, sink/src query handlers, caps-change signaling via `GST_SAMPLE_FLAG_WG_CAPS_CHANGED`.
- **Dependencies**
  - GStreamer core/video/audio (`gst`, `gst_video`, `gst_audio`), Wine MF/NT types, and Wine-local helpers from `unix_private.h` (element creation/link helpers, allocator wrappers, type conversion helpers).
- **Integration role**
  - Core reusable transform engine used by codec wrappers (e.g., WMA decoder) for both compressed and raw flows.
  - Mediates format renegotiation, queueing, drain/flush behavior, timestamp preservation, and zero-copy attempts with allocator cooperation.
- **Risks**
  - Complex caps renegotiation and field stripping can hide incompatibilities or cause stream-change churn.
  - Manual timestamp offset/rewrite (`ts_offset`, preserve meta) can drift if upstream behavior is unusual.
  - Zero-copy path depends on downstream writability/reuse assumptions; fallback copy paths are subtle.
  - Multiple format-specific workarounds (NV12 stride, `avdec_h264` capsfilter hack) imply fragile behavior across plugin/version variance.
- **Study notes**
  - Trace `wg_transform_push_data()` -> `get_transform_output()` -> `wg_transform_read_data()` for end-to-end buffer lifecycle.
  - Compare drain/flush semantics with native MF transform expectations.
  - Validate how allocator tainting (`gst_buffer_replace_all_memory`) affects decoder pools in real workloads.

## `sources/gaming/wine/dlls/winegstreamer/winegstreamer.rgs`
- **Purpose**
  - COM/registry script registering media type mapping under `HKCR\Media Type`.
- **Important symbols/config**
  - Registers subtype `{ffffffff-128f-4dd1-ad22-becfa66ce7aa}` under major media type `{e436eb83-524f-11ce-9f53-0020af0ba770}`.
  - Sets `"Source Filter"` to `{e436ebb5-524f-11ce-9f53-0020af0ba770}`.
- **Dependencies**
  - Used by Wine registration infrastructure for filter discovery/routing.
- **Integration role**
  - Enables DirectShow-style media type resolution to Wine’s source filter path.
- **Risks**
  - Registry GUID mismatches or missing registration break graph building/discovery.
- **Study notes**
  - Cross-check these GUIDs against corresponding filter class definitions and registration outputs.

## `sources/gaming/wine/dlls/winegstreamer/winegstreamer.spec`
- **Purpose**
  - Export table for the `winegstreamer` DLL.
- **Important symbols/config**
  - Private COM entrypoints: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
  - Public/internal creation APIs: `winegstreamer_create_wm_sync_reader`, `winegstreamer_create_video_decoder`, `winegstreamer_create_color_converter`.
- **Dependencies**
  - Wine loader/spec tooling and callers expecting these exported names/signatures.
- **Integration role**
  - Defines binary interface surface for instantiation and COM registration.
- **Risks**
  - Signature drift or missing exports breaks runtime loading and class factory creation.
- **Study notes**
  - Map each export to implementation file(s) to verify full class/feature coverage.

## `sources/gaming/wine/dlls/winegstreamer/winegstreamer_classes.idl`
- **Purpose**
  - Declares COM coclass CLSIDs for winegstreamer components.
- **Important symbols/config**
  - CLSIDs for splitters/decoders/handlers/processor/resampler/converter/sink factories (e.g., `wg_wma_decoder`, `wg_h264_decoder`, `decodebin_parser`, `GStreamerByteStreamHandler`).
  - `threading(both)` for all listed coclasses.
- **Dependencies**
  - MIDL/register generation (`#pragma makedep register`), COM class factory wiring, registration scripts.
- **Integration role**
  - Source of truth for CLSID identity used by registration and client activation.
- **Risks**
  - CLSID mismatch with implementation/registration yields activation failures.
  - Broad `threading(both)` requires implementations to actually be thread-safe.
- **Study notes**
  - Build a CLSID-to-constructor mapping table across this IDL, `.spec`, and class factory code.

## `sources/gaming/wine/dlls/winegstreamer/wm_reader.c`
- **Purpose**
  - Implements `IWMSyncReader2` and related Windows Media interfaces on top of Wine’s `wg_parser` + GStreamer parsing/decoding pipeline.
- **Important symbols/config**
  - `struct wm_reader`: COM aggregation root + parser state + stream list + read thread/semaphore coordination.
  - `struct wm_stream`: per-stream format/selection/EOS, allocator hooks, partial-buffer tracking.
  - Core flow: `init_stream()`, `reinit_stream()`, `read_thread()`, `reader_GetNextSample()`, `wm_reader_read_stream_sample()`.
  - Format policy/workarounds:
    - Audio defaults forced to `S16LE` for compatibility quirks.
    - Video defaults forced toward BGR/bottom-up behavior expected by some apps.
    - `video_formats[]` enumerates output preference order.
  - COM interface coverage is broad, but many methods are stubs (`E_NOTIMPL`) across profile/header/language/packet/timecode/playlist areas.
- **Dependencies**
  - `gst_private.h` and `wg_parser_*` API, Windows Media SDK interfaces (`wmsdk.h`), threading/file/IStream Win32 APIs.
- **Integration role**
  - Compatibility layer allowing Windows Media synchronous-reader clients to consume media via Wine’s GStreamer backend.
  - Bridges stream selection, seeking, output-type selection, allocator customization, and sample delivery semantics.
- **Risks**
  - Heavy reliance on thread/semaphore choreography (`read_sem`, `shutdown_cs`) can deadlock/race if call ordering changes.
  - Numerous stubs may break apps using less-common SDK surface.
  - Format reset/reseek on type changes may drop/duplicate samples (explicitly noted in comments).
  - Error paths in reinit/open/close must preserve handle/parser consistency to avoid leaks or stale state.
- **Study notes**
  - Audit lock/semaphore protocol around `GetNextSample`, `SetRange`, `SetStreamsSelected`, and `reinit_stream`.
  - Catalog implemented vs stubbed WM SDK methods for app-compat risk assessment.
  - Follow how `wg_parser_stream_*` ownership rules interact with `current_buffer` reuse/release.

## `sources/gaming/wine/dlls/winegstreamer/wma_decoder.c`
- **Purpose**
  - Implements WMA decoder as both `IMFTransform` and legacy `IMediaObject` (DMO), backed by `wg_transform`.
- **Important symbols/config**
  - `struct wma_decoder`: dual-interface COM object with input/output `DMO_MEDIA_TYPE`, buffer sizing, `wg_transform`, and `wg_sample_queue`.
  - Supported types:
    - Inputs: MSAUDIO1, WMA v8/v9, WMA Lossless (`wma_decoder_input_types`).
    - Outputs: float PCM / PCM (`wma_decoder_output_types`).
  - Transform lifecycle:
    - MF path: `transform_SetInputType()` / `transform_SetOutputType()` validate attributes and create backend via `try_create_wg_transform()`.
    - DMO path: `media_object_SetInputType()` / `media_object_SetOutputType()` similarly negotiate and create backend.
  - Processing:
    - Input via `wg_transform_push_mf()` / `wg_transform_push_dmo()`.
    - Output via `wg_transform_read_mf()` / `wg_transform_read_dmo()`.
    - Queue cleanup through `wg_sample_queue_flush()`.
- **Dependencies**
  - MF (`mfapi`, `mftransform`, `mfobjects`), DMO (`dmort`, `wmcodecdsp`), and winegstreamer glue (`gst_private.h`, `wg_transform_*`, sample queue helpers).
- **Integration role**
  - Codec-specific COM facade exposing Windows WMA decoder behavior while delegating decode mechanics to shared GStreamer transform backend.
- **Risks**
  - Large portion of IMFTransform/DMO methods are stubs; clients expecting full contract may fail.
  - Type validation is strict in some places but permissive/placeholder in others (`ProcessMessage` mostly ignored).
  - Buffer size heuristics (`output_buf_size`, DMO output size) may be insufficient for edge streams.
  - Different behavior between MF and DMO code paths may create subtle app differences.
- **Study notes**
  - Compare MF vs DMO negotiation paths for divergence (especially format fields and error codes).
  - Validate WMA Lossless multi-packet output assumptions (`DMO_OUTPUT_DATA_BUFFERF_INCOMPLETE` behavior).
  - Review `check_audio_transform_support()` gating to understand dependency on host GStreamer plugin set.

