# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/v4l2/v4l2src-renegotiate.c

Source group: `group-025098-475b36d84545`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `camctrl.c`
**Purpose**
- Demo of per-frame camera control automation using GStreamer control bindings on `v4l2src` (e.g., brightness/contrast bracketing) while capturing JPEG frames to disk.

**Important symbols / configuration**
- `event_loop(GstElement *bin)`: blocks on bus, exits on `EOS` or `ERROR`/`WARNING`.
- `set_program(GstObject *elem, GstStructure *prog)`: builds `GstInterpolationControlSource` + `GstDirectControlBinding` per controlled property, then schedules timed values per frame.
- Hardcoded cadence: `dur = GST_SECOND * 1 / 15`; assumes 15 fps.
- Pipeline: `v4l2src -> videoconvert -> capsfilter(640x480@15) -> jpegenc -> multifilesink(location=image%02d.jpg)`.
- Program data via `gst_structure_from_string(...)` with per-image structures (`brightness`, `contrast`).
- `num-buffers` set to number of program frames; optional `argv[1]` device path.

**Dependencies**
- GStreamer core + controller APIs (`gstinterpolationcontrolsource`, `gstdirectcontrolbinding`).
- V4L2 source element and camera driver property support.

**Integration role**
- Test/example for temporal property control on live capture source; useful for validating camera controls and controller subsystem behavior.

**Risks / caveats**
- Uses old 0.10-era compile hint in comment; source uses APIs that may differ by GStreamer version.
- Assumes controlled properties exist on `v4l2src`; unsupported controls may silently fail or warn.
- Timing precision is open-loop (no feedback/jitter correction).
- Potential leak: `caps` from `gst_caps_from_string` is not explicitly unref’d after `g_object_set`.
- Warning handling uses `gst_message_parse_error` even for warning messages (likely should parse warning).

**Study notes**
- Good reference for `GstControlSource` wiring and timed value programming.
- Compare against modern `GstControlBinding` patterns if porting to newer branches.

---

### `meson.build`
**Purpose**
- Builds three V4L2 example executables under `tests/examples/v4l2`.

**Important symbols / configuration**
- Targets:
  - `camctrl` (`camctrl.c`) with deps `[gstcontroller_dep, gst_dep]`.
  - `v4l2src-renegotiate` (`v4l2src-renegotiate.c`) with `[gst_dep]`.
  - `v4l2src-crop` (`v4l2src-crop.c`) with `[gst_dep]`.
- Shared compile flags: `c_args : gst_plugins_good_args`.
- Includes: `configinc`.
- `install: false` for all (test/example-only binaries).

**Dependencies**
- Meson dependency objects provided by parent project (`gst_dep`, `gstcontroller_dep`).

**Integration role**
- Hooks examples into project build/test tree without installing them as user-facing tools.

**Risks / caveats**
- Build success depends on parent defining dependency variables consistently.
- `camctrl` uniquely requires controller dependency; missing controller package breaks only that target.

**Study notes**
- Minimal, conventional Meson example registration pattern for non-installed helper binaries.

---

### `v4l2src-crop.c`
**Purpose**
- Demonstrates dynamic crop configuration on `v4l2src` using the `crop-bounds` notification and crop edge properties.

**Important symbols / configuration**
- CLI options (`GOptionEntry`): `--device`, `--videosink`.
- `on_crop_bounds(...)`: reads `crop-bounds` array (4 ints), prints bounds, computes a bottom-right quadrant-ish crop, sets:
  - `crop-left`, `crop-top`, `crop-right`, `crop-bottom`.
- Pipeline: `v4l2src(device) -> videoconvert -> videosink`.
- Runtime control:
  - Bus watch via `bus_call`.
  - Auto-stop after `PLAY_TIME_SEC` (5s) by sending EOS (`send_eos`).

**Dependencies**
- GStreamer core; relies on `v4l2src` exposing `crop-bounds` and crop properties.
- GLib main loop and option parsing.

**Integration role**
- Functional sample for driver/camera crop capability and property notification behavior.

**Risks / caveats**
- `on_crop_bounds` calls `g_error()` on invalid values, which aborts process (harsh for sample tooling).
- Crop math uses width/left and height/top in a non-obvious way; may produce odd regions depending on bounds semantics.
- No explicit check that `gst_element_link_many` succeeded.
- `gst_init` is effectively done through option group parse; extra `gst_init` call is redundant but usually harmless.

**Study notes**
- Useful to inspect expected shape/type of `crop-bounds` property values.
- Good starting point for event-driven property-dependent reconfiguration.

---

### `v4l2src-renegotiate.c`
**Purpose**
- Demonstrates live caps renegotiation by periodically changing requested resolution on a running `v4l2src` pipeline.

**Important symbols / configuration**
- CLI options: `--device`, `--videosink`, `--io-mode`, repeated `--resolution`.
- Defaults:
  - `device=/dev/video0`, `videosink=autovideosink`, `io_mode=mmap`.
  - Resolution sequence: `320x240`, `1280x720`, `640x480`.
- Global state: `resolution_index`, `pipeline`, `capsfilter`.
- `change_caps(...)`:
  - Parses current `WxH`, builds `video/x-raw,width=...,height=...`.
  - Sets `capsfilter.caps`.
  - Sends EOS when list exhausted.
- Pipeline created via `gst_parse_launch` string:
  - `v4l2src name=src ... ! capsfilter name=cf ! <videosink>`
- Timer: `g_timeout_add_seconds(3, change_caps, NULL)`.

**Dependencies**
- GStreamer core + GLib main loop/option parsing.
- V4L2 source and downstream sink behavior under live renegotiation.

**Integration role**
- Example to validate renegotiation handling across source, capsfilter, and sink path.

**Risks / caveats**
- Renegotiation may fail on hardware/driver combinations that cannot switch formats live.
- If user supplies malformed resolution strings, code warns and continues timer loop.
- Typo in help text (`v4l2scr`, `renegotition`) indicates sample/demo quality, not production polish.
- Uses global mutable state; fine for demo, less ideal for reusable library code.

**Study notes**
- Clear reference for timed caps updates and EOS termination after scripted reconfig sequence.
- Useful for diagnosing v4l2src `io-mode` effects on renegotiation stability.

