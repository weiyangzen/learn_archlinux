# Research: sources/gaming/vkd3d-proton/tests/d3d12_render_target.c

Source group: `group-018352-e350c369575d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_render_target.c`

**Purpose**
- Large graphics conformance/stress suite for D3D12 render-target/depth-stencil behavior, including valid, invalid, and out-of-spec cases that real games rely on.
- Focuses heavily on Vulkan translation edge cases in vkd3d-proton: attachment binding, format mismatch, render pass semantics, MSAA, and suspend/resume behavior.

**Important symbols / configuration**
- Core tests: `test_srgb_unorm_mismatch_usage_aliasing`, `test_unbound_rtv_rendering`, `test_unknown_rtv_format`, `test_unknown_dsv_format`, `test_depth_stencil_test_no_dsv`, `test_multisample_rendering`, `test_renderpass_validation`, `test_renderpass_rendering`, `test_renderpass_resolve_suspend_resume`, `test_render_pass_suspend_resume_opts`.
- Helper: `decode_rgb9e5()` plus `test_rgb9e5_rendering()` validates packed float format behavior and channel write-mask effects.
- Behavior toggles: `vkd3d_set_behavior_flags(...)`, `vkd3d_set_out_of_spec_test_behavior(...)`, validation muting around alias-image layout (`"09600"`).
- Uses `skip`, `todo`, `bug_if` to encode known runtime/driver deviations.

**Dependencies**
- Test harness in `d3d12_crosstest.h` (`init_test_context`, resource creation, transitions, readback checks, queue sync, debug regions).
- Many compiled shader headers included per-test (`shaders/render_target/headers/*.h`).
- D3D12 interfaces including `ID3D12GraphicsCommandList4/5` and feature checks (`OPTIONS`, `OPTIONS18`, `OPTIONS6`).

**Integration role**
- Acts as regression protection for vkd3d-proton’s D3D12-to-Vulkan render-pass/attachment/state model.
- Encodes native-driver compatibility expectations for problematic game patterns (null RTV/DSV usage, aliasing, mismatched sample counts, suspend/resume chains).
- Validates both API correctness and “compatibility correctness” where native behavior is permissive.

**Risks**
- Many tests intentionally cover undefined/out-of-spec behavior; outcomes can be vendor/runtime sensitive.
- Render-pass suspend/resume tests are complex and stateful; fragile to subtle runtime scheduling/state-tracking changes.
- Some checks accept known driver quirks (`todo_if`, `bug_if`), so failures can be ambiguous (translator bug vs driver behavior shift).

**Study notes**
- Best read by theme: attachment binding/null descriptors, format edge cases, MSAA/resolve, render-pass validation, suspend/resume optimization.
- Track expected resource states closely (`RENDER_TARGET`, `DEPTH_WRITE`, `COPY_SOURCE`, `RESOLVE_*`, `PIXEL_SHADER_RESOURCE`) to understand translator invariants.
- Pair each C test with its included shader header to interpret expected pixel/depth/stencil outputs.

---

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_robustness.c`

**Purpose**
- Compute-focused robustness suite for buffer OOB access, descriptor/view aliasing, and undefined typed/structured/raw reinterpretation behavior.
- Captures real-world “invalid but used” descriptor patterns and compares effective behavior across vendors/backends.

**Important symbols / configuration**
- OOB coverage: `test_buffers_oob_behavior_vectorized_structured_16bit`, `test_buffers_oob_behavior_vectorized_byte_address`, `test_buffers_oob_behavior` (DXBC/DXIL variants).
- Undefined alias/read suites: `test_undefined_structured_raw_alias`, `test_undefined_structured_raw_read_typed`, `test_undefined_typed_read_structured_raw`, `test_undefined_read_typed_buffer_as_untyped_simple`.
- Extreme descriptor misuse case: `test_null_descriptor_mismatch_type`.
- Frequent feature gates: shader model 6.2 and `D3D12_OPTIONS4.Native16BitShaderOpsSupported`.
- Extensive vendor-path branching (`is_amd_windows_device`, `is_nvidia_windows_device`, mesa/nv extension checks) with tailored expectations.

**Dependencies**
- `d3d12_crosstest.h` compute helpers: root signature creation, UAV/SRV heap setup, pipeline creation from embedded DXBC/DXIL shader blobs, UAV barriers, readback helpers.
- Robustness shader headers in `shaders/robustness/headers/*.h`.

**Integration role**
- Protects vkd3d-proton descriptor/buffer robustness implementation from regressions in DXIL->SPIR-V lowering and descriptor translation.
- Provides compatibility targets for vendor-specific native behavior, not just strict D3D12 validity.
- Exercises descriptor heap semantics at scale (`UINT_MAX` ranges, many descriptors, mixed descriptor types).

**Risks**
- Many assertions rely on observed vendor quirks rather than strict spec; behavior may change with driver updates.
- Some tests are acknowledged as flaky/broken on specific stacks and explicitly skipped or marked bug/todo.
- High combinatorial complexity in descriptor layouts and vectorization paths can hide root cause when failures appear.

**Study notes**
- Read by axis: structured-vs-raw-vs-typed reinterpretation, OOB write/read semantics, 16-bit/vectorized behavior.
- Follow descriptor construction carefully (`Format`, `StructureByteStride`, `FirstElement`, `NumElements`, `RAW` flags); most expected outcomes derive directly from these fields.
- Compare DXBC and DXIL paths to isolate translator differences versus runtime behavior.

