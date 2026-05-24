# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/core_validation.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/core_checks/core_validation.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/core_validation.h/chunk-d3fb12fbf005-00001-of-00002_research.md` |
| 2 | 262144-291101 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/core_validation.h/chunk-d3fb12fbf005-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d3fb12fbf005-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/core_checks/core_validation.h` (CHUNK `chunk-d3fb12fbf005-00001-of-00002`)

### Purpose
This chunk defines the main **core validation interface** for Vulkan Validation Layers:
- `core::Instance` for instance-level checks.
- `CoreChecks` for device/command/resource-level checks.

It is a declaration-heavy header that wires validation entry points (`PreCallValidate*`, `PostCallRecord*`, helpers), not implementations.

### Important symbols and configuration
- Core classes:
  - `core::Instance : vvl::InstanceProxy`
  - `CoreChecks : vvl::DeviceProxy`
- Central state/config fields in `CoreChecks`:
  - `qfo_release_image_barrier_map`, `qfo_release_buffer_barrier_map` for queue-family ownership transfer bookkeeping.
  - `core_validation_cache`, `validation_cache_path`.
  - SPIR-V validation setup: `spvtools::ValidatorOptions spirv_val_options`, hash/command/env fields, `stateless::SpirvValidator`.
  - `vvl::SubmitTimeTracker submit_time_tracker` for submit-time validation.
- Large API surface grouped by concern:
  - Pipeline/shader validation, dynamic state validation, descriptor validation.
  - Render pass + dynamic rendering + image layout/barrier validation.
  - Command buffer lifecycle and submit/present synchronization checks.
  - Memory/buffer/image/tensor/tile/data-graph/video/ray-tracing/micromap checks.
  - Platform/extension-specific guards (`VK_USE_PLATFORM_*`, many `KHR/EXT/NV/QCOM/ARM` paths).
- Template helpers are declared for reusable typed validations (video profile checks, copy regions, image bounds, etc.).

### Dependencies
- Internal layer subsystems:
  - `error_message/*` for logging, locations, call records.
  - `state_tracker/*` for tracked Vulkan object/state models.
  - `utils/sync_utils.h`, container helpers, generated dynamic-state helpers.
- External:
  - `spirv-tools/libspirv.hpp` (SPIR-V validator options/environment).
- Namespace coupling:
  - Heavy use of `vvl::*` state objects (`Image`, `Buffer`, `Pipeline`, `CommandBuffer`, `VideoSession`, etc.), showing this file is tightly integrated with state tracking.

### Integration role
- Acts as the **contract/header hub** between:
  - Dispatch/chassis hook layer (override methods),
  - State tracker objects,
  - Core rule enforcement modules implemented in corresponding `.cpp` files.
- Most Vulkan commands map to a validation hook here, making this class the central routing point for rule checks and state-based diagnostics.

### Risks
- Maintainability risk from very large monolithic interface (high coupling, broad blast radius for edits).
- API/extension churn risk: many extension- and platform-specific declarations can drift from spec updates.
- Consistency risk: duplicated patterns across `PreCallValidate*` families can lead to uneven VUID coverage.
- Concurrency/state risk: lock discipline and submit-time tracking correctness are critical; declaration shows shared mutable tracking structures.
- This chunk ends mid-declaration (`PreCallValidateCmdSetRepresentativeFragmentTestEnableNV...`), so full class surface is incomplete here.

### Study notes
- Treat this file as an **index/map**, not logic source.
- For deeper research, follow by domain:
  1. Pipeline/shader
  2. Sync/barriers/layout
  3. Descriptor/push-descriptor
  4. Video/ray tracing/data graph/tensor
  5. Submit/present
- Then locate matching implementations by exact method names in `core_checks/*.cpp` for real rule behavior and VUID emission paths.

### Chunk 2: `chunk-d3fb12fbf005-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/core_checks/core_validation.h` (chunk `...00002-of-00002`)

### Purpose (in this chunk)
This chunk is a declaration-heavy tail section of `CoreChecks` that defines validation-layer hooks for many advanced/extension Vulkan entry points. It primarily lists:
- `PreCallValidate*` interceptors (parameter/state validation before Vulkan calls),
- selected `PostCallRecord*` hooks (state updates after calls),
- internal `Validate*` helpers used by those interceptors.

### Important symbols and configuration
- Core hook pattern:
  - `bool PreCallValidate...(...) const override;`
  - `void PostCallRecord...(...) override;`
  - `bool Validate...(...) const;`
- Common validation context types:
  - `ErrorObject`, `RecordObject`, `Location`, `LogObjectList`
  - `vvl::CommandBuffer`, `vvl::Image`, `vvl::IndirectCommandsLayout`, `vvl::IndirectExecutionSet`, `vvl::Bindable`
- Platform gates:
  - `#ifdef VK_USE_PLATFORM_METAL_EXT` for Metal export/handle validation
  - `#ifdef VK_USE_PLATFORM_ANDROID_KHR` for Android hardware buffer validation
- Lifecycle/integration hooks near end:
  - `Created(vvl::CommandBuffer&)`, `Created(vvl::Queue&)`, `DebugCapture()`

### Functional areas represented
- Dynamic state / draw-state commands (`CmdSet*`, shading rate, color write, vertex input, conditional rendering, feedback loop).
- Descriptor buffer and opaque capture descriptor APIs (`EXT` descriptor buffer path, address/data-size checks).
- Generated commands / indirect execution (`VK_EXT_device_generated_commands` style objects and command validation).
- Rendering attachment location/input index validation for dynamic rendering.
- Device fault / pipeline binary / captured pipeline data operations.
- Acceleration structure partitioned build validation (`NV`).
- Cooperative vector matrix conversion (`NV`).
- New heap/data push style commands (`CmdBind*HeapEXT`, `CmdPushDataEXT`) and reserved range / embedded sampler constraints.
- Tile memory helpers (`HasTileMemoryType`, `ValidateBoundTileMemory`).

### Dependencies and integration role
- Depends on Vulkan handle/types across many KHR/EXT/NV/INTEL/vendor extensions.
- Integrates into the central validation dispatch path by overriding base-class virtual hooks for API calls.
- Acts as the contract surface between generated/dispatch glue and concrete validation logic implemented in corresponding `.cpp` files.

### Risks / maintenance concerns
- High API churn risk: many vendor/extension entry points increase drift between spec updates and validation behavior.
- Declaration/definition mismatch risk due to very large override surface.
- Conditional-compilation blind spots: platform-specific sections may be under-tested on non-target CI.
- Consistency risk across parallel APIs (`KHR`/`EXT`/core variants) if rules diverge.
- State-coupling risk for generated commands and descriptor buffer paths where multiple objects must be mutually consistent.

### Study notes
- Treat this chunk as an index of advanced validation responsibilities, not behavior (no implementations shown).
- For behavior tracing, next files to inspect are the matching `core_validation*.cpp` implementations by function family.
- A productive reading order is:
  1. Descriptor buffer + `GetDescriptorEXT` helpers,
  2. Generated commands (`Create/Update/Execute/Preprocess`),
  3. Dynamic rendering attachment/index setters,
  4. Platform-specific Metal/Android blocks,
  5. Tile memory / heap binding validation.
