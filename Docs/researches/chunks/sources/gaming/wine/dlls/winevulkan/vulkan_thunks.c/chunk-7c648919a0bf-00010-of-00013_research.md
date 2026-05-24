### CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (bytes 2359296-2621440)

**Purpose**
- This slice is the ABI bridge layer for Wine Vulkan calls, mainly:
  - `convert_*_win32_to_host` / `convert_*_win64_to_host` structure translators.
  - `thunk32_*` / `thunk64_*` syscall-style wrappers that invoke host Vulkan entry points.

**Important symbols and configuration**
- Architecture split via `#ifdef _WIN64`.
  - `thunk64_*` usually forwards pointers/values with minimal conversion.
  - `thunk32_*` performs pointer widening (`UlongToPtr`), struct conversion, and handle remapping.
- Conversion memory lifecycle: `init_conversion_context(ctx)` / `conversion_context_alloc()` / `free_conversion_context(ctx)`.
- Handle remap helpers are central: `vulkan_device_from_handle`, `vulkan_command_buffer_from_handle`, `vulkan_device_memory_from_handle`, `wine_deferred_operation_from_handle`.
- `pNext` chain handling is mixed:
  - Some converters explicitly parse known extension structs via `switch (sType)`.
  - Many others set `out->pNext = NULL` and emit `FIXME("Unexpected pNext")`.

**Dependencies**
- Vulkan dispatch tables and per-device function pointers (`vk_funcs->p_vk*`, `device->p_vk*`).
- Wine/WOW64 compatibility types/macros: `PTR32`, `DECLSPEC_ALIGN(8)`, `UlongToPtr`.
- Large internal converter ecosystem (`convert_Vk..._array_win32_to_host`, `convert_*_host_to_win32`).

**Integration role**
- This code is in the hot path translating guest Windows Vulkan command streams to host-native Vulkan ABI.
- It covers a broad command set in this chunk: acquire/allocate/bind/build/copy/draw/dispatch/renderpass/pipeline barrier/push descriptor flows, including many extension commands.
- It also handles some output/write-back scenarios (for example, host-to-win32 back-conversion after indirect build/dispatch-related calls).

**Risks**
- Extension coverage gaps: unrecognized `pNext` `sType` values only log `FIXME`, which can silently degrade feature behavior.
- Correctness sensitivity: repetitive wrappers are prone to subtle mismatches (wrong converter, missing conversion context, missing write-back path).
- Lifetime/ownership complexity when deferred operations reuse a persistent conversion context.
- Mixed “wrapped vs unwrapped” handle paths (`*_to_host` vs `*_to_unwrapped_host`) increase chance of accidental handle-space misuse.

**Study notes**
- Pattern is highly mechanical and likely generated; auditing should focus on exceptions to the template.
- Prioritize reviewing:
  1. Functions that parse/construct `pNext` chains.
  2. Calls with host-to-win32 write-back.
  3. Deferred-operation branches that skip local context free.
- For debugging runtime issues, start from the relevant `thunk32_vkCmd*` wrapper, then trace its converter chain and handle remap calls.
