# Research: sources/graphics/vulkan-validation-layers/layers/stateless/sl_synchronization.cpp

Source group: `group-022058-8f8c32cbb2f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_spirv.cpp`
- **Purpose:** Core stateless SPIR-V validator implementation; enforces Vulkan feature/property/limit VUIDs without requiring full pipeline state.
- **Important symbols/configuration:** `SpirvValidator::Validate` orchestration; targeted passes like `ValidateAtomicsTypes`, `Validate8And16BitStorage`, `ValidateShaderFloatControl`, `ValidateExecutionModes`, `ValidateShaderTensor`; helper `VariableInstInfo` + `GetVariableInfo`; special untyped-pointer gate via `check_untyped_pointers`.
- **Dependencies:** `spirv::Module`, `spirv::Instruction`, `spirv::EntryPoint`, `spirv::StatelessData`; generated SPIR-V helpers (opcode/operand-position logic); device features/properties/extensions captured by `SpirvValidator`.
- **Integration role:** Called from stateless shader/module validation path; consumes pre-indexed module `static_data_`/`stateless_data` instruction lists and emits `LogError` VUID diagnostics.
- **Risks:** Heavy reliance on “spirv-val will catch” assumptions; TODO-marked gaps (e.g., some workgroup/untyped-pointer layout cases); feature cross-product complexity raises regression risk when new SPIR-V/Vulkan features land.
- **Study notes:** Trace where `spirv::StatelessData` is built and where `ValidateShaderCapabilitiesAndExtensions` (generated) is emitted to understand full coverage.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_spirv.h`
- **Purpose:** Declaration of `stateless::SpirvValidator` API and all stateless SPIR-V check entry points.
- **Important symbols/configuration:** Constructor binds immutable references to API version, enabled extensions/features, core/ext physical-device properties, and `SpecialSupported`; private check-method surface mirrors `.cpp`.
- **Dependencies:** `Logger`, `SpecialSupported`, forward-declared SPIR-V model types, `vvl::StatelessDeviceData`.
- **Integration role:** Contract between stateless device context and SPIR-V validation implementation.
- **Risks:** Large method surface increases maintenance overhead; signature drift between header/impl is easy to introduce.
- **Study notes:** Compare with generated-capability validation declarations and call sites in stateless validation dispatch.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_synchronization.cpp`
- **Purpose:** Stateless synchronization-focused manual checks for semaphore/event creation and sync2 dependency structures.
- **Important symbols/configuration:** `ValidateDependencyInfo`; Metal export-object checks under `VK_USE_PLATFORM_METAL_EXT`; address-flag validation for `VkMemoryRangeBarrierKHR` from dependency `pNext`.
- **Dependencies:** `Context` helpers (`ValidateStructPnext`, `ValidateDeviceAddressFlags`), `vku::FindStructInPNextChain`, generated enum flag metadata.
- **Integration role:** Pre-call hooks for `vkCmdPipelineBarrier2`, `vkCmdSetEvent2`, `vkCmdWaitEvents2`, plus semaphore/event create entry points.
- **Risks:** Validation scope is intentionally narrow (only selected `pNext` structs and address flags), so spec additions require explicit expansion.
- **Study notes:** Follow `ValidateDeviceAddressFlags` and VUID mapping in `sl_vuid_maps.*` to see how function-specific VUIDs are selected.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_tensor.cpp`
- **Purpose:** ARM tensor extension stateless validation, mainly `vkCreateTensorARM` and tensor description constraints.
- **Important symbols/configuration:** `ValidateTensorDescriptionARM`; feature gates (`tensors`, `tensorNonPacked`, `maintenance11`, `protectedMemory`, `descriptorBufferCaptureReplay`); limits checks against `tensor_properties`; external-memory compatibility query via `GetPhysicalDeviceExternalTensorPropertiesARM`.
- **Dependencies:** `vk_format_utils` (component/block size), math helper `IsIntegerMultipleOf`, pNext-chain helpers, physical-device tensor properties.
- **Integration role:** Manual pre-call validator for `CreateTensorARM`, including sharing-mode, flags, strides/dimensions, and external handle compatibility.
- **Risks:** Many interdependent numeric checks (strides, dimensions, total elements, overflow flag) are sensitive to boundary errors; extension evolution can invalidate assumptions about required pNext/flags.
- **Study notes:** Cross-check with ARM tensor spec language for packed/non-packed semantics and aliasing constraints.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_utils.cpp`
- **Purpose:** Shared stateless validation utility layer for generic parameter checks (strings, flags, bools, pNext, allocation callbacks, API promotion).
- **Important symbols/configuration:** `CheckPromotedApiAgainstVulkanVersion` overloads; `ValidateStructPnext` chain walker (duplicate/unknown stype detection + per-struct content hooks); `ValidateFlags`/`ValidateFlags64` + single-bit rules; `ValidateDeviceAddressFlags`; UTF-8-ish `ValidateVkString`.
- **Dependencies:** `Context` logging/error location framework, extension-state helpers, `sl_vuid_maps` for dynamic VUID lookup, generated flag metadata.
- **Integration role:** Foundational helper API used across many manual `PreCallValidate*` implementations.
- **Risks:** Centralized helper changes can fan out widely; pNext policy exceptions and warning-only behavior can create subtle acceptance differences; debug-time asserts in downstream VUID maps can terminate on unmapped cases.
- **Study notes:** Read alongside `stateless_validation.h` and generated validation code to understand when helpers are chosen vs autogen checks.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_vuid_maps.cpp`
- **Purpose:** Function/location-aware VUID lookup tables for errors where a single logical rule maps to multiple API-specific VUID strings.
- **Important symbols/configuration:** `GetPipelineBinaryInfoVUID`, `GetPipelineCreateFlagVUID`, `GetAddressFlagVUID`; enums in header drive selection.
- **Dependencies:** `Location` (`Func`, `Field`), `FindVUID` utility, standard maps/arrays.
- **Integration role:** Keeps VUID routing logic out of validators; used by stateless helpers (notably address-flag checks).
- **Risks:** Manual mapping table maintenance (missing new APIs/fields causes assertions or UNASSIGNED fallbacks); branch coverage is essential.
- **Study notes:** Audit against current Vulkan command set whenever new APIs that carry address flags or pipeline-create structs are added.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_vuid_maps.h`
- **Purpose:** Declarations for VUID-map enums and lookup functions.
- **Important symbols/configuration:** `PipelineBinaryInfoError`, `PipelineCreateFlagError`, `AddressFlagError`; corresponding getters.
- **Dependencies:** `Location` forward declaration, `<string>`.
- **Integration role:** Shared interface between stateless validators/utilities and VUID map implementation.
- **Risks:** Enum additions without implementation updates can compile but fail logically at runtime/assert paths.
- **Study notes:** Keep header/impl synchronized and verify all enum values are exhaustively handled.

### `sources/graphics/vulkan-validation-layers/layers/stateless/sl_wsi.cpp`
- **Purpose:** Stateless WSI validation for swapchains, surface queries, presentation, platform-specific surface creation, and calibrated timestamp structures.
- **Important symbols/configuration:** `ValidateSwapchainCreateInfo` + `ValidateSwapchainCreateInfoMaintenance1`; acquire/present sanity checks; surfaceless-query gating; pNext coupling checks (present mode/scaling/fullscreen); platform blocks for Win32/Wayland/XCB/XLIB/Android/DirectFB.
- **Dependencies:** `Context` validation helpers, `vku::FindStructInPNextChain`, generated dispatch calls (e.g., querying surface capabilities), format utilities.
- **Integration role:** Manual pre-call hooks for many WSI commands (`CreateSwapchainKHR`, `QueuePresentKHR`, surface capability/format queries, etc.).
- **Risks:** High combinatorial surface of extensions/features/platform macros; runtime query inside validation path (protected swapchain capability) can be expensive and sensitive to driver behavior.
- **Study notes:** Map each manual validator to its Vulkan command and compare with corresponding VUID blocks in spec to spot coverage gaps and overlap with core/stateful checks.

