# Research: sources/graphics/vulkan-validation-layers/layers/drawdispatch/descriptor_validator.cpp

Source group: `group-022022-71490f95e72d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/drawdispatch/descriptor_validator.cpp`

- **Purpose:** Implements runtime descriptor validation for draw/dispatch/trace-rays paths, checking that bound descriptors are valid, compatible with SPIR-V resource usage, and legal under enabled Vulkan features/extensions.
- **Important symbols/config:**
  - `DescriptorValidator` methods:
    - Entry points: `ValidateBindingStatic(...)` and `ValidateBindingDynamic(...)`.
    - Per-type overloads: `ValidateDescriptor(...)` for `BufferDescriptor`, `ImageDescriptor`, `ImageSamplerDescriptor`, `TexelDescriptor`, `AccelerationStructureDescriptor`, `SamplerDescriptor`, `TensorDescriptor`.
    - Helpers: `DescribeDescriptor(...)`, `DescribeInstruction()`, `ValidateSamplerDescriptor(...)`.
  - GPU-AV plumbing: `is_gpu_av`, mutable `set_index/objlist/loc`, `original_spirv`, `instruction_position_offset`.
  - VUID construction through `CreateActionVuid(loc.Get().function, ActionVUID::...)`.
- **Dependencies:**
  - State trackers: descriptor sets, command buffers, pipeline/shader/module state, image/buffer/tensor/RT states.
  - SPIR-V helpers for image instruction/type metadata and source-location logging.
  - Vulkan format/feature utilities (`vk_format_utils`, format compatibility/component helpers).
  - Device feature/extension flags via `dev_proxy`.
- **Integration role:**
  - Called during command validation to enforce descriptor correctness before/at action execution.
  - Bridges shader interface metadata (`ResourceInterfaceVariable`) with concrete descriptor objects and live resource state.
  - Shares error taxonomy with draw/dispatch VUID mapping (`drawdispatch_vuids`).
- **Risks / sharp edges:**
  - Very large function scope (especially image validation) increases maintenance and regression risk.
  - GPU-AV path intentionally skips some sampler-array relations (`TODO`/issue references), so coverage is partial there.
  - Behavior depends heavily on feature flags (`nullDescriptor`, `protectedMemory`, `tileMemoryHeap`, `format_feature_flags2`, extension checks), making matrix testing important.
  - Multiple `TODO`/special-case comments indicate known gaps (mutable/inline-uniform checks, plain-sampler VU TODO).
- **Study notes:**
  - Read control flow in this order: `ValidateBinding*` -> `ValidateDescriptors*` -> type-specific `ValidateDescriptor`.
  - Track error categories: lifetime/destruction, format/numeric compatibility, layout, sample count, atomics capability, protected memory, attachment overlap hazards, sampler-image feature compatibility.
  - Pay attention to “warning vs error” split (`LogUndefinedValue` for format mismatch advisory path when `only_report_errors` is false).

## `sources/graphics/vulkan-validation-layers/layers/drawdispatch/descriptor_validator.h`

- **Purpose:** Declares `DescriptorValidator` API and state used by draw/dispatch descriptor checks.
- **Important symbols/config:**
  - Public API distinguishes static vs dynamic validation:
    - `ValidateBindingStatic(...) const` for known descriptor access.
    - `ValidateBindingDynamic(...)` for GPU-AV resolved descriptor index.
  - GPU-AV setters: `SetSetIndexForGpuAv`, `SetObjlistForGpuAv`, `SetLocationForGpuAv`, `SetOriginalSpirv`, `SetInstructionPositionOffset`.
  - Internal template helpers for static/dynamic descriptor iteration.
- **Dependencies:**
  - Forward declarations for descriptor/resource state classes reduce header coupling.
  - Inherits `Logger`; includes Vulkan headers and `error_location`.
- **Integration role:**
  - Defines contract used by draw/dispatch validation code to validate per-set/per-binding resources consistently across descriptor classes.
- **Risks / sharp edges:**
  - Mixed const/non-const API is intentional but can complicate call-site design.
  - Mutable GPU-AV context (`set_index`, `objlist`, `loc`, SPIR-V offset) means caller sequencing matters.
- **Study notes:**
  - Keep this header synced with descriptor-class additions; each new descriptor class typically needs a `ValidateDescriptor` overload and switch handling in `.cpp`.

## `sources/graphics/vulkan-validation-layers/layers/drawdispatch/drawdispatch_vuids.cpp`

- **Purpose:** Maps `ActionVUID` enum values plus command function (`Func`) to concrete VUID strings like `VUID-vkCmdDraw-...`.
- **Important symbols/config:**
  - `CreateActionVuid(Func function, ActionVUID id)` is the central generator.
  - Huge `switch` maps enum IDs to suffixes (`"None-08114"`, `"format-07753"`, etc.).
  - Canonicalization of alias commands (`vkCmdDrawIndirectCountKHR` -> `vkCmdDrawIndirectCount`, etc.).
  - Fallback to `kVUIDUndefined` when unmapped.
- **Dependencies:**
  - `drawdispatch_vuids.h` enum definitions.
  - Generated function-name helpers (`String(function)` from error-location helpers).
- **Integration role:**
  - Shared by validation code (including descriptor validator) to avoid hardcoding per-command VUID strings and to unify draw/dispatch/trace-rays coverage.
- **Risks / sharp edges:**
  - Manual mapping table is error-prone (missing case, wrong suffix, stale IDs).
  - Comments note scale/stack-pressure concerns; this file is a deliberate architectural exception.
  - If enum and switch diverge, runtime silently returns undefined VUID.
- **Study notes:**
  - When adding a new `ActionVUID`, update both enum and switch mapping.
  - Use existing comment pattern (`### VUID-...`) because scripts consume it for stats/coverage.

## `sources/graphics/vulkan-validation-layers/layers/drawdispatch/drawdispatch_vuids.h`

- **Purpose:** Declares `ActionVUID` enum and `CreateActionVuid(...)` interface.
- **Important symbols/config:**
  - `enum class ActionVUID` groups a large cross-command validation ID set: descriptor, sampler/image, dynamic state, rendering, mesh/dispatch/RTX, GPU-AV, tensor, etc.
  - Function declaration: `std::string CreateActionVuid(vvl::Func function, const ActionVUID id);`
- **Dependencies:**
  - `generated/error_location_helper.h` for `vvl::Func`.
- **Integration role:**
  - Acts as typed indirection layer between validation logic and textual VUID strings, reducing repeated command-specific literals in validators.
- **Risks / sharp edges:**
  - Naming consistency matters; typos in identifiers become persistent API surface (`SUBRESOURCE_RP_WRTIE_06537` typo is preserved in enum/switch pairing).
  - Enum growth can increase maintenance burden across all call sites.
- **Study notes:**
  - Treat this as authoritative ID registry for action-command VUs.
  - Validate every new enum value has a switch case and at least one call site before merge.

