# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioencoder.h

Source group: `group-024741-2b5a9ec47318`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiodecoder.c`

- **Purpose**
  - Implements `GstAudioDecoder` base-class runtime: pad/event/query wiring, input parsing/queueing, timestamp synthesis/resync, caps negotiation/allocation, draining/flush, reverse-playback handling, and helper APIs used by codec subclasses.
- **Important symbols/configuration**
  - Core state: `GstAudioDecoderPrivate`, nested `GstAudioDecoderContext`.
  - Key properties: `min-latency`, `tolerance`, `plc`, `max-errors`.
  - Main subclass hooks invoked: `start/stop/set_format/parse/handle_frame/flush/pre_push/negotiate/decide_allocation/propose_allocation/sink_query/src_query/transform_meta`.
  - Output path: `gst_audio_decoder_finish_frame()`, `gst_audio_decoder_finish_subframe()` -> `gst_audio_decoder_finish_frame_or_subframe()` -> `gst_audio_decoder_output()` -> `gst_audio_decoder_push_forward()`.
  - Error budget mechanism: `_gst_audio_decoder_error()` increments `error_count` and escalates to `GST_FLOW_ERROR` past `max-errors`.
- **Dependencies**
  - GStreamer core (`GstElement`, pads/events/queries/segments), `GstAdapter`, `GstAudioInfo`, `gst_audio_buffer_clip`, metadata transform APIs, tags/events, allocator/allocation query APIs.
  - Internal helper: `gstaudioutilsprivate.h` (`__gst_audio_element_proxy_getcaps`, encoded<->raw conversion helper).
- **Integration role**
  - Base layer for concrete audio decoders in plugins; centralizes negotiation, stream timing, and serialized event ordering so subclasses focus on codec logic.
  - Coordinates with upstream demux/parser for caps/segment/tags and downstream sinks/muxers for allocation/caps/latency.
- **Risks / edge cases**
  - Event ordering complexity (`pending_events`, `early segment/tag propagation`) can regress on corner cases.
  - Known FIXME notes: pending-event handling with multiple full frames/subframe boundaries may be incorrect.
  - Reverse-playback path (`gather/decode/queued`) is non-trivial and easy to break.
  - Timestamp resync/tolerance behavior can cause discontinuity flags or EOS clipping surprises if subclass timestamps are inconsistent.
- **Study notes**
  - Read in this order: init/reset -> chain/event handlers -> `push_buffers` -> `finish_frame_or_subframe` -> negotiation/allocation/query.
  - Compare with encoder base class to understand shared patterns and opposite dataflow semantics.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiodecoder.h`

- **Purpose**
  - Public API and ABI contract for `GstAudioDecoder` subclasses.
- **Important symbols/configuration**
  - Type/macros for casting/pads/segments/stream lock.
  - `GstAudioDecoder` struct exposes sink/src pads, `stream_lock`, input/output segments.
  - `GstAudioDecoderClass` vfunc table defines subclass contract (`set_format`, `handle_frame` mandatory in practice; many optional hooks).
  - Public helper API: output format/caps set, negotiation, finish frame/subframe, allocator access, PLC/tolerance/drainable/needs-format/tag helpers.
  - Macro `GST_AUDIO_DECODER_ERROR(...)` routes soft/hard decode errors through base-class error budget.
- **Dependencies**
  - `gst/audio/audio.h`, core `gst/gst.h`, `gst/base/gstadapter.h`.
- **Integration role**
  - Header consumed by decoder plugin implementations; defines expected lifecycle and tuning knobs.
- **Risks / edge cases**
  - Macro typo risk: `GST_IS_AUDIO_DECODER_CLASS(obj)` uses `klass` inside expansion (likely unintended and warning-prone).
  - Multiple setters/getters expose overlapping behavior; subclasses need disciplined usage to avoid conflicting policy.
