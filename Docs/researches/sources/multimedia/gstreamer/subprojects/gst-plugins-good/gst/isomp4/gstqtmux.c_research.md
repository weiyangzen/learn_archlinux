# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmux.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmux.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmux.c/chunk-ec15ad278dd2-00001-of-00002_research.md` |
| 2 | 262144-268316 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmux.c/chunk-ec15ad278dd2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ec15ad278dd2-00001-of-00002`

## `gstqtmux.c` (chunk `00001/00002`) — Research Notes

### Purpose
This chunk implements the core of GStreamer’s ISO/QuickTime muxer (`GstQTMux`), covering object/pad class setup, mux mode selection, timestamp/sample bookkeeping, metadata/tag embedding, fragment handling, robust-recording logic, and large parts of audio/video/subtitle/caption caps-to-track mapping.

### Important symbols and configuration
- `GstQTMuxPad` (`G_DEFINE_TYPE`): per-stream state holder (`trak`, timestamps, sample tables, parser hooks, fragment buffers, tags, bitrate stats).
- Mux modes (implicit via `qtmux->mux_mode`):
  - `GST_QT_MUX_MODE_MOOV_AT_END`
  - `GST_QT_MUX_MODE_FRAGMENTED`
  - `GST_QT_MUX_MODE_FAST_START`
  - `GST_QT_MUX_MODE_ROBUST_RECORDING`
  - `GST_QT_MUX_MODE_ROBUST_RECORDING_PREFILL`
- High-impact properties:
  - Timing/interleave: `movie-timescale`, `trak-timescale`, `interleave-time`, `interleave-bytes`
  - Layout/mode: `fragment-duration`, `fragment-mode`, `faststart`, `force-chunks`
  - Robust mode: `reserved-max-duration`, `reserved-moov-update-period`, `reserved-bytes-per-sec`, `reserved-prefill`
  - Drift/gap behavior: `max-raw-audio-drift`, `start-gap-threshold`
  - Timecode/metadata: `force-create-timecode-trak`, tag handling (`udta`, XMP, private tags)
- Notable helpers:
  - File structure writers: `gst_qt_mux_send_ftyp`, `gst_qt_mux_send_mdat_header`, `gst_qt_mux_send_moov`, `gst_qt_mux_send_free_atom`
  - Lifecycle: `gst_qt_mux_start_file`, `gst_qt_mux_stop_file`, `gst_qt_mux_reset`
  - Aggregation path: `gst_qt_mux_aggregate`, `find_best_pad`, `gst_qt_mux_add_buffer`
  - Robust rewrite: `gst_qt_mux_robust_recording_rewrite_moov`
  - Fragment path: `gst_qt_mux_pad_fragment_add_buffer`

### Dependencies
- GStreamer core/base: `GstAggregator`, caps/events/tags, `GstBitReader`, `GstByteReader`, adapters, video timecode/meta utilities.
- ISO MP4 atom layer (internal): `atom_*` constructors/serializers/manipulators (`moov`, `trak`, `moof`, `mfra`, extensions like `avcC`, `hvcC`, `av1C`, `vpcC`, `colr`, etc.).
- GLib/stdio/os APIs for temp files, seek/truncate, locking, memory, list/array operations.

### Integration role
- This is the central “orchestrator” between incoming encoded/raw stream buffers and final ISOBMFF structures.
- It translates negotiated caps + per-buffer timing into track sample tables and atom trees, then emits output atom order based on selected mode.
- It handles downstream constraints (seekable/non-seekable) and adapts output strategy accordingly (buffering, faststart temp file, streamable fragmentation fallback).
- It also merges global/per-pad tags into container and track metadata atoms.

### Risks and edge cases
- Timestamp sensitivity: zero/backward/missing PTS/DTS can trigger warnings/errors or synthetic adjustments; raw-audio drift beyond threshold hard-fails.
- Robust-recording reserved-space sizing is brittle: underestimated `reserved_moov_size` causes fatal errors mid-recording.
- Prefill mode is strict: runtime samples must match precomputed shape/offset expectations; mismatch aborts muxing.
- Fragment logic is complex and stateful (especially `first-moov-then-finalise`), with many seek/offset recalculations that are failure-prone.
- Caps renegotiation is restricted; incompatible mid-stream caps are rejected.
- Some codec handling relies on parsing first frames (`AC3/EAC3`) or valid `codec_data`; malformed input may silently degrade metadata correctness or fail.

### Study notes
- This chunk includes most control flow and codec mapping but ends mid-`gst_qt_mux_set_property`; chunk 2 is needed for full property/event lifecycle and any remaining parser/mux logic.
- For deeper verification, track these invariants:
  - `header_size`, `mdat_pos`, `mdat_size`, `moov_pos` consistency after every seek/write path.
  - Per-pad `sample_offset` / `last_dts` monotonicity.
  - Fragment sequence transitions and when `traf`/`trun` offsets are patched.
- Good focal points for audits/tests: non-seekable outputs, robust mode interruptions, sparse subtitle/caption gaps, and renegotiation on H26x/AV1 streams.

### Chunk 2: `chunk-ec15ad278dd2-00002-of-00002`

## `gstqtmux.c` (chunk `ec15ad278dd2-00002-of-00002`)

### Purpose (in this chunk)
This section covers lifecycle hooks, subclass property wiring, and dynamic type registration for QT/MP4 muxer variants. It finalizes how `qtmux`-family elements are exposed as GStreamer plugin elements with per-format caps/property behavior.

### Important symbols and configuration
- `gst_qt_mux_start(GstAggregator *agg)`
  - Moves muxer state to `GST_QT_MUX_STATE_STARTED`.
  - Initializes and pushes a `GstSegment` in `GST_FORMAT_BYTES` via `gst_aggregator_update_segment()`, signaling byte-oriented downstream behavior and future seek expectations.
- `gst_qt_mux_stop(GstAggregator *agg)`
  - Calls `gst_qt_mux_reset(qtmux, TRUE)` for teardown/reset.
- Subclass property enum:
  - `PROP_SUBCLASS_STREAMABLE = 1`.
- `gst_qt_mux_subclass_set_property/get_property`
  - Thread-safe (`GST_OBJECT_LOCK/UNLOCK`) property access.
  - `streamable` is only mutable for `GST_QT_MUX_FORMAT_ISML`; other formats effectively treat it as deprecated/limited.
- `gst_qt_mux_subclass_class_init`
  - Installs `"streamable"` with format-sensitive metadata:
    - ISML: normal read/write construct property.
    - Other formats: deprecated flag + warning text.
- `gst_qt_mux_register(GstPlugin *plugin)`
  - Registers base type `GstBaseQTMux` (derived from `GST_TYPE_AGGREGATOR`).
  - Adds interfaces: `GST_TYPE_TAG_SETTER`, `GST_TYPE_TAG_XMP_WRITER`, `GST_TYPE_PRESET`.
  - Iterates `gst_qt_mux_format_list` to:
    - Build `GstQTMuxClassParams` caches (`src_caps`, audio/video/subtitle/caption sink caps).
    - Register per-format subclass types and element factories (`gst_element_register`).
  - Registers `GST_TAG_3GP_CLASSIFICATION`.
  - Calls `isomp4_element_init(plugin)`.
  - Export hook: `GST_ELEMENT_REGISTER_DEFINE_CUSTOM(qtmux, gst_qt_mux_register)`.

### Dependencies and interactions
- GStreamer core/object system:
  - `GObject` property machinery and type system (`g_type_register_static`, qdata).
  - `GstAggregator` base behavior and segment propagation.
  - Caps handling (`gst_static_caps_get`, `gst_caps_is_equal`, `gst_caps_unref`).
  - Plugin/element/tag registration APIs.
- Internal dependencies implied but not shown in chunk:
  - `gst_qt_mux_reset`, `gst_qt_mux_format_list`, `GstQTMuxClassParams`, `isomp4_element_init`, class/base init methods.

### Integration role
This is the plugin-facing registration layer that turns one muxer implementation family into multiple concrete elements (different format variants) with format-specific caps and property semantics. It bridges low-level muxer logic to runtime discoverability and negotiation in GStreamer pipelines.

### Risks / edge cases
- Property semantics split by format can confuse callers: `streamable` appears on all subclasses but is only truly valid for ISML in this path.
- Registration failure for any one subtype aborts (`return FALSE`), so one bad format entry can block all registrations.
- Caps cache ownership/lifetime relies on correct cleanup elsewhere (not visible in this chunk).
- Byte-segment assumption in `start` may be incompatible if downstream or pipeline expectations differ.

### Study notes
- Track where `gst_qt_mux_format_list` is defined to map each registered element name/type/caps matrix.
- Verify lifecycle symmetry by reviewing `gst_qt_mux_reset()` and disposal/finalize paths for caps/qdata cleanup.
- Check how fragmented MP4 mode relates to deprecated `streamable` wording in current versions.
- Review `isomp4_element_init()` for additional element/tag side effects beyond qtmux registration.
