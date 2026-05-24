## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_video.cpp` (chunk `0bbbb626263f-00002-of-00002`)

### Purpose
This chunk implements **pre-call validation** for Vulkan video APIs in `CoreChecks`, mainly:
- video session lifecycle/memory binding
- video session parameters create/update/get/destroy
- command recording validation for begin/end/control video coding
- decode/encode command argument, state, and capability checks

It maps API misuse to specific Vulkan **VUID** errors via `LogError`.

### Important symbols and configuration
- Entry points:
  - `PreCallValidateCreateVideoSessionParametersKHR`
  - `PreCallValidateUpdateVideoSessionParametersKHR`
  - `PreCallValidateGetEncodedVideoSessionParametersKHR`
  - `PreCallValidateCmdBeginVideoCodingKHR`
  - `PreCallValidateCmdDecodeVideoKHR`
  - `PreCallValidateCmdEncodeVideoKHR`
  - plus destroy/bind/control/end validators
- Key state objects:
  - `vvl::VideoSession`, `vvl::VideoSessionParameters`, `vvl::CommandBuffer`, `vvl::Buffer`, `vvl::ImageView`, `vvl::QueryPool`
- Heavy use of `pNext` parsing:
  - `vku::FindStructInPNextChain<...>()` per codec/profile feature
- Feature/capability gates:
  - `enabled_features.videoMaintenance2`, `videoEncodeIntraRefresh`
  - profile caps (`maxLevel`, `maxQualityLevels`, DPB/output flags, GOP requirements, alignment constraints)
  - session flags for inline queries, protected content, quantization/emphasis maps
- Resource/layout/usage checks:
  - image/buffer compatibility with session profile
  - required usage bits (`VIDEO_DECODE_*`, `VIDEO_ENCODE_*`)
  - required layouts (`VIDEO_DECODE_*`, `VIDEO_ENCODE_*`)
  - DPB slot bounds, uniqueness, and bound-resource consistency
- Query checks:
  - active query capacity (`opCount`)
  - inline query type/profile compatibility and queue-family support

### Dependencies
- Internal validation helpers: `ValidateVideoPictureResource`, `ValidateVideoImageLayout`, `ValidateVideoEncodeRateControlInfo`, codec-specific `ValidateVideo*Info*`, etc.
- Formatting/string helpers: `FormatHandle`, `string_VideoProfileDesc`, enum-string helpers.
- Relies on tracked runtime state (`device_state`, queue family extended props, bound resources, command buffer transient state).

### Integration role
This is the **runtime safety gate** between app calls and driver execution in the validation layer.  
It enforces cross-object consistency (session ↔ params ↔ command buffer ↔ resources), codec-specific rules, and feature/capability contracts before commands are recorded/executed.

### Risks / notable observations
- Very high branch density; easy to introduce copy/paste mismatches across codec paths.
- Potential typo in VUID literal:  
  - `"VUID-VkVideoSessionParametersCreateInfoKHR-videoSessionParametersTemplate-08310)"` includes trailing `)` in the ID string.
- Possible location-tag copy/paste issue: in H.265 get-info path, location uses `Struct::VkVideoEncodeH264SessionParametersGetInfoKHR`.
- Uses `1 << memoryTypeIndex` in memory type-bit test; Vulkan limits make this mostly safe, but unsigned shift (`1u`) is usually clearer/safer style.
- Multiple `assert(false)` unreachable paths (e.g., VP9 parameter update branch) assume invariant correctness; debug-only crash if violated.

### Study notes
- Read this by API flow, not linearly:
  1. session create/bind  
  2. session params create/update/get  
  3. cmd begin/control/decode/encode
- For each API, track the same validation pattern:
  - object existence/state
  - feature/capability gate
  - `pNext` struct presence
  - format/usage/layout compatibility
  - slot/index/count/alignment bounds
  - codec-specific tail checks
- Good reference chunk for understanding how Vulkan Validation Layers encode spec VUIDs into concrete object/state checks.
