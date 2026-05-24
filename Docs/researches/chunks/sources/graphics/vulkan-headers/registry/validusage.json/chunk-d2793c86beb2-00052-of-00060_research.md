## Chunk Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00052-of-00060)

### Purpose
This chunk is a dense segment of Vulkan Valid Usage ID (VUID) definitions for acceleration-structure APIs and related structs, mostly from `chapters/accelstructures.html`. It encodes machine-readable validation rules used by tooling, docs generation, and validation-layer checks.

### Important symbols/configuration
- Repeated schema pattern: object name -> `"core"` -> array of `{ "vuid", "text", "page" }`.
- High-coverage command entries:
  - `vkCmdBuildAccelerationStructuresIndirectKHR`
  - `vkCmdBuildAccelerationStructureNV`
  - `vkCmdWriteAccelerationStructuresPropertiesKHR/NV`
  - `vkCmdCopyAccelerationStructure*KHR/NV`
  - `vkCmdCopy*ToMemoryKHR` / `vkCmdCopyMemoryToAccelerationStructureKHR`
  - `vkBuildAccelerationStructuresKHR` (host command path)
  - NV cluster/partitioned AS commands (`vkCmdBuildClusterAccelerationStructureIndirectNV`, `vkCmdBuildPartitionedAccelerationStructuresNV`)
- High-coverage struct entries:
  - `VkAccelerationStructureBuildGeometryInfoKHR`, `VkAccelerationStructureGeometryKHR`, `VkAccelerationStructureBuildRangeInfoKHR`
  - Micromap structs (`VkAccelerationStructureTrianglesOpacityMicromapKHR/EXT`, displacement micromap NV)
  - Cluster AS input/command structs (`VkClusterAccelerationStructure*NV`)
  - Partitioned AS structs (`VkPartitionedAccelerationStructure*NV`, `VkBuildPartitionedAccelerationStructureInfoNV`)
- Constraint themes:
  - Feature gating (`accelerationStructure`, `micromap`, `clusterAccelerationStructure`, `partitionedAccelerationStructure`).
  - Address validity/alignment (`VkDeviceAddress` validity, 4/8/16/128/256-byte alignment).
  - Non-overlap and memory-backing requirements.
  - pNext/sType correctness and uniqueness.
  - Cross-object compatibility (build flags, type constraints, serialization/deserialization compatibility).

### Dependencies
- Depends on Vulkan spec enums/types/features in KHR/EXT/NV/AMDX extension space.
- Cross-references many limits/properties queries:
  - `VkPhysicalDevice*Properties*` and feature structs.
  - Build-size query APIs (`vkGetAccelerationStructureBuildSizesKHR`, cluster/partitioned size queries).
- Semantically coupled to serialization/query APIs for size/compatibility and micromap handling.

### Integration role
This chunk likely feeds:
- Vulkan header/spec artifact generation.
- Validation-layer rule lookup keyed by VUID.
- Test expectations for conformance and negative validation coverage.

### Risks
- Very high rule density and extension overlap increases risk of inconsistent constraints across KHR/EXT/NV variants.
- Micromap serialization/update rules are easy to mis-handle due to stateful “original build vs update/deserialized” conditions.
- Address/alignment/non-overlap requirements are repetitive and error-prone for implementers and validator maintainers.
- Emerging NV cluster/partitioned sections are complex and likely less battle-tested.

### Study notes
- Best read by grouping rules into buckets: feature gates, memory/addressing, build/update invariants, serialization invariants.
- Track paired rules (`NONE_KHR` index type -> address must be `0`, otherwise valid address).
- For AS copy/serialize flows, map allowed `mode` values and required query-derived sizes.
- For cluster/partitioned NV paths, focus first on opType/opMode matrix and indirect address-resolution flags, then alignment and buffer-usage requirements.
