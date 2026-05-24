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
