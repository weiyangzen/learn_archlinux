# Research: sources/graphics/vulkan-validation-layers/tests/unit/device_address_commands_positive.cpp

Source group: `group-022118-3494313cf238`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_address_commands.cpp`

- **Purpose:** Large negative-test suite for `VK_KHR_device_address_commands`; verifies validation layer VUID coverage for invalid device-address command usage across copy/fill/update, indirect draw/dispatch, query-result writes, transform feedback, conditional rendering, and acceleration structure creation paths.
- **Important symbols/configuration:**
  - `DeviceAddressCommands::InitBasicDeviceAddressCommands()` sets API 1.3, enables `VK_KHR_DEVICE_ADDRESS_COMMANDS`, and requires `bufferDeviceAddress` + `deviceAddressCommands`.
  - `NegativeDeviceAddressCommands` fixture with extensive `TEST_F` cases keyed to exact VUID strings.
  - Heavy use of `VkDeviceAddressRangeKHR`, `VkStridedDeviceAddressRangeKHR`, `VkDeviceMemoryImageCopyKHR`, `VkDrawIndirect2InfoKHR`, `VkDrawIndirectCount2InfoKHR`, `VkDispatchIndirect2InfoKHR`, `VkBind*3*KHR` structs.
- **Dependencies:** Test framework wrappers (`vkt::Buffer/Image/CommandBuffer/QueryPool`, `CreatePipelineHelper`, `CreateComputePipelineHelper`), `m_errorMonitor`, and many optional extensions/features (`transformFeedback`, `meshShader`, `drawIndirectCount`, `synchronization2`, AS/ray tracing/video/etc.).
- **Integration role:** Acts as the main regression net for new device-address-command validation logic; ensures validators emit specific VUIDs across command-recording and submit-time checks.
- **Risks:** Very high maintenance surface: VUID churn, feature-gated platform variance, queue-family-dependent skips, and several `DISABLED_` tests indicate known instability/spec transition areas.
- **Study notes:** Best read by domain clusters (copy/image, memory ops, indirect draw/dispatch, query-copy, xfb, AS). Repeated setup patterns can be mined to build helper abstractions and reduce future test drift.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_address_commands_positive.cpp`

- **Purpose:** Positive/acceptance tests proving legal `device_address_commands` usage records/submits without validation errors.
- **Important symbols/configuration:**
  - Fixture `PositiveDeviceAddressCommands : DeviceAddressCommands`.
  - Valid paths for `CmdCopyMemoryToImageKHR`, `CmdCopyImageToMemoryKHR`, `CmdFillMemoryKHR`, `CmdUpdateMemoryKHR`.
  - `VertexBindingDifferentFunctions` explicitly mixes legacy (`CmdBindVertexBuffers`, `CmdBindVertexBuffers2`) and new (`CmdBindVertexBuffers3KHR`) binding flows.
  - `StorageBufferAddressFlags` validates permissive use of `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`.
- **Dependencies:** Same shared test harness (`vkt::*`, pipeline helper, render target init) and base init from `InitBasicDeviceAddressCommands`.
- **Integration role:** Counterpart to negative suite; confirms no false positives and validates interoperability with existing vertex binding command families.
- **Risks:** Limited breadth vs negative suite; could miss edge-case regressions where valid-but-complex combinations should pass.
- **Study notes:** Useful as canonical “known-good” command templates when authoring new negative tests.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_address_commands_sync.cpp`

- **Purpose:** Negative tests focused on synchronization semantics for address-range barriers (`VkMemoryRangeBarrierKHR`) under synchronization2.
- **Important symbols/configuration:**
  - Fixture `NegativeDeviceAddressCommandsSync` owns shared `buffer_`, `memory_range_barrier_`, `memory_range_barriers_info_`, `dependency_info_`.
  - `InitSyncDeviceAddressCommands()` enables `synchronization2`, then initializes a transfer->transfer baseline barrier with `addressFlags = VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`.
  - Tests mutate one field at a time (stage masks, access masks, queue family indices, extension-specific stage/access bits) and assert precise VUIDs.
- **Dependencies:** Requires base device-address-command support plus optional extension gates for specific access/stage enums (ray tracing, video, micromap, descriptor buffer, QCOM tile shading, memory decompression).
- **Integration role:** Isolates sync validation from functional copy/draw tests, giving high-signal checks for `CmdPipelineBarrier2` / `CmdPipelineBarrier2KHR` address-range rules.
- **Risks:** Spec-evolution sensitivity is high (stage/access taxonomy changes quickly); many tests depend on extension availability and multi-queue topology.
- **Study notes:** Read as a matrix: “forbidden stage/access on address-range barriers” and “queue family ownership constraints,” including EXTERNAL/FOREIGN cases.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_address_positive.cpp`

- **Purpose:** Positive tests for broader device-address behavior outside `device_address_commands`, especially lifetime/aliasing scenarios and descriptor heap subrange binding.
- **Important symbols/configuration:**
  - Fixture `PositiveDeviceAddress : VkLayerTest`.
  - `DestroyOneOutOfMultipleBuffers` / `DestroyOneBufferBeforeCopy`: two buffers bound to same memory/address, then one destroyed around indirect copy submission.
  - `ValidSubRange1/2`: descriptor heap binding via `VK_EXT_descriptor_heap`, with overlapping memory-backed buffers and subrange binding through `VkBindHeapInfoEXT`.
- **Dependencies:** Requires specific extensions/features per test (`VK_KHR_copy_memory_indirect`, `indirectMemoryCopy`, `bufferDeviceAddress`, `VK_EXT_descriptor_heap`, `descriptorHeap`), plus manual memory allocation with `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT`.
- **Integration role:** Guards against false-positive lifetime/subrange tracking bugs in validation state when handles are destroyed but backing addressable memory remains relevant.
- **Risks:** Relies on runtime-dependent address equality/overlap assumptions; tests may skip on non-matching allocator/device behavior.
- **Study notes:** Good reference for nuanced “address identity vs object identity” semantics and aliasing-safe command-buffer usage patterns.

