# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/equalizer/meson.build

Source group: `group-025074-c57a2eaa0c4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/equalizer/demo.c`

**Purpose**
- GTK + GStreamer example app that plays a URI, applies `equalizer-nbands`, and visualizes live spectrum data.
- Serves as an interactive test/demo for equalizer band controls (`gain`, `bandwidth`, `freq`) and `spectrum` element messages.

**Important symbols / configuration**
- `NBANDS` default band count (`10`), overridable via `--bands/-b`.
- Global UI/spectrum state:
  - `drawingarea`
  - `spect_height` (default `128`)
  - `spect_bands` (default `256`)
  - `height_scale` (derived from widget height)
- Pipeline elements:
  - `uridecodebin` (dynamic source decode)
  - `audioconvert` + `capsfilter` (`audio/x-raw, format=F32LE`)
  - `equalizer-nbands` (`num-bands`)
  - `spectrum` (`bands`, `threshold=-80`, `post-messages=TRUE`, `interval=500ms`)
  - `audioconvert` + `autoaudiosink`
- Event/callback flow:
  - `dynamic_link` for `decodebin`’s `pad-added`
  - `message_handler` consumes bus `ELEMENT` messages named `"spectrum"`
  - GTK scale callbacks update per-band properties directly via `g_object_set`

**Dependencies**
- GStreamer core + plugin elements (`equalizer-nbands`, `spectrum`, `uridecodebin`, converters, sink).
- GTK (drawing area, sliders, window/main loop).
- Cairo/GDK drawing path (`gdk_cairo_create`, paint rect APIs).

**Integration role**
- Example under `tests/examples/equalizer`: not production component, but useful for manual validation of DSP controls and visualization behavior.
- Demonstrates `GstChildProxy` access pattern for equalizer child bands and dynamic pad handling from decodebin.

**Risks / caveats**
- Uses deprecated GDK/Cairo APIs (warnings explicitly disabled).
- Minimal runtime robustness:
  - No explicit bus handling for EOS/error messages.
  - No element creation null-checks (plugin-missing failures can crash later).
- Potential lifecycle/reference concerns in demo-style code:
  - `GstCaps` not unreffed after setting on `capsfilter` (minor leak).
  - Band object refs retained for callbacks with no explicit cleanup strategy.
- Spectrum rendering assumptions:
  - Uses current `spect_bands` for iterating message magnitude list; resize/message timing mismatch could be fragile in edge cases.

**Study notes**
- Good reference for wiring `spectrum` message data into custom drawing.
- Good reference for equalizer band UI binding (`gst_child_proxy_get_child_by_index` + property sliders).
- If adapting for real use: add bus EOS/error handling, null checks, modern GTK drawing APIs, and tighter ref/lifecycle management.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/equalizer/meson.build`

**Purpose**
- Builds the demo binary `equalizer-demo` from `demo.c` for test/example usage.

**Important symbols / configuration**
- `executable('equalizer-demo', 'demo.c', ...)`
- `dependencies: [gst_dep, gtk_dep]`
- `c_args: gst_plugins_good_args`
- `include_directories: [configinc]`
- `install: false` (example not installed system-wide)

**Dependencies**
- Build-time linkage to GStreamer and GTK via Meson dependency objects.

**Integration role**
- Hooks this demo into the gst-plugins-good Meson build as a non-installed example artifact.

**Risks / caveats**
- Build assumes `gst_dep`, `gtk_dep`, `configinc`, `gst_plugins_good_args` are already defined by parent build context.
- No feature gating shown here; availability depends on broader project Meson options/environment.

**Study notes**
- Minimal Meson pattern for optional example binaries: compile for local testing, skip install.

