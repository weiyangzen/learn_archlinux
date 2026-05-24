# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstrtpdtmfdepay.c

Source group: `group-024981-d42ee304665e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstdtmf.c`
- **Purpose:** Plugin entrypoint for the DTMF module; registers three elements: `dtmfsrc`, `rtpdtmfsrc`, and `rtpdtmfdepay`.
- **Important symbols/config:** `plugin_init()`, `GST_ELEMENT_REGISTER(...)`, `GST_PLUGIN_DEFINE(...)` using build macros (`VERSION`, `GST_LICENSE`, package metadata).
- **Dependencies:** Local element headers plus GStreamer plugin API.
- **Integration role:** Single shared object (`gstdtmf`) exposes all DTMF-related elements to registry.
- **Risks:** `ret` uses `|=` semantics, so plugin init can succeed if only one registration succeeds (partial registration not surfaced as hard failure).
- **Study notes:** Good starting point to map element names to implementation files.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstdtmfcommon.h`
- **Purpose:** Shared constants and payload struct for RTP DTMF components.
- **Important symbols/config:** Timing bounds (`MIN_INTER_DIGIT_INTERVAL=100ms`, `MIN_PULSE_DURATION=250ms`), value clamps (`MIN/MAX_VOLUME`, `MIN/MAX_EVENT`), `GstRTPDTMFPayload { event, volume, duration }`.
- **Dependencies:** `gst/math-compat.h` and GLib integer types.
- **Integration role:** Contract layer between RTP source/depayloader and event validation logic.
- **Risks:** Hardcoded ranges assume classic DTMF event set `0..15`; extended events are rejected.
- **Study notes:** Check all CLAMP and validation call sites against these constants.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstdtmfsrc.c`
- **Purpose:** Live `GstBaseSrc` generating raw PCM DTMF tones from `dtmf-event` control events.
- **Important symbols/config:**  
  - Properties: `interval` (10–50ms), `min-inter-digit-interval`, `min-pulse-duration`.  
  - Event queue/state: `GAsyncQueue`, `last_event`, `last_event_was_start`, pause sentinel `DTMF_EVENT_TYPE_PAUSE_TASK`.  
  - Tone synthesis: `DTMF_KEYS[]`, `gst_dtmf_src_generate_tone()`, `pow(10, -volume/20)` scaling.
- **Dependencies:** GLib async queue, GStreamer base source, `gst/audio/audio.h`, math (`sin`, `pow`), shared constants.
- **Integration role:** Non-RTP tone generator path; interoperates with app via custom upstream/both/downstream `dtmf-event`, and bus messages `dtmf-event-processed` / `dtmf-event-dropped`.
- **Risks:**  
  - Accepts events only in `PLAYING`; out-of-state requests are rejected.  
  - Strict start/stop alternation drops duplicates or misordered control events.  
  - If no element clock during timestamp prep, timestamp becomes invalid and stream behavior depends on later flow path.  
  - Abrupt tone boundaries (no envelope) may create clicks.
- **Study notes:** Core logic is in `gst_dtmf_src_create()` state machine plus clock-wait/unlock interaction.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstdtmfsrc.h`
- **Purpose:** Type/API declaration and private instance layout for `dtmfsrc`.
- **Important symbols/config:** `GstDTMFEventType`, `GstDTMFSrcEvent` (`sample`, `packet_count`, `event_number`, `volume`), instance fields for queue, timestamps, clock sync, min timing knobs.
- **Dependencies:** `gst/gst.h`, `gst/base/gstbasesrc.h`.
- **Integration role:** Internal ABI between class init/create/event handlers in `gstdtmfsrc.c`.
- **Risks:** Event payload uses mixed widths (`guint16/guint32/double`); conversions in synthesis/timestamp math deserve scrutiny.
- **Study notes:** Field names map directly to runtime state machine variables in `create`, `unlock`, and state-change paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstrtpdtmfdepay.c`
- **Purpose:** RTP telephone-event depayloader converting RFC2833-like packets into PCM tone audio and emitting `dtmf-event` messages.
- **Important symbols/config:**  
  - Pads: sink `application/x-rtp` with `encoding-name=TELEPHONE-EVENT`; src `audio/x-raw S16 mono`.  
  - Properties: `unit-time` (duration quantization), `max-duration` (cap).  
  - Packet parse: exact 4-byte payload via `GstBitReader` into `GstRTPDTMFPayload`.
