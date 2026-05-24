# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/subenc/gstwebvttenc.h

Source group: `group-024498-dc3d0fea21ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/subenc/gstsrtenc.c`

- **Purpose**: Implements `srtenc`, a GStreamer element that converts raw text subtitle buffers (`text/x-raw`, `pango-markup|utf8`) into SubRip/SRT payload buffers (`application/x-subtitle`).
- **Important symbols/configuration**:
  - `G_DEFINE_TYPE (GstSrtEnc, ...)`, `GST_ELEMENT_REGISTER_DEFINE (srtenc, ...)`.
  - Pad templates: fixed sink/src caps via `sink_template` and `src_template`.
  - Properties: `timestamp` and `duration` (`gint64`, controllable at runtime with `GST_PARAM_CONTROLLABLE`).
  - Core flow: `gst_srt_enc_chain()` builds numbered SRT stanzas and pushes rewritten buffers.
- **Dependencies**: GStreamer core (`gst/gst.h` via header), GLib `GString`, buffer map/unmap APIs, pad/event/state hooks.
- **Integration role**: Stateless-ish encoder in subtitle pipelines; receives text buffers, emits SRT-formatted buffers, registered by the `subenc` plugin.
- **Risks / edge cases**:
  - No guard for invalid/missing `GST_BUFFER_PTS`; operations on `GST_CLOCK_TIME_NONE` can produce invalid large timestamps.
  - `timestamp` is signed but added to `GstClockTime` (unsigned), so negative offsets can underflow/wrap.
  - `counter` resets only on `PAUSED->READY`; behavior depends on pipeline lifecycle.
  - Incoming text is copied as-is (no normalization/escaping), so malformed input remains malformed output.
- **Study notes**: Good reference for minimal pad-based “formatting encoder” pattern (chain+event+state transition) without `GstBaseTransform`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/subenc/gstsrtenc.h`

- **Purpose**: Declares `GstSrtEnc` type, class, instance layout, and registration hook.
- **Important symbols/configuration**:
  - Type macros: `GST_TYPE_SRT_ENC`, `GST_SRT_ENC`, `GST_IS_SRT_ENC`, etc.
  - Instance fields: `sinkpad`, `srcpad`, `timestamp`, `duration`, `counter`.
  - `GST_ELEMENT_REGISTER_DECLARE (srtenc)` for plugin-level registration.
- **Dependencies**: `gst/gst.h`, GObject type system macros.
- **Integration role**: Public internal header used by `gstsrtenc.c` and plugin registration unit.
- **Risks**: Struct exposes mutable fields directly (typical for internal plugin code, but less encapsulated).
- **Study notes**: Mirrors classic GStreamer 1.x element header style for non-`GstBase*` elements.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/subenc/gstsubenc.c`

- **Purpose**: Plugin entrypoint that registers subtitle encoder elements in this module.
- **Important symbols/configuration**:
  - `plugin_init()` calls `GST_ELEMENT_REGISTER (srtenc, plugin)` and `GST_ELEMENT_REGISTER (webvttenc, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` publishes plugin metadata (`subenc`, description, version/license/package fields).
- **Dependencies**: Element registration declarations from `gstsrtenc.h` and `gstwebvttenc.h`; GStreamer plugin loader ABI.
- **Integration role**: Glue layer that makes both encoders discoverable to GStreamer (`gst-inspect`, autoplugging/manual pipelines).
- **Risks**:
  - Uses `ret |= ...` with `gboolean`; works, but less explicit than checking each registration and logging failures.
- **Study notes**: Minimal multi-element plugin pattern.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/subenc/gstwebvttenc.c`

- **Purpose**: Implements `webvttenc`, converting raw text subtitle buffers to WebVTT (`application/x-subtitle-vtt`).
- **Important symbols/configuration**:
  - `GST_ELEMENT_REGISTER_DEFINE (webvttenc, ...)`.
  - Pad caps: sink `text/x-raw` (utf8/pango-markup), src `application/x-subtitle-vtt`.
  - Properties: same offset model as SRT (`timestamp`, `duration`).
  - `gst_webvtt_enc_chain()` prepends `WEBVTT\n\n` once, then writes cue timing lines with `HH:MM:SS.mmm`.
- **Dependencies**: Same GStreamer/GLib primitives as SRT encoder.
- **Integration role**: Parallel encoder option under same plugin; output suitable for VTT-aware muxers/consumers.
- **Risks / edge cases**:
  - `pushed_header` is not reset in `gst_webvtt_enc_reset()`; after state cycling, header may be omitted on subsequent runs.
  - `counter` is reset/increment infrastructure but not used in emitted cues (dead/legacy field).
  - Same timestamp validity and signed/unsigned offset risks as `srtenc`.
  - Input text is passed through verbatim; no cue-id/setting handling.
- **Study notes**: Compare with `srtenc` to see format-specific differences (header injection + timestamp punctuation).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/subenc/gstwebvttenc.h`

- **Purpose**: Declares `GstWebvttEnc` type and instance/class structures.
- **Important symbols/configuration**:
  - Type/check/cast macros for `GST_TYPE_WEBVTT_ENC`.
  - Instance fields include `pushed_header`, `timestamp`, `duration`, `counter`, and pads.
  - `GST_ELEMENT_REGISTER_DECLARE (webvttenc)`.
- **Dependencies**: `gst/gst.h`, GObject runtime type system.
- **Integration role**: Shared contract between implementation and plugin initializer.
- **Risks**: Like SRT header, internal state is openly mutable; correctness depends on implementation lifecycle handling.
- **Study notes**: `pushed_header` field is key to one-time file preamble behavior.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/subenc/meson.build`

- **Purpose**: Build definition for the `subenc` plugin shared library.
- **Important symbols/configuration**:
  - Source set: `gstsrtenc.c`, `gstsubenc.c`, `gstwebvttenc.c`.
  - Header list for docs indexing and plugin source map metadata (`plugin_sources += {'subenc': ...}`).
  - Feature gate: `if get_option('subenc').disabled() subdir_done()`.
  - Library target: `library('gstsubenc', ..., dependencies: [gstbase_dep], install_dir: plugins_install_dir)`.
- **Dependencies**: Meson build system, `gstbase_dep`, shared build args (`gst_plugins_bad_args`) and config include dir (`configinc`).
- **Integration role**: Hooks this module into gst-plugins-bad build/install pipeline and plugin discovery path.
- **Risks**:
  - Depends on external option wiring (`subenc` option defined elsewhere); misconfiguration silently skips build.
- **Study notes**: Standard gst-plugins-bad per-subdir Meson pattern with optional plugin toggling.

