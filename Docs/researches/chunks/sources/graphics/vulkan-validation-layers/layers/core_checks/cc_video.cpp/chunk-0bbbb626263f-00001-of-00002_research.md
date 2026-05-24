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
