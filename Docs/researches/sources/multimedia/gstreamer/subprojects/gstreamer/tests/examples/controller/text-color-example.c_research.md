# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/controller/text-color-example.c

Source group: `group-025302-90362d1f1573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `absolute-example.c`
- **Purpose:** Minimal runtime demo of GStreamer Controller with an absolute direct binding: moves `textoverlay` horizontally over a test video.
- **Important symbols/config:** `gst_direct_control_binding_new_absolute(..., "deltax", cs)`; interpolation source `GST_INTERPOLATION_MODE_LINEAR`; timed keyframes at `0s -> 0` and `5s -> 1000`; pipeline `videotestsrc ! textoverlay ! ximagesink`.
- **Dependencies:** `gst`, `gst-controller`, plugins from `gst-plugins-base` (`videotestsrc`, `textoverlay`, `ximagesink`).
- **Integration role:** Example for absolute-value control binding (no normalization) on a real element property.
- **Risks/quirks:** Hard dependency on X11 sink (`ximagesink`); numeric magic values for `pattern/halignment/valignment`; error path jumps to `Error` without structured partial cleanup; `gstlfocontrolsource`/`gstargbcontrolbinding` headers are included but unused.
- **Study notes:** Compare this with `text-color-example.c` to understand absolute vs normalized/direct modulation patterns.

## `audio-example.c`
- **Purpose:** Demonstrates time-varying control of `audiotestsrc` `volume` and `freq` over a short playback window.
- **Important symbols/config:** Two `GstInterpolationControlSource` instances bound via `gst_direct_control_binding_new`; linear interpolation; frequency values provided as normalized fractions (`220/20000`, `3520/20000`, `440/20000`).
- **Dependencies:** `gst`, `gst-controller`; `audiotestsrc` (`gst-plugins-base`), `autoaudiosink` (`gst-plugins-good`).
- **Integration role:** Canonical audio-side controller sample for multi-property automation in one source element.
- **Risks/quirks:** Assumes property-range normalization semantics for non-absolute direct binding; no bus/error-message handling; partial-construction cleanup is minimal.
- **Study notes:** Good reference for combining multiple control bindings on one object and sequencing keyframes by `GstClockTime`.

## `control-sources.c`
- **Purpose:** Generates `.dat` files (`ctrl_i*.dat`, `ctrl_l*.dat`, `ctrl_cl*.dat`) for plotting interpolation and LFO control-source behavior.
- **Important symbols/config:** Custom element type `GstTestObj` with controllable properties (`GST_PARAM_CONTROLLABLE`); test routines `test_interpolation`, `test_lfo`, `test_chained_lfo`; sampling via `gst_object_sync_values` and `gst_object_get_g_value_array`.
- **Dependencies:** `gst`, `gst-controller`, C stdio/stdlib; external plotting tool (gnuplot) suggested in header comments.
- **Integration role:** Offline characterization/test utility for controller math and waveform behavior, including chained-control-source composition.
- **Risks/quirks:** Uses `exit(-1)` on file-open failure (abrupt termination); assumes successful `testobj` factory creation; relies on manual value unsetting and array management (easy to regress if modified).
- **Study notes:** Key file for understanding controller internals beyond pipelines, especially how bound properties are evaluated at arbitrary timestamps.

## `controller-graph.c`
- **Purpose:** GTK interactive visualizer for `GstInterpolationControlSource` output across interpolation modes and editable control points.
- **Important symbols/config:** Global `GstControlSource *cs`; draw callback rebuilds control points each repaint; combo box drives `mode`; spin buttons edit `yval[]`; samples via `gst_control_source_get_value_array`.
- **Dependencies:** `gtk+-3.0`, `glib`, `cairo` (via GTK), `gst`, `gst-controller`.
- **Integration role:** Human-facing exploration/debug tool for interpolation behavior, complementary to static `.dat` generation in `control-sources.c`.
- **Risks/quirks:** Timestamp step uses integer division (`ts_step = w/(N-1)`) and can collapse at very small widths; some small object/class refs are not explicitly released; UI signal choice for spin changes may be less precise than `value-changed`.
- **Study notes:** Best file for quickly seeing interpolation-mode differences without plotting external data.

## `meson.build`
- **Purpose:** Defines build targets for controller examples and conditionally builds the GTK visualizer.
- **Important symbols/config:** `progs` list builds `audio-example`, `control-sources`, `text-color-example`, `absolute-example`; `controller-graph` gated by `dependency('gtk+-3.0', required : get_option('examples'))`.
- **Dependencies:** `gst_dep`, `gst_controller_dep`, `gmodule_dep`, `mathlib`, optional `gtk_dep`.
- **Integration role:** Build-system entry point wiring all controller sample binaries for test/examples scope.
- **Risks/quirks:** `controller-graph` silently omitted when GTK is unavailable; behavior depends on Meson `examples` option.
- **Study notes:** Use this file first when reproducing or packaging example binaries.

## `text-color-example.c`
- **Purpose:** Richer controller demo: modulates `textoverlay` position (`xpos`, `ypos`) and text color channels over video.
- **Important symbols/config:** LFO control sources for position and RGB channels; `gst_argb_control_binding_new(..., "color", NULL, cs_r, cs_g, cs_b)`; different frequencies per channel for non-repeating color dynamics.
- **Dependencies:** `gst`, `gst-controller`, plugins from `gst-plugins-base` (`videotestsrc`, `textoverlay`, `ximagesink`).
- **Integration role:** Shows multi-source, multi-parameter control including compound ARGB binding on one property.
- **Risks/quirks:** Comment says “run for 10 seconds” but code waits `30 * GST_SECOND`; hardcoded `ximagesink` limits portability; numeric enum literals reduce readability; same minimal error-path cleanup pattern as other examples.
- **Study notes:** Useful template for combining scalar direct bindings and packed-color control binding in one element.

