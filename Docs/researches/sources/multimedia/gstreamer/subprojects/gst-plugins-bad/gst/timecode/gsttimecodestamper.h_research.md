# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/timecode/gsttimecodestamper.h

Source group: `group-024501-1989751607b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/timecode/gstavwait.c`
- **Purpose:** Implements `avwait`, a 2-in/2-out A/V gate that drops or clips buffers until a start condition (timecode, running-time, or first video frame) and optionally until an end condition.
- **Important symbols/config:** `GstAvWaitMode` (`MODE_TIMECODE`, `MODE_RUNNING_TIME`, `MODE_VIDEO_FIRST`); properties `target-timecode(-string)`, `target-running-time`, `end-timecode`, `end-running-time`, `recording`, `mode`; status message `"avwait-status"` with `dropping` and `running-time`.
- **State model:** Uses shared timing state (`running_time_to_wait_for`, `audio_running_time_to_wait_for`, `*_to_end_at`), EOS/flush/shutdown flags, and `must_send_end_message` bitflags to coordinate exactly when “recording stopped” is announced.
- **Concurrency/dependencies:** Heavy cross-thread coordination via `GMutex` + `GCond` between audio/video chain functions; depends on `gst`, `gstaudio`, `gstvideo`, segment conversion APIs, `GstVideoTimeCodeMeta`, and audio clipping (`gst_audio_buffer_clip`).
- **Integration role:** Core runtime behavior for synchronized start/stop capture windows; intended to sit between decoded raw A/V branches and downstream sinks/encoders.
- **Risks:** Complex lock/condition logic can deadlock or race under unusual EOS/flush/property-toggle timing; strict requirement for valid TIME segments/timestamps; timecode-string parsing accepts numeric fields without explicit range validation; start/end behavior when properties change mid-stream is subtle.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/timecode/gstavwait.h`
- **Purpose:** Declares `GstAvWait` element type and full internal state layout.
- **Important symbols/config:** Public mode enum `GstAvWaitMode`; type macros; registration declaration `GST_ELEMENT_REGISTER_DECLARE (avwait)`.
- **State highlights:** Separate video vs audio start/end running-time targets, segment tracking (`asegment`, `vsegment`), last seen video timecode/time, recording and drop flags, and synchronization primitives (`mutex`, `cond`, `audio_cond`).
- **Dependencies:** `gst/gst.h`, `gst/audio/audio.h`, `gst/video/video.h`.
- **Integration role:** Shared contract between implementation and plugin registration; reveals threading model and timing invariants used by `gstavwait.c`.
- **Risks/study notes:** Internal struct is dense and mutable across threads; when modifying behavior, preserve lock discipline around all timing and flag fields.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/timecode/gsttimecodestamper.c`
- **Purpose:** Implements `timecodestamper`, an in-place video transform that adds/replaces `GstVideoTimeCodeMeta` using selectable sources.
- **Important symbols/config:** Source enum includes `internal`, `zero`, `last-known`, `ltc`, `rtc`, `running-time`, `ancillary-meta`; set policy enum `never/keep/always`; properties for resync/timeouts/drop-frame/scaling/offset/message-posting and LTC/RTC tuning.
- **Core behavior:** Tracks internal/upstream/ancillary/RTC (and optional LTC) counters, updates per frame, handles seek-triggered reset, framerate changes, drop-frame flags, optional metadata replacement, and optional element messages carrying current timecode info.
- **LTC path (`#if HAVE_LTC`):** Adds request pad `ltc_sink`, decodes LTC audio (`ltc_decoder_*`), queues timestamped decoded timecodes, synchronizes video with LTC using mutex/conds and extra latency, and reports downstream latency impact.
- **Ancillary path:** Parses ST12-2/ST12-3 payload from `GstAncillaryMeta`, optionally filtered by `ancillary-meta-locations` (`line:offset` list).
- **Dependencies:** `gstbase`, `gstvideo`, `gstaudio`, GLib date/time, optional `libltc`.
- **Integration role:** Source-of-truth timecode injector for downstream components (including `avwait` in timecode mode).
- **Risks:** Very high complexity around lock domains (`GST_OBJECT_LOCK` vs `mutex`) and live/non-live timing; invalid caps/framerate or missing PTS are hard errors; ancillary location parser fails closed on malformed strings; LTC behavior changes materially with compile-time `HAVE_LTC`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/timecode/gsttimecodestamper.h`
- **Purpose:** Declares `GstTimeCodeStamper` API, enums, and internal state.
- **Important symbols/config:** `GstTimeCodeStamperSource`, `GstTimeCodeStamperSet`; type macros and registration declaration; compile-time LTC extension fields under `#if HAVE_LTC`.
- **State highlights:** Property-backed controls (timeouts, drift, scaling, offsets), tracked timecodes (`internal`, `last`, `last_anc`, `rtc`, optional `ltc_internal`), seek bookkeeping, framerate/interlace state, and LTC synchronization/latency members.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`, `gst/audio/audio.h`, optional `ltc.h`.
- **Integration role:** Defines the transform’s configuration and threading contract used by `gsttimecodestamper.c`.
- **Risks/study notes:** Many fields are “protected by object lock” vs “protected by mutex”; maintaining that separation is critical when extending code paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/timecode/meson.build`
- **Purpose:** Build definition for the `timecode` plugin library (`gsttimecode`) and docs source aggregation.
- **Important symbols/config:** `timecode_sources` includes `plugin.c`, `gsttimecodestamper.c`, `gstavwait.c`; conditional feature option `timecode`; optional `ltc` dependency sets `HAVE_LTC` in `cdata`.
- **Dependencies:** Mandatory `gstbase_dep`, `gstaudio_dep`, `gstvideo_dep`; optional `ltc >= 1.1.4`.
- **Integration role:** Controls whether LTC functionality is compiled in and links required libs; installs plugin into `plugins_install_dir`.
- **Risks:** Behavioral surface differs significantly between `HAVE_LTC=0/1`, so runtime capabilities depend on build environment and dependency availability.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/timecode/plugin.c`
- **Purpose:** Plugin entry point registering `timecodestamper` and `avwait` elements.
- **Important symbols/config:** `plugin_init`, `GST_ELEMENT_REGISTER(...)`, `GST_PLUGIN_DEFINE(...)` metadata for plugin `timecode`.
- **Dependencies:** Includes both element headers; depends on GStreamer plugin registration macros.
- **Integration role:** Wiring layer that exposes both elements to the GStreamer registry.
- **Risks/study notes:** `ret` uses `|=` starting from `FALSE`, so plugin init returns success if *any* registration succeeds (not strictly “all must succeed”); if one element fails registration, partial plugin availability is possible.

