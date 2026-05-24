## `sources/graphics/mesa/src/microsoft/vulkan/dzn_cmd_buffer.c` (CHUNK 1/2, bytes 0-262144)

### Purpose
Implements a large part of the DZN Vulkan command-buffer recording path on top of D3D12.  
This chunk covers command-buffer lifecycle, barrier/sync translation, descriptor and pipeline state binding, clear/copy/blit/resolve commands, draw/dispatch paths, and query/event bookkeeping.

### Important symbols and configuration
- Barrier paths:
  - Legacy barriers: `dzn_cmd_buffer_queue_transition_barriers`, `..._layout_transition`, `dzn_CmdPipelineBarrier2`
  - Enhanced barriers: `dzn_cmd_buffer_global_barrier`, `..._buffer_barrier`, `..._image_barrier`, `dzn_CmdPipelineBarrier2_enhanced`
  - Translation helpers: `translate_sync`, `translate_access`, `valid_access_for_layout`, `adjust_sync_for_access`
- Command buffer lifecycle:
  - `dzn_cmd_buffer_create`, `dzn_cmd_buffer_destroy`, `dzn_cmd_buffer_reset`
  - `dzn_AllocateCommandBuffers`, `dzn_BeginCommandBuffer`, `dzn_EndCommandBuffer`
- State management:
  - Dirty-bit driven updates: `dzn_cmd_buffer_update_pipeline/heaps/sysvals/...`
  - Descriptor heap caching for RTV/DSV: `dzn_cmd_buffer_get_rtv/get_dsv/get_null_rtv`
- Query/event tracking:
  - Event hash collection: `dzn_cmd_buffer_gather_events`
  - Query pool per-cmdbuf state and bitsets: `dzn_cmd_buffer_get_query_pool_state`, `...collect_queries`, `...gather_queries`
- Graphics/data ops:
  - Clears: `dzn_cmd_buffer_clear_color`, `...clear_zs`, `...clear_attachment`, plus copy-based clear fallbacks
  - Copies/blits/resolves: `dzn_CmdCopy*`, `dzn_CmdBlitImage2`, `dzn_CmdResolveImage2`, rendering attachment resolve helpers
  - Draw/dispatch: `dzn_CmdDraw*`, `dzn_CmdDispatchBase`, indirect draw rewrite path, triangle-fan lowering/rewrite compute paths
- Queue-type capability masks:
  - `cmd_buffer_valid_sync[]`, `cmd_buffer_valid_access[]` constrain translated barriers per D3D12 command list type.

### Dependencies
- Internal driver/types/utilities:
  - `dzn_private.h`, dzn image/buffer/pipeline/query/descriptor helpers
- Mesa/Vulkan utility layers:
  - `vk_alloc.h`, `vk_format.h`, `vk_util.h`, hash tables, dynarray, bitset macros
- D3D12 COM interfaces:
  - `ID3D12GraphicsCommandList1/8/9`, `ID3D12Device*`, command signatures, barriers, descriptors
- Shader-interface structs:
  - `dxil_spirv_nir.h` (bindless entry layout, sysval interactions)

### Integration role
This file is the core “Vulkan command encoding -> D3D12 command list” bridge for DZN.  
It stitches together pipeline state, resource state transitions, descriptor materialization, and meta compute/graphics passes so higher-level Vulkan entrypoints can execute correctly on D3D12.

### Risks and edge cases visible in this chunk
- High synchronization complexity:
  - Dual legacy/enhanced barrier paths and many special cases (queue ownership, layout/access filtering, depth/stencil split layouts).
- Validation/workaround-sensitive logic:
  - Explicit comments about D3D validation quirks and vendor bug workarounds (e.g., view instance mask ordering).
- Memory/error handling unevenness:
  - Some paths have `TODO: error handling` around descriptor allocations.
- Behavior fallback paths:
  - Multiple “copy/blit/resolve via alternate path” branches can diverge subtly.
- State corruption risk if dirty-bit discipline regresses:
  - Many operations temporarily bind internal compute/graphics state and then re-dirty user state.
- Chunk ends mid-function (`dzn_CmdDispatchIndirect`), so dispatch-indirect tail behavior is not fully visible yet.

### Study notes
- Read this file by subsystem, not top-to-bottom:
  1. Barrier model (legacy vs enhanced),
  2. Descriptor/pipeline dirty-state model,
  3. Meta operations (blit/resolve/triangle-fan rewrite),
  4. Query/event collection model.
- Track invariants:
  - `cmdbuf->enhanced_barriers` branching,
  - `cmdbuf->state.*.dirty` lifecycle,
  - temporary internal resources from `dzn_cmd_buffer_alloc_internal_buf`.
- For follow-up in chunk 2, prioritize:
  - Completion of `dzn_CmdDispatchIndirect`,
  - any remaining synchronization/resource-state transitions,
  - command signatures and indirect execution completion paths.
