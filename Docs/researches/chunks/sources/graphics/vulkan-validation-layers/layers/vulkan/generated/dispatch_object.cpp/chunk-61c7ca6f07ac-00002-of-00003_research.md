## CHUNK: `dispatch_object.cpp` (bytes 262144–524288)

### Purpose
This chunk is generated dispatch glue for Vulkan Validation Layers. It forwards Vulkan API calls to `device_dispatch_table` / `instance_dispatch_table`, while translating validation-layer wrapped handles to raw driver handles and re-wrapping returned handles when needed.

### Important Symbols / Configuration
- `wrap_handles`: global gate for whether handle translation logic runs.
- `Unwrap(...)`, `WrapNew(...)`, `Erase(...)`, `MaybeWrapDisplay(...)`: core handle lifecycle helpers.
- `UnwrapPnextChainHandles(...)`: recursively fixes wrapped handles inside `pNext` chains.
- `vku::safe_*` structs and `small_vector<..., DISPATCH_MAX_STACK_ALLOCATIONS>`: local safe copies for mutating inbound structs/arrays before dispatch.
- `deferred_operation_post_completion.insert(...)`: deferred cleanup path for `VK_OPERATION_DEFERRED_KHR` (notably micromap/deferred-operation flows).
- Platform/beta gates: heavy use of `#ifdef VK_USE_PLATFORM_*` and `#ifdef VK_ENABLE_BETA_EXTENSIONS`.

### Dependencies
- Vulkan generated type wrappers (`vku::safe_*`), handle map utilities, and dispatch table definitions from validation-layer runtime.
- Extensive Vulkan extension surface across KHR/EXT/NV/AMD/ARM/QCOM/HUAWEI/FUCHSIA/OHOS/etc.
- C++ STL bits (`std::vector`, lambdas, function cleanup lists) for deferred resource cleanup.

### Integration Role
- Sits between layer entrypoints and ICD function pointers.
- Ensures object tracking remains coherent by:
  - Unwrapping inbound non-dispatchable handles before driver call.
  - Wrapping newly created handles on success.
  - Erasing mapping on destroy paths.
- Keeps extension/platform-specific APIs wired without hand-maintaining each function.

### Risks / Observations
- Correctness depends on generator completeness; any missed unwrap in nested structs (`pNext`, arrays, descriptor writes, acceleration/micromap structs) can break calls subtly.
- Deferred-operation code paths allocate heap objects and defer deletion; if completion hooks fail, leak risk exists.
- Repetition is very high; manual edits are fragile and likely to be overwritten by regeneration.
- This chunk ends mid-function (`CreateAccelerationStructureKHR`), so analysis is partial by definition.

### Study Notes
- Best way to understand behavior is by pattern classes:
  - Pass-through (no wrapping).
  - Unwrap-only calls.
  - Create/destroy pair with wrap/erase symmetry.
  - Deep-copy + nested unwrap for complex structs.
  - Deferred-operation cleanup special case.
- For debugging a broken API call, inspect the specific wrapper here and verify every handle-bearing field in the input struct (including `pNext`) is translated.
