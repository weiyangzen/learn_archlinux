# Research: sources/gaming/vkd3d-proton/tests/d3d12_sampler_feedback.c

Source group: `group-018354-925e6947bd39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/d3d12_sampler_feedback.c`

**Purpose**
- End-to-end conformance/regression test suite for D3D12 Sampler Feedback in vkd3d-proton.
- Validates resource creation rules, feature reporting, runtime encode/decode behavior, and shader write semantics for both `MIN_MIP` and `MIP_REGION_USED` feedback modes.
- Captures real vendor behavior (AMD/NVIDIA/Intel on Windows) and encodes compatibility expectations where spec and hardware diverge.

**Important symbols / configuration**
- Feature gating: `D3D12_FEATURE_D3D12_OPTIONS7` and `SamplerFeedbackTier >= D3D12_SAMPLER_FEEDBACK_TIER_0_9`.
- Core APIs under test:  
  `ID3D12Device8_CreateCommittedResource2`, `CreatePlacedResource1`, `CreateSamplerFeedbackUnorderedAccessView`, `ID3D12GraphicsCommandList1_ResolveSubresourceRegion` (encode/decode modes).
- Main test entry points:
  - `test_sampler_feedback_resource_creation`
  - `test_sampler_feedback_format_features`
  - `test_sampler_feedback_min_mip_level(_array)`
  - `test_sampler_feedback_npot_min_mip_level`
  - `test_sampler_feedback_decode_encode_min_mip`
  - `test_sampler_feedback_decode_encode_mip_used`
  - `test_sampler_feedback_mip_used_region_level`
  - `test_sampler_feedback_npot_used_region`
  - `test_sampler_feedback_grad`
  - `test_sampler_feedback_implicit_lod(_bias)`
  - `test_sampler_feedback_implicit_lod_aniso`
- Embedded DXIL bytecode blobs (`cs_code_*`, `vs_code_*`, `ps_code_*`) implement shader-side feedback writes without runtime compilation.
- Vendor/platform branches: `is_amd_windows_device`, `is_nvidia_windows_device`, `is_intel_windows_device`, plus `bug_if(...)` guarded assertions.

**Dependencies**
- Heavy reliance on `d3d12_crosstest.h` helpers (`init_test_context`, resource creation/readback helpers, barriers/transitions, root signature/pipeline builders, assertion macros).
- Requires graphics queue path for resolve operations (comments note resolve isn’t valid on compute/copy queue).
- Uses DirectX sampler feedback formats: `DXGI_FORMAT_SAMPLER_FEEDBACK_MIN_MIP_OPAQUE` and `...MIP_REGION_USED_OPAQUE`.

**Integration role**
- Acts as a behavioral reference for vkd3d-proton’s D3D12→Vulkan translation decisions, especially around undefined/underspecified edges.
- Protects against regressions in sampler feedback handling, NPOT mapping, SRV mip clamping, resolve encode/decode paths, and gradient/implicit-LOD behavior.
- Documents where implementation intentionally follows dominant hardware behavior over strict spec interpretation.

**Risks / fragility**
- Vendor-specific expectations are intentionally non-uniform; tests may be brittle across new driver versions.
- Some checks are exploratory and selectively skipped/relaxed, reducing strict portability signal.
- Large embedded shader blobs are hard to audit and maintain.
- NPOT and array encode/decode behavior is described as irregular; correctness criteria sometimes depend on heuristics.

**Study notes**
- This file is best read as grouped scenarios: creation/feature queries → min-mip write behavior → encode/decode transcode behavior → mip-used behavior → gradient/implicit-LOD/aniso edge cases.
- Comments contain key empirical findings (rounding rules, footprint expansion, broken offset handling, driver hangs/workarounds) and are as important as assertions.
- For deeper understanding, pair with DirectX Sampler Feedback spec text referenced in comments and with the helper implementations in the test framework.

