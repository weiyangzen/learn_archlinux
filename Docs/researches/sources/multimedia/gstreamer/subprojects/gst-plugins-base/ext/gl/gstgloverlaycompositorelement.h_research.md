# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgloverlaycompositorelement.h

Source group: `group-024723-0a8114880b34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglimagesink.c`

- **Purpose**: Implements `glimagesinkelement` (core GL video sink) and `glimagesink` (wrapper bin via `GstGLSinkBin`) for rendering video frames with OpenGL, including window management, overlay integration, navigation events, rotation, and multiview output handling.
- **Important symbols/configuration**:
  - Types: `GstGLImageSink`, `GstGLImageSinkBin`.
  - Properties: `rotate-method`, `force-aspect-ratio`, `pixel-aspect-ratio`, `handle-events`, `ignore-alpha`, `output-multiview-*`, `show-preroll-frame`, overlay properties.
  - Signals: `client-draw`, `client-reshape` (both bin-forwarded and sink-local).
  - Caps: GLMemory RGBA sink caps with `texture-target={2D,external-oes}` and optional overlay-composition meta.
  - State hooks: `_ensure_gl_setup()`, `change_state()`, `set_caps()`, `prepare()`, `show_frame()`, `propose_allocation()`.
- **Dependencies**:
  - GStreamer base/video APIs (`GstBaseSink`, `GstVideoSink`, `GstVideoOverlay`, `GstNavigation`).
  - GL stack (`GstGLContext`, `GstGLWindow`, `GstGLShader`, `GstGLViewConvert`, `GstGLOverlayCompositor`, sync meta).
  - Affine/meta handling: `GstVideoAffineTransformationMeta`, overlay composition meta.
- **Integration role**:
  - Terminal sink endpoint for GL pipelines.
  - Bridges app-facing overlay/window APIs to internal GL window.
  - Negotiates GLMemory allocations and sync semantics upstream.
  - Performs optional multiview conversion before final draw.
- **Risks / pitfalls**:
  - Heavy cross-thread/state coordination (`drawing_lock`, GL thread callbacks, async draw) is deadlock/regression-prone.
  - Context/window lifecycle is complex; misuse can leak resources or break redraw/resize.
  - Rotation/multiview mode changes trigger output format regeneration; timing bugs can cause stale buffers or mismatch.
  - Handles input events with coordinate transforms; wrong display rect math affects navigation accuracy.
- **Study notes**:
  - Trace lifecycle in order: `set_context` → `_ensure_gl_setup` → `set_caps`/`update_output_format` → `prepare_next_buffer` → `redisplay`/`on_draw`.
  - Focus on buffer ownership transitions (`input_*`, `next_*`, `stored_*`) and sync meta usage.
  - Compare `glimagesink` bin property forwarding with direct `glimagesinkelement` behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglimagesink.h`

- **Purpose**: Declares `GstGLImageSink` struct/state and public type APIs used by `gstglimagesink.c`.
- **Important symbols/configuration**:
  - Tracks window IDs, GL contexts (`context`, `other_context`), caps/info (`in_info/out_info`), texture target, multiview settings, rotation state (`current_rotate_method`, `transform_matrix`), and draw resources (`shader`, VAO/VBO).
  - Buffer pipeline state: input/next/stored buffers and sync meta.
- **Dependencies**: `gst/video`, `gst/gl` core headers, GL funcs.
- **Integration role**: Contract between GL sink implementation and plugin/type system.
- **Risks**:
  - Many mutable fields require lock discipline; misuse causes races.
  - Large state surface increases chance of partial-reset bugs during state transitions.
- **Study notes**: Map each field to the function that owns it (setup, prepare, draw, teardown) before modifying behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglmixerbin.c`

- **Purpose**: Generic bin wrapper (`glmixerbin`) around a GL mixer element; builds per-input chains (`glupload -> glcolorconvert -> gloverlaycompositor -> mixer pad`) and output chain (`mixer -> glcolorconvert -> gldownload`).
- **Important symbols/configuration**:
  - `struct input_chain` with ghost pad + per-input elements.
  - Properties forwarded or cached: `mixer`, `latency`, `start-time-selection`, `start-time`, `force-live`, `min-upstream-latency`, `context`.
  - Signal: `create-element` for deferred mixer creation.
