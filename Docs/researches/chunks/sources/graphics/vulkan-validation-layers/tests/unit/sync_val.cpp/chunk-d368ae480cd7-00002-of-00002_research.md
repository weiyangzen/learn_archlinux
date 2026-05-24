## CHUNK Notes: `sources/graphics/vulkan-validation-layers/tests/unit/sync_val.cpp` (bytes `262144-315675`)

### Purpose
This chunk is a dense set of **negative sync-validation unit tests** (`TEST_F(NegativeSyncVal, ...)`) that intentionally create synchronization mistakes and assert expected hazard diagnostics from SyncVal (e.g., `SYNC-HAZARD-READ-AFTER-WRITE`, `...WRITE-AFTER-WRITE`, `...WRITE-RACING-READ`).

### Important symbols and configuration
- Test fixture/utilities:
  - `NegativeSyncVal`, `InitSyncValFramework()`, `InitSyncVal()`, `InitState()`
  - `m_errorMonitor->SetDesiredError(...)`, `SetDesiredErrorRegex(...)`, `VerifyFound()`
- Vulkan sync2 and feature gating:
  - `SetTargetApiVersion(VK_API_VERSION_1_3)`
  - `AddRequiredFeature(vkt::Feature::synchronization2)`
  - Additional gates in specific tests: `timelineSemaphore`, `VK_EXT_LOAD_STORE_OP_NONE`, `VK_AMD_BUFFER_MARKER`, `VK_EXT_DEBUG_UTILS`
- Wrapper types used heavily:
  - `vkt::Buffer`, `vkt::Image`, `vkt::CommandBuffer`, `vkt::Queue`, `vkt::Semaphore`, `vkt::Fence`
  - `OneOffDescriptorSet`, `CreateComputePipelineHelper`, `CreatePipelineHelper`
- Core sync primitives under test:
  - `VkMemoryBarrier2`, `VkBufferMemoryBarrier2`, `VkImageMemoryBarrier2`, `VkDependencyInfo`
  - `vk::CmdPipelineBarrier`, `m_command_buffer.Barrier(...)`, queue submit/wait ordering

### What this chunk specifically tests
- Incorrect/insufficient barriers for transfer writes (`CmdFillBuffer`, `CmdUpdateBuffer`, copy/read-after-write cases).
- Misuse of access masks (`VK_ACCESS_2_SHADER_READ_BIT` not sufficient for uniform-buffer reads in the tested scenario).
- Multi-queue race detection (graphics/compute/transfer interactions with semaphores and submit ordering).
- Render pass/layout transition corner cases (`storeOp=NONE`, external subpass dependency mismatch).
- Execution dependency semantics:
  - Single `CmdPipelineBarrier2` with multiple barriers does **not** chain internal dependencies.
  - Pipeline barriers can synchronize some prior accesses via stage execution dependency while still missing required memory dependency for others.
- Robustness/regression tests:
  - Handle-index stability after deliberate core-validation misuse.
  - Device destruction path safety (`BadDestroy`) to avoid crash in validation teardown.

### Dependencies and integration role
- Depends on Vulkan Validation Layers test harness (`vkt::*`, helper builders, error monitor).
- Integrates as a regression safety net for SyncVal hazard tracking logic, especially:
  - access scope classification,
  - async tag/order tracking across queues,
  - barrier semantics in sync1 vs sync2,
  - resilience under invalid API usage after core errors.

### Risks and fragility points
- Highly timing/order sensitive: submit/wait/semaphore topology must remain exact.
- Queue-availability assumptions (`TransferOnlyQueue`, `ComputeOnlyQueue`, `m_third_queue`) can skip coverage on limited hardware.
- Some tests intentionally violate core rules and allow VUID failures; these can mask unrelated issues if harness behavior changes.
- Hazard strings are part of assertions; message format changes in SyncVal can break tests without semantic regressions.

### Study notes
- Read these tests as **spec-semantics probes**, not API-usage examples.
- Focus on why each barrier is “almost right” but still wrong; many cases target subtle distinctions:
  - execution dependency vs memory dependency,
  - stage/access compatibility,
  - per-submit/per-queue visibility scope,
  - render-pass implicit/explicit dependency participation in layout transitions.
- Good entry points for deeper audit: tests named `QSWriteRacingRead`, `ExternalDependencyDoesNotSyncLayoutTransition`, and `CmdPipelineBarrier2IndependentBarriers` because they encode non-obvious sync rules.
