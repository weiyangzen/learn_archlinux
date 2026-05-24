# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/shapewipe/shapewipe-example.c

Source group: `group-025095-a9d46f598974`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/shapewipe/meson.build`

**Purpose**
- Defines a non-installed test/example binary `shapewipe-example` built from `shapewipe-example.c`.

**Important symbols/configuration**
- `executable('shapewipe-example', ...)`: Meson target declaration.
- `dependencies: [gstcontroller_dep, gst_dep]`: requires core GStreamer plus controller subsystem.
- `c_args: gst_plugins_good_args`: inherits project-wide compile flags/macros for `gst-plugins-good`.
- `include_directories: [configinc]`: includes generated/config headers.
- `install: false`: example is for dev/test runs, not packaged install output.

**Dependencies**
- Build-time linkage to GStreamer core and control APIs (needed for LFO-driven property control).

**Integration role**
- Hooks this sample into the `tests/examples/shapewipe` build graph so developers can manually validate the `shapewipe` element behavior.

**Risks**
- If controller deps are disabled/misconfigured, this example target will fail to build.
- Non-installed target can be overlooked in downstream packaging/testing unless explicitly invoked.

**Study notes**
- Good entry point for understanding how `gst-plugins-good` examples are compiled with optional subsystem deps.


## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/shapewipe/shapewipe-example.c`

**Purpose**
- Demonstrates a runtime pipeline using `shapewipe` with an image mask and animated transition `position` via `GstLFOControlSource`.

**Important symbols/configuration**
- `on_message(...)`: bus callback; quits main loop on `ERROR`, `WARNING`, or `EOS`.
- CLI:
  - `argv[1]`: mask image path (`mask.png` style input).
  - `argv[2]` optional: `border` (default `0.05`).
- `pipeline_string` (via `gst_parse_launch`):
  - Base `videotestsrc` into `shapewipe name=shape border=%f`.
  - `filesrc -> typefind -> decodebin -> videoconvert -> videoscale -> queue -> shape.mask_sink` feeds mask input.
  - Secondary `videotestsrc pattern=snow -> ... -> mixer.` provides second video stream.
- Control binding:
  - `gst_lfo_control_source_new()` + `gst_direct_control_binding_new(..., "position", cs)`.
  - LFO params: `amplitude=0.5`, `offset=0.5`, `frequency=0.25`, `timeshift=500*GST_MSECOND`.

**Dependencies**
- GStreamer core (`gst/gst.h`), controller APIs (`gstlfocontrolsource.h`, `gstdirectcontrolbinding.h`), GLib main loop/signals, C stdlib (`atof`).

**Integration role**
- Serves as a practical example for plugin users and maintainers to validate `shapewipe` element behavior, mask pad wiring, and time-varying property control.

**Risks**
- `GST_MESSAGE_WARNING` branch calls `gst_message_parse_error` instead of warning parser; likely incorrect API usage.
- `GError *err` / `debug` are not freed after parse calls (minor leak in short-lived sample).
- Any warning currently terminates playback (`g_main_loop_quit`), which is strict for demo behavior.
- Pipeline relies on runtime availability of elements (`shapewipe`, `videomixer`, decoders); missing plugins cause startup failure.

**Study notes**
- Useful reference for legacy/explicit control-binding pattern on element properties.
- Highlights multi-branch `gst_parse_launch` composition and named-pad linking (`shape.mask_sink`).
- Good candidate to compare with newer mixer/aggregator elements in modern GStreamer setups.

