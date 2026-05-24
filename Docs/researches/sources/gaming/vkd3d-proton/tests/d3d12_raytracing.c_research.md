# Research: sources/gaming/vkd3d-proton/tests/d3d12_raytracing.c

Source group: `group-018351-9fe4df4b791b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_raytracing.c`

**Purpose**
- End-to-end conformance and regression tests for D3D12 raytracing features in vkd3d-proton.
- Validates RTAS build/update/copy/postbuild info, RTPSO construction/linking rules, SBT behavior, root-signature association semantics, ray flags, ray query path, and newer OMM (opacity micromap) behavior.
- Also checks API validation/error paths (`E_INVALIDARG`, missing required subobjects, duplicate/conflicting subobjects).

**Important symbols / configuration**
- Core context/fixtures: `raytracing_test_context`, `test_geometry`, `test_rt_geometry`, `test_rt_omm_geometry`, `rt_acceleration_structure`.
- Setup/teardown and capability gates: `init_raytracing_test_context()`, `destroy_raytracing_test_context()`, tier checks via `D3D12_FEATURE_D3D12_OPTIONS5`.
- RTAS utilities: `create_acceleration_structure()`, `update_acceleration_structure()`, `duplicate_acceleration_structure()`.
- PSO builder abstraction: `rt_pso_factory_*` helpers + `rt_pso_factory_compile()` centralize subobject graph creation and association wiring.
- Major test entrypoints:
  - `test_raytracing()` / `test_raytracing_pipeline()`
  - `test_rayquery_root_desc()`, `test_rayquery_root_table()`
  - `test_raytracing_local_rs_static_sampler*()`
  - validation/linking semantics tests (`*_missing_required_objects`, `*_reject_duplicate_objects`, `*_embedded_subobjects`, `*_deferred_compilation`, etc.)
  - `test_raytracing_opacity_micro_map()` (Tier 1.2 features)
  - `test_raytracing_huge_dispatch()`, `test_raytracing_null_rtas()`, `test_raytracing_acceleration_structure_validation()`
- OMM logic includes CPU-side expected-value model and helper `BarycentricsToSpaceFillingCurveIndex()` to verify per-ray expected opacity outcome.

**Dependencies**
- Heavy reliance on `d3d12_crosstest.h` test infrastructure and helpers (`create_root_signature`, `create_upload_buffer`, `get_buffer_readback_with_command_list`, `ok`, `skip`, `todo`, `bug_if`).
- Uses DXIL blobs embedded via generated headers under `shaders/rt/headers/*.h` (`default`, `rayquery`, `misfire`, `omm`, etc.).
- Depends on D3D12 interfaces up to newer versions (`ID3D12Device5/7/10`, `ID3D12GraphicsCommandList4`) and feature tiers/options 5/12.

**Integration role**
- Acts as a broad RT compatibility matrix in the vkd3d-proton test suite, covering both normative API behavior and observed vendor/runtime differences.
- Encodes expected semantics for translation layer correctness (D3D12 behavior mapped to Vulkan backend), including edge cases likely to regress during driver/runtime changes.

**Risks / fragile areas**
- Vendor/runtime divergence is explicit (AMD/NV behavior branches, `todo`, `bug_if`), so strict expectations can be unstable across platforms.
- Very large monolithic test file increases maintenance cost and cognitive load.
- Some tests intentionally rely on undocumented/ambiguous behavior (refcounts, identifier invariance, AddToStateObject details), which may change.
- OMM and advanced RT features require higher tiers/extensions; skipped coverage can hide regressions on lower-capability CI nodes.

**Study notes**
- Start with `test_raytracing_pipeline()` + `rt_pso_factory_*` to understand the canonical PSO/SBT flow.
- Then read `init_rt_geometry()` and RTAS helpers for BLAS/TLAS lifecycle.
- Treat OMM section separately; it has its own geometry setup and expected-result model.
- Pay attention to comments marked as driver quirks; they explain why assertions are permissive in some paths.