- **Study notes**
  - Treat this header as the canonical subclass checklist; cross-reference each vfunc with its concrete call sites in `gstaudiodecoder.c`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioencoder.c`

- **Purpose**
  - Implements `GstAudioEncoder` base-class runtime: raw-audio intake batching, discontinuity/timestamp policy, encoded output push, caps negotiation/allocation, tags/events, drain/flush handling.
- **Important symbols/configuration**
  - Core state: `GstAudioEncoderPrivate` + `GstAudioEncoderContext`.
  - Key properties: `perfect-timestamp`, `mark-granule` (read-only property but settable via API), `hard-resync`, `tolerance`.
  - Input batching controls from subclass: `frame_samples_min/max`, `frame_max`, `lookahead`, `drainable`, `hard_min`.
  - Main output API: `gst_audio_encoder_finish_frame()`.
  - Negotiation path: `gst_audio_encoder_set_output_format()` + `gst_audio_encoder_negotiate[_unlocked]()` + allocator preparation (`prepare_allocator`/`decide_allocation`).
- **Dependencies**
  - GStreamer core APIs, `GstAdapter`, audio conversion/timestamp helpers, allocation query/allocator APIs, metadata transform and tag merge APIs, internal audio utils helpers.
- **Integration role**
  - Shared base for audio encoders (Vorbis/Opus/etc.) that need consistent timestamping, buffering, and event sequencing across varied codecs.
- **Risks / edge cases**
  - `perfect_ts` + `hard_resync` path clips/drains buffers; subtle for discontinuous inputs.
  - `set_format` reset behavior (frame_* settings reset before subclass `set_format`) is explicitly called out as surprising and can cause subclass misconfiguration if overlooked.
  - Pending vs early-pending serialized events depend on adapter state; ordering bugs possible.
  - Overflow guard in `finish_frame` is fatal by design (`g_assert_not_reached` after error path).
- **Study notes**
  - Follow dataflow: `chain` -> adapter -> `push_buffers` -> subclass `handle_frame` -> subclass calls `finish_frame`.
  - Compare discontinuity handling to decoder side; policies are intentionally different.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioencoder.h`

- **Purpose**
  - Public API/ABI contract for implementing `GstAudioEncoder` subclasses.
- **Important symbols/configuration**
  - Type/pad/segment/lock macros and `GstAudioEncoder` public struct layout.
  - `GstAudioEncoderClass` vfuncs: lifecycle, `set_format`, `handle_frame`, events/queries, allocation hooks, metadata transform, `prepare_allocator` (since 1.30).
  - Public API exposes frame sizing policy, lookahead, latency, headers, granule/timestamp/resync/tolerance controls, allocator/tag helpers.
- **Dependencies**
  - Core `gst/gst.h` and `gst/audio/audio.h`.
- **Integration role**
  - Main include used by concrete encoder elements; defines how plugins delegate generic streaming concerns to base class.
- **Risks / edge cases**
  - API has both GObject properties and direct setters for related behavior; mixing runtime changes requires thread-safety awareness.
  - `prepare_allocator` is newer than older codepaths; subclasses must remain compatible when overriding allocation behavior.
- **Study notes**
  - Map each public setter to where `priv->ctx`/`priv` fields are consumed in `.c` to understand actual runtime effect.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiofilter.c`

- **Purpose**
  - Implements `GstAudioFilter`, a thin `GstBaseTransform`-derived helper for same-format audio filters.
- **Important symbols/configuration**
  - Overrides: `set_caps`, `get_unit_size`, `submit_input_buffer`, `transform_meta`, and element `change_state`.
  - `set_caps` parses `GstAudioInfo` and calls subclass `setup`.
  - `submit_input_buffer` clips against TIME segments via `gst_audio_buffer_clip`.
  - `transform_meta` fast-path copies pure audio-tagged meta.
  - Convenience API: `gst_audio_filter_class_add_pad_templates()` adds matching src/sink templates from one caps set.
- **Dependencies**
  - `GstBaseTransform`, `GstAudioInfo`, metadata tag APIs, clipping utilities.
- **Integration role**
  - Minimal base class for DSP-style filters that do not change format; reduces boilerplate versus raw `GstBaseTransform`.
- **Risks / edge cases**
  - Requires successful caps negotiation before buffer processing; otherwise returns `GST_FLOW_NOT_NEGOTIATED`.
  - Metadata forwarding relies on tag semantics; custom metas may need parent-path handling.
- **Study notes**
  - Very small abstraction; most behavior remains in subclass `transform`/`transform_ip`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiofilter.h`

- **Purpose**
  - Public declaration of `GstAudioFilter` base class.
- **Important symbols/configuration**
  - Type macros and convenience access macros (`GST_AUDIO_FILTER_RATE`, `..._BPF`, etc.).
  - `GstAudioFilter` struct embeds `GstBaseTransform` plus current negotiated `GstAudioInfo`.
  - `GstAudioFilterClass` adds single key vfunc: `setup(filter, info)`.
  - Exposes helper `gst_audio_filter_class_add_pad_templates()`.
- **Dependencies**
  - `gst/base/gstbasetransform.h`, `gst/audio/audio.h`.
- **Integration role**
  - Primary include for simple same-format audio filter elements.
- **Risks / edge cases**
  - Subclasses must still correctly implement transform vfuncs; `setup` alone is not sufficient.
- **Study notes**
  - Use this base when no sample format/rate/channel conversion is needed; otherwise start from broader transform/base classes.

