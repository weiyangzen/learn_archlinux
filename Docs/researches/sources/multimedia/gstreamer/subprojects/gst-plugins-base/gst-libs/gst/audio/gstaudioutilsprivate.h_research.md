# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioutilsprivate.h

Source group: `group-024743-3ca34db6c1ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioringbuffer.c`
- **Purpose:** Core `GstAudioRingBuffer` implementation: lifecycle (open/acquire/start/pause/stop/release), segment-based read/write, timing, channel reorder, and optional rate/reverse handling.
- **Important symbols/config:** `GstAudioRingBufferPrivate` (`segdone`, `segbase` as 64-bit atomics), `gst_audio_ring_buffer_parse_caps()`, `wait_segment()`, `default_commit()` macro-driven copy/resample/reverse paths, `set_segdone/get_segdone/get_segbase`.
- **Dependencies:** GLib atomics/locks/conds, `GstAudioInfo`, caps parsing utilities, DSD helpers (`gstdsd.h`) and silence pattern.
- **Integration role:** Shared concurrency/timing abstraction used by `GstAudioBaseSink`/`GstAudioBaseSrc` subclasses and concrete sink/src ringbuffer wrappers.
- **Risks:** Complex lock+atomic state transitions (`waiting`, `may_start`, `flushing`) are deadlock-prone if subclass vfuncs misbehave; commit macros are hard to reason about; fallback atomic path uses global lock and has type inconsistency (`gint64*` getter signature).
- **Study notes:** Track the segment math (`segdone - segbase`, `writeseg/readseg`, `samples_per_seg`) first; then map state transitions (`STOPPED/PAUSED/STARTED/ERROR`) to wakeup paths.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioringbuffer.h`
- **Purpose:** Public API/ABI contract for audio ringbuffers and subclass vfuncs.
- **Important symbols/config:** `GstAudioRingBufferState`, `GstAudioRingBufferFormatType` (includes DSD), `GstAudioRingBufferSpec` with ABI-preserving union and `GST_AUDIO_RING_BUFFER_SPEC_DSD_FORMAT`.
- **Dependencies:** `gst/audio/audio.h`, `gstdsdformat.h`, GLib/GObject type system.
- **Integration role:** Declares all control/data APIs used by audio sources/sinks and subclass implementers.
- **Risks:** Struct fields are partly public and documented “with LOCK/ATOMIC”; misuse in out-of-tree plugins can violate invariants.
- **Study notes:** Treat vfunc table as required implementation checklist for hardware-backed ringbuffers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiosink.c`
- **Purpose:** “Simple” audio sink base class implementation via an internal `GstAudioSinkRingBuffer` worker thread that writes ringbuffer segments to device.
- **Important symbols/config:** Internal subclass `GstAudioSinkRingBuffer`; `audioringbuffer_thread_func()` loop around `prepare_read()` + sink `write`; vfunc bridges (`open/prepare/write/pause/resume/stop/delay`).
- **Dependencies:** `GstAudioRingBuffer`, `GstAudioSinkClass` methods, private thread-priority helpers.
- **Integration role:** Adapts device-facing `GstAudioSinkClass` operations into ringbuffer-driven scheduling required by `GstAudioBaseSink`.
- **Risks:** Thread lifecycle depends on correct `activate()`/`running` signaling; `write()` contract violations (<0 or >left) degrade to warning+segment skip.
- **Study notes:** Read together with `gstaudioringbuffer.c` to understand who owns blocking/wakeup decisions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiosink.h`
- **Purpose:** Public base-class API for sink implementers.
- **Important symbols/config:** `GstAudioSinkClass` vmethods (`open/prepare/unprepare/close/write/delay/reset/pause/resume/stop`) and `GstAudioSinkClassExtension::clear_all`.
- **Dependencies:** `gstaudiobasesink.h`, GObject.
- **Integration role:** Plugin sinks implement these hooks; framework wraps them with thread/ringbuffer scheduling.
- **Risks:** `reset` is deprecated but still used as fallback; partial implementations can cause unblock/flush issues.
- **Study notes:** Minimum robust implementation should provide `pause` and `stop` (not only `reset`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiosrc.c`
- **Purpose:** Simple audio source counterpart with internal thread pulling device data into ringbuffer segments.
- **Important symbols/config:** Internal `GstAudioSrcRingBuffer`; thread loop calls source `read()` then `set_timestamp()` and `advance()`.
- **Dependencies:** `GstAudioSrcClass` vmethods, `GstAudioRingBuffer`, thread-priority helpers.
- **Integration role:** Bridges device capture callbacks into `GstAudioBaseSrc` timing/ringbuffer model.
- **Risks:** Thread creation path notes `FIXME` for failure handling; sync relies on condition variable signaling and running flag.
- **Study notes:** Compare with sink path: source thread is started during `acquire()`, not `activate()`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiosrc.h`
- **Purpose:** Public base-class API for source implementers.
- **Important symbols/config:** `GstAudioSrcClass` vmethods (`open/prepare/unprepare/close/read/delay/reset`).
- **Dependencies:** `gstaudiobasesrc.h`, GObject.
- **Integration role:** Capture plugins implement device access while base classes handle scheduling/timestamps.
- **Risks:** Only `reset` exists (no dedicated pause/stop hooks), so unblocking semantics are coarser than sink side.
- **Study notes:** Ensure `read()` handles short reads and unblocking correctly under reset/stop transitions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiostreamalign.c`
- **Purpose:** Boxed helper for timestamp/sample-position alignment and discontinuity detection.
- **Important symbols/config:** `GstAudioStreamAlign` fields (`next_offset`, `discont_time`, thresholds), `gst_audio_stream_align_process()`.
- **Dependencies:** GStreamer time scaling helpers.
- **Integration role:** Normalizes timestamps/durations for audio streams and flags disconts after tolerance windows.
- **Risks:** Reverse-rate logic is subtle; wrong rate/threshold setup can over/under-detect discontinuities.
- **Study notes:** Focus on `max_sample_diff` and `discont_wait` gating behavior; test forward and reverse separately.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiostreamalign.h`
- **Purpose:** Public API for the stream alignment helper.
- **Important symbols/config:** Constructor/config getters/setters, `mark_discont`, `process`.
- **Dependencies:** `audio-prelude.h`, GStreamer core types.
- **Integration role:** Lightweight utility usable by audio elements that track continuity.
- **Risks:** API accepts signed rate; callers must consistently treat negative as reverse.
- **Study notes:** Output sample position and output timestamp are both authoritative after `process()`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioutilsprivate.c`
- **Purpose:** Internal utilities: proxy-caps negotiation, encoded-audio unit conversion, and thread-priority helpers.
- **Important symbols/config:** `__gst_audio_element_proxy_getcaps()`, `__gst_audio_encoded_audio_convert()`, Win32 AVRT priority setup/restore.
- **Dependencies:** Pad/caps APIs, `GstAudioInfo`, Win32 `avrt.dll` (conditionally).
- **Integration role:** Shared support for audio elements and ringbuffer threads.
- **Risks:** Encoded convert is estimate-based (bytes/samples), so timing can drift for variable bitrate; Windows priority path depends on dynamic symbol loading.
- **Study notes:** Proxy caps intentionally forwards only audio topology fields (`rate/channels/channel-mask`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioutilsprivate.h`
- **Purpose:** Internal declarations for private audio utility functions.
- **Important symbols/config:** Internal-only (`G_GNUC_INTERNAL`) APIs for caps proxy, conversion, thread priority.
- **Dependencies:** GStreamer core/audio headers.
- **Integration role:** Shared private header across audio library implementation files.
- **Risks:** Not public ABI; external use would be unstable.
- **Study notes:** Good map of cross-file utility coupling in this sublibrary.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstdsd.c`
- **Purpose:** DSD support implementation: metadata type, DSD info parsing/serialization, format/layout conversion kernels.
- **Important symbols/config:** `GstDsdPlaneOffsetMeta` registration and safety checks, `GstDsdInfo` boxed type helpers, `gst_dsd_convert()` with 4 layout conversion paths, byte-bit reversal table.
- **Dependencies:** `gstdsdformat`, audio channel-mask utilities, `GstMeta`.
- **Integration role:** Supplies DSD-specific infrastructure used by ringbuffer caps parsing and DSD-capable plugins.
- **Risks:** Conversion index math is intricate; wrong plane offsets can cause overlap/OOB (guarded with checks); heavy per-byte loops may be CPU-expensive.
- **Study notes:** Start with DSD “rate/word-width/layout” semantics comments; they explain why conversion logic differs from PCM.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstdsd.h`
- **Purpose:** Public DSD API and data model.
- **Important symbols/config:** `GST_DSD_MEDIA_TYPE`, DSD rate/silence macros, `GstDsdInfo`, `GstDsdPlaneOffsetMeta`, `gst_dsd_convert()`.
- **Dependencies:** Core audio types and `gstdsdformat.h`.
- **Integration role:** Stable public contract for DSD-aware elements and buffer metadata producers/consumers.
- **Risks:** Header docs are detailed but typo-prone; callers must respect planar offset invariants and byte-count semantics.
- **Study notes:** Key conceptual difference from PCM: DSD “rate” is bytes/sec per channel, and grouping width affects playtime mapping.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstdsdformat.c`
- **Purpose:** String/enum/width conversion helpers for `GstDsdFormat`.
- **Important symbols/config:** `gst_dsd_format_from_string`, `gst_dsd_format_to_string`, `gst_dsd_format_get_width`.
- **Dependencies:** `gstdsdformat.h` only.
- **Integration role:** Canonical mapping used by caps parsing and conversion routines.
- **Risks:** Unknown-format returns (`UNKNOWN`/`NULL`/`0`) must be checked by callers.
- **Study notes:** Small but central validation layer for DSD capability negotiation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstdsdformat.h`
- **Purpose:** Public DSD format enum and helpers.
- **Important symbols/config:** `GstDsdFormat` values, native-endian aliases, `GST_DSD_FORMATS_ALL`.
- **Dependencies:** GStreamer core + audio prelude.
- **Integration role:** Defines allowed DSD grouping formats across the library/API.
- **Risks:** Native-endian aliases are compile-time dependent; string caps should stay explicit to avoid ambiguity.
- **Study notes:** Width/endian are separate concerns from `reversed-bytes` bit order.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/meson.build`
- **Purpose:** Build/install/GIR/pkg-config definition for `gstaudio-1.0`.
- **Important symbols/config:** `audio_src`, public header sets, enum generation (`gnome.mkenums_simple`), ORC generation/fallback, SIMD static libs (`SSE/SSE2/SSE4.1`), shared library and dependency export.
- **Dependencies:** Meson/gnome module, ORC toolchain, gst/base/tag deps, optional SIMD flags.
- **Integration role:** Aggregates all listed audio sources (including DSD and ringbuffer stack) into installable library and introspection artifacts.
- **Risks:** Feature-conditional paths (`have_orcc`, SIMD availability, GIR/static build) can change binary composition and behavior.
- **Study notes:** Use this file as authoritative inventory of what is public header vs internal source.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/streamvolume.c`
- **Purpose:** `GstStreamVolume` interface implementation helpers and volume-format conversion.
- **Important symbols/config:** Interface properties (`volume`, `mute`), getters/setters, `gst_stream_volume_convert_volume()` (linear/cubic/dB).
- **Dependencies:** GObject interface APIs, `math.h` (`pow`, `log10`).
- **Integration role:** Standard control surface for elements exposing stream volume (e.g., sinks/playback bins).
- **Risks:** dB/linear conversions have edge behavior at zero (`log10(0)`); callers should avoid invalid domain inputs.
- **Study notes:** Property values are always stored as linear factor; format conversion is a view-layer concern.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/streamvolume.h`
- **Purpose:** Public interface declaration for stream volume control.
- **Important symbols/config:** `G_DECLARE_INTERFACE`, `GstStreamVolumeFormat`, API for get/set mute and volume conversion.
- **Dependencies:** GObject + audio prelude visibility macros.
- **Integration role:** Public ABI for application-level volume/mute manipulation across compatible elements.
- **Risks:** Interface assumes implementers expose `volume` and `mute` properties correctly.
- **Study notes:** Prefer helper APIs over direct property math when using cubic/dB UI scales.

