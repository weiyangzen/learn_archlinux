# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_device_memory.cpp

Source group: `group-022012-38056980939e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_device_memory.cpp`

### Purpose
Implements `CoreChecks` pre-call validation and related helpers for Vulkan device memory lifecycle and binding correctness.  
Main scope: allocation, bind/unbind/map/flush/invalidate, dedicated allocation rules, external memory import/export compatibility, sparse binding constraints, device-address-based validation, and newer extension paths (tensor/data-graph/decompression).

### Important symbols and configuration
- `CoreChecks::PreCallValidateAllocateMemory`:
  Central gate for `vkAllocateMemory*` rules: allocation count/size limits, memoryTypeIndex validity, feature-gated memory properties, dedicated alloc structs, import/export constraints, and platform-specific handle checks.
- `ValidateBindBufferMemory`, `ValidateBindImageMemory`, `ValidateBindTensorMemoryARM`, `ValidateBindDataGraphPipelineSessionMemoryARM`:
  Enforce memory type bits, offset/alignment/size fit, dedicated allocation pairing, protected/unprotected compatibility, and external handle compatibility.
- `ValidateMapMemory`, `PreCallValidateMapMemory2`, `PreCallValidateUnmapMemory2`:
  Map/unmap semantics, range bounds, host-visible requirement, and `VK_MEMORY_MAP_PLACED_BIT_EXT` feature/property constraints.
- `ValidateSparseMemoryBind`, `ValidateSparseImageMemoryBind` (+ alignment helpers):
  Sparse memory rules for offsets/sizes/alignment, resource bounds, and external memory handle constraints.
- `ValidateDeviceAddress`, `ValidateDeviceAddressRange`, decompression validators:
  Buffer-device-address backed checks for address/range containment and usage-flag requirements.
- Platform/extension conditionals:
  `#ifdef VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_METAL_EXT`, Android/QNX paths, and many feature toggles (`bufferDeviceAddress`, `descriptorBufferCaptureReplay`, `protectedMemory`, `tileMemoryHeap`, etc.).
- Frequent use of VUID-specific `LogError(...)` calls with precise `Location` tracking for spec-mapped diagnostics.

### Dependencies
- Internal state trackers:
  `vvl::DeviceMemory`, `vvl::Buffer`, `vvl::Image`, `vvl::Tensor`, `vvl::AccelerationStructureKHR`, `vvl::DataGraphPipelineSession`, `vvl::CommandBuffer`, `vvl::Swapchain`.
- Helper frameworks:
  `error_location_helper`, `pnext_chain_extraction`, `BufferAddressValidation`, `vku::FindStructInPNextChain`, string/format helpers, math/alignment helpers.
- Vulkan dispatch helpers:
  Physical-device capability queries (`Get*FormatProperties*`, external memory properties, DRM modifier properties, etc.).

### Integration role
This file is a core validation “policy engine” that sits on API call boundaries. It combines tracked runtime state plus queried device capabilities to reject invalid memory usage before driver execution, and to produce spec-referenced diagnostics (`VUID-*`) used by developers/tools. It also supports state progression via post-call hooks (`PostCallRecordBindImageMemory*`).

### Risks and sharp edges
- High complexity and branch density:
  Many feature/extension/platform combinations increase regression risk when specs evolve.
- Query-dependent behavior:
  Validation outcomes depend on live physical-device property queries; mismatch with cached assumptions can cause subtle false positives/negatives.
- pNext-chain handling:
  Multiple paths manually reconstruct pNext for format queries; TODO comments indicate known maintainability debt.
- Cross-platform divergence:
  Win32/Metal/Android/QNX paths are partially isolated by preprocessor guards; low-test platforms are more fragile.
- Spec churn pressure:
  Large number of hardcoded VUID mappings means frequent maintenance required when Vulkan spec or extension language changes.

### Study notes
- Read in this order:
  `PreCallValidateAllocateMemory` -> `ValidateBindBufferMemory` -> `ValidateBindImageMemory` -> map/unmap/flush/invalidate -> sparse bind -> device address validators.
- Track recurring validation pattern:
  1) fetch state, 2) check feature enablement, 3) enforce memory requirements/alignment, 4) enforce import/export compatibility, 5) emit VUID-mapped error.
- Pay special attention to:
  dedicated allocation compatibility rules, disjoint image plane handling, descriptor/device-address capture-replay requirements, and `VK_MEMORY_MAP_PLACED_BIT_EXT` logic.

