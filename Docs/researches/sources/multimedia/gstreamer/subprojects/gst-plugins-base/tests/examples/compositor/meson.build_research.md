# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/compositor/meson.build

Source group: `group-024849-da90b87bbf8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `crossfade.c`
**Purpose**
- Minimal compositor demo that crossfades between two decoded video inputs over 10 seconds, then exits after ~11 seconds or on EOS/error.

**Important symbols / configuration**
- `VideoInfo { compositor, z_order }`: per-input state passed to `pad-added`.
- `ensure_uri()`: normalizes CLI path/URI input for `uridecodebin`.
- `_pad_added_cb()`: requests `compositor` sink pad (`sink_%u`), sets:
  - `operator`: first stream `"source"`, second `"add"`.
  - `alpha` control binding via `GstInterpolationControlSource` + `GstDirectControlBinding`.
  - Linear timeline: one stream fades out `1.0->0.0`, the other fades in `0.0->1.0` from `t=0` to `t=10s`.
  - `zorder` from `VideoInfo`.
- `main()`:
  - Requires exactly 2 inputs.
  - Pipeline core: `uridecodebin x2 -> compositor -> videoconvert -> autovideosink`.
  - `compositor.background=black`.
  - Waits on bus for `EOS|ERROR` with 11s timeout.
  - Dumps graph via `GST_DEBUG_BIN_TO_DOT_FILE_WITH_TS`.

**Dependencies**
- GStreamer core (`gst/gst.h`) plus controller subsystem (`gstdirectcontrolbinding`, `gstinterpolationcontrolsource`).
- Runtime elements: `uridecodebin`, `compositor`, `videoconvert`, `autovideosink`.

**Integration role**
- Example/test utility under compositor examples to validate alpha-control crossfade behavior and dynamic pad hookup from decodebin.

**Risks / caveats**
- Memory leaks in sample code: `uri` and caps from `gst_caps_from_string(...)` are not explicitly freed.
- `gst_pad_link()` result is unchecked.
- Assumes decodebin produces compatible raw video pads; no handling for non-video pads beyond `caps` hint.
- Fixed timing (10s/11s) may not match short/long media behavior.

**Study notes**
- Good reference for animating pad properties (`alpha`) using control bindings.
- Demonstrates sink pad operator semantics (`source` vs `add`) in compositor blending.

---

## `meson.build`
**Purpose**
- Builds three non-installed compositor example executables: `crossfade`, `mosaic`, `signals`.

**Important symbols / configuration**
- Common compile settings:
  - `include_directories: [configinc]`
  - `c_args: ['-DHAVE_CONFIG_H']`
  - `install: false`
- Per-target deps:
  - `crossfade`: `[gst_controller_dep, gst_dep]`
  - `mosaic`: `[video_dep, gst_dep]`
  - `signals`: `[gst_dep, gst_base_dep]`

**Dependencies**
- Meson dependency objects from parent project configuration (`gst_dep`, `video_dep`, etc.).

**Integration role**
- Registers examples as test/example build artifacts inside `gst-plugins-base` tree, not shipped binaries.

**Risks / caveats**
- If dependency objects are misconfigured upstream, example targets fail to compile.
- `install: false` means binaries are only for build-tree execution.

**Study notes**
- Dependency split reflects API usage: controller API for `crossfade`, video converter options for `mosaic`, aggregator/base APIs for `signals`.

---

## `mosaic.c`
**Purpose**
- Compositor demo that places two video inputs into a fixed-layout mosaic (main pane + smaller inset-like pane).

**Important symbols / configuration**
- `VideoInfo { compositor, x,y,w,h,zorder }`: per-input placement metadata.
- `ensure_uri()`: same URI normalization helper pattern.
- `_pad_added_cb()`:
  - Requests compositor sink pad.
  - Builds `converter-config` (`GstVideoConverter` structure):
    - `THREADS=0` (auto/default behavior),
    - resampler method `NEAREST`,
    - destination rectangle (`DEST_*`) from `VideoInfo`.
  - Sets pad properties: `xpos`, `ypos`, `width`, `height`, `converter-config`.
- `main()`:
  - Launches base pipeline via `gst_parse_launch`:
    - live black `videotestsrc` into compositor,
    - output caps forced to `AYUV` `1275x833@25`,
    - `videoconvert ! autovideosink`.
  - Retrieves compositor by name `comp`, sets `background=black`.
  - Adds two `uridecodebin` sources with hard-coded layout coordinates/sizes.
  - Waits up to 60s for `EOS|ERROR`, emits verbose DOT graph.

**Dependencies**
- GStreamer core + video API (`gst/video/video.h`).
- Runtime elements include `videotestsrc`, `compositor`, `videoconvert`, `autovideosink`, `uridecodebin`.

**Integration role**
- Layout/scaling example for compositor pad geometry and converter tuning.

**Risks / caveats**
- `zorder` field is set in `VideoInfo` but never applied to sink pad (likely oversight).
- Hard-coded output and tile geometry may distort arbitrary source aspect ratios.
- `gst_pad_link()` status unchecked.
- Similar leak pattern: URI/caps lifetime not cleaned explicitly in sample.

**Study notes**
- Useful for understanding `converter-config` on compositor sink pads and deterministic scene composition with explicit output caps.

---

## `signals.c`
**Purpose**
- Demonstrates compositor/aggregator signal instrumentation: tracks which input buffers were consumed and which sample gets selected for each aggregated output.

**Important symbols / configuration**
- `MAKE_AND_ADD` macro:
  - Creates elements from parse descriptions with robust error reporting.
  - Adds to pipeline, jumps to `err` on failure.
- `pad_buffer_consumed_cb()`:
  - Connected to `GstAggregatorPad::buffer-consumed`.
  - Stores refcounted consumed buffers per pad in `GHashTable`.
- `samples_selected_cb()`:
  - Connected to compositor `samples-selected`.
  - Calls `gst_aggregator_peek_next_sample()` per sink pad and compares against recorded consumed buffers.
  - Prints whether each consumed buffer was aggregated.
- `check_aggregated_buffer()` / `unref_consumed_buffers()`:
  - Per-pad inspection and cleanup helpers.
- Pipeline:
  - `videotestsrc(num-buffers=300) -> capsfilter(30fps) -> compositor -> capsfilter(6fps) -> autovideosink`.
  - `compositor.emit-signals=TRUE`, `sink_0.emit-signals=TRUE`.
  - Blocks until EOS.

**Dependencies**
- GStreamer core + base aggregator API (`gst/base/gstaggregator.h`).
- GLib containers (`GHashTable`, `GList`) for buffer tracking state.

**Integration role**
- Diagnostic example for aggregator timing/selection semantics and signal contract validation.

**Risks / caveats**
- Assumes compositor sink pad named `sink_0` exists after linking; if topology changes, signal hookup may fail.
- Uses pointer identity comparison for buffers; valid here but sensitive to buffer replacement/copying scenarios.
- Logging-only diagnostics; no assertions, so regressions may pass unnoticed unless output is inspected.

**Study notes**
- Valuable reference for observing internal aggregation behavior without patching compositor internals.
- Shows practical pattern for correlating `buffer-consumed` events with `samples-selected` decisions.

