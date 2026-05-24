### CHUNK: `sources/gaming/wine/dlls/d3d11/tests/d3d11.c` (chunk-dc0b5c56e87b-00007-of-00007)

**Purpose**
- Tail section of Wine’s D3D11 conformance suite: validates advanced/edge D3D11 + DXGI + D3D11 video behaviors against native expectations.
- Emphasis is on feature-gated behavior, invalid-argument handling, cross-driver quirks, and regression-sensitive synchronization/state semantics.

**Important symbols / configuration**
- Global/runtime toggles:
- `damavand`: detects Vulkan-backed wined3d renderer; used with `todo_wine_if(!damavand)` to relax known backend gaps.
- `use_mt`, `WINETEST_NO_MT_D3D`, `--single`: control parallel test execution.
- `--validate`, `--warp`, `--adapter`: debug layer / adapter selection.
- Feature checks used to gate tests:
- `D3D11_FEATURE_D3D11_OPTIONS` (`ConstantBufferOffsetting`, `OutputMergerLogicOp`)
- `D3D11_FEATURE_D3D11_OPTIONS1` (`MinMaxFiltering`)
- format support checks for `DXGI_FORMAT_NV12`.
- Key test functions in this chunk:
- `test_constant_buffer_offset()`: `ID3D11DeviceContext1_PSSet/GetConstantBuffers1` offsets/counts validity, default semantics, and rendering correctness.
- `test_dynamic_map_synchronization()`: stress of `MAP_WRITE_DISCARD` + `MAP_WRITE_NO_OVERWRITE`.
- `test_user_defined_annotation()`: annotation COM behavior on immediate/deferred contexts.
- `test_logic_op()`: logic-op blend state behavior and invalid independent-blend combos.
- `test_rtv_depth_slice()`: render-to-3D-texture slice targeting and sampled readback.
- `test_vertex_formats()`: IA vertex format decode coverage across many DXGI formats.
- `test_shared_resource()` / `test_keyed_mutex()`: shared handle modes (KMT vs NT), keyed mutex lifecycle/state transitions.
- `test_clear_during_render()`: clear-vs-draw interactions for color/depth.
- `test_stencil_export()`: `SV_StencilRef` export and sampling stencil via typed SRV.
- `test_high_resource_count()`: large SRV arrays + sampler usage + dynamic buffer updates.
- `test_nv12()`: NV12 SRV/RTV/UAV interactions, copy/update rules, pitch behavior, staging upload/download.
- `test_h264_decoder()`: D3D11 video decoder pipeline (DXVA H.264), buffer submission, status query, output validation.
- `test_filter_minmax()`: MIN/MAX reduction filtering semantics vs average filtering.
- `START_TEST(d3d11)`: master queue registration for all tests, then `run_queued_tests()`, then two serial-only tests.

**Dependencies**
- Heavy dependency on test harness helpers (`init_test_context`, `draw_quad*`, `get_texture_readback`, `compare_*`, `queue_test`, etc.).
- COM interfaces: `ID3D11*`, `ID3D11Device1`, `IDXGIResource(1)`, `IDXGIKeyedMutex`, `ID3D11VideoDevice`, `ID3D11VideoContext`, shader compilation helpers.
- Windows APIs and DXVA structures for video decode (`FindResourceW`, `LoadResource`, `DXVA_*` structs).

**Integration role**
- Acts as backend/driver-compatibility contract for Wine D3D11 translation layers.
- Encodes expected native behavior (including documented invalid-call behavior), with selective `todo_wine` for known deltas.
- Final `START_TEST` scheduling integrates these cases into the broader regression matrix and multi-feature-level coverage.

**Risks / fragility**
- Highly driver-sensitive: explicit AMD/NVIDIA/WARP/native divergence handling; some behaviors marked broken/todo.
- Synchronization and mapping tests are timing/implementation sensitive; potential nondeterminism under MT.
- NV12 and video decode paths are especially brittle due to plane alignment, pitch conventions, and vendor decode quirks.
- Large inlined shader bytecode reduces readability and increases maintenance burden.

**Study notes**
- Read this chunk as behavior specs, not just tests: many assertions document de facto native semantics.
- Track `todo_wine` and vendor-specific comments; they map directly to known conformance gaps.
- For debugging regressions, prioritize: constant buffer offseting, shared handle mode correctness, NV12 copy/update alignment, and decoder buffer lifecycle/state transitions.
