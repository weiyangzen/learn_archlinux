# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/inter/gstinteraudiosink.h

Source group: `group-024461-76e730b1494b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstinter.c`
- Purpose: Plugin entrypoint that registers all inter-pipeline elements (`interaudiosrc/sink`, `intersubsrc/sink`, `intervideosrc/sink`).
- Important symbols/config: `plugin_init()`, `GST_PLUGIN_DEFINE(...)`, element registration macros.
- Dependencies: Depends on all element headers and GStreamer plugin API.
- Integration role: Central glue that makes the `inter` plugin discoverable by GStreamer.
- Risks: `ret |= GST_ELEMENT_REGISTER(...)` means plugin init can still return `TRUE` if only some elements register (partial registration acceptance).
- Study notes: Start here to map exported element names to implementation files.

### `gstinteraudiosink.c`
- Purpose: Audio sink side of inter-pipeline bridge; receives audio and writes into shared `GstInterSurface->audio_adapter`.
- Important symbols/config: `channel` property; `input_adapter` staging; `start/stop/set_caps/event/render/query`; latency handling via `audio_latency_time`; pad caps `GST_AUDIO_CAPS_MAKE(GST_AUDIO_FORMATS_ALL)`.
- Dependencies: `GstBaseSink`, `GstAudioInfo`, `GstAdapter`, `GstAudioMeta`, shared surface mutex.
- Integration role: Producer for `interaudiosrc`; enforces buffer/period limits and forwards audio with metadata stripped.
- Risks:  
  - Copies each buffer deeply; potential CPU/memory cost.  
  - EOS flush logic depends on staged adapter state.  
  - Comments indicate race/ownership concern: src can overwrite latency values.  
  - No explicit channel change synchronization while running.
- Study notes: Focus on `render()` buffering math (`buffer_time`, `period_time`, `bpf`) and latency query adjustments.

### `gstinteraudiosink.h`
- Purpose: Type/instance definition for `GstInterAudioSink`.
- Important symbols/config: `GstInterAudioSink` fields (`surface`, `channel`, `input_adapter`, `info`), `GST_ELEMENT_REGISTER_DECLARE(interaudiosink)`.
- Dependencies: `gstbasesink.h`, `gstintersurface.h`.
- Integration role: Shared contract between implementation and plugin registration.
- Risks: Macro typo: `GST_IS_INTER_AUDIO_SINK_CLASS(obj)` uses `klass` internally; likely compile/use bug if macro is referenced.
- Study notes: Struct fields reveal sink keeps local format copy plus shared-surface pointer.

### `gstinteraudiosrc.c`
- Purpose: Audio source side; reads from shared `audio_adapter`, outputs live audio, fills silence when underrun.
- Important symbols/config: Properties `channel`, `buffer-time`, `latency-time`, `period-time`; methods `get_caps/set_caps/start/stop/create/query/fixate`; defaults from `gstintersurface.h`.
- Dependencies: `GstBaseSrc`, `GstAudioInfo`, `GstAdapter`, allocator/memory APIs.
- Integration role: Consumer paired with `interaudiosink`, with dynamic caps following sink-side `audio_info`.
- Risks:  
  - Silent fill may mask producer starvation.  
  - Timestamp offset resets on caps changes; timing discontinuities possible if renegotiations are frequent.  
  - Uses shared surface config that either side can overwrite.
- Study notes: `create()` is key: pulls available frames up to `period_time`, prepends generated silence, sets offsets/PTS/duration, adds audio meta for non-interleaved layout.

### `gstinteraudiosrc.h`
- Purpose: Type/instance definition for `GstInterAudioSrc`.
- Important symbols/config: Runtime state (`n_samples`, `timestamp_offset`, `info`, timing properties).
- Dependencies: `gstbasesrc.h`, `gst/audio/audio.h`, shared surface header.
- Integration role: Exposes fields needed by src lifecycle and timing logic.
- Risks: Same class-macro typo pattern (`GST_IS_INTER_AUDIO_SRC_CLASS(obj)` uses `klass`).
- Study notes: Field layout makes clear this source is stateful across buffer generation.

### `gstintersubsink.c`
- Purpose: Subtitle sink side; stores latest subtitle buffer in shared surface.
- Important symbols/config: `channel` property; text caps `"text/plain"`; `start/stop/render/get_times`.
- Dependencies: `GstBaseSink`, shared surface mutex/buffer.
- Integration role: Producer for `intersubsrc`; “latest-buffer handoff” model (single-slot storage).
- Risks:  
  - Single-buffer overwrite drops intermediate subtitle events if producer is faster than consumer.  
  - No explicit caps negotiation path beyond static sink pad template.
- Study notes: Much simpler than audio/video; primarily shared pointer swap with locking.

### `gstintersubsink.h`
- Purpose: Type/instance definition for subtitle sink.
- Important symbols/config: Fields `surface`, `channel`, `fps_n/fps_d`.
- Dependencies: `gstbasesink.h`, `gstintersurface.h`.
- Integration role: Defines timing-related placeholders used by `get_times()`.
- Risks: Same macro typo class-check (`klass` vs arg name). `sinkpad` field appears unused in shown source.
- Study notes: `fps_*` defaults to 1/1; used only when duration missing.

### `gstintersubsrc.c`
- Purpose: Subtitle source side; reads one shared subtitle buffer or emits 1-byte placeholder buffer when none available.
- Important symbols/config: `channel` property; live source; `create()` uses `sub_buffer` once then clears it.
- Dependencies: `GstBaseSrc`, shared surface mutex.
- Integration role: Consumer paired with `intersubsink` using pull-style polling.
- Risks:  
  - Placeholder dummy buffer (`1` byte, value `0`) may propagate non-semantic data downstream.  
  - Timestamp/duration generation is effectively absent (`#if 0` block), so timing quality depends on incoming buffers.  
  - Single-consume behavior can miss repeat display semantics.
