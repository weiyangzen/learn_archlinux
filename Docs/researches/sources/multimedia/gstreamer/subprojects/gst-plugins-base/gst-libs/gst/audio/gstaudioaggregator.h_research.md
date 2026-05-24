# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioaggregator.h

Source group: `group-024740-d5e084b75658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioaggregator.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioaggregator.h)
- **Purpose:** Declares audio aggregation base types built on `GstAggregator`: `GstAudioAggregator`, per-sink-pad `GstAudioAggregatorPad`, and conversion-capable `GstAudioAggregatorConvertPad`.
- **Important symbols/config:** Pad `info` (`GstAudioInfo`, read-only under object lock), aggregator `current_caps`, vfuncs `create_output_buffer`, `aggregate_one_buffer`, pad vfuncs `convert_buffer` and `update_conversion_info`, helpers `gst_audio_aggregator_set_sink_caps()` and `gst_audio_aggregator_has_current_output_buffer()`.
- **Dependencies:** `gst/base/gstaggregator.h`, `gst/audio/audio.h`, GObject type system macros.
- **Integration role:** Core ABI contract for mixers/combiners in gst-audio; subclasses implement frame-wise mixing and optional per-pad format conversion.
- **Risks:** Frame units in `aggregate_one_buffer` offsets must match negotiated format exactly; lock discipline around pad `info` is mandatory; subclass vfunc misimplementation can silently desync/mix incorrectly.
- **Study notes:** Track how subclasses override pad class methods vs aggregator class methods; pay attention to `Since: 1.14` API boundaries.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesink.c)
- **Purpose:** Implements `GstAudioBaseSink` runtime: ringbuffer lifecycle, rendering, timestamp clipping/alignment, clock provision, and clock-slaving strategies.
- **Important symbols/config:** Properties `buffer-time`, `latency-time`, `provide-clock`, `slave-method`, `can-activate-pull`, `drift-tolerance`, `alignment-threshold`, `discont-wait`; private sync state (`avg_skew`, `last_align`, `sync_latency`, `eos_time`); slaving paths (`RESAMPLE`, `SKEW`, `NONE`, `CUSTOM`).
- **Dependencies:** `GstBaseSink`, `GstAudioRingBuffer`, `GstAudioClock`, segment/timestamp APIs, `gst_clock_*` calibration APIs.
- **Integration role:** Shared engine for concrete audio sinks; subclasses mainly supply ringbuffer implementation (`create_ringbuffer`) and optional payload transform.
- **Risks:** Complex lock/unlock paths and atomic flags around EOS/preroll can race if subclass/device callbacks behave unexpectedly; mixed microsecond/nanosecond properties and conversions are easy to misuse; discontinuity/alignment heuristics can cause audible jumps if thresholds are poorly tuned.
- **Study notes:** Follow state machine (`NULL->READY->PAUSED->PLAYING`) and `render()` path; understand where slaving adjusts clock calibration vs where alignment adjusts sample positions.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesink.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesink.h)
- **Purpose:** Public API/ABI for `GstAudioBaseSink`.
- **Important symbols/config:** Enums `GstAudioBaseSinkSlaveMethod`, `GstAudioBaseSinkDiscontReason`; callback typedef `GstAudioBaseSinkCustomSlavingCallback`; class vfuncs `create_ringbuffer` and `payload`; runtime fields (`ringbuffer`, `buffer_time`, `latency_time`, `next_sample`, `provided_clock`).
- **Dependencies:** `gst/audio/audio.h`, `gst/base/gstbasesink.h`, GObject type system.
- **Integration role:** Contract for sink subclasses and apps configuring slaving/clock behavior.
- **Risks:** Callback contract is subtle (`requested_skew` may be `NULL` on discontinuity); incorrect ringbuffer ownership or clock expectations in subclasses can break synchronization.
- **Study notes:** Read header + `gstaudiobasesink.c` together; header describes “what,” C file defines “when/how.”

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesrc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesrc.c)
- **Purpose:** Implements `GstAudioBaseSrc` capture loop: ringbuffer setup/readout, buffer timestamping, optional slaving against external clock, and state/error handling.
- **Important symbols/config:** Properties include requested and actual buffer/latency times; slave methods (`RESAMPLE`, `RE_TIMESTAMP`, `SKEW`, `NONE`); `create()` does sequential reads, sets `PTS/DURATION/OFFSET`, flags `DISCONT` on dropped samples.
- **Dependencies:** `GstPushSrc`/`GstBaseSrc`, `GstAudioRingBuffer`, `GstAudioClock`, scheduler/query/event base APIs.
- **Integration role:** Base implementation used by hardware capture sources; subclasses provide ringbuffer creation/device backend.
- **Risks:** Strict sequential offset requirement in pull mode; dropped-sample path indicates downstream backpressure; slaving behavior is nontrivial and affects timestamp quality under drift.
- **Study notes:** Key path is `setcaps()` (ringbuffer spec) then `create()` (read loop + timestamp policy); inspect `post_message()` for ringbuffer error propagation behavior.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesrc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiobasesrc.h)
- **Purpose:** Public API/ABI for `GstAudioBaseSrc`.
- **Important symbols/config:** `GstAudioBaseSrcSlaveMethod` enum (incl. alias `GST_AUDIO_BASE_SRC_SLAVE_RETIMESTAMP`), class vfunc `create_ringbuffer`, instance fields (`ringbuffer`, timing params, `next_sample`, `clock`), provide-clock and slave-method setters/getters.
- **Dependencies:** `gst/base/gstpushsrc.h`, gst-audio core headers.
- **Integration role:** Defines extension points for concrete capture sources.
- **Risks:** Time fields are documented as required buffer/latency but actual negotiated values may differ; users should check actual properties from C implementation.
- **Study notes:** Pair with `gstaudiobasesrc.c` for property semantics and state transitions.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiocdsrc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiocdsrc.c)
- **Purpose:** Base class for CDDA sources with track-aware formats, seeks, TOC/tags, disc ID computation, URI handling, and sector-by-sector push output.
- **Important symbols/config:** Custom formats `track` and `sector`; caps fixed to 44.1kHz stereo S16 interleaved; mode property (`NORMAL` per-track stream vs `CONTINUOUS` full-disc stream); mandatory subclass hooks `open`, `close`, `read_sector`.
- **Dependencies:** `GstPushSrc`, gst-tag (CDDB/MusicBrainz tags), URI handler interface, TOC/event/query/seek APIs.
- **Integration role:** High-level logic shared by platform/device-specific CD readers; subclass only supplies physical I/O and track discovery via `gst_audio_cd_src_add_track()`.
- **Risks:** TODO notes indicate unresolved mixed-mode CDDB behavior; URI parsing and track constraints can fail hard on invalid inputs; non-audio tracks are sorted away after discid calculations, so track list semantics differ before/after `start()`.
- **Study notes:** Lifecycle: subclass `open()` adds tracks -> base computes IDs/tags/TOC -> `create()` reads sectors and updates track events/duration.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiocdsrc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiocdsrc.h)
- **Purpose:** Public/derived-class API for Audio CD source base class.
- **Important symbols/config:** `GstAudioCdSrcMode`, `GstAudioCdSrcTrack` struct (track number/LBA start/end/audio flag/tags), class hooks `open/close/read_sector`, helper API `gst_audio_cd_src_add_track()`.
- **Dependencies:** `gstpushsrc`, gst-audio types, tag list ownership conventions.
- **Integration role:** Defines how low-level CD plugins hand TOC/track metadata to shared base logic.
- **Risks:** `GstAudioCdSrcTrack` is shallow-copied and tag ownership is transferred; misuse can leak or double-free tags.
- **Study notes:** Header comments clarify intended subclass-only usage; apps should consume TOC/tags rather than internal track structs.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioclock.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioclock.c)
- **Purpose:** Implements `GstAudioClock`, a callback-driven clock wrapper with monotonic enforcement and adjustable offset.
- **Important symbols/config:** Core fields `func`, `user_data`, `last_time`, `time_offset`; APIs `gst_audio_clock_new`, `reset`, `get_time`, `adjust`, `invalidate`; internal `get_internal_time` clamps non-monotonic regressions.
- **Dependencies:** Inherits `GstSystemClock`, uses `GstClock` virtual `get_internal_time`.
- **Integration role:** Used by audio base source/sink classes as device-rate clocks and for clock slaving/calibration.
- **Risks:** If callback intermittently returns `GST_CLOCK_TIME_NONE`, clock reuses previous time (can mask backend stalls); offset/reset misuse can produce large jumps if caller assumptions are wrong.
- **Study notes:** Distinguish `gst_audio_clock_get_time()` (raw callback domain) vs internal-time path (offset+monotonic domain).

## FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioclock.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioclock.h)
- **Purpose:** Public declaration of `GstAudioClock` type and API.
- **Important symbols/config:** `GstAudioClockGetTimeFunc` contract, struct fields (protected callback/user data; private `last_time`/`time_offset`), exported helpers for creation/reset/adjust/invalidate.
- **Dependencies:** `gst/gstsystemclock.h`, core GStreamer type system.
- **Integration role:** Stable interface for elements needing custom audio-device-backed clocks.
- **Risks:** Callback implementers must return consistent units (`GstClockTime`) and thread-safe results; invalid user_data requires explicit `invalidate`/lifecycle care.
- **Study notes:** This header is small; most behavioral nuance is in `gstaudioclock.c` monotonic and offset logic.

