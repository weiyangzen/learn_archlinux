## `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `00013/00013`)

**Purpose**  
This tail chunk implements a large block of Vulkan call thunks for Wine’s Unix bridge, mostly `vkGet*`, `vkQueue*`, `vkSet*`, `vkReset*`, `vkWait*`, `vkMap/Unmap*`, and descriptor/video/tensor/raytracing helpers. It adapts guest-side Windows ABI data (32-bit and 64-bit call paths) to host Vulkan calls, then marshals results back.

**Important symbols / configuration**  
- `thunk32_*` and `thunk64_*`: per-API wrappers for WoW64 (`PTR32`) and native 64-bit paths.  
- `conversion_context` (`init_conversion_context`, `free_conversion_context`): transient allocator for deep struct/array conversion (especially `pNext` chains and array payloads).  
- Conversion helpers: `convert_*_win32_to_host`, `convert_*_win32_to_unwrapped_host`, `convert_*_host_to_win32`, and array variants.  
- Handle mapping/unwrapping: `vulkan_*_from_handle(...)`, `wine_vk_unwrap_handle(...)`, and host handle fields like `->host.device`.  
- Dispatch tables:  
  - `__wine_unix_call_funcs[]` (native `_WIN64` build)  
  - `__wine_unix_call_wow64_funcs[]` / `__wine_unix_call_funcs[]` (WoW64/32 path)  
  Both are validated by `C_ASSERT(ARRAYSIZE(...) == unix_count)`.  
- `wine_vk_is_type_wrapped(VkObjectType)`: explicit whitelist of wrapped handle object types.

**Dependencies**  
- `vk_funcs` global function table for direct Vulkan entrypoints.  
- Wine Vulkan wrapper object model (`vulkan_device_from_handle`, `vulkan_queue_from_handle`, `vulkan_surface_from_handle`, etc.).  
- Generated marshalling layer (`Vk*32` shadow structs, pointer-width conversion macros `UlongToPtr`/`PtrToUlong`).  
- NT layer conventions (`NTSTATUS`, `STATUS_SUCCESS`, `TRACE`, `DECLSPEC_ALIGN`).

**Integration role**  
This chunk is where many exported Vulkan operations are finally wired into the Unix-call index tables. Correct ordering is critical: call ID ↔ thunk index must match across 64-bit and WoW64 tables. This is effectively ABI glue between Wine user-space callers and host Vulkan ICD interactions.

**Risks / review hotspots**  
- 32-bit size marshalling: multiple APIs copy `size_t` via `PTR32` temporaries; large-size truncation behavior needs careful validation.  
- Count-driven conversions (`*(uint32_t*)pCount` before/after call) rely on caller-provided counts and can be sensitive to malformed inputs.  
- Mixed wrapped/unwrapped conversions are easy to misapply; wrong helper choice can leak guest handles into host calls.  
- Some paths intentionally ignore allocator args (e.g., pass `NULL` for allocator); confirm this is by design for compatibility.  
- Dispatch table maintenance risk: adding/removing thunks without synchronized `unix_count`/ordering changes can silently break function routing.

**Study notes**  
- Read as a generated pattern: `TRACE` → convert inputs → call host Vulkan function pointer → convert outputs → free context.  
- Compare paired core/KHR/EXT variants (e.g., `MapMemory2` vs `MapMemory2KHR`) to understand when Wine uses `vk_funcs` directly vs wrapper object dispatch.  
- `wine_vk_is_type_wrapped()` is a quick anchor for understanding which Vulkan object types are tracked with Wine-side wrapper structs.
