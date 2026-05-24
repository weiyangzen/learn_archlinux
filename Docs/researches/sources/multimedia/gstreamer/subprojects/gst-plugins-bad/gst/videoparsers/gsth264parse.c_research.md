# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth264parse.c

Source group: `group-024507-91a8862a6ea0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth264parse.c`

**Purpose**
- Implements the `h264parse` GStreamer element (`GstBaseParse` subclass) for `video/x-h264`.
- Parses H.264 NAL units, normalizes stream format/alignment (`byte-stream`, `avc`, `avc3`; `au`/`nal`), updates/derives caps, and manages metadata/events around keyframes, SEI, HDR, multiview, and timing.

**Important symbols / configuration**
- Element/class wiring: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`, pad templates (`sink: video/x-h264`, `src: parsed=true` + format/alignment fields).
- Public properties:
  - `config-interval` (`PROP_CONFIG_INTERVAL`): SPS/PPS insertion cadence (`0` disabled, `-1` every IDR).
  - `update-timecode` (`PROP_UPDATE_TIMECODE`): rewrite existing Picture Timing SEI from `GstVideoTimeCodeMeta`.
- Core state enums/flags:
  - format/alignment enums (`GST_H264_PARSE_FORMAT_*`, `GST_H264_PARSE_ALIGN_*`).
  - parse state bits (`GOT_SPS`, `GOT_PPS`, `GOT_SLICE`) and validity macro `GST_H264_PARSE_STATE_VALID`.
  - SEI state machine (`EXPIRED/ACTIVE/PARSED`) for HDR metadata lifecycle.
- Key pipeline vfuncs:
  - lifecycle: `start`, `stop`
  - parsing: `handle_frame`, `parse_frame`, `pre_push_frame`
  - negotiation/events: `set_caps`, `get_caps`, `sink_event`, `src_event`

**Dependencies**
- GStreamer core/base/video/pbutils APIs.
- H.264 codecparser APIs (`gst_h264_parser_*`, SPS/PPS/slice/SEI decode, avcC parsing).
- `gstvideoparseutils` for registered/unregistered user data extraction and propagation.
- Uses `GstAdapter`, `GstByteWriter`, and buffer/caps/event primitives heavily.

**Integration role**
- Sits between demuxer/depayloader and decoder/muxer; can convert in-band representation and stabilize downstream expectations.
- Negotiates downstream caps and may inject AUD/SPS/PPS (in-band or separate buffers depending on alignment).
- Maintains frame flags (`DELTA_UNIT`, `HEADER`, `MARKER`, interlace flags), timestamps/duration interpolation, and force-key-unit behavior.
- Extracts SEI payloads for:
  - multiview caps changes
  - HDR signaling (`mastering-display-info`, `content-light-level`, inferred `hdr-format`)
  - user data/LCEVC hints
  - optional Picture Timing SEI rewrite and timecode meta emission.

**Risks / edge cases**
- Complex stateful logic across AU boundaries (`current_off`, `picture_start`, `idr_pos`/`sei_pos`/`pic_timing` offsets) is fragile under malformed streams.
- Explicit FIXME/limitations:
  - multi-message SEI NAL cannot be safely rewritten for timecode update.
  - passthrough optimization is disabled due to known regressions (multi-resolution/MVC behavior).
  - byte-stream wrapping assumes 4-byte start code in some paths.
- Caps churn risk: frequent SPS/SEI changes can trigger caps updates; codec_data update handling avoids mid-frame renegotiation but is subtle.
- Timestamp synthesis depends on VUI/SEI correctness; code includes sanity guards (e.g., unrealistic VUI fps suppression).

**Study notes**
- Trace flow in this order for comprehension: `set_caps` → `handle_frame(_packetized)` → `process_nal/collect_nal` → `parse_frame` → `pre_push_frame`.
- Focus on three cross-cutting concerns:
  1. **Format transform path** (`transform`, `frame_out`, `wrap_nal`)
  2. **Caps derivation path** (`update_src_caps`, SPS/VUI/HDR/multiview/profile compatibility)
  3. **Injection path** (AUD + SPS/PPS + SEI timecode replacement)
- Good test targets: AVC↔byte-stream conversion, split-packetized NAL mode, force-key-unit, HDR SEI transitions across IDR, bad NAL recovery.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth264parse.h`

**Purpose**
- Declares `GstH264Parse` / `GstH264ParseClass` and all parser state persisted across buffers/frames.
- Defines the data contract used by `gsth264parse.c`.

**Important symbols / configuration**
- Type macros: `GST_TYPE_H264_PARSE`, cast/check helpers, `gst_h264_parse_get_type()`.
- `GstH264Parse` fields grouped by concern:
  - stream properties (dimensions, fps, PAR, colorimetry, LCEVC flags)
  - codec data and NAL storage (`codec_data`, `codec_data_in`, `sps_nals[]`, `pps_nals[]`)
  - negotiated/input format state (`format`, `align`, `in_align`, `nal_length_size`, `packetized`, `split_packetized`, `transform`)
  - parse progress/state bits + offsets for in-frame surgery (`idr_pos`, `sei_pos`, `pic_timing_sei_pos/end`)
  - timing/interpolation state (`dts`, `ts_trn_nb`, `do_ts`, `ignore_vui_fps`)
  - frame classification flags (`keyframe`, `predicted`, `bidirectional`, `header`, `frame_start`, `picture_start`)
  - event/control fields (`pending_key_unit_ts`, `force_key_unit_event`, `discard_bidirectional`)
  - SEI-derived metadata caches (multiview, HDR structs/states, user-data stores)
  - properties (`interval`, `update_timecode`)

**Dependencies**
- Includes: `gstbaseparse`, H.264 codec parser headers, video headers, and local `gstvideoparseutils.h`.
- Tightly coupled to codecparser structs (`GstH264NalParser`, `GstH264PicTiming`, `GstH264SEIPicStructType`) and video metadata structs.

**Integration role**
- Provides the persistent internal model enabling the `.c` implementation to coordinate negotiation, parsing, rewriting, and metadata/caps output across discontinuous input buffers.

**Risks / maintenance notes**
- Large mutable struct with many interdependent booleans/offsets; easy to introduce state bugs if reset semantics are incomplete.
- Multiple “same concept at different scopes” flags (stream-level vs frame-level SPS/PPS/AUD) require careful distinction.
- Any new feature touching SEI/caps/timing should specify which reset path updates it (`reset_frame`, `reset_stream_info`, `reset`).

**Study notes**
- Map each field to its reset function to understand lifecycle.
- Use this header as a checklist when reviewing parser regressions: negotiation state, AU assembly state, metadata caches, event state.

