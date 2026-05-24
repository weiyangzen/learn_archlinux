# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkoverlaycompositor.c

Source group: `group-024348-5e69319dec5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkh264enc.c`
- **Purpose:** Implements `vulkanh264enc`, a `GstH264Encoder` subclass that drives Vulkan Video H.264 encode sessions and emits `video/x-h264` byte-stream AUs.
- **Important symbols/config:** `GstVulkanH264Encoder`, per-frame `GstVulkanH264EncoderFrame`, property set (`bitrate`, `aud`, `quality`, `rate-control`, `qp-i/p/b`, `min-qp`, `max-qp`), SPS/PPS conversion macros (`SPS_GST_2_VK`, `PPS_MEMBERS`), callbacks `_setup_codec_pic` and `_setup_rc_pic`.
- **Dependencies:** GStreamer H.264 base encoder/parsers/bitwriter (`gsth264encoder`, `gsth264parser`, `gsth264bitwriter`), private Vulkan encoder API (`gstvkencoder-private.h`), Vulkan video encode KHR structs/caps.
- **Integration role:** Handles sequence/profile negotiation, session parameter updates, DPB/reference list translation, bitstream header generation (AUD/SPS/PPS/filler), buffer-pool proposal, and device-specific element registration.
- **Risks:** Integer bug in RC setup (`initialVirtualBufferSizeInMs = cpb_size * (3 / 4)` becomes `0`); many `g_assert`/`g_assert_not_reached` paths can hard-abort on unsupported input/driver behavior; TODO notes missing multi-slice support; driver SPS/PPS overrides are currently forcibly ignored.
- **Study notes:** Good reference for Gst→StdVideo/Vulkan struct mapping patterns and runtime capability clamping; compare with VA encoder elements for RC behavior parity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkh264enc.h`
- **Purpose:** Public registration surface for the Vulkan H.264 encoder element.
- **Important symbols/config:** `gst_vulkan_h264_encoder_register(GstPlugin*, GstVulkanDevice*, guint rank)`.
- **Dependencies:** `gst/vulkan/vulkan.h` types only.
- **Integration role:** Called by plugin init/device enumeration code to register per-device encoder features.
- **Risks:** Minimal; correctness depends on `vkh264enc.c` and caller lifecycle.
- **Study notes:** Confirms this element is registered dynamically per Vulkan device, not as a single static type.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkh265dec.c`
- **Purpose:** Implements `vulkanh265dec`, a `GstH265Decoder` subclass using Vulkan Video decode for H.265/HEVC.
- **Important symbols/config:** `GstVulkanH265Decoder`, per-picture `GstVulkanH265Picture`, large SPS/PPS/VPS translation helpers (`_fill_sps/_fill_pps/_fill_vps`), decode lifecycle hooks (`new_sequence`, `new_picture`, `start_picture`, `decode_slice`, `end_picture`, `output_picture`).
- **Dependencies:** `gsth265decoder` codec base, private Vulkan decoder/physical-device APIs, Vulkan decode H.265 KHR structs/capabilities, overlay of parser-side HEVC metadata into StdVideo structures.
- **Integration role:** Negotiates decoder output format and Vulkan-image caps, builds/updates video-session params, allocates output+DPB pools, maps DPB references to slot indices, and submits per-picture decode info with slice offsets.
- **Risks:** Likely use-after-unref in `decide_allocation` (`new_caps` is unreffed before `gst_vulkan_decoder_create_dpb_pool(self->decoder, new_caps)`); duplicated helper logic noted by FIXME; conservative `gst_vulkan_decoder_wait` per frame can limit throughput; heavy reliance on parser completeness (multiple FIXMEs where parser data is missing).
- **Study notes:** This is the key file for understanding Vulkan decode DPB slot management and how GStreamer H.265 parser structures are translated into Vulkan `StdVideoDecodeH265*`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkh265dec.h`
- **Purpose:** Public registration API for the Vulkan H.265 decoder.
- **Important symbols/config:** `gst_vulkan_h265_decoder_register(GstPlugin*, GstVulkanDevice*, guint rank)`.
- **Dependencies:** Vulkan GStreamer headers only.
- **Integration role:** Entry point for per-device decoder feature registration.
- **Risks:** None beyond caller/context correctness.
- **Study notes:** Mirrors the H.264 encoder header pattern.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkimageidentity.c`
- **Purpose:** Implements `vulkanimageidentity`, a Vulkan image-to-image copy/filter using a fullscreen quad pass-through shader pair.
- **Important symbols/config:** `gst_vulkan_image_identity_start/stop/set_caps/transform`, pad caps restricted to Vulkan BGRA images.
- **Dependencies:** `GstVulkanVideoFilter` base, `gst_vulkan_full_screen_quad_*` helpers, embedded identity shaders (`identity.vert`, `identity.frag`).
- **Integration role:** Lightweight GPU copy/normalization element for Vulkan-image pipelines.
- **Risks:** Narrow format support (`BGRA` only); runtime failures if shader creation or quad draw fails.
- **Study notes:** Smallest example of Vulkan filter element lifecycle in this module.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkimageidentity.h`
- **Purpose:** Type declaration for `GstVulkanImageIdentity`.
- **Important symbols/config:** Type macros, struct fields (`quad`, `uniforms`), `GST_ELEMENT_REGISTER_DECLARE(vulkanimageidentity)`.
- **Dependencies:** GStreamer core/video/vulkan headers.
- **Integration role:** Exposes class/instance layout to the C implementation and plugin registry.
- **Risks:** `uniforms` field appears unused in current `.c`, potential dead state.
- **Study notes:** Legacy-style manual type macros, unlike newer `G_DECLARE_*` style used elsewhere.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkoverlaycompositor.c`
- **Purpose:** Implements `vulkanoverlaycompositor`, rendering `GstVideoOverlayCompositionMeta` rectangles directly into Vulkan-image frames.
- **Important symbols/config:** Internal `vk_overlay` cache objects, `vk_overlay_upload` (CPU buffer -> Vulkan staging/image -> textured quad), `transform_ip` that draws overlays in-place and removes composition metas afterward.
- **Dependencies:** `GstVulkanVideoFilter`, `GstVideoOverlayComposition` APIs, fullscreen quad renderer, Vulkan command buffer/barrier/submit primitives, swizzle fragment shader.
- **Integration role:** Bridges metadata-based subtitle/OSD overlays into actual pixels for downstream elements that do not consume overlay meta.
- **Risks:** Upload path is expensive (per-overlay staging/copy/sync); overlay reuse keyed by rectangle pointer identity may miss content changes if object reuse semantics vary; manual barrier/queue handling is complex and error-prone.
- **Study notes:** Strong reference for Vulkan-side overlay blending setup (premultiplied vs straight alpha factors) and meta-to-rendered-pixel conversion.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkoverlaycompositor.h`
- **Purpose:** Final-type declaration for overlay compositor element.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GstVulkanOverlayCompositor, ...)`, registration declare macro.
- **Dependencies:** GStreamer/video/vulkan headers.
- **Integration role:** Public type surface for element registration and use.
- **Risks:** None significant.
- **Study notes:** Uses modern GLib type declaration style.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkshaderspv.c`
- **Purpose:** Implements `vulkanshaderspv`, a programmable Vulkan filter loading SPIR-V vertex/fragment shaders from bytes or file paths.
- **Important symbols/config:** Properties `vertex`, `fragment`, `vertex-location`, `fragment-location`; binary validator (`SPIRV_MAGIC_NUMBER_*`); uniform block `ShaderUpdateData { time, width, height }`; fullscreen quad draw path.
- **Dependencies:** `GstVulkanVideoFilter`, Vulkan shader creation API, GIO file IO for path loading, embedded identity shader fallback.
- **Integration role:** Generic GPU effect stage for custom shader pipelines without writing a new plugin.
- **Risks:** Shader binaries are validated only by size/magic (not semantic compatibility); potential lock scope and resource handling complexity in `start`; file-path loading has runtime IO failure surface.
- **Study notes:** Useful template for property-driven shader hot configuration and per-frame uniform updates using Vulkan host-visible buffers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkshaderspv.h`
- **Purpose:** Type and struct declaration for shader-SPIRV filter.
- **Important symbols/config:** Stores in-memory/path shader sources (`GBytes *vert/frag`, `gchararray vert_path/frag_path`), quad and uniforms handles.
- **Dependencies:** GStreamer/video/vulkan headers.
- **Integration role:** Defines instance state used by runtime shader loader and draw logic.
- **Risks:** Field `period` appears unused; keep in mind for cleanup/refactor.
- **Study notes:** Good at-a-glance map of mutable shader source inputs supported by the element.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vksink.c`
- **Purpose:** Implements `vulkansink`, a `GstVideoSink` that presents Vulkan-image frames through `GstVulkanSwapper` to a Vulkan window/display.
- **Important symbols/config:** State transitions allocate/release instance/device/window/swapper; properties `force-aspect-ratio`, `pixel-aspect-ratio`, read-only `device`; navigation and video-overlay interface hooks; caps negotiation via swapper-supported formats.
- **Dependencies:** GStreamer base/video sink APIs, Vulkan display/window/swapper abstractions, navigation/video-overlay interfaces.
- **Integration role:** Terminal renderer for Vulkan memory pipelines and user input bridge (mouse/key events translated to navigation events).
- **Risks:** Subtle property name inconsistency when configuring swapper (`force_aspect-ratio` string) may be fragile; heavy setup in `READY->PAUSED` can fail late; input/display coordinate mapping depends on accurate negotiated geometry.
- **Study notes:** Central file for understanding how Vulkan elements participate in GStreamer context propagation and sink lifecycle.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vksink.h`
- **Purpose:** Struct definitions and register API for `GstVulkanSink`.
- **Important symbols/config:** `GstVulkanSink` fields for instance/device/display/window/swapper, aspect-ratio properties, negotiated `GstVideoInfo`, window handle, input signal IDs.
- **Dependencies:** GStreamer video sink + Vulkan headers.
- **Integration role:** Captures runtime sink state shared across query/caps/render/navigation code paths.
- **Risks:** Lifecycle correctness depends on matching unref/close order in `.c`.
- **Study notes:** Helpful map of what sink resources are long-lived across states vs per-playback session.

