# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/accurip/gstaccurip.h

Source group: `group-024426-07398ee29a10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/accurip/gstaccurip.c`

**Purpose**
Implements a GStreamer audio filter element (`accurip`) that computes AccurateRip CRC/CRCv2 checksums for CD-audio-like PCM streams and emits them as tags (`accurip-crc`, `accurip-crcv2`).

**Important symbols / configuration**
- `G_DEFINE_TYPE (GstAccurip, ..., GST_TYPE_AUDIO_FILTER)`: element type based on `GstAudioFilter`.
- `GST_ELEMENT_REGISTER_DEFINE_CUSTOM (accurip, accurip_element_init)`: custom registration hook.
- `PAD_CAPS`: hard caps constraint to `audio/x-raw`, `S16`, `44100 Hz`, `2 channels`.
- Properties:
  - `first-track` (`PROP_FIRST_TRACK`): ignore leading 5 CD sectors.
  - `last-track` (`PROP_LAST_TRACK`): enable trailing-sector rollback ring buffer.
- `IGNORED_SAMPLES_COUNT`: `(2352 * 5) / (2*2)` samples (5 sectors of 16-bit stereo PCM).
- Core methods:
  - `gst_accurip_transform_ip()`: per-buffer in-place checksum accumulation.
  - `gst_accurip_sink_event()`: emits tags on `EOS` and on `SEGMENT`/`FLUSH_STOP`, then reset behavior.
  - `gst_accurip_emit_tags()`: publishes CRC tags, with end-trim rollback for last-track mode.
  - `gst_accurip_set_property()`: toggles first/last behavior and alloc/free ring storage.

**Dependencies**
- GStreamer core/base/audio APIs (`GstBaseTransform`, `GstAudioFilter`, tag/event/pad APIs).
- GLib object/property/memory primitives.
- No external AccurateRip library; algorithm implemented inline.

**Integration role**
- Plugin-level element registration via `plugin_init()` + `GST_PLUGIN_DEFINE`.
- Intended pipeline position: after decode/convert to CD PCM constraints, before sink/analyzer.
- Emits metadata tags downstream rather than producing new media format.

**Risks / edge cases**
- Data interpretation casts mapped buffer to `guint32*` while format is `S16` stereo; this assumes packed 4-byte frames and alignment, and depends on native endianness handling from negotiated `GST_AUDIO_NE(S16)`.
- Exact ignore-window logic uses `< IGNORED_SAMPLES_COUNT` (not `<=`), worth verifying against AccurateRip spec off-by-one expectations.
- Tags may be emitted on `SEGMENT`/`FLUSH_STOP` and again on `EOS` depending on stream/event flow.
- `DEFAULT_MAX_DURATION` is defined but unused (possible leftover/dead constant).
- `last-track` ring allocation depends on property being set; incorrect property usage yields different CRC semantics.

**Study notes**
- Treat this as a stateful checksum accumulator with event-driven lifecycle (segment/reset/EOS).
- Verify CRC math against known test vectors, especially first/last track modes.
- If modifying caps support, revisit frame parsing and arithmetic assumptions.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/accurip/gstaccurip.h`

**Purpose**
Declares the `GstAccurip` element type, tag keys, and internal state fields used by the implementation.

**Important symbols / configuration**
- Type macros: `GST_TYPE_ACCURIP`, `GST_ACCURIP(...)`, etc.
- Tag names:
  - `GST_TAG_ACCURIP_CRC` = `"accurip-crc"`
  - `GST_TAG_ACCURIP_CRC_V2` = `"accurip-crcv2"`
- `struct _GstAccurip` fields:
  - Running sums: `crc`, `crc_v2`
  - Stream position: `num_samples`
  - Mode flags: `is_first`, `is_last`
  - Last-track rollback storage: `crcs_ring`, `crcs_v2_ring`, `ring_samples`
- `GST_ELEMENT_REGISTER_DECLARE (accurip)` for plugin registration linkage.

**Dependencies**
- Includes GStreamer core/base/audio headers (`gst.h`, `gstaudiofilter.h`, etc.).
- Uses GLib/GObject type system macros and conventions.

**Integration role**
- Public/private boundary for this plugin component: exposes type/tag API while embedding private runtime state in instance struct.
- Matches `gstaccurip.c` registration and method implementations one-to-one.

**Risks / edge cases**
- Header includes `gstadapter.h` though no adapter appears in shown implementation (possible unnecessary include).
- Internal fields are visible in header (not fully opaque), so ABI/layout changes would require care.

**Study notes**
- Good anchor for understanding element state machine before reading transform/event logic.
- Tag macros here define the metadata contract consumed downstream.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/accurip/meson.build`

**Purpose**
Build script for compiling and installing the `gstaccurip` plugin library and wiring sources into plugin documentation/source lists.

**Important symbols / configuration**
- `accurip_sources = ['gstaccurip.c']`
- `accurip_headers = ['gstaccurip.h']`
- `plugin_sources += { 'accurip': pathsep.join(doc_sources) }` for source listing/metadata.
- Feature gate:
  - `if get_option('accurip').disabled() subdir_done() endif`
- Library target:
  - `library('gstaccurip', ...)`
  - `dependencies : [gstbase_dep, gstaudio_dep]`
  - Installed to `plugins_install_dir`
  - Added to global `plugins` list.

**Dependencies**
- Meson options/environment from parent project (`get_option('accurip')`, `gst_plugins_bad_args`, `configinc`, `plugins_install_dir`).
- GStreamer base/audio Meson dependency objects.

**Integration role**
- Hooks this element into gst-plugins-bad build graph and install set.
- Controls whether `accurip` is compiled via feature option.

**Risks / edge cases**
- Build availability entirely depends on the `accurip` Meson option and parent dependency resolution.
- No extra source files; all functionality concentrated in one C unit, so changes there directly affect plugin behavior.

**Study notes**
- For enabling/disabling in distro builds, inspect Meson feature option definitions upstream.
- Minimal build surface makes this plugin straightforward to patch/test in isolation.

