## CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (bytes 262144–524288)

**Purpose**
- This chunk is the ABI-bridge core for Wine Vulkan thunks: it defines many `*32` struct mirrors and conversion routines that transform Win32-facing Vulkan inputs into host Vulkan structs before dispatch.
- It also includes handle unwrapping logic (`wine_vk_unwrap_handle`) to map Wine wrapper handles to host driver handles.

**Important symbols / configuration**
- `Vk*32` typedefs: 32-bit layout variants of Vulkan core/extension structs (especially pipeline, render, swapchain, ray tracing, video encode/decode, micromap, tensor, etc.).
- `convert_*_win32_to_host(...)`: main conversion functions; often recurse through nested structs and arrays.
- `#ifdef _WIN64` parallel paths: separate conversion behavior for Win64 callers vs Win32 callers.
- `conversion_context_alloc(ctx, ...)`: allocator used for temporary converted trees/lists.
- `UlongToPtr` / `PtrToUlong`: pointer-width translation helpers.
- `VkBaseInStructure32` traversal of `pNext` chains with `switch (sType)` dispatch.
- `FIXME("Unhandled sType ...")` and `FIXME("Unexpected pNext")`: explicit unsupported-path markers.

**Dependencies**
- Vulkan headers/types (core + many vendor/extensions).
- Wine Vulkan wrapper objects and resolvers like `vulkan_device_memory_from_handle`, `vulkan_swapchain_from_handle`, `vulkan_*_from_handle`.
- Windows ABI helpers/types (`SECURITY_ATTRIBUTES32`, `HANDLE`, `LPCWSTR`, etc.).
- Internal thunk infrastructure (`conversion_context`, logging macros, wrapper handle model).

**Integration role**
- Sits between Windows application Vulkan calls and host Vulkan ICD calls.
- Ensures:
  - pointer-size-safe struct marshaling,
  - host-handle substitution for wrapped objects,
  - extension `pNext` chain reconstruction where implemented.
- High-impact call families in this chunk: memory binding, command buffer begin/inheritance, render pass/dynamic rendering, copy/blit operations, acceleration structure/micromap, and Vulkan video encode/decode paths.

**Risks / fragility**
- Many converters reject/ignore unknown `pNext` entries (`FIXME`), so newer extension chains can be silently dropped in behavior.
- Some paths assume single-element optional structs (`count=1` conversions), which is correct for many Vulkan fields but easy to misuse if schema evolves.
- Mixed shallow/deep copies: many pointers are passed through directly; correctness depends on caller-side memory lifetime and ABI compatibility.
- Handle unwrapping coverage is selective by object type; missing cases may leak wrapped handles to host.
- Very large extension surface means regression risk when Vulkan spec/extensions expand.

**Study notes**
- Pattern to learn: `sType/pNext` reset, field copy, then `pNext` chain rebuild via per-`sType` allocations.
- Prioritize auditing `FIXME` branches to identify unsupported real-world extensions.
- Good verification targets:
  - deep `pNext` chains (video + rendering + descriptor buffer features),
  - nested arrays/pointer-arrays (`ppUsageCounts`, `ppGeometries`),
  - handle-bearing structs (memory/swapchain/tensor) for unwrap correctness.
- This chunk indicates mostly generated/mechanical glue with hand-maintained edge handling; review should focus on coverage gaps rather than algorithmic logic.
