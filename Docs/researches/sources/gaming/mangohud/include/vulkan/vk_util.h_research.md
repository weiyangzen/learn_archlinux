# Research: sources/gaming/mangohud/include/vulkan/vk_util.h

Source group: `group-017897-9527adc1301c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/mangohud/include/vulkan/vk_util.h`

### Purpose
Utility header of Vulkan-facing helper macros/inlines used by driver/layer code to:
- Traverse and manipulate `pNext` structure chains.
- Implement Vulkan-style two-call output array semantics (`count` query, then fill).
- Decode extension-based enum numeric layout.
- Expose version query hooks (`vk_get_driver_version`, `vk_get_version_override`).

### Important Symbols / Configuration
- `vk_foreach_struct`, `vk_foreach_struct_const`: iterate `VkBaseOutStructure` / `VkBaseInStructure` linked lists via `pNext`.
- `struct __vk_outarray`: generic state for output-array writes:
  - `data`, `cap`, `filled_len`, `wanted_len`.
- `__vk_outarray_init`, `__vk_outarray_next`, `__vk_outarray_status`: core logic for append-and-report (`VK_SUCCESS` vs `VK_INCOMPLETE`).
- Type-safe macro layer:
  - `vk_outarray(elem_t)`, `VK_OUTARRAY_MAKE`, `vk_outarray_next`, `vk_outarray_append`, `vk_outarray_status`.
- `__vk_find_struct` + `vk_find_struct` / `vk_find_struct_const`: lookup by `VkStructureType` in `pNext`.
- `__vk_append_struct`: append struct to end of `pNext` chain.
- Enum helpers:
  - `VK_EXT_OFFSET` (`1000000000UL`)
  - `VK_ENUM_EXTENSION`, `VK_ENUM_OFFSET` for extension/offset extraction.

### Dependencies
- Direct include: `<vulkan/vulkan.h>`.
- Assumes Vulkan base chain types (`VkBaseOutStructure`, `VkBaseInStructure`) and `VkStructureType` constants.
- Uses GCC/Clang extensions (`__typeof__`, flexible array member in wrapper macro).

### Integration Role
- Shared low-level helper used by Vulkan implementation code to reduce repeated boilerplate and avoid mistakes in:
  - output buffer counting/partial-fill behavior expected by Vulkan API contracts,
  - `pNext` chain parsing/appending in extension handling paths.
- `vk_get_driver_version` / `vk_get_version_override` declarations imply a companion implementation file provides runtime/version policy logic.

### Risks / Edge Cases
- `__vk_outarray_init` dereferences `len`; caller must provide non-null `uint32_t*`.
- `wanted_len` increments even when capacity exceeded by design; misuse can confuse callers expecting only written count.
- `vk_outarray_append` executes block only when space exists; logic in block must not be required for side effects.
- `__vk_append_struct` assumes `start` is non-null and chain is valid/terminated.
- Macros depend on type inference and can be harder to debug in non-GNU toolchains.
- No explicit overflow guard on `wanted_len`/`filled_len` arithmetic (practically unlikely but theoretical).

### Study Notes
- This file encodes standard Vulkan “query count then fetch array” semantics cleanly; good reference for implementing APIs like `vkGet*Properties`.
- `vk_find_struct`/`vk_append_struct` show canonical `pNext` chain operations without manual casting at call sites.
- Enum math macros reflect Vulkan extension enum numbering convention (extension block + per-extension offsets).

