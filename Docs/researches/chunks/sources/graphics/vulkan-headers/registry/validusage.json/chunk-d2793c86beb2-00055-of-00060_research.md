## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00055-of-00060`)

### Purpose
This chunk defines **Valid Usage ID (VUID)** rules for Vulkan video coding objects and commands, mainly around:
- Video profile/capability discovery
- Video session/session-parameters creation and updates
- Begin/control/end video coding scopes
- Decode command validation (`vkCmdDecodeVideoKHR`)
- Early encode-related query/session-parameter retrieval rules

### Important symbols and configuration patterns
- Core structs/functions covered heavily:
  - `VkVideoProfileInfoKHR`, `VkVideoCapabilitiesKHR`
  - `vkGetPhysicalDeviceVideoCapabilitiesKHR`, `vkGetPhysicalDeviceVideoFormatPropertiesKHR`
  - `VkVideoSessionCreateInfoKHR`, `vkCreateVideoSessionKHR`, `vkBindVideoSessionMemoryKHR`
  - `VkVideoSessionParametersCreateInfoKHR`, `vkUpdateVideoSessionParametersKHR`
  - `vkCmdBeginVideoCodingKHR`, `vkCmdControlVideoCodingKHR`, `vkCmdEndVideoCodingKHR`
  - `vkCmdDecodeVideoKHR`, `VkVideoDecodeInfoKHR`
- Repeated validation themes:
  - Strict `sType` requirements and `pNext` allow-lists with unique `sType` in chains
  - Feature-gated flags (`videoMaintenance1/2`, `videoEncodeQuantizationMap`, `videoEncodeAV1`, `videoDecodeVP9`, `videoEncodeRgbConversion`, etc.)
  - Capability cross-checking against queried limits (`maxDpbSlots`, `maxActiveReferencePictures`, coded extents, quality levels)
  - Codec-specific required extension structs for H264/H265/VP9/AV1 in `pNext`
  - Resource layout/usage constraints (`VK_IMAGE_USAGE_VIDEO_*`, decode layouts, protected/unprotected compatibility)

### Dependencies
- Depends on Vulkan video extension model:
  - Queue family video capabilities/properties
  - Queried capabilities and format properties as prerequisites for valid create/decode params
- Depends on codec-standard parameter payload types:
  - `StdVideoH264*`, `StdVideoH265*`, `StdVideoAV1*`, `StdVideoDecode*`
- Depends on session state machines:
  - Session initialization state, DPB slot state, update sequence counters, bound session-parameters presence

### Integration role
This is a **validation rules dataset** consumed by Vulkan validation/documentation tooling. It encodes the normative constraints that implementations/layers use to:
- Reject invalid app API usage early
- Enforce cross-object consistency (profile ↔ capabilities ↔ session ↔ commands)
- Enforce codec-specific decode/encode contract details during command recording/execution

### Risks and sharp edges
- High complexity in `pNext` composition: missing one codec-specific struct can invalidate calls.
- Easy misconfiguration from capability-driven constraints (formats, limits, flags) if apps skip capability queries.
- Decode path has many stateful constraints (DPB slot matching, unique reference resources, session parameter presence, inline-session-parameter exceptions).
- Protected memory/no-fault rules create subtle protected/unprotected command buffer and image/buffer compatibility pitfalls.
- AV1/VP9/H264/H265 each have different required offsets/reference semantics; mixing assumptions across codecs is error-prone.

### Study notes
- Read this chunk as a pipeline:
  1. Profile selection
  2. Capability/format query
  3. Session creation + memory binding
  4. Session-parameters creation/update
  5. Begin/control/end coding scope
  6. Per-codec decode command constraints
- Build a per-codec checklist for required `pNext` structs and session-parameter requirements; that is the densest failure surface in this segment.
- Track VUID families by command/struct (`VkVideoSessionCreateInfoKHR-*`, `vkCmdDecodeVideoKHR-*`) to map validation errors back quickly.
