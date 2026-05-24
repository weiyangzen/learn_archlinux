## Chunk Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00002-of-00060)

### Purpose
This chunk is a machine-readable slice of Vulkan Valid Usage rules: per-command/per-struct VUID entries (`vuid`, `text`, `page`) used to encode normative constraints from `cmdbuffers` and `synchronization` spec chapters.

### Important symbols/configuration in this chunk
- Data schema pattern: object keys like `vkCmdExecuteCommands`, `VkFenceCreateInfo`, `VkDependencyInfo`, each with `core: [ { vuid, text, page } ]`.
- Heavy command-buffer validation block:
`vkCmdExecuteCommands` includes lifecycle/state rules, render pass and dynamic rendering inheritance compatibility, nested command buffer feature gates, protected/unprotected mixing, query-state constraints, tile-shading/QCOM rules, and descriptor heap inheritance constraints.
- Device-group controls:
`VkDeviceGroupSubmitInfo`, `VkDeviceGroupCommandBufferBeginInfo`, `vkCmdSetDeviceMask`.
- Synchronization object lifecycle and external-handle interoperability:
`vkCreate/destroy/reset/wait/get/import` for fences/semaphores/events, including Win32/FD/Zircon handle rules.
- Sync2 migration surface:
`vkCmdSetEvent2`, `vkCmdResetEvent2`, `vkCmdWaitEvents2`, `vkCmdPipelineBarrier2`, plus legacy `vkCmdSetEvent`, `vkCmdResetEvent`, `vkCmdWaitEvents`, `vkCmdPipelineBarrier`.
- `pNext` validation and extension chaining rules appear repeatedly (unique `sType`, allowed struct types, platform-specific chain members).

### Dependencies
- Depends on Vulkan feature/limit toggles:
`timelineSemaphore`, `synchronization2`, `nestedCommandBuffer*`, `dynamicRenderingLocalRead`, ray tracing/acceleration-structure features, etc.
- Depends on many extension-defined structs/flags:
KHR/NV/EXT/QCOM/FUCHSIA/ANDROID/AMD/HUAWEI variants are referenced directly.
- Depends on queue-family capability model and command-pool provenance rules.
- Depends on external handle compatibility tables (`VkExternal*Properties`) for import/export semantics.

### Integration role
This chunk is a validation knowledge source: it links API entry points and structs to enforceable VUID checks. Tooling can map runtime conditions to specific VUID IDs and spec pages for diagnostics and conformance.

### Risks
- High complexity density in `vkCmdExecuteCommands` and sync/event/barrier commands increases risk of partial or inconsistent validator coverage.
- Platform-handle paths (Win32/FD/Zircon) are easy to mis-handle because semantics differ (copy vs reference transference, temporary import requirements, one-time export constraints).
- Legacy vs sync2 event/barrier paths can diverge if implementations mix rules incorrectly.
- Rapid extension growth means stale VUID mappings are a maintenance risk.

### Study notes
- Treat this chunk as rule clusters:
`secondary command buffers`, `device groups`, `external sync handles`, `event/barrier sync2`.
- For learning, compare legacy vs sync2 command pairs and track what changed in masks/scopes/dependency info shape.
- Build a quick cross-reference table by VUID prefix (`vkCmdExecuteCommands-*`, `vkCmdWaitEvents2-*`, `vkCmdPipelineBarrier2-*`) to speed debugging and spec lookup.
