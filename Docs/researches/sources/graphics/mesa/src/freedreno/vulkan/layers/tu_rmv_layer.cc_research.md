# Research: sources/graphics/mesa/src/freedreno/vulkan/layers/tu_rmv_layer.cc

Source group: `group-020966-39a8bcf2fa2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/freedreno/vulkan/layers/tu_rmv_layer.cc`

**Purpose**
This file adds RMV tracing hooks around selected Vulkan entrypoints in Freedreno (`tu_*`). It wraps normal driver/WSI calls, and conditionally emits RMV events when memory tracing is enabled.

**Important symbols / behavior**
- `tu_rmv_QueuePresentKHR(...)`
  - Calls `wsi_QueuePresentKHR`.
  - Logs `VK_RMV_MISC_EVENT_TYPE_PRESENT` only if result is `VK_SUCCESS` or `VK_SUBOPTIMAL_KHR` and `device->vk.memory_trace_data.is_enabled`.
- `tu_rmv_FlushMappedMemoryRanges(...)`
  - Calls `tu_FlushMappedMemoryRanges`.
  - On success + tracing enabled, logs `VK_RMV_MISC_EVENT_TYPE_FLUSH_MAPPED_RANGE`.
- `tu_rmv_InvalidateMappedMemoryRanges(...)`
  - Calls `tu_InvalidateMappedMemoryRanges`.
  - On success + tracing enabled, logs `VK_RMV_MISC_EVENT_TYPE_INVALIDATE_RANGES`.
- `tu_rmv_SetDebugUtilsObjectNameEXT(...)`
  - Asserts `pNameInfo->sType` is correct.
  - Calls `vk_common_SetDebugUtilsObjectNameEXT`.
  - If tracing enabled and object type is in an allowlist (`BUFFER`, `DEVICE_MEMORY`, `IMAGE`, `EVENT`, `QUERY_POOL`, `DESCRIPTOR_POOL`, `PIPELINE`), logs name via `tu_rmv_log_resource_name(...)`.

**Configuration / gating**
- Central runtime gate: `device->vk.memory_trace_data.is_enabled`.
- Logging is non-invasive: if disabled or call fails, function returns underlying result without extra logging.

**Dependencies**
- Vulkan/common entrypoints: `vk_common_entrypoints.h`, `wsi_common_entrypoints.h`, `tu_entrypoints.h`.
- Device/queue internals: `tu_device.h`, `tu_queue.h`.
- RMV logging API: `tu_rmv.h`, including `vk_rmv_log_misc_token` and `tu_rmv_log_resource_name`.

**Integration role**
- Acts as a thin instrumentation layer between API entrypoints and core driver/WSI implementations.
- Converts key runtime actions (present, mapped-memory sync ops, debug naming) into RMV trace tokens for later memory/usage analysis.

**Risks / caveats**
- Trace coverage is selective: only certain object types get name logging.
- No logging on failed present/flush/invalidate paths, so failure diagnostics are limited.
- `objectHandle` is cast to `const void *`; correctness depends on downstream logger treating it as an opaque identifier.
- Thread-safety/ordering guarantees rely entirely on RMV logging internals (not shown here).

**Study notes**
- Follow up in `tu_rmv.h` / RMV backend to confirm token schema and resource-ID interpretation.
- Check where these wrappers are wired into dispatch tables to ensure calls actually route through this layer.
- Compare with other Mesa Vulkan drivers’ RMV layers to assess expected event coverage parity.

