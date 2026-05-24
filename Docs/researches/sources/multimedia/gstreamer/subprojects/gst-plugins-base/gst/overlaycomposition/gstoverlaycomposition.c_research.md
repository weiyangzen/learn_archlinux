# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/overlaycomposition/gstoverlaycomposition.c

Source group: `group-024800-aa9c6ae49d65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/overlaycomposition/gstoverlaycomposition.c`

**Purpose**
- Implements the `overlaycomposition` GStreamer element (`GstElement`) that renders application-provided overlays on video frames.
- Exposes a `draw` signal for app-side composition generation and a `caps-changed` signal for resize/caps awareness.

**Important symbols / behavior**
- Registration/type: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE`, `GST_PLUGIN_DEFINE`.
- Signals:
  - `draw(GstSample) -> GstVideoOverlayComposition`
  - `caps-changed(GstCaps, window_width, window_height)`
- Caps constants:
  - `OVERLAY_COMPOSITION_CAPS` (software blend-supported formats)
  - `ALL_CAPS` (blend formats + `ANY` video formats)
- Negotiation path: `gst_overlay_composition_negotiate()`
  - Decides between:
    - attaching composition meta (`GST_CAPS_FEATURE_META_GST_VIDEO_OVERLAY_COMPOSITION`)
    - software blending into frame pixels.
  - Uses downstream caps query + allocation query to detect meta support and optional render window dimensions.
- Data path: `gst_overlay_composition_sink_chain()`
  - Emits `draw`, receives composition, then either:
    - `gst_buffer_add_video_overlay_composition_meta()`, or
    - maps frame and calls `gst_video_overlay_composition_blend()`.

**Dependencies**
- Core GStreamer (`gst/gst.h`) and GStreamer video APIs (`gst/video/video.h`).
- Relies heavily on caps/features/query/event APIs, `GstVideoOverlayComposition`, `GstVideoFrame`, and plugin registration macros.
- GLib signal system for app callbacks.

**Integration role**
- Acts as a filter/editor stage between decoder/producer and sink/renderer.
- Bridges app-defined overlay generation with downstream capabilities:
  - meta passthrough when possible (more efficient/flexible),
  - software fallback when meta is unavailable but format is blendable.
- Tracks segment/caps and provides dynamic reconfiguration support.

**Risks / edge cases**
- Negotiation failures trigger reconfigure; during flushing it can return `GST_FLOW_FLUSHING` or `NOT_NEGOTIATED`.
- If app keeps non-writable `GstSample`, internal buffer handling becomes constrained (code comments acknowledge this).
- Software path depends on `gst_video_frame_map()` success; map failure returns `GST_FLOW_ERROR`.
- If neither meta attach nor blending is possible for caps, element cannot operate (`can_blend_caps` gate).
- `caps-changed` emitted even around negotiation transitions; app signal handlers must tolerate rapid updates.

**Study notes**
- Compare logic with `gstbasetextoverlay.c` (explicitly referenced) to understand feature/caps duplication strategy.
- Focus on `add_feature_and_intersect()` and `intersect_by_feature()`; these are key to dual-mode caps exposure.
- Follow lifecycle transitions (`READY->PAUSED`, `PAUSED->READY`) for state cleanup correctness.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/overlaycomposition/gstoverlaycomposition.h`

**Purpose**
- Declares the final `GstOverlayComposition` type and its instance state layout.

**Important symbols / configuration**
- `GST_TYPE_OVERLAY_COMPOSITION`, `G_DECLARE_FINAL_TYPE(...)`.
- Instance fields define runtime state:
  - pads: `sinkpad`, `srcpad`
  - current sample/segment/caps/video info
  - `window_width`, `window_height`
  - mode flag: `attach_compo_to_buffer`
- `GST_ELEMENT_REGISTER_DECLARE(overlaycomposition)` for plugin-level registration linkage.

**Dependencies**
- Includes `gst/gst.h` and `gst/video/video.h`.
- Depends on `GstElement`, `GstPad`, `GstSample`, `GstSegment`, `GstVideoInfo`.

**Integration role**
- Shared contract between implementation and build/plugin system.
- Encodes all state needed by negotiation and chain processing in `.c`.

**Risks / study notes**
- State members are mutable across streaming and event threads; review locking assumptions in `.c` when auditing concurrency.
- No private struct split here; ABI-sensitive layout awareness matters in plugin evolution.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/overlaycomposition/meson.build`

**Purpose**
- Builds and installs the `gstoverlaycomposition` plugin library and contributes source/header paths for docs/plugin metadata aggregation.

**Important symbols / configuration**
- Source/header lists: `overlaycomposition_sources`, `overlaycomposition_headers`.
- Adds file paths to `plugin_sources` map under key `'overlaycomposition'`.
- Feature gate: `if get_option('overlaycomposition').disabled() subdir_done()`.
- Library target:
  - name: `gstoverlaycomposition`
  - deps: `[video_dep]`
  - include dirs: `[configinc, libsinc]`
  - c args: `gst_plugins_base_args`
  - install target dir: `plugins_install_dir`.

**Dependencies**
- Meson options/config from parent project.
- Requires video dependency (`video_dep`) from gst-plugins-base build graph.

**Integration role**
- Hooks this element into the gst-plugins-base plugin set and install pipeline.
- Ensures documentation/source indexing includes both `.c` and `.h`.

**Risks / study notes**
- Build is fully gated by the `overlaycomposition` option; disabled option silently omits plugin.
- Incorrect parent-provided vars (`video_dep`, `plugins_install_dir`, etc.) would fail this subdir build.

