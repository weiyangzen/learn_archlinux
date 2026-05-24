## CHUNK Notes: `dispatch_object.cpp` (chunk `...00003-of-00003`)

### Purpose
This chunk implements `DispatchDevice` wrappers for newer Vulkan device commands (mainly ray tracing acceleration-structure ops and mesh shader draw ops).  
Primary function is conditional handle translation: pass-through when `wrap_handles == false`, otherwise unwrap input handles before calling `device_dispatch_table`, and wrap/track returned handles when needed.

### Important symbols / configuration
- `wrap_handles`: global gate for wrapper behavior vs direct dispatch.
- `device_dispatch_table.*`: actual driver-call entrypoints used by every wrapper.
- `Unwrap(...)`, `WrapNew(...)`, `Erase(...)`: handle mapping utilities.
- `vku::safe_*` structs: copied/owned safe versions of Vulkan create/info structs for temporary mutation.
- `small_vector<..., DISPATCH_MAX_STACK_ALLOCATIONS>`: stack-friendly temporary arrays for count-based args.
- `deferred_operation_post_completion`: stores deferred cleanup callbacks keyed by deferred operation handle.
- `VK_OPERATION_DEFERRED_KHR` path: special lifetime handling for heap-allocated `safe_*` copies.

### Dependencies
- Vulkan KHR/EXT APIs in this chunk include:
  - Acceleration structure lifecycle/copy/build/address/property functions (`*AccelerationStructure*KHR`)
  - Ray tracing dispatch and shader group helpers (`CmdTraceRays*KHR`, `GetRayTracing*KHR`)
  - Mesh shader draws (`CmdDrawMeshTasks*EXT`)
- Relies on generated safe-struct helpers (`vku::safe_*`) and validation-layer handle map infrastructure.

### Integration role
- Sits in the generated dispatch layer between validation objects and raw Vulkan function pointers.
- Ensures wrapped object handles remain consistent across app-facing and driver-facing domains.
- Handles async/deferred-operation memory lifetime so temporary copied structs survive until deferred completion.

### Risks / edge cases visible in this chunk
- Deferred-operation cleanup correctness depends on `deferred_operation_post_completion` being completed/flushed reliably; otherwise heap allocations could leak.
- Correctness depends on exhaustive unwrapping of all handle-bearing fields; omissions would cause invalid driver handles.
- Several wrappers are pure pass-through (no unwrap), which is fine only if parameters truly contain no wrapped handles.
- Array-size/count assumptions (`infoCount`, `accelerationStructureCount`) are trusted from caller; malformed inputs rely on upstream validation.

### Study notes
- Good pattern examples for generated wrapper design:
  - Stack-local safe struct for synchronous calls.
  - Heap allocation + deferred cleanup for operations that may outlive call return.
- The issue comment (`Vulkan-ValidationLayers#5817`) highlights why deferred lifetime handling exists; worth reviewing that bug for context.
- Compare this chunk with earlier parts of the same file to see consistency of unwrap/wrap strategy across older Vulkan commands.
