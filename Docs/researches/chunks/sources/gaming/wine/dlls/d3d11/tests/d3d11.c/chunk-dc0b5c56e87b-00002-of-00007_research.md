### `sources/gaming/wine/dlls/d3d11/tests/d3d11.c` (chunk `00002/00007`)

**Purpose**
- This chunk is a large conformance block for Wine’s D3D11 implementation, focused on runtime behavior of:
  - query/predicate APIs,
  - state object lifetime/refcounting,
  - `ID3DDeviceContextState` state swapping semantics,
  - blending correctness,
  - texture sampling/format interpretation (1D/2D/cube/depth-stencil),
  - edge/error return codes and driver-specific quirks.

**Important symbols / configuration**
- Core test functions in this chunk:
  - `test_create_query`, `test_occlusion_query`, `test_pipeline_statistics_query`, `test_timestamp_query`, `test_so_statistics_query`
  - `test_private_data`, `test_state_refcounting`, `test_device_context_state`
  - `test_blend`, `test_texture1d`, `test_texture`, `test_cube_maps`, `test_depth_stencil_sampling`, partial `test_sample_c_lz`
- Helper/macro patterns:
  - `get_query_data_()` polling wrapper over `ID3D11DeviceContext_GetData()`
  - `ok`, `todo_wine`, `todo_wine_if`, `broken`, `win_skip`, `skip` for expected-vs-known-divergent behavior
- Configuration gates repeatedly used:
  - Feature-level checks (`10_0`, `10_1`, `11_0`, `11_1`)
  - Adapter/driver checks (`is_warp_device`, `is_amd_device`, `damavand`)
  - Interface-availability checks (`ID3D11Device1`, older D3D10 interop interfaces)

**Dependencies**
- Heavy COM API usage across `ID3D11*`, `IDXGI*`, and some `ID3D10*` compatibility interfaces.
- Relies on test harness helpers not defined in this chunk (e.g., `init_test_context`, `draw_quad`, `draw_color_quad`, `create_buffer`, `check_texture_*`, `get_refcount`, `check_interface`).
- Uses embedded shader bytecode blobs (VS/PS/GS/HS/DS/CS), avoiding runtime shader compilation.

**Integration role**
- Acts as regression/behavior lock for Wine’s D3D11 + wined3d bridge:
  - Verifies API contracts (HRESULTs, invalid-call paths, data size validation).
  - Verifies object/state ownership semantics (especially refcounts under context binding/swap).
  - Verifies format/view reinterpretation and sampling behavior (typed/typeless, SRGB, BCn, depth/stencil SRVs, cube/cube-array).
  - Captures Windows-vs-Wine and driver-specific deviations with explicit `todo_wine`/`broken` expectations.

**Risks / fragile areas**
- High flakiness potential from GPU/driver timing and async query completion (`Sleep` polling, WARP randomness, race-condition comments).
- Cross-driver behavior differences are explicitly acknowledged (AMD/NVIDIA quirks, WARP anomalies); brittle expectations can regress by vendor/OS.
- Very large `test_device_context_state` surface means small state-management bugs can cascade into many failures.
- Texture format tests depend on format support and exact conversion behavior; platform capability gaps can produce skips/failures.

**Study notes**
- Read this chunk by subsystem, not linearly:
  1. Query lifecycle and `GetData` contract tests.
  2. Refcount/state object ownership tests.
  3. `DeviceContextState` swap/reset semantics (default state reset + retained previous state).
  4. Texture sampling matrix (shader op × format × sampler LOD controls × SRV reinterpretation).
  5. Depth/stencil sampling and comparison samplers.
- Track `todo_wine` blocks as known conformance gaps; they are the likely implementation TODO map.
- This chunk starts mid-function and ends mid-`test_sample_c_lz`, so surrounding setup/teardown context is partially out of view.
