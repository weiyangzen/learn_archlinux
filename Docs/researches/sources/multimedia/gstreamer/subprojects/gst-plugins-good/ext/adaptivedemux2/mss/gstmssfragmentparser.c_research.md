# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmssfragmentparser.c

Source group: `group-024937-cf0fcdbe5b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmss-prelude.h`
- **Purpose**: Compatibility shim that aliases legacy `gst_mss_*` symbol names to `gst_mss2_*` implementations.
- **Important symbols/config**: Pure `#define` remapping for manifest, stream, and fragment-parser APIs.
- **Dependencies**: Consumed by MSS headers/sources before API declarations to keep call sites stable.
- **Integration role**: Lets adaptivedemux2 MSS code use old symbol names while linking against newer/renamed internals.
- **Risks**: Macro aliasing can obscure true symbol ownership and make debugging/linker errors harder; include-order sensitivity.
- **Study notes**: If tracing behavior, mentally resolve every `gst_mss_*` call to `gst_mss2_*`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmssdemux.c`
- **Purpose**: GStreamer element implementation (`mssdemux2`) that parses Smooth Streaming manifests and drives adaptive fragment fetching/playback.
- **Important symbols/config**:
  - Type registration: `G_DEFINE_TYPE (GstMssDemux2, ..., GST_TYPE_ADAPTIVE_DEMUX)`.
  - Virtual method wiring: manifest processing, live/duration, seek, manifest refresh, per-stream fragment ops, bitrate switching.
  - Pad templates: sink `application/vnd.ms-sstr+xml`, dynamic `video_%02u` / `audio_%02u`.
  - DRM handling: `gst_protection_select_system`, protection event queueing.
- **Dependencies**: `gstadaptivedemuxelements.h`, `gstadaptivedemux.h`, `gstmssmanifest.*`, GLib/GStreamer core URI/caps/event APIs.
- **Integration role**: Bridge between adaptive demux framework and MSS manifest model; creates adaptive streams/tracks, resolves fragment URLs, updates caps on bitrate changes, handles live refresh.
- **Risks**:
  - Protected streams fail hard if no decryptor is found.
  - Live fragment parsing uses a fixed `4096`-byte threshold (`FIXME`), potentially brittle across content variants.
  - Base-URL heuristic warns if URI not ending with `/manifest` or `/Manifest`.
- **Study notes**: Key flow is `process_manifest -> setup_streams -> per-stream update_fragment_info/advance/select_bitrate -> data_received (live parser path)`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmssdemux.h`
- **Purpose**: Public/private type declarations for MSS demux element and its stream subclass.
- **Important symbols/config**:
  - Core structs: `GstMssDemux2` (`manifest`, `base_url`) and `GstMssDemuxStream` (`manifest_stream`).
  - Type macros and `get_type()` declarations.
- **Dependencies**: GStreamer core/base (`gst`, `gstadapter`, `gstdataqueue`, `gstprotection`), MSS manifest/prelude, adaptive demux base class.
- **Integration role**: Contract between demux implementation and surrounding adaptive demux infrastructure.
- **Risks**: Macro set appears internally inconsistent in this snippet (`GST_TYPE_MSS_DEMUX2` defined, but cast/check macros reference `GST_TYPE_MSS_DEMUX`), which is a maintenance/porting hazard unless defined elsewhere.
- **Study notes**: Verify macro correctness against current tree before refactors; this area is easy to break with rename churn.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmssfragmentparser.c`
- **Purpose**: Incremental parser for MSS ISO BMFF fragment headers (not full media decode), extracting timing metadata from `moof`/`traf`.
- **Important symbols/config**:
  - Parser lifecycle: `init`, `clear`, `add_buffer`.
  - Validity checks require `moof`, first `traf`, `tfxd`, and `tfrf`, and current box reaching `mdat`.
- **Dependencies**: `gstbytereader`, ISO box parser helpers from `gstisoff`.
- **Integration role**: Supports live MSS mode by discovering future fragment timing from fragment metadata (look-ahead).
- **Risks**:
  - Strict assumptions on box presence/order may reject some valid-but-different streams.
  - Single-traf focus (`traf->len == 0` check then first traf usage) may miss multi-traf nuances.
- **Study notes**: This parser is metadata-oriented; failures here mainly impact live fragment list extension, not static manifest parsing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmssfragmentparser.h`
- **Purpose**: Defines MSS fragment parser state and API.
- **Important symbols/config**:
  - `GstFragmentHeaderParserStatus` (`INIT`, `FINISHED`).
  - `GstMssFragmentParser` fields: `status`, parsed `moof`, `current_fourcc`.
- **Dependencies**: GStreamer core and `gstisoff` box structs.
- **Integration role**: Shared state embedded in each `GstMssStream` for live-fragment header parsing.
- **Risks**: Minimal abstraction; callers must enforce correct lifecycle (`clear` before reuse) to avoid stale parsed state.
- **Study notes**: Pair this with `gst_mss_stream_fragment_parsing_needed()` and live adapter logic in manifest/demux code.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmssmanifest.c`
- **Purpose**: Core MSS manifest/stream model: XML parsing, quality/fragments management, caps derivation, seeking, live updates, bitrate selection.
- **Important symbols/config**:
  - Manifest parse: `gst_mss_manifest_new`, protection parse, live flags (`IsLive`, `DVRWindowLength`, `LookAheadFragmentCount`).
  - Stream state: fragment list with repetitions, current fragment/repetition index, qualities sorted by bitrate.
  - Caps builders for video/audio (`FourCC`, `AudioTag`, `CodecPrivateData`, `WaveFormatEx`), codec_data synthesis for H.264/AAC.
  - Live updates: adapter buffering + fragment parser (`tfrf`) to append new fragments.
- **Dependencies**: `libxml2`, GLib containers/regex, GStreamer caps/buffer/time utilities, fragment parser.
- **Integration role**: Backend data/control plane used by `gstmssdemux.c` for all manifest-driven decisions (URLs, timestamps, duration, seek ranges, bitrate, live refresh).
- **Risks**:
  - Stream matching during reload assumes stable server stream order.
  - Bitrate adaptation TODO notes algorithm simplicity (per-stream target vs aggregate budget).
  - Several FIXME/TODO comments indicate known edge cases (reverse playback repositioning, multi-stream live-range bounding).
  - Hex parsing path can fail on malformed codec private data; some manifests may rely on nonstandard metadata.
- **Study notes**: Highest-value functions for behavior tracing: `_gst_mss_stream_init`, `gst_mss_stream_seek`, `gst_mss_manifest_reload_fragments`, `gst_mss_stream_parse_fragment`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/mss/gstmssmanifest.h`
- **Purpose**: API surface for MSS manifest and stream operations consumed by demux.
- **Important symbols/config**:
  - Opaque types: `GstMssManifest`, `GstMssStream`.
  - Stream enum: `UNKNOWN/VIDEO/AUDIO`.
  - APIs for parse/free, duration/timescale, seek, bitrate control, fragment URL/timing, live adapter/parser hooks, DRM metadata access.
- **Dependencies**: GLib/GIO/GStreamer base and prelude remapping layer.
- **Integration role**: Defines the contract that decouples demux control logic from manifest internals.
- **Risks**: In this provided snapshot, declarations such as `gst_mss_manifest_get_dvr_window_length` and `gst_mss_manifest_get_look_ahead_fragments_count` are declared but not visible in the shown `.c`, so verify implementation presence elsewhere.
- **Study notes**: Good entry point for API-level understanding before diving into `.c` internals; map each declaration to implementation to detect drift.