- Study notes: `create()` clears `surface->sub_buffer` immediately after one read; this is an edge-triggered handoff.

### `gstintersubsrc.h`
- Purpose: Type/instance definition for subtitle source.
- Important symbols/config: Fields `rate` and `n_frames` (rate appears unused in active logic).
- Dependencies: `gstbasesrc.h`, `gstintersurface.h`.
- Integration role: Holds per-source counters for offsets/discontinuity flags.
- Risks: Same class-macro typo; potential stale/unused field (`rate`) suggests incomplete timing model.
- Study notes: `n_frames` controls DISCONT flag only; not real subtitle cadence.

### `gstintersurface.c`
- Purpose: Global shared registry of named `GstInterSurface` objects for cross-pipeline exchange.
- Important symbols/config: Global `list` + global `mutex`; `gst_inter_surface_get()` and `_unref()` manage refcount and lifecycle.
- Dependencies: GLib list/mutex/memory, `GstAdapter`, `gst_buffer_replace`.
- Integration role: Core cross-element rendezvous layer keyed by channel name.
- Risks:  
  - Global singleton-like state; mistakes in channel naming create accidental sharing.  
  - Manual refcount under global lock is correct-looking but fragile for future changes.  
  - Deinit clears mutex and frees object while external users must obey refcount discipline strictly.
- Study notes: This file defines the true communication substrate; all media types share one struct.

### `gstintersurface.h`
- Purpose: Shared data structure and defaults for inter plugin communication.
- Important symbols/config: `GstInterSurface` fields for video/audio/subtitle buffers and timing; defaults: `buffer=1s`, `latency=100ms`, `period=25ms`.
- Dependencies: `gstadapter`, `audio`, `video` headers.
- Integration role: ABI-like contract across all inter source/sink implementations.
- Risks: Heterogeneous shared struct increases coupling between media paths; changes can affect all elements.
- Study notes: Important to track which fields are producer-owned vs consumer-read for each media type.

### `gstintervideosink.c`
- Purpose: Video sink side; stores latest video frame plus negotiated `GstVideoInfo` on shared surface.
- Important symbols/config: `channel` property; `set_caps`; `show_frame`; `get_times`.
- Dependencies: `GstVideoSink`, `GstBaseSink`, `GstVideoInfo`, shared surface mutex.
- Integration role: Producer for `intervideosrc` with latest-frame semantics.
- Risks:  
  - Single-frame storage drops historical frames under slow consumer.  
  - Buffer ref replacement is lock-protected, but no queue/backpressure model.
- Study notes: `video_buffer_count` reset to `0` here drives timeout/repeat behavior in source.

### `gstintervideosink.h`
- Purpose: Type/instance definition for video sink.
- Important symbols/config: Fields `surface`, `channel`, `info`.
- Dependencies: `gst/video/video.h`, shared surface header.
- Integration role: Holds local negotiated info mirrored to shared surface.
- Risks: Same `GST_IS_INTER_VIDEO_SINK_CLASS` macro typo (`klass` mismatch).
- Study notes: Minimal state; core behavior lives in `.c`.

### `gstintervideosrc.c`
- Purpose: Video source side; reads shared latest frame, handles renegotiation, emits black frames on timeout/no data.
- Important symbols/config: Properties `channel`, `timeout`; `black_frame` generation in `set_caps`; `create()` handles caps renegotiation and gap marking.
- Dependencies: `GstBaseSrc`, `GstVideoInfo`, `GstVideoConverter`, shared surface.
- Integration role: Consumer paired with `intervideosink`; provides stable live stream even when producer stalls.
- Risks:  
  - Repeated frame/black-frame fallback can hide upstream failure unless GAP flags are monitored.  
  - Caps renegotiation path is complex; negotiation failure returns `NOT_NEGOTIATED`.  
  - Timeout math depends on FPS; unusual caps may affect gap timing.
- Study notes: Key logic is `create()`: detect format change, renegotiate framerate with downstream, choose real/shared frame or black frame, stamp PTS/duration/offset.

### `gstintervideosrc.h`
- Purpose: Type/instance definition for video source.
- Important symbols/config: Fields `timeout`, `info`, `black_frame`, `n_frames`, `timestamp_offset`.
- Dependencies: `gstbasesrc`, `gstvideo`, shared surface header.
- Integration role: Captures stream-generation state and fallback resources.
- Risks: Same class-macro typo pattern in class check macro.
- Study notes: `black_frame` lifecycle is managed in `set_caps`/`stop`; critical for no-input behavior.

### `meson.build`
- Purpose: Build script for `gstinter` plugin library and doc source aggregation.
- Important symbols/config: `inter_sources`, `inter_headers`, `plugin_sources['inter']`; option gate `get_option('inter').disabled()`; library target `gstinter`.
- Dependencies: Links against `gstaudio_dep`, `gstvideo_dep`, `gstbase_dep`; includes `configinc`; uses `gst_plugins_bad_args`.
- Integration role: Registers this directory’s sources into gst-plugins-bad build and install pipeline (`plugins_install_dir`).
- Risks: If `inter` option disabled, subdir exits early (`subdir_done()`), so plugin silently absent unless option checked.
- Study notes: Good map for file inventory and required link deps when porting or isolating this plugin.

