# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_buffer_address.h

Source group: `group-022008-92eb7d884ec9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_android.cpp`

**Purpose**
- Implements Android-specific `CoreChecks` / `core::Instance` validation for AHardwareBuffer (AHB) import/export, external format images, and related memory/image binding constraints.
- Enforces Vulkan spec VUIDs for `VK_ANDROID_external_memory_android_hardware_buffer` paths, plus safe no-op stubs when `VK_USE_PLATFORM_ANDROID_KHR` is not defined.

**Important symbols / configuration**
- Format/usage helpers:
  - `GetAhbToVkFormat(uint32_t)` maps AHB formats to Vulkan formats.
  - `string_AHardwareBufferGpuUsage`, `string_AHardwareBufferFormat` format diagnostics.
  - `FullMipChainLevels(VkExtent3D)` derives full mip count.
- Major validators:
  - `PreCallValidateGetAndroidHardwareBufferPropertiesANDROID`
  - `PreCallValidateGetMemoryAndroidHardwareBufferANDROID`
  - `ValidateAllocateMemoryANDROID`
  - `ValidateGetImageMemoryRequirementsANDROID`
  - `ValidateGetPhysicalDeviceImageFormatProperties2ANDROID`
  - `Validate*ImportedHandleANDROID` for buffer/image/tensor
  - `ValidateCreateImageANDROID`, `ValidateCreateImageViewANDROID`
- Compile-time gate:
  - `#if defined(VK_USE_PLATFORM_ANDROID_KHR)` full logic
  - `#else` functions return `false` (no Android checks)

**Dependencies**
- Core validation/state APIs: `core_validation.h`, `vvl::Image`, `vvl::DeviceMemory`, `vvl::SamplerYcbcrConversion`.
- Dispatch queries to driver: external buffer/image format properties, AHB properties.
- PNext parsing via `vku::FindStructInPNextChain`.
- Error infra: `LogError`, `Location`, `Field`, `Struct`, handle/string helpers.

**Integration role**
- Sits on pre-call validation path for memory/image APIs and external format/image view creation.
- Bridges platform-native AHB descriptors (`AHardwareBuffer_describe`) to Vulkan compatibility checks.
- Tracks known external formats via `device_state->ahb_ext_formats_map` to validate image/image-view chains.

**Risks / edge cases**
- Heuristic assumptions in format-property probing (`type=2D`, `tiling=OPTIMAL`) could diverge from unusual producer usage.
- Multiple exception paths around `GPU_DATA_BUFFER` + `BLOB`/`STORAGE` are spec-sensitive and easy to regress.
- Mip-level and usage equivalence checks rely on exact flag mapping; future Android/Vulkan flag additions need updates.
- Driver quirks are already handled (Mali re-query comment), indicating fragility in cross-driver behavior.

