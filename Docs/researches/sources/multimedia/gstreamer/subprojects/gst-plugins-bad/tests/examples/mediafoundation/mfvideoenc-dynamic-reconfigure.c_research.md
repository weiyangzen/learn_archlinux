# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mediafoundation/mfvideoenc-dynamic-reconfigure.c

Source group: `group-024659-31cc3dd79c91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mediafoundation/meson.build`

- **Purpose**: Defines a test/example executable for MediaFoundation dynamic encoder reconfiguration in `gst-plugins-bad`.
- **Platform gating**:  
  - `if host_system != 'windows' subdir_done()` hard-skips this subdir on non-Windows hosts.
  - Confirms this example is Windows-only (expected due to MediaFoundation + D3D11 usage).
- **Build target**:
  - Builds `mfvideoenc-dynamic-reconfigure` from:
    - `mfvideoenc-dynamic-reconfigure.c`
    - shared helper `../key-handler.c`
- **Dependencies/config**:
  - Includes `configinc`.
  - Links GStreamer deps: `gst_dep`, `gstbase_dep`, `gstvideo_dep`.
  - Uses shared compiler args: `gst_plugins_bad_args`.
  - `install: false` indicates example-only artifact, not installed system-wide.
- **Integration role**: Wires this example into the test/examples build graph for Windows CI/dev environments.
- **Risks/notes**:
  - Silent exclusion on non-Windows can hide regressions in cross-platform workflows.
  - Relies on `key-handler.c` from parent examples directory; path coupling matters during refactors.
- **Study notes**:
  - Verify where `gst_plugins_bad_args` and `configinc` are defined to understand warning levels/feature flags.
  - Check how this executable is invoked in CI (if at all), since build-only examples may not be runtime-tested.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mediafoundation/mfvideoenc-dynamic-reconfigure.c`

- **Purpose**: Interactive GStreamer sample demonstrating runtime reconfiguration of MediaFoundation video encoder pipeline properties, mainly resolution and bitrate changes while streaming.
- **Core flow**:
  - Builds pipeline: `videotestsrc -> capsfilter -> mf encoder -> queue -> parser -> d3d11 decoder -> queue -> d3d11videosink`.
  - Chooses parser/decoder by encoder name heuristic:
    - contains `h265` -> `h265parse` + `d3d11h265dec`
    - contains `vp9` -> `vp9parse` + `d3d11vp9dec`
    - otherwise defaults to H.264 path.
  - Registers keyboard handler for live controls and bus watch for errors/state changes.
- **Important symbols/configuration**:
  - Global mutable controls:
    - `width` (default 640), `height` (480), `bitrate` (1000)
    - guarded by `G_LOCK_DEFINE_STATIC(input_lock)`.
  - `TestCallbackData` carries shared objects (`pipeline`, `capsfilter`, `encoder`, probe id, previous dimensions).
  - Encoder property setup: `"bitrate"`, `"gop-size"=30`, `"rc-mode"=0`.
  - Optional CLI arg `--encoder` (default `mfh264enc`).
- **Dynamic reconfigure mechanism**:
  - Pad probe on `capsfilter:src` (`resolution_change_probe`) intercepts buffers.
  - For each buffer, manually chains to peer pad and returns `GST_PAD_PROBE_HANDLED`.
  - On width/height change, rewrites `capsfilter` caps (`video/x-raw`, width/height).
  - Bitrate change is direct `g_object_set` on encoder from keyboard callback.
- **Dependencies**:
  - GStreamer core/video APIs, GLib main loop/options/locking, local `key-handler` abstraction for nonblocking key input.
  - Runtime dependency on Windows MediaFoundation-backed encoder elements and D3D11 decode/sink plugins.
- **Integration role**:
  - Acts as a focused manual validation tool for encoder dynamic property changes and pipeline resilience, not production code.
  - Emits DOT graphs on state changes and error for debugging (`GST_DEBUG_BIN_TO_DOT_FILE_WITH_TS`).
- **Risks**:
  - Probe forwards buffers manually; unusual flow control can be fragile if pad behavior changes.
  - Caps changes happen from streaming path under lock; frequent changes may stress renegotiation.
  - Encoder name matching via substring is heuristic and may misroute parser/decoder for unexpected names.
  - Min/max handling is asymmetric (`bitrate` upper cap is very large relative to increment unit), and units may be plugin-specific.
  - Keyboard ‘q’ both sends EOS and quits loop immediately; shutdown race behavior may differ by backend.
- **Study notes**:
  - Confirm expected units/ranges for MediaFoundation encoder `bitrate` property.
  - Inspect `key-handler.*` for threading/input model and callback context guarantees.
  - Compare with other dynamic-reconfigure examples to validate whether probe-based forwarding is canonical or test-specific.