- **Dependencies:** `GstRTPBaseDepayload`, `gstrtpbuffer`, `gstbitreader`, audio caps, math synthesis, shared `gstdtmfcommon.h`.
- **Integration role:** Receiver-side complement to `rtpdtmfsrc`; reconstructs tone continuity from cumulative RTP durations (`previous_ts`, `previous_duration`, `sample`).
- **Risks:**  
  - End bit is parsed only via skipped bits; logic relies mostly on timestamp/marker and duration deltas.  
  - Late/duplicate handling is implicit via duration comparisons; edge RTP reorder/jitter behavior is sensitive.  
  - Fixed expectation `payload_len == 4`; nonconforming packets dropped.
- **Study notes:** Review `gst_rtp_dtmf_depay_process()` for first-packet detection and duration-delta math.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstrtpdtmfdepay.h`
- **Purpose:** Type declaration and private state for RTP DTMF depayloader.
- **Important symbols/config:** `GstRtpDTMFDepay` fields `sample`, `previous_ts`, `previous_duration`, `first_gst_ts`, `unit_time`, `max_duration`.
- **Dependencies:** RTP base depayload API, `gstdtmfcommon.h`.
- **Integration role:** Maintains cross-packet decode context needed for incremental tone output and timestamping.
- **Risks:** `previous_duration` is `guint16`; duration clipping/updates must avoid wrap-edge behavior.
- **Study notes:** Header succinctly describes the decode-memory model; implementation is fully in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstrtpdtmfsrc.c`
- **Purpose:** Live RTP DTMF event packet generator (`TELEPHONE-EVENT`) driven by app `dtmf-event` control messages.
- **Important symbols/config:**  
  - Properties: RTP identity/timing (`ssrc`, `pt`, `clock-rate`, `timestamp/seqnum offsets`), `packet-redundancy`, `min-inter-digit-interval`, `min-pulse-duration`.  
  - Event queue model with start/stop/pause sentinel and strict ordering.  
  - RTP payload writer: 4-byte telephone-event payload via `GstBitWriter`; marker only on first packet; redundant first/last packet emission.
- **Dependencies:** `GstBaseSrc`, RTP buffer/bitwriter utilities, GLib async queue, shared common header.
- **Integration role:** Sender-side RFC2833 path; negotiates RTP caps with downstream, timestamps packets from running-time and `clock-rate`, emits processed/dropped bus messages.
- **Risks:**  
  - `gst_rtp_dtmf_src_handle_event()` handles only custom-upstream and does not delegate other event types to parent.  
  - Requires valid clock in create path; missing clock triggers stream error and task pause.  
  - Duration/ptime rounding influences inter-digit timing and may alter perceived cadence.
- **Study notes:** Most behavior is in `gst_rtp_dtmf_src_create()` and `gst_rtp_dtmf_src_negotiate()`; inspect redundancy and stop handling for interoperability tuning.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/gstrtpdtmfsrc.h`
- **Purpose:** Type declarations/private struct for RTP DTMF source.
- **Important symbols/config:** `GstRTPDTMFEventType`, queued `GstRTPDTMFSrcEvent` with optional `GstRTPDTMFPayload*`; instance fields for RTP sequence/timestamp bases, ptime, redundancy, queue/clock state, min timing constraints.
- **Dependencies:** GStreamer base source + RTP buffer, shared `gstdtmfcommon.h`.
- **Integration role:** Defines all mutable stream state used across negotiation, packetization, and lifecycle transitions.
- **Risks:** Multiple coupled state flags (`first_packet`, `last_packet`, `paused`, `dirty`) increase transition complexity; correctness depends on strict update order.
- **Study notes:** Use this header as a map when tracing create/state-change/unlock code paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/dtmf/meson.build`
- **Purpose:** Build wiring for the `dtmf` plugin library.
- **Important symbols/config:** `dtmf_sources`, `dtmf_headers`, docs aggregation into `plugin_sources`, option gate `get_option('dtmf').disabled()`, library target `gstdtmf`.
- **Dependencies:** Links `gstbase_dep`, `gstrtp_dep`, and `libm`; uses shared plugin cflags and install dir.
- **Integration role:** Produces installable plugin binary containing all DTMF elements.
- **Risks:** If option `dtmf` is disabled, subdir exits early and no elements are registered at runtime.
- **Study notes:** Confirms compile-time boundary: all behavior above ships as one plugin artifact.

