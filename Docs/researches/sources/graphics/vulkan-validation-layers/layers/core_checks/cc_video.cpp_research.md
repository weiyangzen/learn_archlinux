# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_video.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_video.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_video.cpp/chunk-0bbbb626263f-00001-of-00002_research.md` |
| 2 | 262144-404227 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_video.cpp/chunk-0bbbb626263f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0bbbb626263f-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_video.cpp` (chunk 1/2, bytes 0–262144)

### Purpose
Implements Vulkan Video validation logic in `CoreChecks`/`core::Instance` for:
- video profile and profile-list correctness,
- session/session-parameter creation constraints,
- decode/encode command-time checks (H.264/H.265/AV1/VP9),
- rate control and intra-refresh rules,
- format/resource compatibility and DPB/reference-slot consistency.

It is primarily a VUID-driven rule engine that maps spec constraints to `LogError(...)` checks.

### Important symbols and configuration
- Scope helpers:
  - `InsideVideoCodingScope`, `OutsideVideoCodingScope`.
- Format/profile helpers:
  - `GetVideoFormatProperties`, `IsSupportedVideoFormat`, `IsVideoFormatSupported`,
  - `IsBufferCompatibleWithVideoSession`, `IsImageCompatibleWithVideoSession`.
- Profile validation templates:
  - `core::ValidateVideoProfileInfo<T>`,
  - `core::ValidateVideoProfileListInfo<T>`.
- Encode rate control validation stack:
  - `ValidateVideoEncodeRateControlInfo*`,
  - per-codec layer checks and shared QP/QIndex validators.
- Decode validation per codec:
  - `ValidateVideoDecodeInfoH264/H265/AV1/VP9`.
- Encode validation per codec:
  - `ValidateVideoEncodeInfoH264/H265/AV1`.
- Session-parameter add/create validation:
  - `ValidateDecode/Encode*ParametersAddInfo`,
  - quantization-map parameter checks.
- Physical-device query validation:
  - `PreCallValidateGetPhysicalDeviceVideoCapabilitiesKHR`,
  - `PreCallValidateGetPhysicalDeviceVideoFormatPropertiesKHR`,
  - `PreCallValidateGetPhysicalDeviceVideoEncodeQualityLevelPropertiesKHR`.
- Session creation validation (partial in chunk):
  - `PreCallValidateCreateVideoSessionKHR` (continues past chunk end).

### Dependencies
- Internal validation/state systems:
  - `core_validation.h`, `cc_state_tracker.h`,
  - state objects: `vvl::VideoSession`, `VideoSessionParameters`, `CommandBuffer`, `Image`, `Buffer`, `ImageView`, `QueryPool`.
- Utility/logging:
  - `Location`, `Field`, `Struct`, `Func` path builders,
  - `LogError`, `LogObjectList`, `FormatHandle`, enum-to-string helpers.
- Vulkan dispatch/query:
  - `DispatchGetPhysicalDeviceVideoFormatPropertiesKHR`.
- Capability/profile abstraction:
  - `vvl::VideoProfileDesc` and `profile->GetCapabilities()` used heavily for capability-gated checks.

### Integration role
This file is a central policy layer between tracked runtime state and Vulkan Video spec VUID enforcement.  
It validates:
- API call structure (`pNext` chains, required codec-specific structs),
- feature gating (`enabled_features.*`),
- capability limits from profile caps (bitrate/QP/QIndex/rates/tiles/references/extents),
- cross-object compatibility (session ↔ image/buffer/session-params),
- per-command semantic consistency (reference lists, slot indices, frame type/prediction mode/intra-refresh relationships).

### Risks / maintenance hotspots
- Very high coupling to evolving Vulkan Video extensions and VUID IDs; stale VUIDs or capability fields are easy regression points.
- Dense codec-specific branching with duplicated patterns (H264/H265/AV1) increases drift risk.
- Many invariants depend on nuanced `pNext` combinations and session flags; missing one path can silently under-validate.
- Several `assert(false)` default paths imply assumptions about exhaustive codec handling; future codec additions require careful updates.
- Complex AV1 prediction/reference-name logic is error-prone and should be regression-tested thoroughly.

### Study notes
- Read as layered validators:
  1. profile/profile-list validity,
  2. session/session-parameter creation-time limits,
  3. command-time decode/encode semantics.
- Track `vs_state.profile->GetCapabilities()` as the main source of dynamic limits.
- Watch inline session parameter flow (`VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`) vs bound session parameter requirements.
- Chunk ends mid-`PreCallValidateCreateVideoSessionKHR` (`strncmp(...)` line), so remaining session-create checks are in chunk 2.

### Chunk 2: `chunk-0bbbb626263f-00002-of-00002`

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