- **Dependencies**:
  - `GstBin`, `GstChildProxy`, request-pad APIs.
  - GL helper elements (`glupload`, `glcolorconvert`, `gloverlaycompositor`, `gldownload`).
- **Integration role**:
  - Infrastructure element for GL mixers (dynamic inputs, property forwarding, child exposure).
  - Ensures non-GL/raw inputs are normalized into GL path before mixer.
- **Risks**:
  - Dynamic pad add/remove and chain teardown ordering can leak pads/elements if error paths are incomplete.
  - Mixer replacement is marked FIXME; runtime replacement behavior is constrained.
- **Study notes**:
  - Read `_create_input_chain()` and `_free_input_chain()` together to verify symmetry.
  - Verify child-proxy index behavior if relying on deterministic ordering.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglmixerbin.h`

- **Purpose**: Declares `GstGLMixerBin` public struct, class hooks, and init helpers.
- **Important symbols/configuration**:
  - Class virtuals: `create_element`, `create_input_pad`.
  - Stored controls: latency/start-time/live-related fields and output chain elements.
- **Dependencies**: GStreamer core/video/gl headers.
- **Integration role**: Extension point for mixer-bin subclasses and plugin users.
- **Risks**: Public struct field mutations by subclasses can bypass internal assumptions.
- **Study notes**: Pair with `.c` property forwarding to understand which values are authoritative before mixer exists.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglmosaic.c`

- **Purpose**: Implements `glmosaic`, a `GstGLMixer` effect that maps up to 6 input textures onto rotating cube faces (mosaic-like 3D scene).
- **Important symbols/configuration**:
  - GLSL sources `mosaic_v_src`, `mosaic_f_src`.
  - Core render path: `process_textures()` → GL thread `_mosaic_render()` → framebuffer callback `gst_gl_mosaic_callback()`.
  - Maintains VAO/VBO/index buffers and incremental rotations `xrot/yrot/zrot`.
- **Dependencies**:
  - `GstGLMixer`, `GstGLFramebuffer`, GL shader/context APIs.
  - Child-proxy for sink pad exposure.
- **Integration role**:
  - Specialized GL mixer effect element in the plugin family.
  - Consumes multiple GL input pads, produces single GL output texture.
- **Risks**:
  - Hard cap at 6 inputs (extra pads skipped with FIXME logging).
  - Shader/buffer init is lazy in callback; failures may surface at runtime under load.
  - Uses element sinkpad list under lock; pad churn during rendering needs careful synchronization.
- **Study notes**:
  - Check vertex/index layout to understand face-to-pad mapping.
  - Validate lifecycle cleanup in `gl_stop()` against allocated GL resources.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglmosaic.h`

- **Purpose**: Declares `GstGLMosaic` state (shader, buffers, output texture pointer, rotation accumulators).
- **Important symbols/configuration**: `GstGLMosaic` inherits `GstGLMixer`; minimal class surface.
- **Dependencies**: `gstglmixer.h`.
- **Integration role**: Type declaration for mosaic plugin registration/runtime casting.
- **Risks**: Render-state fields are mutable from render path; thread assumptions come from parent mixer framework.
- **Study notes**: Track which fields are reset in `gl_stop()` to avoid stale GL handles.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgloverlay.c`

- **Purpose**: Implements `gloverlay`, a GL filter that composites a PNG/JPEG image over input video texture.
- **Important symbols/configuration**:
  - Properties: `location`, absolute/relative offsets, overlay width/height, `alpha`.
  - Loads image file on-demand when location changes (`load_file`, JPEG/PNG decoding paths).
  - Rendering path: draw input fullscreen then blend overlay quad with configurable geometry.
- **Dependencies**:
  - `GstGLFilter` framework, GL shaders/VBO.
  - `libjpeg`, `libpng`, typefind helper.
  - GL memory allocator (`GstGLMemory`) for uploaded overlay texture.
