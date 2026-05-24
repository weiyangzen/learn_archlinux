# Research: sources/graphics/vulkan-validation-layers/tests/unit/subpass_positive.cpp

Source group: `group-022157-b32165b70a9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/subgroups.cpp`

- **Purpose:** Negative validation coverage for subgroup-related Vulkan rules: subgroup capabilities/stages, subgroup size control, shader-module-identifier paths, and SPIR-V execution mode/feature gating.
- **Important symbols/configuration:**
  - Test fixture: `NegativeSubgroup : VkLayerTest`.
  - Heavy use of `SetTargetApiVersion`, `AddRequiredExtensions`, `AddRequiredFeature`, `Init()/InitRenderTarget()`.
  - Key helper objects: `VkShaderObj`, `CreateComputePipelineHelper`, `CreatePipelineHelper`, `m_errorMonitor`.
  - VUID-driven checks (e.g., `06343`, `06342`, `02754`-`02762`, `02784`, `02785`, `08988`, `06379`, `02756`, `02757`, `02755`).
  - Runtime capability probing via `VkPhysicalDeviceSubgroupProperties`, `VkPhysicalDeviceSubgroupSizeControlPropertiesEXT`, `VkPhysicalDeviceVulkan11Properties`, mesh properties.
- **Dependencies:** Validation test framework headers (`layer_validation_tests.h`, `pipeline_helper.h`), Vulkan 1.1/1.2/1.3 feature structs, optional extensions (`VK_EXT_subgroup_size_control`, `VK_EXT_shader_module_identifier`, `VK_EXT_mesh_shader`, etc.).
- **Integration role:** Ensures layer catches invalid subgroup usage across shader compile and pipeline creation paths, including newer identifier-based pipeline creation and mesh/task shader stage interactions.
- **Risks:** Highly device-capability-dependent branching can reduce coverage on some GPUs; tests are tightly coupled to exact VUID strings and spec evolution; some cases explicitly allow/expect multiple possible failures.
- **Study notes:** Follow the pattern “query property bits -> craft minimal shader/pipeline -> assert exact VUID”; compare similar cases in negative/positive subpass files for barrier/synchronization style consistency.

## `sources/graphics/vulkan-validation-layers/tests/unit/subpass.cpp`

- **Purpose:** Broad negative test suite for render pass/subpass correctness: invalid bind points, dependency masks/stages, multiview/view-local rules, subpass transitions, pipeline-subpass compatibility, input attachment validation, sync2 edge cases.
- **Important symbols/configuration:**
  - Fixture: `NegativeSubpass : VkLayerTest`.
  - Frequent helper: `CreateRenderPassTest(...)` dual-checking legacy RP and RP2 VUIDs.
  - Command-buffer misuse checks: `NextSubpass`/`EndRenderPass` sequencing, draw in wrong subpass, barrier in render pass.
  - Input attachment stress cases: wrong indices, array/spec-constant interactions, descriptor count mismatch, aspect mask misuse.
  - Sync2-specific test: `SubpassDependencyMasksSync2` verifies `VkMemoryBarrier2` in `pNext` overrides `VkSubpassDependency2` masks.
- **Dependencies:** Test framework + render pass helpers (`render_pass_helper.h`), conversion utils (`convert_utils.h`), optional extensions (`KHR_create_renderpass2`, `KHR_multiview`, `KHR_synchronization2`, `KHR_maintenance_8`, etc.).
- **Integration role:** Acts as regression and conformance guardrail for many spec-validity edges that are easy to regress in render pass and pipeline validation logic.
- **Risks:** Very large surface area; brittle to spec/VUID renames; conditional extension/feature paths may hide failures in limited environments; several tests rely on expected co-occurring unexpected errors.
- **Study notes:** Good file to map VUID families by topic (dependency stage/access, view-local/multiview, input attachments, command sequencing) and understand how framework captures multiple expected errors per API call.

## `sources/graphics/vulkan-validation-layers/tests/unit/subpass_positive.cpp`

- **Purpose:** Positive/allow-list companion tests proving valid subpass patterns are accepted (no false positives), especially around barriers/events, spec-constant input attachments, dependency stage masks, and multi-subpass blend/depth setups.
- **Important symbols/configuration:**
  - Fixture: `PositiveSubpass : VkLayerTest`.
  - Key positive scenarios:
    - In-subpass self-dependency image barriers with both `vkCmdPipelineBarrier` and `vkCmdPipelineBarrier2`.
    - `vkCmdWaitEvents`/`vkCmdWaitEvents2` inside render pass (regression for issue `#4258`).
    - Spec constants resolving input-attachment array bounds to valid runtime values.
    - Valid use of `ALL_COMMANDS_BIT`, `TOP_OF_PIPE`, `BOTTOM_OF_PIPE` in subpass dependencies.
    - Complex multi-subpass render pass validating blend/depth-subpass compatibility.
- **Dependencies:** Same unit-test framework stack; conversion helper for barrier v1->v2; requires synchronization2/maintenance8/multiview features in specific tests.
- **Integration role:** Balances negative coverage by locking in accepted behavior and preventing over-strict validation changes from breaking legitimate applications.
- **Risks:** Positive tests can become stale if valid usage assumptions shift with spec changes; some rely on nuanced synchronization semantics and extension interactions.
- **Study notes:** Pair each positive case with its negative analogue in `subpass.cpp`/`subgroups.cpp` to understand validator boundary lines; especially useful for distinguishing “invalid stage/access combination” vs “valid but uncommon usage.”

