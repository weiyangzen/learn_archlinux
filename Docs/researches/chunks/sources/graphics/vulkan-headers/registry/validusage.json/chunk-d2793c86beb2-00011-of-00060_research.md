## File: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00011-of-00060`)

### Purpose
This chunk is a **Vulkan Valid Usage rule dataset** (JSON) for `chapters/resources.html`, encoding per-command/per-struct validation constraints as VUID-tagged entries (`vuid`, `text`, `page`).

### Important symbols and configuration surfaces
- **Schema pattern**: object keys are API commands/structs (for example `vkBindImageMemory2`, `VkTensorCreateInfoARM`), each with a `core` array of rule objects.
- **Feature gates heavily represented**:
  - Ray tracing / AS: `accelerationStructure`, `accelerationStructureCaptureReplay`, `deviceAddressCommands`, `bufferDeviceAddressMultiDevice`
  - Micromap: `micromap`, `micromapCaptureReplay`
  - Descriptor capture/replay: `descriptorBufferCaptureReplay`, descriptor heap/device address flags
  - Tensor ARM: `tensors`, `maintenance11`, `tensorNonPacked`, `protectedMemory`
- **Platform/extension-specific rule clusters**:
  - `NV`/`KHR` acceleration structure paths
  - `EXT` micromap and descriptor replay
  - `ARM` tensor creation/binding/view
  - `FUCHSIA` buffer collection/sysmem constraints
  - `QCOM` tile memory alignment/size behavior
  - Android/QNX external memory edge cases

### Dependencies and integration role
- Depends on Vulkan spec entities (handles, structs, flags, features, limits) by name and VUID.
- Feeds downstream tooling such as validation layers/spec tooling that enforce or surface these constraints.
- Cross-links old/new API pairs and struct-driven variants:
  - `vkBindBufferMemory` ↔ `vkBindBufferMemory2`/`VkBindBufferMemoryInfo`
  - `vkBindImageMemory` ↔ `vkBindImageMemory2`/`VkBindImageMemoryInfo`

### Risks and correctness hotspots
- **Rule drift risk** from duplicated logic across legacy and `*2`/info-struct APIs.
- **High combinatorial complexity** in `pNext` legality, `sType` uniqueness, dedicated allocation, and device-address capture-replay interactions.
- **Platform-conditional pitfalls** (FUCHSIA sysmem, QCOM tile memory, Android/QNX external handles) are easy to miss in generic implementations.
- **Memory binding invariants** (alignment, memory type bits, protected vs non-protected, disjoint planes) are dense and error-prone.

### Study notes
- Read this chunk by topic, not by API alphabet:
  1. Image view handle/address (`NVX`)
  2. AS create/build/address/destroy (`KHR` + legacy `NV`)
  3. Micromap lifecycle (`EXT`)
  4. Buffer/image/tensor memory requirements and bind paths
  5. Device-group and swapchain bind variants
  6. FUCHSIA buffer collection constraints
  7. ARM tensor object model (create/bind/view/destroy)
- Track invariant families: `sType/pNext`, feature enablement, parent-device ownership, alignment/size, dedicated allocation, external handle compatibility.
- Chunk boundaries are partial: it begins/ends mid-entry (notably truncates `VkTensorViewCreateInfoARM` rule text), so final interpretation needs adjacent chunks.
