# Research: sources/graphics/vulkan-validation-layers/tests/unit/fragment_shading_rate_positive.cpp

Source group: `group-022123-3ab9036697f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/fragment_shading_rate.cpp`

- **Purpose:** Large negative-test suite for fragment shading rate and fragment density map validation. It intentionally triggers Vulkan VUID failures across pipeline state, render pass/framebuffer setup, dynamic rendering, command recording, and shader semantics.
- **Important symbols/configuration:** `NegativeFragmentShadingRate` fixture; helper `BasicFragmentDensityMapImage()`; repeated use of `AddRequiredExtensions`, `AddRequiredFeature`, `SetTargetApiVersion`, `RETURN_IF_SKIP(Init...)`; error assertions via `m_errorMonitor->SetDesiredError(...)`; creation helpers like `CreatePipelineHelper::OneshotTest`, `RenderPass2SingleSubpass`, `vkt::Image/View/Framebuffer/RenderPass`.
- **Coverage clusters:**  
  - `VK_KHR_fragment_shading_rate` command/pipeline validation (`CmdSetFragmentShadingRateKHR`, combiner ops, viewport limits, feature gating).  
  - Fragment shading rate attachment/render pass/framebuffer constraints (formats, usage bits, texel-size limits, multiview/layer constraints).  
  - `VK_EXT_fragment_density_map` / `_2` / `_offset` and `VK_QCOM_fragment_density_map_offset` rules (attachment role conflicts, offset granularity/count, forbidden subpass attachments, dynamic-rendering end-info checks, suspend/resume consistency).  
  - `VK_NV_shading_rate_image` legacy path (image/view constraints, palette/coarse sample order, layout transitions, dynamic state usage).  
  - `VK_VALVE_fragment_density_map_layered` limits and per-layer rendering/pipeline compatibility.
- **Dependencies:** Vulkan core headers plus test framework wrappers (`layer_validation_tests.h`, `pipeline_helper.h`, `render_pass_helper.h`). Strong dependency on validation-layer VUID mapping and feature/property query paths (`GetPhysicalDeviceProperties2`, format feature checks, extension/feature probing).
- **Integration role:** Acts as a regression wall for validation logic: each test encodes expected errors for specific spec rules so layer changes that weaken/alter checks are caught quickly.
- **Risks/maintenance concerns:** Very VUID-string brittle (spec/VUID renumbering causes churn); broad hardware/driver capability branching means uneven runtime coverage; many extension-combination branches increase false-skip risk and test fragility.
- **Study notes:** Best read by feature family (KHR FSR, EXT FDM, EXT/QCOM offset, NV SRI, VALVE layered). Track repeated VUID groups to understand invariants and compare against positive cases for “minimal valid” configurations.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/fragment_shading_rate_positive.cpp`

- **Purpose:** Positive companion suite proving legal usage patterns for the same feature areas, ensuring validation does not over-report errors.
- **Important symbols/configuration:** `PositiveFragmentShadingRate` fixture; same extension/feature gating style; valid command paths for stage masks, render-pass/framebuffer setup, offset end-info, dynamic rendering, and VALVE layered pipeline/draw.
- **Key valid scenarios covered:**  
  - Stage-bit usage (`VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`) in reset/set/timestamp and pipeline barrier when required feature is enabled.  
  - Valid fragment shading rate attachment framebuffer creation with multiview.  
  - Valid EXT/QCOM fragment density map offset use in render pass end-info and dynamic rendering end-info.  
  - Valid multiview offset count matching view mask.  
  - Valid VALVE layered pipeline/rendering/draw within `maxFragmentDensityMapLayers`.
- **Dependencies:** Same framework helpers and Vulkan feature/property discovery as negative file; relies on correct initialization wrappers and helper object lifetimes.
- **Integration role:** Prevents regressions where stricter validation accidentally rejects compliant usage; complements negative tests to define both forbidden and accepted boundaries.
- **Risks/maintenance concerns:** Capability-dependent skips can hide regressions on limited test environments; valid-path assumptions may need updates when extensions evolve.
- **Study notes:** Use this file as the canonical “known-good recipe” set when debugging failures from the negative suite; each test is a compact reference for proper feature + extension + struct-chain combinations.

