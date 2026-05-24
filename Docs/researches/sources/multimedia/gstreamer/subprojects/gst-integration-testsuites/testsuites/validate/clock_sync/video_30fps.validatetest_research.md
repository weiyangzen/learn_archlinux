# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/clock_sync/video_30fps.validatetest

Source group: `group-024144-65087c1cd90c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `video_1fps.validatetest`
- **Purpose**: Validate clock-sync behavior for a 1 FPS video path under a bounded seek (`0.0` to `5.0`) and controlled clock advancement.
- **Important symbols/configuration**:
  - `meta.handles-states=true`: test script drives/handles pipeline state transitions.
  - `meta.ignore-eos=true`: EOS is expected and not treated as immediate failure condition.
  - `args`: pipeline uses `videotestsrc pattern=blue ! ... framerate=1/1 ! timeoverlay ! $(videosink)`.
  - `configs`: `validateflow` on `videosink:sink` with `record-buffers=true` to capture sink-pad buffer flow for validation.
  - `seek ... flags=accurate+flush`: precise segment with pipeline flush before playback.
  - `crank-clock`: explicit simulated clock progression checks elapsed behavior.
- **Dependencies**:
  - GStreamer elements: `videotestsrc`, caps negotiation (`video/x-raw`), `timeoverlay`, dynamic `$(videosink)`.
  - GstValidate test runner semantics (`play`, `seek`, `crank-clock`, `stop`).
- **Integration role**: Part of clock synchronization validate suite; acts as low-rate baseline timing case to compare against higher-FPS behavior.
- **Risks / fragility**:
  - Timing assumptions around “first buffer displayed as fast as possible” can be sink/platform sensitive.
  - Reliance on sink pad naming (`videosink:sink`) and `allocation-meta-flags=0` behavior may vary with sink implementation.
- **Study notes**:
  - Sequence implies first frame may render immediately (`expected-elapsed-time=0.0`), then steady 1-second cadence.
  - Final extra `crank-clock` before EOS stop verifies EOS arrival delay expectation.

## `video_30fps.validatetest`
- **Purpose**: Validate clock-sync at higher effective frame rate (30 FPS) within a short seeked segment (`1.0` to `2.0`).
- **Important symbols/configuration**:
  - Reuses same base pipeline string but applies runtime caps change:
    - `set-property` on `capsfilter.caps` to `video/x-raw,framerate=30/1,format=I420`.
  - `seek ... accurate+flush` to 1-second segment.
  - `crank-clock, expected-elapsed-time=0.0, expected-time=0.0`: first buffer immediate display expectation.
  - `crank-clock, repeat=29`: advances through remaining frames in the 1-second, 30-frame window.
  - `crank-clock, expected-time=1.0`: checks segment-end timing before EOS.
- **Dependencies**:
  - Same GstValidate command DSL and base elements as above.
  - Requires a `capsfilter` targetable by `target-element-factory-name=capsfilter` for runtime caps update.
- **Integration role**: High-FPS counterpart to low-FPS clock tests; verifies scheduler/frame pacing and timestamp progression under denser frame cadence.
- **Risks / fragility**:
  - Potential mismatch risk if pipeline does not include a resolvable `capsfilter` element instance/factory in runtime context.
  - Tight frame-count timing (`repeat=29`) can expose nondeterminism on slower or unusual sinks/clocks.
- **Study notes**:
  - Test intentionally models 30 frames across one second: first frame immediate, then 29 more clock cranks.
  - `expected-time` checks wall-clock progression, while buffer recording on sink pad supports post-run flow inspection.

