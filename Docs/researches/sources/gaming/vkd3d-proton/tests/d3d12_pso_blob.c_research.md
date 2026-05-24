# Research: sources/gaming/vkd3d-proton/tests/d3d12_pso_blob.c

Source group: `group-018349-67540680fceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_pso.c`

**Purpose**
- Large conformance/regression suite for D3D12 pipeline state behavior in vkd3d-proton.
- Validates both API-level creation rules (`CreateGraphicsPipelineState`, `CreateComputePipelineState`, `ID3D12Device2_CreatePipelineState`) and runtime draw/dispatch behavior.

**Important symbols/configuration**
- Core test entrypoints: many `test_*` functions grouped around PSO lifecycle, validation, shader IO, dynamic state, and modern features.
- Heavy use of pipeline stream subobjects (`union d3d12_*_subobject`) to validate stream-based PSO creation semantics.
- Feature gates:
  - `D3D12_FEATURE_D3D12_OPTIONS/3/7/15/16/19`
  - Shader model checks (notably SM 6.1/6.6)
  - Interface checks (`ID3D12Device2`, `ID3D12GraphicsCommandList9`, etc.)
- Dynamic PSO flags tested:
  - `D3D12_PIPELINE_STATE_FLAG_DYNAMIC_DEPTH_BIAS`
  - `D3D12_PIPELINE_STATE_FLAG_DYNAMIC_INDEX_BUFFER_STRIP_CUT`
- Extensive DXBC/DXIL shader fixture includes via `shaders/pso/headers/*.h`.

**Dependencies**
- `d3d12_crosstest.h` helpers: context setup/teardown, root-signature creation, PSO init helpers, readback/compare utilities, vendor detection (`is_amd_windows_device`, `is_nvidia_windows_device`, etc.), validation muting.
- D3D12 COM interfaces and refcount behavior.
- Vulkan-backed capability probes for some behavior (`VK_EXT_line_rasterization`, DGC extension checks) through helper wrappers.

**Integration role**
- Acts as a cross-driver compatibility contract for vkd3d-proton’s PSO translation layer.
- Covers both strict API validation paths and practical rendering correctness under mixed hardware/driver behavior.
- Encodes known driver/runtime divergences via `todo`, `bug_if`, `skip`, and conditional expectations.

**Risks / fragile areas**
- Many tests depend on exact COM refcounts and object identity; easy to regress with lifetime/cache changes.
- Vendor-specific divergence is explicit; behavior may shift with new native drivers, Vulkan drivers, or D3D runtime revisions.
- Some scenarios are intentionally disabled (`#if 0`) due to known translator/driver issues.
- Advanced feature tests (view instancing, mesh shaders, dynamic state) have many prerequisites and can silently skip if capabilities change.

**Study notes**
- Read this file by feature cluster, not linearly:
  1. PSO creation/refcount/interface basics
  2. Blend/format/stage validation rules
  3. Stream-subobject PSO creation
  4. Dynamic state features (depth bias, strip cut)
  5. View instancing and indirect execution
  6. Shader interface mismatch matrix
- For debugging regressions, use `vkd3d_test_set_context()` labels to map failures back to per-case expectations quickly.

---

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_pso_blob.c`

**Purpose**
- Focused tests for PSO caching and library persistence:
  - cached blobs from individual PSOs
  - named pipeline storage/loading via `ID3D12PipelineLibrary`.

**Important symbols/configuration**
- `test_get_cached_blob()`:
  - Creates compute PSO from inline DXBC.
  - Retrieves blob via `ID3D12PipelineState_GetCachedBlob`.
  - Reuses blob in `CachedPSO` and validates compatibility checks.
  - Expects `E_INVALIDARG` for mismatched shader bytecode or root signature.
- `test_pipeline_library()`:
  - Requires `ID3D12Device1`.
  - Uses named entries (`u"GRAPHICS"`, `u"COMPUTE"`), `StorePipeline`, `Load*Pipeline`, `Serialize`, `GetSerializedSize`, deserialization via `CreatePipelineLibrary`.
  - Verifies pointer identity/refcount semantics for repeated loads.
  - Validates type/name mismatch handling and private-data lifetime behavior on cached PSOs.

**Dependencies**
- `d3d12_crosstest.h` for test context and helper utilities.
- `ID3D12Device1`/`ID3D12PipelineLibrary` APIs and COM refcount behavior.
- Inline DXBC test shaders (no external compiler dependency at runtime).

**Integration role**
- Verifies that vkd3d-proton’s PSO cache/library behavior matches D3D12 expectations for:
  - compatibility invalidation
  - serialization/deserialization round-trip
  - object reuse and lifecycle correctness.

**Risks / fragile areas**
- Strong dependence on exact refcount/lifetime semantics (device refs, private-data interface refs, “zombie” PSO behavior in library).
- Cache compatibility expectations are strict; hash/signature logic regressions will surface here early.
- Behavior differences across native/runtime implementations can cause subtle expectation drift.

**Study notes**
- Treat this file as the cache/lifetime companion to `d3d12_pso.c` creation-validation tests.
- If cache-related regressions appear, inspect:
  1. root-signature/shader compatibility keys
  2. library entry uniqueness rules
  3. serialized format versioning/validation paths
  4. object retention and private-data release timing.

