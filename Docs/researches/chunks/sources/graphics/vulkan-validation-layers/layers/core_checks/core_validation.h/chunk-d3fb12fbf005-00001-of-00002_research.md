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
