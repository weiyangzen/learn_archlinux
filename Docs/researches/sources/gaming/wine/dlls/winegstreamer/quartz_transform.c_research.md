# Research: sources/gaming/wine/dlls/winegstreamer/quartz_transform.c

Source group: `group-019742-04c7baf0c2c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/winegstreamer/quartz_parser.c`

- **Purpose**
  - Implements DirectShow parser/splitter filters on top of `wg_parser` (GStreamer-backed): decodebin parser, WAVE parser, AVI splitter, MPEG-1 splitter.
  - Handles stream discovery, pin creation, media-type negotiation, seeking/flush, and sample delivery.

- **Important symbols / configuration**
  - Core structs: `struct parser`, `struct parser_source`.
  - Format bridges: `amt_from_wg_format*()`, `amt_to_wg_format*()`, `wg_format_get_max_size()`.
  - Threading: `read_thread()` pulls bytes via `IAsyncReader`; `stream_thread()` pushes parsed buffers downstream.
  - Synchronization: `streaming_cs`, per-pin `flushing_cs`, `flushing_cv`, `eos_cv`.
  - Filter variants wired via function pointers: `init_gst`, `source_query_accept`, `source_get_media_type`.

- **Dependencies**
  - Wine strmbase (`strmbase_filter/sink/source`, seeking helpers), DirectShow COM interfaces (`IPin`, `IMemInputPin`, `IMediaSample`, `IAMStreamSelect`), and `wg_parser_*` API.
  - Media format headers (`dvdmedia.h`, `mmreg.h`, `ksmedia.h`, etc.) for GUID/wave/video structs.

- **Integration role**
  - Acts as the DirectShow-side demux/parser bridge between file readers and downstream decoders/renderers.
  - Converts caps/formats between Wine/GStreamer internal `wg_format` and DirectShow `AM_MEDIA_TYPE`.
  - Implements splitter-specific pin exposure and media-type policy (e.g., AVI RGB variants, decodebin fallback candidates).

- **Risks**
  - Several formats are explicitly unimplemented (`WG_MAJOR_TYPE_AUDIO_MPEG4`, `VIDEO_H264`) or partially guessed (compressed max sample sizes, MPEG/WMA codec extras).
  - Dynamic format-change path is fragile and may force re-seek/redecode.
  - Complex lock ordering/flush semantics; high regression risk for deadlocks/races around seek/flush/EOS.
  - Multiple `FIXME`/stubs (`IAMStreamSelect::Enable`, AU/AIFF support, unknown subtype paths).

- **Study notes**
  - Trace end-to-end flow: `parser_sink_connect()` -> `init_gst()` -> threads -> `send_buffer()`.
  - Cross-check lock ordering comments with `GST_Seeking_SetPositions()` and thread loops.
  - Compare per-filter media-type acceptance logic for compatibility behavior differences.

---

## FILE: `sources/gaming/wine/dlls/winegstreamer/quartz_transform.c`

- **Purpose**
  - Implements DirectShow transform filters using `wg_transform`: MPEG audio decoder, MPEG video decoder, MP3 decoder.
  - Provides generic transform skeleton (`struct transform`) with per-codec ops table.

- **Important symbols / configuration**
  - `struct transform_ops`: pluggable sink/source accept, type enumeration, buffer sizing, QoS handling.
  - Data path: `transform_sink_receive()` wraps input/output samples to `wg_sample`, pushes to transform, drains outputs.
  - Quality control: sink/source `IQualityControl` implementations; either pass-through or converted to GStreamer QoS.
  - Dynamic format change support via output sample media type inspection and transform recreation.

- **Dependencies**
  - DirectShow strmbase + allocator/sample interfaces.
  - `wg_transform_*`, `wg_sample_queue_*`.
  - Codec-specific format structs (`MPEG1WAVEFORMAT`, `MPEG1VIDEOINFO`, `MPEGLAYER3WAVEFORMAT`).

- **Integration role**
  - Provides classic quartz decoder filter behavior while delegating decode work to GStreamer-backed transform.
  - Bridges DirectShow connection negotiation and buffer contract to GStreamer pipeline expectations.

