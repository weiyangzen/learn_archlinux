## `validation_object_device_methods.h` (chunk `00002/00003`)

### Purpose
This chunk is a generated virtual hook table for **device-level Vulkan commands** in the validation layers.  
For each API entry point it declares three overridable hooks:

1. `PreCallValidate*` (returns `bool`, default `false`)
2. `PreCallRecord*` (default no-op)
3. `PostCallRecord*` (default no-op)

So this acts as a base interface that derived validation objects selectively override.

### Important symbols and configuration
- Core hook types:
1. `ErrorObject` passed to validation hooks.
2. `RecordObject` passed to state-recording hooks.
- Naming contract:
1. `PreCallValidateXxx` -> detect/report issues before dispatch.
2. `PreCallRecordXxx` / `PostCallRecordXxx` -> update tracking state around the driver call.
- Heavy extension surface in this chunk, including:
1. KHR/EXT dynamic state and descriptors (`CmdSet*EXT`, descriptor buffer APIs, shader object APIs).
2. Vendor APIs (NV, AMD, QCOM, ARM, HUAWEI, INTEL, GOOGLE, VALVE, FUCHSIA, OHOS).
3. Ray tracing, micromap, optical flow, CUDA/CU module paths, latency and performance APIs.
- Compile-time gating macros:
1. `VK_USE_PLATFORM_WIN32_KHR`
2. `VK_USE_PLATFORM_ANDROID_KHR`
3. `VK_USE_PLATFORM_FUCHSIA`
4. `VK_USE_PLATFORM_METAL_EXT`
5. `VK_USE_PLATFORM_OHOS`
6. `VK_ENABLE_BETA_EXTENSIONS`

### Dependencies
- Vulkan type universe (`VkDevice`, `VkCommandBuffer`, many extension structs/handles).
- Layer framework types (`ErrorObject`, `RecordObject`) defined elsewhere.
- Code generation pipeline (this header is not hand-maintained; signatures mirror Vulkan registry/protos).

### Integration role
- Sits between dispatch interception and concrete checkers.
- Concrete validation components override only relevant methods; unimplemented hooks are benign due to default no-op/`false`.
- Ensures consistent API coverage shape across all device commands, including optional platform/vendor commands.

### Risks and maintenance concerns
1. Silent coverage gaps: default `false`/no-op means missed override yields no validation for that API.
2. Signature churn risk: when registry updates, stale overrides can break or be bypassed if names/signatures change.
3. Duplication/alias confusion across KHR/EXT/NV variants can lead to checks implemented in one path but missing in another.
4. Platform-macro skew can hide codepaths on some builds, reducing test coverage.
5. Very large generated vtable surface increases compile cost and review difficulty.

### Study notes
1. Treat this file as an **API coverage index**, not business logic.
2. For any command, grep its `PreCallValidate*` name in concrete layer sources to find actual checks.
3. Verify paired coverage for aliased commands (for example KHR vs EXT forms of similar operations).
4. When debugging missing validation, first confirm the hook exists here, then confirm an override exists and is compiled under the active macro set.
5. This chunk ends mid-declaration (`CreateDataGraphPipelinesARM`), confirming it is a partial view of the full generated header.
