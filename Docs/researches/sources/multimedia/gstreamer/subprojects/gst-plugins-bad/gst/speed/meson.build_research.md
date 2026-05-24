# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/speed/meson.build

Source group: `group-024497-d44a88b9ee00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/speed/gstspeed.c`

**Purpose**
- Implements `speed` GStreamer element: an audio raw-stream speed/pitch effect via simple resampling/interpolation.
- Header comment explicitly marks it as legacy/not recommended (prefer `pitch` or rate-based seek).

**Important symbols / behavior**
- Type/registration: `G_DEFINE_TYPE (GstSpeed, gst_speed, GST_TYPE_ELEMENT)`, `GST_PLUGIN_DEFINE(...)`.
- Property: `speed` (`0.1` to `40.0`, default `1.0`), stored in `filter->speed`.
- Pads/caps:
- `sink` and `src` always pads.
- Caps limited to `audio/x-raw` formats `F32` and `S16`, arbitrary rate/channels.
- Core processing:
- `speed_chain()` allocates output buffer size ≈ `input_size / speed`, aligned to bytes-per-frame.
- Per-channel interpolation in `speed_chain_int16()` / `speed_chain_float32()`.
- Timestamp/offset bookkeeping updated from sample count.
- Event/query handling:
- `speed_sink_event()` rescales segment start/stop by `1/speed`, handles CAPS parsing.
- `speed_src_event()` rewrites outgoing SEEK in TIME by multiplying start/stop by `speed` before forwarding upstream.
- `speed_src_query()` queries upstream position/duration (TIME, fallback BYTES), converts formats, divides by `speed`, returns adjusted downstream view.
- Conversion helper: `gst_speed_convert()` supports `TIME/BYTES/DEFAULT` conversions using `GstAudioInfo` (`rate`, `bpf`).

**Dependencies**
- GStreamer core/audio APIs: `gst/gst.h`, `gst/audio/audio.h`.
- GLib/GObject property + type system.
- `libm` math (`ceil`, `floor`).

**Integration role**
- Built as a plugin element in `gst-plugins-bad`.
- Sits in raw-audio pipelines between decoder/convert/resample/sink stages.
- Acts as a temporal facade: rewrites segments/seeks/queries so downstream time reflects altered playback speed.

**Risks / edge cases**
- `speed_src_query()` error path does `gst_object_unref(filter)` even though `filter` comes from `parent` (no new ref acquired there); likely ref-management bug risk.
- `speed_chain_float32()` maps input buffer with `GST_MAP_WRITE` instead of read; incorrect map flag risk.
- Quality is basic linear interpolation; no high-quality time-stretch/pitch-preserving algorithm.
- Assumes negotiated caps are valid and fixed; limited format support (`S16`, `F32` only).
- Speed changes during streaming can cause discontinuity artifacts in timestamp/offset continuity.
- No explicit clipping/anti-aliasing for resampling; possible artifacts at extreme speed factors.

**Study notes**
- Good reference for how a filter can transform perceived timeline via seek/segment/query rewriting.
- Compare with modern approach (`pitch` or rate-seek) for correctness and quality differences.
- Trace `offset/timestamp` lifecycle across `READY->PAUSED`, first buffer, segment events.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/speed/gstspeed.h`

**Purpose**
- Declares `GstSpeed` element type, instance/class structs, and registration/type macros.

**Important symbols / configuration**
- Type macros: `GST_TYPE_SPEED`, `GST_SPEED(...)`, `GST_IS_SPEED(...)`, etc.
- Instance struct fields:
- Pads: `sinkpad`, `srcpad`.
- Runtime control/state: `speed`, `offset`, `timestamp`.
- Audio negotiation state: `GstAudioInfo info`.
- Exported API: `gst_speed_get_type(void)`, `GST_ELEMENT_REGISTER_DECLARE(speed)`.

**Dependencies**
- Includes `gst/gst.h` (and relies on audio info type used by C file).

**Integration role**
- Private/public boundary for this plugin module: keeps type identity and shared struct layout for implementation/registration.

**Risks / notes**
- Declares `typedef enum _GstSpeedFormat GstSpeedFormat;` but no enum definition in shown files; likely leftover/unused API artifact.
- Struct layout tightly coupled to `gstspeed.c`; changes require synchronized updates.

**Study notes**
- Standard GStreamer element header pattern: macros + instance/class structs + type declaration.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/speed/meson.build`

**Purpose**
- Meson build definition for compiling/installing the `gstspeed` plugin library and wiring doc-source metadata.

**Important symbols / configuration**
- `speed_sources = ['gstspeed.c']`, `speed_headers = ['gstspeed.h']`.
- Registers doc source paths into `plugin_sources += { 'speed': ... }`.
- Feature gate: if Meson option `speed` is disabled, `subdir_done()`.
- Builds shared plugin:
- Target: `library('gstspeed', ...)`
- Dependencies: `gstbase_dep`, `gstaudio_dep`, `libm`
- Install dir: `plugins_install_dir`
- Appends to global `plugins` list.

**Dependencies**
- Meson options/environment from parent `gst-plugins-bad` build.
- GStreamer base/audio dev dependencies and math library.

**Integration role**
- Connects this element into the plugin set produced by the overall `gst-plugins-bad` project; controls optional inclusion and install location.

**Risks / notes**
- Build inclusion depends on option naming consistency (`speed`) in top-level Meson options.
- Minimal source set means behavior is entirely in one C file; any ABI/API changes are concentrated there.

**Study notes**
- Typical pattern for optional plugin subdir in GStreamer Meson: source lists, docs aggregation, feature gate, library target, append to `plugins`.