- **Risks**
  - `IMpegAudioDecoder` is mostly stubbed (`E_NOTIMPL`).
  - Dynamic reconnection transform recreation may fail mid-stream.
  - QoS forwarding differs by codec path (pass-through vs transform notify), potential behavior inconsistencies.
  - Flush/state assumptions rely on stable pin connection during run.

- **Study notes**
  - Compare codec ops tables to see negotiated output formats and buffer policy differences.
  - Review `wg_transform_create_quartz()` expectations for dynamic media type changes.

---

## FILE: `sources/gaming/wine/dlls/winegstreamer/resampler.c`

- **Purpose**
  - Implements an audio resampler MFT-like COM object (`IMFTransform`) backed by `wg_transform`.
  - Also exposes compatibility interfaces (`IMediaObject`, `IPropertyBag`, `IPropertyStore`, `IWMResamplerProps`), mostly stubbed.

- **Important symbols / configuration**
  - `struct resampler` stores input/output media types, stream info, transform handle, sample queue.
  - Type handling: `check_media_type()`, `transform_SetInputType()`, `transform_SetOutputType()`, `try_create_wg_transform()`.
  - Processing path: `ProcessInput` -> `wg_transform_push_mf`; `ProcessOutput` -> `wg_transform_read_mf`.

- **Dependencies**
  - Media Foundation APIs (`IMFMediaType`, `MFT_*`, `MFCreateMediaType`), DMO-style interfaces, `wg_transform_*`.
  - Uses `check_audio_transform_support()` at creation time.

- **Integration role**
  - Supplies WMResampler-compatible component in Wine’s media stack with MF entry point and partial legacy COM surface.

- **Risks**
  - Large interface surface is stubbed (`E_NOTIMPL`), especially IMediaObject/property operations.
  - Stream ID validation is minimal in some methods.
  - Type availability defaults are generic; may not match strict app expectations.

- **Study notes**
  - Focus on the implemented MF path; treat DMO/property interfaces as compatibility placeholders.
  - Verify required MF attributes in real app traces when debugging negotiation failures.

---

## FILE: `sources/gaming/wine/dlls/winegstreamer/rsrc.rc`

- **Purpose**
  - Resource script that embeds registry script `winegstreamer.rgs`.

- **Important symbols / configuration**
  - `1 WINE_REGISTRY winegstreamer.rgs`.

- **Dependencies**
  - Wine resource/build tooling; `winegstreamer.rgs` content defines registration.

- **Integration role**
  - Enables COM/filter registration metadata inclusion at build/package time.

- **Risks**
  - If `winegstreamer.rgs` is wrong/missing, runtime registration breaks despite binary presence.

- **Study notes**
  - Pair with the `.rgs` file to understand CLSID/progID registrations.

---

## FILE: `sources/gaming/wine/dlls/winegstreamer/unix_private.h`

- **Purpose**
  - Internal Unix-side header exposing helper utilities and Unix-call entry points for GStreamer integration.

- **Important symbols / configuration**
  - Utility APIs: element discovery/linking (`find_element*`, `append_element`, link helpers), format conversion, allocator helpers.
  - Unix-call handlers: `wg_transform_*`, `wg_muxer_*`, `wg_init_gstreamer`.
  - Logging category binding (`GST_CAT_DEFAULT wine`).

- **Dependencies**
  - GStreamer core/audio headers and shared transport structs from `unixlib.h`.

- **Integration role**
  - Contract surface for Unix implementation files (`wg_transform.c`, `wg_format.c`, etc.) used by Wine-side wrappers.

- **Risks**
  - Interface drift between this header and actual implementations can silently break Wine<->Unix calls.
  - Ownership semantics (e.g., `append_element`) must be followed precisely.

- **Study notes**
  - Read together with `unixlib.h` (ABI structs/enums) and implementation files for full call flow.

---

## FILE: `sources/gaming/wine/dlls/winegstreamer/unixlib.c`

- **Purpose**
  - Unix-side bootstrap and common GStreamer utility layer used by WineGStreamer components.

- **Important symbols / configuration**
  - `wg_init_gstreamer()` initializes GStreamer, debug env, segtrap behavior, thread-count heuristic, custom stepper registration.
  - Factory/element helpers: `find_element_factories()`, `find_element()`, `factory_create_element()`.
  - Pipeline wiring helpers: `append_element()`, pad linking, event pushing.
  - Thread tuning: `set_max_threads()` limits ffmpeg decoder threads based on process affinity.