- **Integration role**:
  - Utility effect element for logo/watermark overlays in GL pipelines.
- **Risks**:
  - File I/O/decode occurs during transform path when `location_has_changed`; can introduce runtime hiccups.
  - Geometry depends on negotiated window size and offsets; invalid sizes produce placement issues.
  - Error handling in decode/load must fully clear partial state to avoid stale textures.
- **Study notes**:
  - Follow `location_has_changed` + `geometry_change` flags to understand update timing.
  - Compare JPEG vs PNG paths (format conversions, alpha handling differences).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgloverlay.h`

- **Purpose**: Declares `GstGLOverlay` fields for overlay properties, decoded image texture memory, geometry state, and GL objects.
- **Important symbols/configuration**: `location_has_changed`, `geometry_change`, `window_width/height`, `image_width/height`.
- **Dependencies**: `GstGLFilter`, GL funcs.
- **Integration role**: Shared state contract for gloverlay implementation.
- **Risks**: Runtime property changes rely on flags rather than deep locking; mutation timing matters.
- **Study notes**: Use this header as a quick map for which properties force geometry or texture reload.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgloverlaycompositorelement.c`

- **Purpose**: Implements `gloverlaycompositor`, a GL filter that flattens `GstVideoOverlayCompositionMeta` overlays into video textures.
- **Important symbols/configuration**:
  - Caps templates include optional overlay-composition meta feature on sink/src.
  - Allocation proposal adds overlay-composition meta with width/height hint.
  - GL lifecycle: create `GstGLOverlayCompositor` + identity shader in `gl_start`, free in `gl_stop`.
  - Fast path: passthrough if no overlay rectangles.
- **Dependencies**:
  - `GstGLFilter`, `GstBaseTransform`, video overlay composition meta APIs.
  - `GstGLOverlayCompositor` helper.
- **Integration role**:
  - Canonical compositor stage used by other bins/chains (e.g., mixer input chains, sinks) to materialize overlay metadata.
- **Risks**:
  - Meta negotiation/caps feature handling is subtle; mismatches can silently drop overlays.
  - Passthrough logic depends on detecting non-empty overlay meta.
- **Study notes**:
  - Study `_oce_transform_internal_caps()` and `propose_allocation()` together; they define metadata propagation behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgloverlaycompositorelement.h`

- **Purpose**: Declares compositor element state (`shader`, `overlay_compositor`) and type macros.
- **Dependencies**: `GstGLFilter`.
- **Integration role**: Type definition for compositor plugin.
- **Risks**: Minimal; lifecycle correctness depends on `.c` start/stop.
- **Study notes**: Useful to confirm element is lightweight wrapper around shared compositor helper.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglsinkbin.c`

- **Purpose**: Implements `glsinkbin`, an infrastructure bin for GL sink chains: `glupload -> glcolorconvert -> glcolorbalance -> sink`.
- **Important symbols/configuration**:
  - Properties include sink selection plus forwarded `GstBaseSink` controls (`sync`, `qos`, etc.) and color balance controls (`contrast`, `brightness`, `hue`, `saturation`).
  - Signal `create-element` for deferred sink creation.
  - Implements `GstVideoOverlay`, `GstNavigation`, `GstColorBalance` by forwarding to child element implementing the interface.
- **Dependencies**:
  - GStreamer bin/interface APIs, proxy control binding.
  - GL helper elements (`glupload`, `glcolorconvert`, `glcolorbalance`).
- **Integration role**:
  - Reusable base wrapper used by `glimagesink` bin variant and potentially custom GL sinks.
  - Central place for common controls and interface proxying.
- **Risks**:
  - Property forwarding checks param-spec type equality; mismatches silently log and skip.
  - Dynamic sink replacement must handle state/locking correctly to avoid dangling links.
