# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/autovideoconvert/renegotiate.validatetest

Source group: `group-024678-bc5bd349b8bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/autovideoconvert/renegotiate.validatetest`

### Purpose
Defines a GStreamer Validate scenario to test **caps renegotiation** through `autovideoconvert` when switching between system memory (`video/x-raw`) and GL memory (`video/x-raw(memory:GLMemory)`).

### Important symbols and configuration
- `meta.args` pipeline:
  - `gltestsrc ! gldownload ! autovideoconvert name=convert ! capsfilter name=capsfilter caps="video/x-raw(memory:GLMemory)" ! fakevideosink name=sink`
- `configs.validateflow`:
  - `pad="^convert:src$"`: records flow on `autovideoconvert` source pad.
  - `record-buffers=true`
  - `ignored-fields` excludes unstable/non-deterministic fields (`stream-id`, `group-id`, `stream`, `buffer meta`).
- Control flow:
  - Initial `crank-clock` + `wait` primes playback.
  - `foreach caps=<...>` iterates target caps:
    1. `video/x-raw`
    2. `video/x-raw(memory:GLMemory)`
    3. `video/x-raw`
  - For each, it checkpoints, sets `capsfilter::caps`, advances clock, and waits.
  - Ends with `stop`.

### Dependencies
- GStreamer Validate test runner and action language (`meta`, `foreach`, `set-properties`, `checkpoint`, etc.).
- Plugins/elements:
  - `gltestsrc`, `gldownload` (GL stack),
  - `autovideoconvert` (element under test),
  - `capsfilter`, `fakevideosink`.
- GLMemory caps support in runtime.

### Integration role
Part of `gst-plugins-bad` validate tests, specifically exercising dynamic negotiation behavior in mixed GL/non-GL pipelines. It validates that `autovideoconvert` can handle repeated memory-type transitions without flow breakage.

### Risks / fragility points
- Environment sensitivity: GL context/platform availability can affect reproducibility.
- Negotiation timing reliance: uses clock cranking/waits; race/timing issues may still appear on slower/loaded systems.
- Limited assertions: focuses on flow recording/checkpoints rather than explicit visual/data correctness.
- Narrow path coverage: one pipeline topology and one conversion element placement.

### Study notes
- Key learning target is how Validate scenarios script renegotiation via runtime `capsfilter` property changes.
- The `ignored-fields` list is important for stable trace comparison across runs.
- The caps sequence intentionally toggles memory domain back and forth to catch regressions in renegotiation state handling.