- **Dependencies**
  - GStreamer API (`gst_*`), Wine NT APIs (`NtQueryInformationProcess`) for affinity.
  - Uses pure GStreamer logging in this file due to non-Wine thread constraints.

- **Integration role**
  - Foundational runtime utility for Unix-backed parser/transform/muxer modules.
  - Central place for plugin discovery policy (e.g., skipping `vaapidecodebin`).

- **Risks**
  - Environment-based debug setting can override expectations.
  - Plugin selection heuristics may impact performance/compatibility.
  - Affinity snapshot happens at init; later affinity changes are not reflected.

- **Study notes**
  - Check this first for “missing plugin” failures and unexpected decoder selection.
  - Understand why `vaapidecodebin` is explicitly excluded (sync drain/flush requirements).

---

## FILE: `sources/gaming/wine/dlls/winegstreamer/unixlib.h`

- **Purpose**
  - Shared ABI/contracts between Wine side and Unix side for parser/transform/muxer operations.

- **Important symbols / configuration**
  - Canonical media structs: `wg_media_type`, `wg_format`, `wg_sample`, `wg_parser_buffer`.
  - Enumerations for major/audio/video formats (`WG_MAJOR_TYPE_*`, `WG_AUDIO_FORMAT_*`, `WG_VIDEO_FORMAT_*`).
  - Parameter structs for every unix call (`wg_parser_*_params`, `wg_transform_*_params`, `wg_muxer_*_params`).
  - Dispatch enum `unix_funcs` defines call IDs.

- **Dependencies**
  - Windows media headers (`vfw.h`, `dshow.h`, `mfobjects.h`) + `wine/unixlib.h`.

- **Integration role**
  - ABI backbone for cross-boundary media calls; both sides must agree on layout and semantics.

- **Risks**
  - Any struct packing/field change is high risk ABI break.
  - Fixed-size codec data buffers can truncate unexpected codec extra data.
  - `wg_sample`/timestamp semantics must stay consistent across all adapters.

- **Study notes**
  - Treat this as the schema reference when tracing parser/transform bugs.
  - Verify `C_ASSERT`s and size assumptions when modifying related structs.

---

## FILE: `sources/gaming/wine/dlls/winegstreamer/video_decoder.c`

- **Purpose**
  - Generic video decoder component exposing MF transform interface, with optional DMO/property interfaces (notably for WMV path).
  - Uses `wg_transform` backend for actual decoding and supports dynamic output format handling.

- **Important symbols / configuration**
  - `struct video_decoder`: MF/DMO state, attributes, type lists, allocator/copier, `wg_transform_attrs`.
  - Type negotiation: `transform_SetInputType()`, `transform_SetOutputType()`, `create_output_media_type()`.
  - Runtime behaviors: stride normalization (`normalize_stride()`), output sample allocation/copy path with DX manager support.
  - Stream change handling: `MF_E_TRANSFORM_STREAM_CHANGE` -> `handle_stream_type_change()`.
  - Factory entry points: `h264_decoder_create()`, `winegstreamer_create_video_decoder()` (IV50), `wmv_decoder_create()`.

- **Dependencies**
  - Media Foundation (`IMFTransform`, `IMFVideoSampleAllocatorEx`, sample copier MFT), DMO interfaces, `wg_transform_*`.
  - Relies on `check_video_transform_support()` at creation time for plugin capability checks.

- **Integration role**
  - Primary MF/DMO-facing video decode bridge, mapping app-expected media types and timestamps to GStreamer decode outputs.
  - Supports both software-style sample flow and allocator-provided D3D sample output mode.

- **Risks**
  - Many MF/DMO/property methods are partial/stubbed.
  - Complex stride/sign rules and WMV-specific quirks can cause subtle format mismatch bugs.
  - Timestamp synthesis path differs by decoder mode; potential A/V sync issues in edge cases.
  - Dynamic output type changes require allocator reset and stream-type propagation.

- **Study notes**
  - Follow `ProcessInput`/`ProcessOutput` with and without `MFT_OUTPUT_STREAM_PROVIDES_SAMPLES`.
  - For WMV issues, inspect DMO conversion helpers (`get_dmo_subtype`, `media_object_*`) and stride normalization behavior.

