# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/vulkan/sdl3_vulkandec.c

Source group: `group-024671-aa349e1839ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/vulkan/meson.build`
- **Purpose**: Build Vulkan example binaries under `tests/examples`; skip this subdir entirely when Vulkan support is unavailable.
- **Important symbols/config**:  
  - `if not gstvulkan_dep.found() subdir_done()` hard-gates all targets.  
  - Builds `vulkanenc` from `vulkanenc.c` + shared `../key-handler.c`.  
  - Conditionally builds `sdl3_vulkandec` only if `dependency('sdl3', version: '>=3.2.0', required: get_option('examples'))` resolves.
  - Adds `-DGST_USE_UNSTABLE_API` to both targets.
- **Dependencies**: `gst_dep`, `gstbase_dep`, `gstvideo_dep` for `vulkanenc`; `gst_dep`, `gstapp_dep`, `gstvulkan_dep`, `sdl3_dep` for `sdl3_vulkandec`.
- **Integration role**: Test/example-only binaries (`install: false`) that exercise Vulkan encode/decode paths and SDL3 interop.
- **Risks**: Build behavior depends on Meson `examples` option and system SDL3 availability; unstable API define implies potential breakage across GStreamer versions.
- **Study notes**: Read this as feature-gating + optional example wiring, not production packaging.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/vulkan/sdl3_vulkandec.c`
- **Purpose**: SDL3 callback-style app that decodes H.264 via `vulkanh264dec` and renders Vulkan-backed frames in an SDL Vulkan renderer.
- **Important symbols/config**:  
  - `AppData` central state: pipeline/bus, Vulkan instance/device, SDL window/renderer/texture, sync primitives, sample handoff flags.  
  - Pipeline: `filesrc ! parsebin ! vulkanh264dec ! appsink name=vksink`.  
  - Appsink caps forced to `video/x-raw(memory:VulkanImage)`.  
  - `pad_query_cb()` answers context queries via `gst_vulkan_handle_context_query(...)`.  
  - `vulkan_init()` picks a device with required queue capabilities (graphics/transfer + video decode codec support).  
  - `sdl_format_from_vk()` maps Vk formats to SDL pixel formats for texture creation.
- **Dependencies**: GStreamer core/app/video/vulkan APIs, Vulkan types/queue flags, SDL3 window/renderer/events/thread callbacks.
- **Integration role**: Demonstrates zero-copy-ish Vulkan image flow from GStreamer decode into SDL renderer using shared Vulkan instance/device handles.
- **Risks**:  
  - Heavy use of `g_assert*` (unexpected formats/memory layout cause abort).  
  - Uses internal Vulkan struct fields (`physical_device`, queue-family internals) with unstable API assumptions.  
  - Cross-thread coordination (`get_sample` waits on condition) can stall if render loop stops progressing.  
  - `GCond` lifecycle is not explicitly initialized/cleared in shown code; portability/maintenance risk.
- **Study notes**: Focus on three boundaries: GStreamer bus/error lifecycle, appsink-to-main-thread frame handoff, and Vulkan context propagation into downstream elements/SDL.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/vulkan/vulkanenc.c`
- **Purpose**: Interactive Vulkan encoder reconfiguration demo (currently H.264 path) with live keyboard-driven property/caps changes during playback.
- **Important symbols/config**:  
  - Globals: `width`, `height`, `rc_ctrl`, `alive`, `loop`; guarded by `input_lock`.  
  - `TestCallbackData` stores pipeline, encoder, capsfilter, probe state, previous resolution.  
  - Element chain: `videotestsrc ! capsfilter ! videoconvert ! vulkanupload ! vulkanh264enc ! [h264parse] ! avdec_h264 ! videoconvert ! autovideosink`.  
  - `resolution_change_probe()` intercepts buffers, forwards manually, and mutates caps when dimensions change.  
  - `keyboard_cb()` changes bitrate/quality/QP/rate-control, triggers keyframe (`gst_video_event_new_upstream_force_key_unit`), and can quit.
- **Dependencies**: GStreamer core/video APIs, local `key-handler` helper, specific runtime plugins (`vulkanh264enc`, `vulkanupload`, parser/decoder/sinks).
- **Integration role**: Serves as a manual stress/demo harness for runtime encoder property tuning and dynamic resolution changes.
- **Risks**:  
  - **Bug**: `codec` is freed before unsupported-codec error path prints it (`Unsupported codec: %s`), so message uses freed memory.  
  - Probe’s manual `gst_pad_chain(peer, buffer)` + `GST_PAD_PROBE_HANDLED` is invasive and can be fragile with pipeline behavior.  
  - Keyboard-driven dimension changes may violate encoder constraints (alignment/minimums) and fail downstream.  
  - Multiple `exit(1)` paths skip structured teardown.
- **Study notes**: Good file to trace dynamic reconfiguration patterns, but treat it as experimental example code rather than robust application architecture.