**Study notes**
- Focus first on `ValidateAllocateMemoryANDROID`; it contains most policy logic and VUID coverage.
- Track the import vs export split and dedicated-allocation branch behavior.
- Cross-check VUIDs around external format image/image view creation (`01974`, `02396`, `02397`, `02400`) for call-chain understanding.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_buffer.cpp`

**Purpose**
- Implements core buffer-related validation: create/destroy buffer/view, buffer view range/alignment/format rules, descriptor buffer address-space limits, transfer fill commands, and device-address command semantics.

**Important symbols / configuration**
- Reusable helpers:
  - `ValidateBufferUsageFlags(...)`
  - `ValidateBufferViewRange(...)`
  - `ValidateProtectedBuffer(...)`, `ValidateUnprotectedBuffer(...)`
  - `ValidateDeviceAddressCommands(...)`
- Key pre-call validators:
  - `PreCallValidateCreateBuffer`
  - `PreCallValidateCreateBufferView`
  - `PreCallValidateDestroyBuffer`
  - `PreCallValidateDestroyBufferView`
  - `PreCallValidateCmdFillBuffer`
  - `PreCallValidateCmdFillMemoryKHR`
- Descriptor buffer checks:
  - `ValidateCreateBufferDescriptorBuffer` enforces feature/property/flag compatibility and global address-space accounting (`device_state->descriptor_buffer_address_space.*`).
- Video-related creation checks:
  - Handles decode/encode usages and `VK_BUFFER_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR` with `videoMaintenance1`.

**Dependencies**
- State tracker objects: `vvl::Buffer`, `vvl::CommandBuffer`, `vvl::BufferView`.
- Physical/device limits and extension properties: texel alignment, descriptor-buffer address spaces, protectedNoFault, format features.
- Utility math/format helpers: `MostSignificantBit`, `SafeDivision`, `IsIntegerMultipleOf`, `GetTexelBufferFormatSize`, `GetPDFormatProperties`.
- Dispatch helper for external-memory compatibility probing.

**Integration role**
- Central enforcement layer before Vulkan calls execute, using `Location`/VUID-specific errors.
- Connects buffer creation metadata to later command validation (usage flags, protection state, bound memory, sparse coverage).
- Extends validation into newer APIs (`vkCmdFillMemoryKHR`) via device-address-aware checks.

**Risks / edge cases**
- Sparse-buffer full-bound verification in `ValidateDeviceAddressCommands` is nontrivial and marked with TODOs; high regression risk.
- Offset/alignment logic for texel formats divisible by 3 bytes is specialized and easy to break.
- External-memory compatibility uses a representative handle bit (`MostSignificantBit`) and then compares compatibility mask; behavior depends on spec guarantees.
- Comments indicate known complexity around device-address command rules (“stupid mess” TODO), suggesting ongoing spec/implementation churn.

**Study notes**
- Read `PreCallValidateCreateBufferView` end-to-end; it combines multiple spec domains (usage2 override, alignment features, format features, size/range limits).
- For address-command behavior, pair this file with `cc_buffer_address.h` to understand shared patterns and differing validation styles.
- Descriptor buffer limits are cumulative checks, so runtime state (`device_state->descriptor_buffer_address_space`) matters, not just per-call inputs.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_buffer_address.h`

**Purpose**
- Provides a reusable templated helper (`BufferAddressValidation<ChecksCount>`) for validating families of VUIDs tied to one `VkDeviceAddress`, using a two-pass strategy:
  1. Fast pass: find any buffer satisfying all checks.
  2. Error pass: aggregate per-VUID failures across candidate buffers.

**Important symbols / configuration**
- `using ErrorMsgBuffer = std::function<std::string(const vvl::Buffer&)>;`
- Standard message lambdas:
  - `kEmptyErrorMsgBuffer`
  - `kUsageErrorMsgBuffer`
  - `kFlagErrorMsgBuffer`
- `VuidAndValidation` tuple:
  - `vuid`
  - `is_invalid_func`
  - `error_msg_header_func`
  - `error_msg_buffer_func`
- `vuid_and_validations` array size is `ChecksCount + 1`; extra slot reserved for generic “valid VkDeviceAddress / memory bound” check (`VUID-VkDeviceAddress-None-10894`).
- Public entry point:
  - `ValidateDeviceAddress(...)`
- Internal:
  - `HasValidBuffer(...)`
  - `LogInvalidBuffers(...)`

**Dependencies**
- Uses `vvl::DeviceProxy` (not `CoreChecks`) to allow reuse (noted for GPU-AV interoperability).
- Buffer lookup utilities: `GetBuffersByAddress`, `GetNearestBuffersByAddress`.
- Logging/location infrastructure: `LogObjectList`, `Location`, `validator.LogError`.
- Buffer introspection via `buffer->Describe(...)`, memory state checks.

**Integration role**
- Shared abstraction to reduce duplicated device-address validation logic across call sites.
- Produces cleaner diagnostics by grouping failures by violated VUID instead of emitting per-buffer/per-rule noise.
- Supports optional `update_callback` side effects while iterating candidate buffers.

**Risks / edge cases**
- `ChecksCount + 1` convention is subtle; misuse can overwrite or ignore the implicit generic check.
- Correctness depends on caller-provided `is_invalid_func` semantics (must represent invalidity, not validity).
- `VK_WHOLE_SIZE` handling is partially contextual; message warns it is only meaningful in specific API cases.

**Study notes**
- Understand this header as an internal validation framework, not a single API rule implementation.
- When adding a new address-based VUID family, ensure all constraints are expressed in one `BufferAddressValidation` instance so “one buffer must satisfy all” semantics are preserved.
- `DeviceProxy` usage is a deliberate architecture compromise for sharing with GPU-assisted validation.

