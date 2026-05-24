# Research: sources/gaming/vkd3d-proton/tests/d3d12_enhanced_barriers.c

Source group: `group-018347-a56d8f3a3166`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/vkd3d-proton/tests/d3d12_enhanced_barriers.c](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/d3d12_enhanced_barriers.c)
- **Purpose:** Cross-tests D3D12 Enhanced Barriers and relaxed format casting behavior, including resource creation validation, layout/state transitions, subresource targeting, discard semantics, self-copy hazards, and direct barrier API smoke coverage.
- **Important symbols/configuration:** `test_enhanced_barrier_*` functions; heavy use of `D3D12_FEATURE_D3D12_OPTIONS12` (`RelaxedFormatCastingSupported`, `EnhancedBarriersSupported`), `ID3D12Device10/12`, `ID3D12GraphicsCommandList7`, `D3D12_*_BARRIER` structs, and explicit cast-format matrices for expected valid/invalid cases.
- **Dependencies:** `d3d12_crosstest.h` helpers (`init_test_context`, `create_*resource*`, `transition_resource_state`, `check_sub_resource_uint`, `get_*_readback*`, descriptor-heap helpers), COM D3D12 interfaces, DXGI formats, and embedded compute shader blobs (DXBC).
- **Integration role:** Acts as behavioral contract for vkd3d-proton’s D3D12-to-Vulkan barrier/resource model translation, especially where D3D12 runtime/validation behavior is inconsistent or stricter/different than Vulkan assumptions.
- **Risks/quirks:** Many vendor/runtime quirks are documented inline; some checks are `#if 0`-disabled or `todo`, indicating unstable expectations. Split barrier path is intentionally downgraded due known Agility SDK 610 issues. Typeless/depth cast cases can trigger odd behavior (including device-loss scenarios), so these tests encode defensive interpretation rather than clean spec logic.
- **Study notes:** Read this as a catalog of edge cases, not just pass/fail tests. Track which APIs are “enhanced” vs “legacy” in each function, and note where tests intentionally transition between models to verify compatibility assumptions.

### [sources/gaming/vkd3d-proton/tests/d3d12_geometry_shader.c](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/d3d12_geometry_shader.c)
- **Purpose:** Validates geometry-shader-related pipeline behavior across DXBC and DXIL paths: basic GS expansion, layered rendering via `SV_RenderTargetArrayIndex`, and layer propagation from VS/GS into PS outputs.
- **Important symbols/configuration:** `test_geometry_shader()`, `test_layered_rendering()`, `test_ps_layer()` with `*_dxbc`/`*_dxil` wrappers; embedded shader bytecode arrays; feature gate `VPAndRTArrayIndexFromAnyShaderFeedingRasterizerSupportedWithoutGSEmulation`; array RT configurations (`rt_array_size` 4 and 6).
- **Dependencies:** Same `d3d12_crosstest.h` harness utilities plus pipeline setup helpers (`init_pipeline_state_desc`, context init/destroy, upload buffers, readback checks), and D3D12 graphics pipeline creation/state commands.
- **Integration role:** Ensures vkd3d-proton correctly handles GS semantics and RT array indexing across shader models/IR formats, and that DXIL/DXBC backends produce equivalent observable rendering results.
- **Risks/quirks:** Embedded binary shaders are hard to audit and maintain; tests rely on a few probe pixels/subresource checks rather than full-frame validation; feature-based skips can reduce coverage on some hardware.
- **Study notes:** Use the `#if 0` HLSL blocks as the readable source of intent, then map each expected color/subresource assertion to the corresponding layer-routing path (with GS vs without GS) to understand what translation behavior is being pinned down.

