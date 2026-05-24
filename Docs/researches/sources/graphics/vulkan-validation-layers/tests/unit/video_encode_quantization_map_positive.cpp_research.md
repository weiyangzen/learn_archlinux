# Research: sources/graphics/vulkan-validation-layers/tests/unit/video_encode_quantization_map_positive.cpp

Source group: `group-022169-f7e813e92998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_quantization_map.cpp`
- **Purpose:** Negative coverage for `VK_KHR_video_encode_quantization_map` validation; ensures invalid session/session-params/encode/image/image-view usage triggers the expected VUIDs.
- **Important symbols/configuration:** `NegativeVideoEncodeQuantizationMap` fixture; heavy use of `VideoConfig`, `VideoContext`, `VideoEncodeQuantizationMap`, `VideoEncodeInfo`; extension/feature gates via `AddRequiredExtensions`, `AddRequiredFeature`, `ForceDisableFeature`; expected failures tracked with `m_errorMonitor`.
- **Dependency surface:** `../framework/video_objects.h` wrappers, Vulkan KHR video encode APIs, pNext structs like `VkVideoEncodeQuantizationMapSessionParametersCreateInfoKHR`, and image/view creation structs.
- **Integration role:** Regression net for validation-layer rule mapping around:
  - `vkCreateVideoSessionKHR` flags/capabilities/profile compatibility.
  - `vkCreateVideoSessionParametersKHR` quant-map compatibility + template matching + texel size.
  - `vkCmdEncodeVideoKHR` flag/session/profile/layout/extent/protection/rate-control constraints.
  - `vkCreateImage` / `vkCreateImageView` quant-map usage/profile/format/view restrictions.
- **Risks/maintenance notes:** Highly capability-dependent (many skip paths), many `SetAllowedFailureMsg` calls can mask shifts in primary failure ordering, and several copy-paste-sensitive branches are easy to drift. A few suspicious spots worth re-checking in future edits (e.g., emphasis-path code using delta-map accessors/config objects in some test setup blocks).
- **Study notes:** Use this file as a VUID index for quant-map rules (`1025x`, `1026x`, `1027x`, `1030x`, `1031x`, `1035x`). The test style is “construct minimally invalid object/command, assert one canonical VUID, allow known collateral VUIDs.”

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_quantization_map_positive.cpp`
- **Purpose:** Positive-path sanity tests that quantization delta maps and emphasis maps can be used successfully when feature/caps/setup are correct.
- **Important symbols/configuration:** `PositiveVideoEncodeQuantizationMap` fixture; tests `QuantDeltaMap` and `EmphasisMap`; loops all encode configs and all supported map formats/texel sizes; session create flags set per map type.
- **Dependency surface:** Same video test framework (`video_objects.h`), command recording helpers, queue submit/wait cycle; emphasis path additionally configures rate control via `VideoEncodeRateControlInfo` + layer info.
- **Integration role:** Complements negative tests by proving valid setup survives validation across codecs and format variants.
- **Risks/maintenance notes:** Primarily “no-error” smoke coverage (does not validate output bitstream quality), and runtime can grow with platform capability matrix due to nested loops.
- **Study notes:** Emphasis-map flow demonstrates required rate-control setup that is absent in delta-map flow.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_positive.cpp`
- **Purpose:** General positive smoke tests for video command-scope behavior and submit-time handling across command buffers.
- **Important symbols/configuration:** `PositiveVideo` fixture; tests `VideoCodingScope`, `MultipleCmdBufs`, `BeginCodingOutOfBoundsSlotIndex`; uses `VideoContext`, `CreateResources`, explicit DPB slot limits.
- **Dependency surface:** Video framework abstractions, decode-focused configs, command pools/buffers, queue submit/wait.
- **Integration role:** Guards baseline stability for video command sequencing and multi-command-buffer submit validation paths.
- **Risks/maintenance notes:** Coverage is intentionally narrow; mostly checks “no crash / no unexpected validation error” rather than deep semantic correctness.
- **Study notes:** `BeginCodingOutOfBoundsSlotIndex` is a robustness check: invalid slot index is allowed as expected failure but should not destabilize submit-time validation.

### `sources/graphics/vulkan-validation-layers/tests/unit/viewport_inheritance.cpp`
- **Purpose:** Focused negative validation suite for `VK_NV_inherited_viewport_scissor` interactions (plus related dynamic state extensions), including complex primary/secondary command-buffer inheritance scenarios.
- **Important symbols/configuration:** `ViewportInheritanceTestData` helper class encapsulates render pass/image/framebuffer/pipeline setup and cached pipeline variants; static `InitState(...)` performs feature/extension probing and enablement; large predefined viewport/scissor arrays model depth-match/mismatch cases; `NegativeViewportInheritance` tests include `BasicUsage`, `MissingFeature`, `MultiViewport`, `ScissorMissingFeature`, `PipelineMissingDynamicStateDiscardRectangle`.
- **Dependency surface:** `layer_validation_tests.h`, `pipeline_helper.h`, Vulkan core + `VK_EXT_extended_dynamic_state`, `VK_NV_inherited_viewport_scissor`, `VK_EXT_nested_command_buffer`, optional `VK_EXT_discard_rectangles`.
- **Integration role:** Stress-tests validator state tracking across:
  - Inherited viewport/scissor declaration vs actual dynamic state.
  - Multi-viewport count semantics (`VIEWPORT_WITH_COUNT` / `SCISSOR_WITH_COUNT`).
  - Ordering effects across `vkCmdExecuteCommands`.
  - Pipeline compatibility when inheritance is enabled.
- **Risks/maintenance notes:** Stateful/ordering-heavy tests are brittle by nature; some paths are TSAN-skipped; there is an explicitly documented crash-prone branch (`EndCommandBuffer` commented out in one check), signaling fragile edge behavior.
- **Study notes:** This file is the main reference for inheritance-related draw VUID behavior (`07850`, `07831`, `07832`, `04808`, `04809`, `04782`-`04789`) and for understanding how static pipeline binds can invalidate inherited dynamic state.

