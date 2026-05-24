# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkviewconvert.h

Source group: `group-024349-6be85b3d2352`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkupload.c`

- **Purpose:** Implements `vulkanupload` (`GstBaseTransform`) to move video frames into Vulkan-backed memory, supporting passthrough and conversion across `SystemMemory`, `VulkanBuffer`, and `VulkanImage`.
- **Important symbols/config:** `UploadMethod` table (`buffer_upload`, `raw_to_buffer_upload`, `raw_to_image_upload`, `buffer_to_image_upload`), dynamic method selection via `current_impl`, caps feature rewriting with `_set_caps_features_with_passthrough()`, queue/device setup in `change_state`.
- **Core flow:** Negotiation picks a method in `gst_vulkan_upload_set_caps()`, allocation is proposed/decided with Vulkan pools, real upload work happens in `prepare_output_buffer()` (not `transform()`), with fallback to next method if current one fails.
- **Dependencies:** GStreamer base/video APIs, Vulkan GStreamer helpers (`gst_vulkan_operation_*`, buffer/image pools, queue/context helpers), Vulkan commands (`vkCmdPipelineBarrier`, `vkCmdCopyBufferToImage`).
- **Integration role:** Bridge element used in Vulkan pipelines to normalize upstream memory into Vulkan resources for downstream Vulkan filters/sinks; also handles context/queue propagation.
- **Risks/study notes:**  
  - Method fallback at runtime can mask performance regressions if first-choice upload path fails frequently.  
  - Explicit barrier/layout handling is critical; sync2/non-sync2 split doubles validation surface.  
  - `RawToImage` internal `in_pool` lifetime/reallocation logic is subtle and tied to caps changes (fps intentionally ignored for pool reallocation).  
  - `transform()` is effectively no-op by design; behavior depends on `prepare_output_buffer()` hook.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkupload.h`

- **Purpose:** Public/private type and method contract for `GstVulkanUpload`.
- **Important symbols/config:** `struct UploadMethod` function-pointer interface (`new_impl`, `transform_caps`, `set_caps`, `propose_allocation`, `perform`, `free`); `GstVulkanUpload` stores `instance/device/queue`, caps, method impl array, `current_impl`.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`, `gst/vulkan/vulkan.h`; inherits `GstBaseTransform`.
- **Integration role:** Enables pluggable upload strategies in `vkupload.c` while keeping element instance state centralized.
- **Risks/study notes:** ABI-sensitive struct layout; method contract assumes each implementation is robust to repeated caps/allocation cycles and fallback retries.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkviewconvert.c`

- **Purpose:** Implements `vulkanviewconvert`, a Vulkan image-to-image multiview/stereo layout converter using fullscreen-quad shaders.
- **Important symbols/config:**  
  - `ViewUpdate` uniform payload (swizzles, texture offsets/scales, output mode, downmix matrices).  
  - Properties: `input/output mode override`, `input/output flags override`, `downmix-mode`.  
  - Shader assets: `identity.vert`, `view_convert.frag`.
- **Core flow:** Caps transform expands multiview possibilities (`_expand_structure`), fixates geometry/PAR (`fixate_size`), `transform()` builds image views + descriptor set + uniform buffer, records draw commands, submits via Vulkan queue/fence.
- **Dependencies:** `GstVulkanVideoFilter`, fullscreen quad helper, Vulkan descriptor/pipeline APIs, GStreamer multiview caps/value utilities.
- **Integration role:** Negotiation-heavy converter in Vulkan image domain; handles stereo packing/unpacking/downmix while preserving GPU path.
- **Risks/study notes:**  
  - Caps expansion/fixation is complex; easy place for negotiation edge-case bugs (PAR, half-aspect, mode/flags masks).  
  - Swizzle/reorder logic depends on both GStreamer and Vulkan format metadata; packed YUV special-cases are fragile.  
  - Descriptor layout size tied to plane count (`n_mems * 2 + 1`); verify assumptions for unusual formats.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkviewconvert.h`

- **Purpose:** Type definition and API declaration for `GstVulkanViewConvert`.
- **Important symbols/config:** `GstVulkanStereoDownmix` enum (three Dubois anaglyph modes), instance fields for mode/flag overrides, `quad`, and cached `uniform`.
- **Dependencies:** GStreamer + Vulkan headers; inherits `GstVulkanVideoFilter`.
- **Integration role:** Declares plugin element contract consumed by implementation/registration macros.
- **Risks/study notes:** Property defaults and enum ordering must stay aligned with shader/uniform expectations (downmix matrix indexing depends on enum order).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkvp9dec.c`

- **Purpose:** Vulkan-backed VP9 decoder element (`vulkanvp9dec`) built on `GstVp9Decoder` + Vulkan video decode extensions.
- **Important symbols/config:**  
  - Decoder state: `instance/device`, `graphic_queue/decode_queue`, `GstVulkanDecoder *decoder`.  
  - Per-picture state: `GstVulkanVp9Picture` with Vulkan decode structs, DPB slot index, segmentation/loop-filter payloads.  
  - DPB management: `GST_VULKAN_VP9_MAX_DPB_SLOTS`, `free_slot_mask`, `_find_next_slot_idx()`.
- **Core flow:** `open()` discovers queues and creates `GstVulkanDecoder`; `new_sequence()` starts/restarts decoder on profile/size changes; `new_picture()/decode_picture()/end_picture()/output_picture()` map VP9 headers to Vulkan std structs and submit decode work.
- **Dependencies:** `gstvp9decoder` codec parser/base class, Vulkan decoder private API, Vulkan video KHR structs/caps querying, Vulkan image buffer pool.
- **Integration role:** Hardware decode endpoint producing `video/x-raw(memory:VulkanImage)` for downstream Vulkan elements or download path.
- **Risks/study notes:**  
  - Capability/negotiation path is tightly coupled to device-reported Vulkan video limits; unsupported profiles/subsampling paths intentionally rejected.  
  - DPB slot mask bookkeeping must remain exact; leaks/corruption here can stall decode.  
  - Resolution-change handling renegotiates and preserves DPB continuity via max-resolution DPB pool sizing; good for correctness but can increase memory usage.  
  - Decoder currently waits between frames in decode path for synchronization safety; may limit throughput depending on backend behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/vkvp9dec.h`

- **Purpose:** Minimal public declaration for registering per-device VP9 Vulkan decoder element.
- **Important symbols/config:** `gst_vulkan_vp9_decoder_register(GstPlugin*, GstVulkanDevice*, guint rank)`.
- **Dependencies:** Vulkan GStreamer header only.
- **Integration role:** Entry point used by plugin init/registration code to instantiate device-specific decoder types/features.
- **Risks/study notes:** Registration is device-dependent; callers must pass valid Vulkan device with VP9 decode capability or registration will fail gracefully.

