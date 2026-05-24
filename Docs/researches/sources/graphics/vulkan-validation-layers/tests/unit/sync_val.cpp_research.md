# Research: sources/graphics/vulkan-validation-layers/tests/unit/sync_val.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/sync_val.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/sync_val.cpp/chunk-d368ae480cd7-00001-of-00002_research.md` |
| 2 | 262144-315675 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/sync_val.cpp/chunk-d368ae480cd7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d368ae480cd7-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val.cpp` (chunk `00001/00002`)

### Purpose
This chunk is a large **negative test suite** for Vulkan Synchronization Validation (“syncval”).  
It intentionally records hazardous command sequences and verifies expected diagnostics (e.g. `SYNC-HAZARD-*`) are reported.

### Important symbols and configuration
- **Fixture**
  - `class NegativeSyncVal : public VkSyncValTest {}` is the main test fixture.
- **Core test pattern**
  - `RETURN_IF_SKIP(InitSyncVal() / InitSyncValFramework()+InitState())`
  - Record commands in `m_command_buffer`
  - `m_errorMonitor->SetDesiredError("SYNC-...")` + `VerifyFound()`
- **Hazard classes exercised**
  - Buffer/image copy hazards: RAW/WAR/WAW (`READ/WRITE-AFTER-*`)
  - Attachment `loadOp`/`storeOp` hazards (render pass + dynamic rendering)
  - Descriptor-driven shader read/write hazards
  - Event/semaphore/fence/queue-submit ordering hazards
  - Stage/access mismatch and sync2 barrier misuse
  - Layout-transition interaction hazards
- **Sync API coverage**
  - Legacy sync (`vkCmdPipelineBarrier`, `Vk*MemoryBarrier`)
  - Sync2 (`Vk*MemoryBarrier2`, `BarrierKHR`, `Submit2`, stage/access 2 bits)
- **Feature/extension gating**
  - Frequent `SetTargetApiVersion(...)`, `AddRequiredFeature(...)`, `AddRequiredExtensions(...)`
  - Examples: `synchronization2`, `dynamicRendering`, `dynamicRenderingLocalRead`, `drawIndirectCount`,
    `VK_EXT/KHR_LOAD_STORE_OP_NONE`, `VK_KHR_COPY_COMMANDS_2`, descriptor indexing features.
- **Helper utilities in this chunk**
  - `DataOrNull(...)` for Vulkan-null-pointer expectations on empty vectors.
  - `CreateRenderPassHelper` builder struct for configurable multi-subpass/renderpass hazard setups.

### Dependencies
- Local framework headers:
  - `sync_val_tests.h`, `pipeline_helper.h`, `render_pass_helper.h`, `descriptor_helper.h`
- Test infra/types:
  - `vkt::*` wrappers (`Buffer`, `Image`, `ImageView`, `CommandBuffer`, `RenderPass`, `Framebuffer`, `Sampler`, `Semaphore`, etc.)
  - `CreatePipelineHelper`, `CreateComputePipelineHelper`, `OneOffDescriptorSet`
  - `VkShaderObj`, common GLSL snippets (`kVertexMinimalGlsl`, `kFragmentSubpassLoadGlsl`, etc.)
- Vulkan C API entry points (`vk::CmdCopy*`, `vk::CmdBegin/EndRendering`, `vk::QueueSubmit`, etc.)

### Integration role
- Acts as a regression safety net for syncval:
  - Verifies hazard detection across transfer, graphics, compute, renderpass, dynamic rendering, and multi-queue paths.
  - Ensures false negatives are caught when barriers are wrong/incomplete.
  - Includes “positive within negative” subcases showing correct synchronization patterns that should pass.

### Risks / maintenance hotspots
- **State-after-error semantics**: many tests rely on “validation skip means state not updated”; fragile if layer behavior changes.
- **Spec/implementation sensitivity**: stage/access scopes, layout semantics, and renderpass dependency chaining are subtle and easy to regress.
- **Platform variability**: capability-dependent skips (formats, sample counts, queue counts).
- **Suppressed/disabled coverage**:
  - `DISABLED_StoreOpAferLoadOpWAR` indicates known gap.
  - Some tests suppress non-sync validation messages to isolate sync behavior.
- **Large monolithic file**: high coupling and harder triage when failures appear.

### Study notes
- Read tests by theme (copy hazards, attachment hazards, descriptor hazards, queue-submit hazards) rather than linearly.
- Track each case as:
  1. Prior access,
  2. Synchronization primitive used (or intentionally wrong),
  3. Expected hazard string.
- Pay extra attention to:
  - Execution-only vs memory+execution dependencies,
  - Event wait scopes,
  - External subpass dependency chaining,
  - Sync1 vs sync2 stage/access mapping differences.
- This chunk ends mid-test (`WriteOnlyImageWriteHazard`), so final conclusions require chunk `00002/00002`.

### Chunk 2: `chunk-d368ae480cd7-00002-of-00002`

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
