# Research: sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering_local_read_positive.cpp

Source group: `group-022120-5bd6871b4267`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering_local_read.cpp`

- **Purpose:** Negative validation suite for `VK_KHR_dynamic_rendering_local_read`; verifies the layer emits the correct VUIDs when local-read layouts, remapping state, barriers, and render-pass context rules are violated.
- **Important symbols/configuration:**  
  - Test fixture: `NegativeDynamicRenderingLocalRead : DynamicRenderingTest`.  
  - Core setup helpers: `InitBasicDynamicRenderingLocalRead()`, `InitBasicDynamicRendering()`, `InitDynamicRenderTarget()`, `CreatePipelineHelper`.  
  - Frequent structs: `VkRenderingAttachmentLocationInfo`, `VkRenderingInputAttachmentIndexInfo`, `VkPipelineRenderingCreateInfo`, `VkImageMemoryBarrier(2)`.  
  - Heavy `m_errorMonitor->SetDesiredError(...)` usage to pin exact VUID behavior.
- **Dependencies:** Vulkan dynamic rendering + local read extension, synchronization2, shader tile image, graphics pipeline library, shader object, and format/limit queries from physical device limits.
- **Integration role:** Acts as spec-regression guard for local-read-related validation logic, especially command legality during `vkCmdBeginRendering` instances and pipeline/create-time remapping constraints.
- **Risks:**  
  - High fragility to spec/VUID renumbering and extension behavior changes.  
  - Many tests are feature/limit-sensitive (`maxColorAttachments`, descriptor limits), so cross-driver/platform variance can cause expected-message drift (some guarded with `SetAllowedFailureMsg`).
- **Study notes:**  
  - Major coverage clusters: attachment layout legality, draw-time remap validity, clear-attachment mapping, barrier rules inside rendering (stage masks/layout transition/ownership), secondary inheritance mismatch checks, and shader `input_attachment_index` array validation.  
  - Good map of “what must fail” for local read when feature/extension/state preconditions are incomplete.

## `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering_local_read_positive.cpp`

- **Purpose:** Positive counterpart for local-read dynamic rendering; demonstrates valid usage patterns that should not trigger validation errors.
- **Important symbols/configuration:**  
  - Defines `DynamicRenderingTest::InitBasicDynamicRenderingLocalRead()` (API 1.2 + dynamic rendering/local read extension + both features).  
  - Test fixture: `PositiveDynamicRenderingLocalRead`.  
  - Valid flows for `CmdSetRenderingAttachmentLocationsKHR` / `CmdSetRenderingInputAttachmentIndicesKHR`, allowed barrier usage/layouts, GPL linking, depth input-attachment use.
- **Dependencies:** Same framework helpers as negative tests plus optional features/extensions (e.g., `VK_KHR_synchronization2`, `VK_EXT_graphics_pipeline_library`).
- **Integration role:** Prevents over-validation/false positives by locking in accepted local-read patterns (including null index arrays, unused mappings, and compatible shader input-attachment index arrays).
- **Risks:**  
  - Positive tests can silently become stale if spec narrows behavior; they may keep passing only on some implementations.  
  - Some tests rely on permissive `VK_FORMAT_UNDEFINED`/remap semantics that are easy to misunderstand without spec context.
- **Study notes:**  
  - Useful paired reading with the negative file: each “allowed” case here mirrors a common invalid pattern there.  
  - `BasicUsage` is the canonical end-to-end local-read sample (pre-barrier, in-render barrier, remap change, second draw).

## `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering_positive.cpp`

- **Purpose:** Broad positive validation coverage for base dynamic rendering (not limited to local read), including extension interactions and historical regression cases.
- **Important symbols/configuration:**  
  - Defines `DynamicRenderingTest::InitBasicDynamicRendering()`, `GetSimpleRenderingInfo()`, `GetSimpleSuspendInfo()`, `GetSimpleResumeInfo()`.  
  - Test fixture: `PositiveDynamicRendering`.  
  - Large matrix of scenarios: draw flows, suspend/resume across primary/secondary CBs, format/null attachment handling, unused attachments extension, shader tile image, custom resolve, GPL, legacy dithering, multiview/library viewMask, ARM-specific extensions.
- **Dependencies:** Core dynamic rendering + many optional extensions/features (`EXT_dynamic_rendering_unused_attachments`, `EXT_custom_resolve`, `EXT_extended_dynamic_state*`, `ARM_*`, `EXT_graphics_pipeline_library`, etc.).
- **Integration role:** Central “known-good behavior” suite ensuring validator compatibility across modern dynamic-rendering ecosystem features and extension composition.
- **Risks:**  
  - Very broad feature surface increases maintenance cost and platform-conditional behavior.  
  - Some tests encode issue-specific regressions (GitHub/GitLab references); future refactors can break intent if comments aren’t preserved.
- **Study notes:**  
  - This file is a practical catalog of valid dynamic-rendering patterns under diverse extension stacks.  
  - The helper methods at top are foundational; many other unit files likely depend on these setup conventions.

