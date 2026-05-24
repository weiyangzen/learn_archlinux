# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiolatency/gstaudiolatency.h

Source group: `group-024433-58140753c37c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiolatency/gstaudiolatency.c`

**Purpose**
Implements `audiolatency`, a `GstBin`-based measurement element that emits periodic audio ticks via an internal `audiotestsrc` and measures loopback delay when matching waveform peaks return on the sink pad. Reports last/average latency in microseconds.

**Important symbols / configuration**
- Type/registration:
  - `G_DEFINE_TYPE_WITH_CODE (GstAudioLatency, ..., GST_TYPE_BIN)`
  - `GST_ELEMENT_REGISTER_DEFINE (audiolatency, ...)`
  - `GST_PLUGIN_DEFINE (...)`
- Caps contract: `AUDIOLATENCY_CAPS` fixed to `audio/x-raw`, `F32LE`, interleaved, any rate/channels.
- Properties:
  - `print-latency` (`bool`, RW): prints ms to stdout.
  - `last-latency` (`int64`, R): last measured value, bounded to `G_USEC_PER_SEC`.
  - `average-latency` (`int64`, R): running avg over 5 values.
  - `samplesperbuffer` (`int`, RW): forwarded to internal `audiotestsrc`.
- Core logic:
  - `buffer_has_wave()`: maps buffer memory, reads float samples, detects threshold `ABS(sample) > 0.7`, computes intra-buffer offset.
  - `gst_audiolatency_src_probe_buffer()`: captures send timestamp (`g_get_monotonic_time`) near detected tick.
  - `gst_audiolatency_sink_chain()`: detects returned tick and computes `recv_pts - send_pts`.
  - `gst_audiolatency_set_latency()`: ring-buffer update + element message `"latency"` with `last-latency` and `average-latency`.
- Event/query behavior:
  - Upstream latency query/event forwarding from source probe to sink peer.
  - Sink event handler drops `STREAM_START`, `CAPS`, `SEGMENT` (internal source emits its own).

**Dependencies**
- GStreamer core APIs: pads, probes, buffers/memory map, events/queries, plugin registration.
- `gstbase_dep` at build level; runtime relies on `audiotestsrc` factory.
- GLib timing/threading primitives (`g_get_monotonic_time`, object lock macros).

**Integration role**
Acts as an inline diagnostic element in audio pipelines; creates its own source stream while also consuming external return audio on sink. Suitable for physical/virtual loopback setups and for programmatic monitoring via properties or bus element messages.

**Risks / caveats**
- Measurement window limited by 1 Hz tick cadence; only latencies < 1s are meaningful (also reflected by property bounds).
- Heuristic detection (`>0.7`, single-channel scan starting at index 1) may fail under low gain/noise/distortion/channel layout surprises.
- Uses wall-clock monotonic timestamps plus estimated intra-buffer offsets; scheduling jitter and buffering can bias results.
- Mixed integer types: header stores `latencies` as `gint` while API uses `gint64`; practical values are small but type mismatch is notable.
- Drops some sink events intentionally; unusual downstream expectations may need inspection.

**Study notes**
- Understand this as a self-contained `GstBin` with ghosted src + manual sink chain, not a simple transform.
- Key data path: internal test tone generation -> external audio path -> sink waveform match.
- For consumers, bus message `"latency"` is the robust interface; property polling should be low frequency (about once per second).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiolatency/gstaudiolatency.h`

**Purpose**
Declares the `GstAudioLatency` type, instance/class structs, and plugin registration symbol for the audiolatency element.

**Important symbols / configuration**
- GObject/GStreamer type macros (`GST_TYPE_AUDIOLATENCY`, cast/check helpers).
- `GST_AUDIOLATENCY_NUM_LATENCIES 5`: ring-buffer length for running average.
- Instance state fields:
  - Pads: `sinkpad`, `srcpad`
  - Internal source: `audiosrc`
  - Measurement state: `send_pts`, `recv_pts`, `next_latency_idx`, `latencies[]`
  - Property-backed fields: `print_latency`, `samples_per_buffer`
- Public declarations:
  - `GType gst_audiolatency_get_type (void);`
  - `GST_ELEMENT_REGISTER_DECLARE (audiolatency);`

**Dependencies**
- Only `gst/gst.h` from public header side; no external custom headers.

**Integration role**
Defines ABI/layout contract used by `gstaudiolatency.c` and plugin loader registration. Exposes enough for type system integration while keeping behavior in `.c`.

**Risks / caveats**
- `latencies` typed as `gint` though calculations/messages use `gint64`; potential precision/range inconsistency if expanded beyond current bounds.
- Struct is concrete (not private), so ABI-sensitive changes require care.

**Study notes**
- Map each struct field directly to lifecycle in `.c` to track thread-safety and measurement correctness.
- `NUM_LATENCIES=5` is semantic behavior (running average scope), not just storage detail.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiolatency/meson.build`

**Purpose**
Builds and installs the audiolatency plugin shared library and registers source/header paths for plugin documentation/source indexing.

**Important symbols / configuration**
- Source/header lists:
  - `audiolatency_sources = ['gstaudiolatency.c']`
  - `audiolatency_headers = ['gstaudiolatency.h']`
- `plugin_sources += { 'audiolatency': pathsep.join(doc_sources) }` for metadata/doc tooling.
- Feature gate:
  - `if get_option('audiolatency').disabled() subdir_done() endif`
- Library target:
  - `library('gstaudiolatency', ..., dependencies : [gstbase_dep], install_dir : plugins_install_dir)`
  - Appended to `plugins` list.

**Dependencies**
- Meson project globals: `gst_plugins_bad_args`, `configinc`, `gstbase_dep`, `plugins_install_dir`, `plugins` accumulator.
- Build option `audiolatency` controls inclusion.

**Integration role**
Hooks this element into gst-plugins-bad modular build so it is built/installed as a loadable GStreamer plugin when enabled.

**Risks / caveats**
- Misconfigured `audiolatency` option silently excludes plugin.
- Depends on project-wide vars being defined in parent Meson scope; refactors there can break subdir build.

**Study notes**
- For packaging/debugging “element missing” issues, check this option gate first, then plugin install path/load path.