- **Study notes**:
  - Review `gst_gl_sink_bin_set_sink()` and `_connect_sink_element()` for hot-swap behavior limits.
  - Interface forwarding uses `gst_bin_get_by_interface`; can be expensive if called frequently.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglsinkbin.h`

- **Purpose**: Declares `GstGLSinkBin` struct (core chain elements + ghost sink pad) and class hook `create_element`.
- **Dependencies**: GStreamer core/video/gl headers.
- **Integration role**: Public base type for sink-bin wrappers (including `glimagesink` bin aliasing pattern).
- **Risks**: Subclasses relying on struct internals must preserve chain assumptions.
- **Study notes**: Pair with `.c` to understand mandatory internal element order.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglsrcbin.c`

- **Purpose**: Implements `glsrcbin`, source-side infrastructure bin: `src -> glcolorconvert -> gldownload`, exposing a raw-compatible `src` ghost pad.
- **Important symbols/configuration**:
  - Property `src` to inject/replace GL source element.
  - Signal `create-element` for lazy source creation on state change.
- **Dependencies**:
  - GStreamer bin APIs, GL helper elements (`glcolorconvert`, `gldownload`).
- **Integration role**:
  - Reusable wrapper for GL-native sources that need standardized downstream output path.
- **Risks**:
  - Source replacement during READY/NULL transitions is supported but runtime hot-swap semantics are limited.
  - Link assumptions require source has `"src"` pad with expected caps.
- **Study notes**:
  - Compare with `glsinkbin`: same pattern in reverse direction (download instead of upload).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglsrcbin.h`

- **Purpose**: Declares `GstGLSrcBin` state (`src`, `convert`, `download`, ghost `srcpad`) and class hook `create_element`.
- **Dependencies**: GStreamer core + GL headers.
- **Integration role**: Type declaration for extensible GL source bin wrappers.
- **Risks**: Minimal in header; operational risk is in linked element compatibility.
- **Study notes**: Use as reference for expected internal members when subclassing/debugging.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglstereomix.c`

- **Purpose**: Implements `glstereomix`, a `GstGLMixer`/`GstVideoAggregator`-based element that combines left/right streams into stereoscopic multiview output using `GstGLViewConvert`.
- **Important symbols/configuration**:
  - Pad type: `GstGLStereoMixPad` stores `current_buffer`.
  - Property: `downmix-mode` (`GstGLStereoDownmix`).
  - Caps negotiation:
    - `_update_caps()` computes best dimensions/FPS from sink pads, sets separated 2-view intermediate.
    - `_negotiated_caps()` configures `viewconvert` from intermediate to downstream-chosen multiview format.
  - Frame pipeline: collect per-pad buffers → append GL memories into intermediate buffer → `viewconvert` outputs primary/aux buffers.
- **Dependencies**:
  - `GstAggregator`/`GstVideoAggregator`, `GstGLMixer`, `GstGLViewConvert`, GL memory/video meta APIs.
- **Integration role**:
  - Specialized stereoscopic combiner for GL pipelines and encoding/display branches.
- **Risks**:
  - Requires valid buffers on all required inputs; missing one stalls output generation.
  - Output logic differs for `FRAME_BY_FRAME` mode (primary pushed early, aux timestamps cleared); timing issues possible if downstream assumptions differ.
  - Lock-held processing around pad/buffer collection requires careful extension to avoid contention.
- **Study notes**:
  - Start with `gst_gl_stereo_mix_make_output()` and `gst_gl_stereo_mix_process_frames()`.
  - Verify multiview mode/flags conversions when debugging unexpected stereo layout.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglstereomix.h`

- **Purpose**: Declares stereo mixer and pad structs, including `viewconvert`, output buffers, and per-pad current buffer tracking.
- **Important symbols/configuration**:
  - `GstGLStereoMixPad.current_buffer`.
  - `GstGLStereoMix.downmix_mode`, `mix_info`, `primary_out`, `auxilliary_out`.
- **Dependencies**: GL/GStreamer core types.
- **Integration role**: Public type contract for stereo mixer element and custom pad gtype.
- **Risks**: Buffer ownership fields require strict lifecycle discipline with aggregator callbacks.
- **Study notes**: Cross-check header fields with start/stop and output creation paths to understand who allocates/frees each buffer.

