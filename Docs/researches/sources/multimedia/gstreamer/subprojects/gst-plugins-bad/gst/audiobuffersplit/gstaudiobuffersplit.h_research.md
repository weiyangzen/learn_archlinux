# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiobuffersplit/gstaudiobuffersplit.h

Source group: `group-024431-b177b6db594b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstaudiobuffersplit.c`
**Purpose**
Implements `audiobuffersplit`, a `GstElement` that takes interleaved raw audio and emits fixed-size chunks (by duration or byte size), while handling discontinuities, segment changes, reverse playback segments, and optional gapless behavior.

**Important symbols / configuration**
- Type/registration:
  - `G_DEFINE_TYPE_WITH_CODE(GstAudioBufferSplit, ...)`
  - `GST_ELEMENT_REGISTER_DEFINE(audiobuffersplit, ...)`
  - `GST_PLUGIN_DEFINE(...)`
- Pads/caps:
  - Always-present `sink` and `src` pads, both constrained to `GST_AUDIO_CAPS_MAKE(GST_AUDIO_FORMATS_ALL), layout=interleaved`.
- Key properties:
  - `output-buffer-duration` (fraction, default `1/50` sec)
  - `output-buffer-size` (bytes; overrides duration when non-zero)
  - `alignment-threshold`, `discont-wait` (forwarded into `GstAudioStreamAlign`)
  - `strict-buffer-size` (drop undersized tail at EOS/discont)
  - `gapless` + `max-silence-time` (silence insertion/drop strategy vs emitting discont)
- Core routines:
  - `gst_audio_buffer_split_update_samples_per_buffer()`
  - `gst_audio_buffer_split_output()`
  - `gst_audio_buffer_split_handle_discont()`
  - `gst_audio_buffer_split_sink_chain()`
  - `gst_audio_buffer_split_sink_event()`
  - `gst_audio_buffer_split_src_query()` (latency query adjustment)

**Dependencies**
- GStreamer core (`gst/gst.h`), base (`GstAdapter`), audio (`GstAudioInfo`, `GstAudioStreamAlign`, audio buffer clip/truncate helpers).
- Relies on segment/time conversions (`gst_segment_to_running_time`, `gst_util_uint64_scale`) for timestamping and discontinuity math.

**Integration role**
- Plugin in `gst-plugins-bad` audio path for downstream elements that require uniform buffer sizing.
- Adds buffering latency equal to configured output duration; exposes that via LATENCY query.
- Handles CAPS, SEGMENT, EOS/SEGMENT_DONE, FLUSH_STOP, GAP events with internal adapter flushing/output behavior.

**Risks / edge cases**
- Timing/sample rounding is managed via `error_per_buffer` and `accumulated_error`; incorrect config can still produce subtle drift perceptions.
- `output-buffer-size` converted to sample count via `bpf`; non-multiples effectively quantize to sample boundaries.
- Gapless mode can insert potentially large silence unless bounded by `max-silence-time`; if exceeded, falls back to discontinuity semantics.
- Reverse-segment path copies/reverses sample payload; correctness depends on `bps/channels` handling and clipped segment math.
- Not negotiated (`GST_FLOW_NOT_NEGOTIATED`) if format/rate info or computed `samples_per_buffer` is unavailable/zero.

**Study notes**
- Read `gst_audio_buffer_split_handle_discont()` first: it defines behavioral policy (reset vs gapless fill/drop).
- Then trace `sink_chain -> adapter push -> output` for steady-state chunking/timestamp generation.
- Event handling (`SEGMENT`, `GAP`, `EOS`) is where most integration subtleties live.

---

## `gstaudiobuffersplit.h`
**Purpose**
Declares the `GstAudioBufferSplit` instance/class structures, type macros, and plugin registration declaration.

**Important symbols / configuration**
- GObject/GStreamer type macros: `GST_TYPE_AUDIO_BUFFER_SPLIT`, cast/check helpers.
- `struct _GstAudioBufferSplit` fields group into:
  - Pads: `srcpad`, `sinkpad`
  - Config properties: duration fraction, `output_buffer_size`, `strict_buffer_size`, `gapless`, `max_silence_time`
  - Runtime state: `in_segment/out_segment`, seqnum/pending/reversed flags, `GstAudioInfo`
  - Buffering/timing internals: `GstAdapter`, `GstAudioStreamAlign`, `resync_pts/resync_rt`, `current_offset`, `drop_samples`, sample/error accumulators.
- API surface:
  - `GType gst_audio_buffer_split_get_type(void);`
  - `GST_ELEMENT_REGISTER_DECLARE(audiobuffersplit);`

**Dependencies**
- Includes `gst/gst.h`, `gst/base/base.h`, `gst/audio/audio.h`.

**Integration role**
- Internal plugin header for element implementation and registration wiring.
- Encodes all mutable runtime state used by chain/event/query paths in the `.c`.

**Risks / edge cases**
- `current_offset` is `guint64` but used with sentinel `-1`; behavior relies on wrap semantics and consistent comparisons in C.
- Struct exposes many mutable fields; thread-safety depends on disciplined locking in implementation.

**Study notes**
- Use this header as a field map while reading `.c` to understand state transitions across lifecycle/events.
- Focus on which fields are lock-protected vs plain access.

---

## `meson.build`
**Purpose**
Build script for the `audiobuffersplit` plugin library in `gst-plugins-bad`.

**Important symbols / configuration**
- Source/header lists:
  - `audiobuffersplit_sources = ['gstaudiobuffersplit.c']`
  - `audiobuffersplit_headers = ['gstaudiobuffersplit.h']`
- Documentation/source indexing:
  - Populates `plugin_sources += { 'audiobuffersplit': pathsep.join(doc_sources) }`
- Feature gate:
  - `if get_option('audiobuffersplit').disabled() subdir_done() endif`
- Library target:
  - `library('gstaudiobuffersplit', ...)`
  - Dependencies: `gstbase_dep`, `gstaudio_dep`
  - Install: `true`, to `plugins_install_dir`
  - Added to global `plugins` list.

**Dependencies**
- Meson options/env from parent project (`gst_plugins_bad_args`, `configinc`, `plugins_install_dir`, dependency objects).

**Integration role**
- Controls whether this element is compiled and installed as a loadable GStreamer plugin module.
- Registers doc source paths for plugin metadata tooling.

**Risks / edge cases**
- If Meson option `audiobuffersplit` is disabled, feature disappears entirely at build time.
- Dependency/link issues would surface here first (missing `gstbase`/`gstaudio`).

**Study notes**
- Confirm parent `meson_options.txt` for default enablement and packaging expectations.
- Track this target in overall plugin bundle composition (`plugins += [...]`).

