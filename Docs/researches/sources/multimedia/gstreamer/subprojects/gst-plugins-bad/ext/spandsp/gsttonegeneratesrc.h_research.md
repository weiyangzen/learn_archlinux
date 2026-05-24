# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gsttonegeneratesrc.h

Source group: `group-024334-a088b6028506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gstdtmfdetect.c`
- **Purpose:** `dtmfdetect` `GstBaseTransform` element that pass-throughs 8kHz mono S16 audio and emits `dtmf-event` element messages when SpanDSP detects DTMF digits.
- **Important symbols/configuration:** `gst_dtmf_detect_transform_ip()`, `gst_dtmf_detect_state_reset()`, `gst_dtmf_detect_sink_event()`, fixed sink/src caps (`audio/x-raw`, S16 native endian, 8000 Hz, 1 channel), `GST_BUFFER_FLAG_GAP` handling, `GST_BUFFER_IS_DISCONT` reset, DTMF char→event mapping (`0-9`, `*`, `#`, `A-D` to payload `0-15`), message fields `type=1`, `method=2`.
- **Dependencies:** GStreamer base transform/audio APIs; SpanDSP DTMF RX APIs (`dtmf_rx_init/free/rx/get`).
- **Integration role:** Analyzer stage in telephony pipelines; does not alter samples, only posts bus messages for control/telemetry.
- **Risks:** No null-check after `dtmf_rx_init`; no return check for `gst_buffer_map`; unrecognized symbols are silently skipped; hardcoded telephony format (8kHz mono S16) limits reuse.
- **Study notes:** State lifecycle is tied to caps/discontinuity/flush-stop, which is key for robust stream restarts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gstdtmfdetect.h`
- **Purpose:** Type/interface definition for `GstDtmfDetect`.
- **Important symbols/configuration:** GObject type macros, instance struct with `dtmf_rx_state_t *dtmf_state`, `GST_ELEMENT_REGISTER_DECLARE(dtmfdetect)`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstbasetransform.h`, `spandsp.h`.
- **Integration role:** Shared ABI contract between element implementation and plugin registration.
- **Risks:** `GST_IS_DTMF_DETECT_CLASS` macro uses `klass` token while parameter is `obj` (macro typo risk if used).
- **Study notes:** Minimal public surface; most behavior is implementation-private in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gstspandsp.c`
- **Purpose:** Plugin entrypoint for the SpanDSP-backed GStreamer module.
- **Important symbols/configuration:** `plugin_init()` registers `spanplc`, `dtmfdetect`, `tonegeneratesrc`; `GST_PLUGIN_DEFINE(...)` metadata.
- **Dependencies:** Local element headers and GStreamer plugin macros.
- **Integration role:** Aggregates three telephony-focused elements into one loadable plugin (`spandsp`).
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` means any one success can yield success; partial registration failures may be masked.
- **Study notes:** Central place to verify element availability and plugin naming during runtime inspection.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gstspanplc.c`
- **Purpose:** `spanplc` element implementing packet-loss concealment (PLC) on mono S16 audio using SpanDSP.
- **Important symbols/configuration:** Custom `GstElement` with sink/src pads, chain/event handlers; `gst_span_plc_send_fillin()` for GAP events; `stats` property (`application/x-spanplc-stats`) with counters and pitch info; state transitions create/reset/free PLC state.
- **Dependencies:** GStreamer core/audio APIs and SpanDSP PLC APIs (`plc_init/free/rx/fillin`).
- **Integration role:** Repairs missing audio regions by generating synthetic samples, preserving pipeline continuity for VoIP-like streams.
- **Risks:** Fill-in buffer size computed via float scaling can introduce rounding error; GAP handling depends on valid `sample_rate` and `duration`; no explicit map-failure checks.
- **Study notes:** Event-path behavior is crucial: `GST_EVENT_GAP` is consumed and replaced with generated audio buffer, not forwarded as GAP.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gstspanplc.h`
- **Purpose:** Public type/struct definitions for `GstSpanPlc`.
- **Important symbols/configuration:** Type macros; struct fields for pads, `plc_state`, `sample_rate`, and stats counters guarded by object lock.
- **Dependencies:** `gst/gst.h`, `spandsp.h`.
- **Integration role:** Declares runtime state layout used by PLC implementation and registration.
- **Risks:** `sample_rate` initialization/updates rely on CAPS event flow; malformed negotiation could affect fill-in behavior.
- **Study notes:** Header documents which counters back the read-only `stats` property.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gsttonegeneratesrc.c`
- **Purpose:** `tonegeneratesrc` push-source generating telephony tones (single/dual frequency with cadence) at fixed 8kHz mono S16.
- **Important symbols/configuration:** Properties for frequencies, volumes, cadence (`on/off` pairs), repeat flag, and `samplesperbuffer`; `gst_tone_generate_src_fill()` sets timestamps/offsets and generates PCM through SpanDSP tone generator; lazy re-init of tone state when properties change.
- **Dependencies:** GStreamer `GstPushSrc`/`GstBaseSrc` APIs and SpanDSP tone generation APIs (`tone_gen_descriptor_init/free`, `tone_gen_init/free`, `tone_gen`).
- **Integration role:** Test/signal source for telephony pipelines; can feed analyzers/decoders (including `dtmfdetect`).
- **Risks:** Hardcoded samplerate/bpf assumptions in fill path must stay aligned with fixed caps; map return value not checked; property updates during streaming depend on lock discipline.
- **Study notes:** Runtime retuning is supported via `properties_changed`, with generator descriptor/state rebuilt inside `fill()`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/gsttonegeneratesrc.h`
- **Purpose:** Type and state definition for tone generator source element.
- **Important symbols/configuration:** Parameter fields (`freq/freq2`, `volume/volume2`, cadence, repeat), timing fields (`next_time`, `next_sample`), SpanDSP state pointers, `samples_per_buffer`.
- **Dependencies:** GStreamer base/audio headers and `spandsp.h`.
- **Integration role:** Defines controllable tone synthesis model exposed as GObject properties.
- **Risks:** Public struct exposes many mutable fields; correctness depends on setter/getter lock usage in implementation.
- **Study notes:** Field comments clarify telephony-specific semantics (e.g., negative `freq2` as AM modulation frequency).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/spandsp/meson.build`
- **Purpose:** Build wiring for the `gstspandsp` plugin and source documentation list.
- **Important symbols/configuration:** `spandsp_sources`, `spandsp_headers`, `plugin_sources` registration, dependency gate `dependency('spandsp', version : '>= 0.0.6', required : get_option('spandsp'))`, plugin library target `gstspandsp`.
- **Dependencies:** Meson, GStreamer build vars (`gst_plugins_bad_args`, `plugins_install_dir`, `gstvideo_dep`), external SpanDSP dev package.
- **Integration role:** Conditionally compiles/installs plugin only when SpanDSP is available/enabled.
- **Risks:** Links against `gstvideo_dep` despite audio-only code path here (possibly inherited convention, but extra dependency surface); feature presence varies by build option/env.
- **Study notes:** Runtime availability of these elements is build-time optional, so downstream docs/tests should account for plugin absence.

