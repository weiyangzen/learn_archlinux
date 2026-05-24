# Research: sources/gaming/wine/dlls/win32u/vertical.c

Source group: `group-019640-500724bdf353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/win32u/vertical.c`

**Purpose**
- Auto-generated Unicode Vertical Orientation data blob (from Unicode 17.0 `VerticalOrientation.txt`) for win32u text/layout logic.

**Important symbols/config**
- `const unsigned short vertical_orientation_table[1294]`
  - Packed multi-level lookup table (`level 1 offsets`, `level 2 offsets`, `values`) used by consumer code to map codepoints to vertical-orientation classes.
- Generation note + `DO NOT EDIT` indicates this file is regenerated, not hand-maintained.

**Dependencies**
- Minimal: `windef.h` for base Win32 types.

**Integration role**
- Acts as static data input for lookup helpers elsewhere in `win32u` (no functions defined here).
- Central to correct glyph orientation behavior in vertical text rendering paths.

**Risks**
- Drift risk if Unicode version updates but table regeneration is missed.
- High fragility for manual edits (offset/value packing must stay consistent with consumer algorithm).
- Any consumer-side indexing bug can silently corrupt orientation results.

**Study notes**
- Trace the exact decoder/lookup function that reads this table to document numeric value semantics (`0..3`).
- Locate and review the generator script and regeneration workflow for reproducibility.

---

## `sources/gaming/wine/dlls/win32u/vulkan.c`

**Purpose**
- Main Unix-side Vulkan bridge in `win32u`: loads host Vulkan, wraps host handles as Wine client objects, remaps Win32 Vulkan interop to host-native primitives (mostly FD-based), and integrates surfaces/swapchains with Wine windowing.

**Important symbols/config**
- Global dispatch/load state:
  - `p_vkGetDeviceProcAddr`, `p_vkGetInstanceProcAddr`, `vulkan_handle`, `vulkan_funcs`, `driver_funcs`.
- Extension/interop bitmasks:
  - `EXTERNAL_MEMORY_WIN32_BITS`, `EXTERNAL_SEMAPHORE_WIN32_BITS`, `EXTERNAL_FENCE_WIN32_BITS`.
- Core wrapper structs:
  - `instance`, `device_memory`, `surface`, `swapchain`, `semaphore`, `fence`.
- Object mapping:
  - RB-tree mapping host handles -> client handles (`vulkan_object_compare`, insert/remove/lookup helpers).
- Temporary allocator:
  - `mempool`, `mem_alloc`, `mem_free` for pNext/array rewrites during call marshalling.
- Exported entrypoint:
  - `__wine_get_vulkan_driver()` returns populated `struct vulkan_funcs`.

**Dependencies**
- Host/system: `dlopen/dlsym` (`dlfcn.h`), pthread once/locks, POSIX fd handling.
- Wine internals: `win32u_private.h`, `ntuser_private.h`, user driver callbacks (`pVulkanInit`), NT/GDI syscalls (`NtGdiDdDDI*`, `NtAllocateVirtualMemory`, `NtUser*`).
- Vulkan extension ecosystem/macros: `ALL_VK_*` extension/function lists and many `VK_*` structs.

**Integration role**
- Sits between Wine’s Vulkan client-side thunks and host ICD.
- Performs:
  - Instance/device creation and proc binding.
  - Physical-device caching/wrapping for dispatchable handle semantics.
  - Win32 handle import/export emulation for memory/semaphore/fence through D3DKMT + fd bridges.
  - Surface/swapchain adaptation to Wine window semantics, DPI/present-rect behavior, and fallback emulation for missing `KHR` “2” APIs.
  - Queue submission rewriting (handle translation, keyed-mutex synthesis via timeline semaphores).

**Risks**
- Complex ownership/lifetime paths across Vulkan objects, NT handles, D3DKMT objects, and fds: leak/regression risk on error paths.
- Heavy pNext-chain mutation with “cast-away-const” assumption relies on thunk-copied writable memory; unsafe if caller contract changes.
- Many unhandled/ignored `sType` branches (`FIXME`) can cause feature gaps or subtle behavior mismatches.
- WOW64 mapping path (`zero_bits`, placed mapping, external host memory) is fragile and extension-dependent.
- Concurrency risks around instance object RB-tree and lock discipline if future paths bypass helpers.
- Apparent precedence hazard in `vulkan_init_once()` loop for instance extension enumeration (assignment vs comparison grouping) is worth re-validating in source.

**Study notes**
- Review companion headers/macros defining `struct vulkan_*`, `ALL_VK_INSTANCE_EXTS`, `ALL_VK_DEVICE_EXTS`, `ALL_VK_*_FUNCS`.
- Trace D3DKMT helper implementations (`d3dkmt_create/open/destroy_*`, `d3dkmt_object_get_fd`) to verify import/export correctness.
- Validate fallback driver path (`nulldrv_funcs`) behavior, especially headless surface creation and extension remapping policy.
- Add targeted tests around:
  - external handle round-trips,
  - keyed mutex acquire/release sequencing,
  - resize/DPI swapchain suboptimal/out-of-date signaling,
  - WOW64 map/unmap pointer constraints.

