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
