## `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00051-of-00060`)

### Purpose
This chunk is a machine-readable valid-usage rule block (VUID catalog) for Vulkan APIs/types, mainly:
- WSI/swapchain lifecycle and presentation
- Deferred host operations
- Private data slots
- Acceleration-structure build commands (direct + indirect)

Each rule entry has:
- `vuid` (stable validation ID)
- `text` (normative constraint)
- `page` (spec chapter path)

### Important symbols / configuration in this chunk
- Swapchain creation/present path:
  - `VkSwapchainCreateInfoKHR`, `vkCreateSwapchainKHR`, `vkDestroySwapchainKHR`
  - `vkAcquireNextImageKHR`, `vkAcquireNextImage2KHR`, `VkAcquireNextImageInfoKHR`
  - `vkQueuePresentKHR`, `VkPresentInfoKHR`
- WSI/present extensions and feature-gated structs:
  - `VkSwapchainPresentModesCreateInfoKHR`, `VkSwapchainPresentScalingCreateInfoKHR`
  - `VkPresentIdKHR`, `VkPresentId2KHR`, `vkWaitForPresentKHR`, `vkWaitForPresent2KHR`
  - `VkPresentTimingsInfoEXT`, `VkPresentTimingInfoEXT`, `VkSetPresentConfigNV`
  - NV latency structs/functions (`vkSetLatencySleepModeNV`, `vkLatencySleepNV`, etc.)
- Device-group presentation:
  - `VkDeviceGroupSwapchainCreateInfoKHR`, `VkDeviceGroupPresentInfoKHR`
- Other API families present here:
  - Deferred ops: `vkCreateDeferredOperationKHR`, `vkDeferredOperationJoinKHR`, etc.
  - Private data: `vkCreatePrivateDataSlot`, `vkSetPrivateData`, `vkGetPrivateData`
  - Ray tracing AS builds:
    - `vkCmdBuildAccelerationStructuresKHR`
    - `vkCmdBuildAccelerationStructuresIndirectKHR`
- Repeated config patterns:
  - `sType` exact-match constraints
  - `pNext` allowed-structure whitelists + unique `sType`
  - Feature gating (`swapchainMaintenance1`, `presentTiming`, `presentWait2`, `privateData`, etc.)
  - Alignment/address validity requirements for device addresses

### Dependencies and cross-links
- Heavy references to spec chapters:
  - `chapters/VK_KHR_surface/wsi.html`
  - `chapters/VK_KHR_deferred_host_operations/deferred_host_operations.html`
  - `chapters/private_data.html`
  - `chapters/accelstructures.html`
- Semantic dependencies on:
  - queried capabilities/features (`vkGetPhysicalDeviceSurfaceCapabilities*`, feature structs)
  - extension-defined structs in `pNext` chains
  - memory model constraints (non-overlap, alignment, aliasing, backing memory)

### Integration role
This section feeds the global Vulkan validity database for tooling that needs structured constraints (e.g., validation/message generation/spec correlation). In this chunk, WSI and acceleration-structure rules are especially dense and likely high-impact for runtime validation coverage.

### Risks / pitfalls
- Extremely high rule density around swapchain + AS build creates high regression risk for parsers/transforms.
- Many near-duplicate constraints between direct/indirect AS build commands can drift if downstream tooling deduplicates incorrectly.
- `text` includes HTML fragments (`<code>`, lists, entities), so consumers must treat content as markup-rich strings, not plain text.
- This chunk is truncated at the end (mid-rule in `vkCmdBuildAccelerationStructuresIndirectKHR`), so any local reasoning must be treated as partial.

### Study notes
- Best read as constraint families:
  1. Handle/parent validity
  2. Feature/capability gating
  3. `pNext` legality/uniqueness
  4. Memory overlap/alignment/device-address validity
  5. Lifecycle state rules (retired swapchain, unsignaled sync objects)
- For AS build commands, build/update mode invariants and scratch/input buffer requirements are the core logic to map first.
