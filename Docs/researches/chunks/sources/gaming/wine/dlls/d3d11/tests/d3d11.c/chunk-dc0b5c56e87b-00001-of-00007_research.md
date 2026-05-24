## `sources/gaming/wine/dlls/d3d11/tests/d3d11.c` (chunk `00001/00007`)

- **Purpose**
  - Core conformance/regression test body for Wine’s D3D11 implementation, focused on object creation semantics, interface exposure, descriptor normalization, shader creation, and resource readback validation.
  - Establishes expected HRESULTs/refcounts/descriptor outputs across feature levels and runtime variants (native Windows behavior vs Wine gaps via `todo_wine` / `broken` paths).

- **Important symbols / configuration**
  - Global runtime knobs: `damavand`, `use_adapter_idx`, `enable_debug_layer`, `use_warp_adapter`, `use_mt`.
  - Multithread test queue: `struct test_entry`, `queue_test*()`, `run_queued_tests()`, `thread_func()`.
  - Device/swapchain/resource abstractions: `device_desc`, `resource_desc`, `swapchain_desc`.
  - Descriptor helper/validator pairs:
    - `get_srv_desc()` / `check_srv_desc_()`
    - `get_rtv_desc()` / `check_rtv_desc_()`
    - `get_dsv_desc()` / `check_dsv_desc_()`
    - `get_uav_desc()` / `check_uav_desc_()`
  - Readback framework:
    - `resource_readback` struct
    - `get_*_readback()`, `get_readback_*()`, `check_readback_data_*()`
  - Test context harness: `d3d11_test_context`, `init_test_context_()`, `release_test_context_()`, `draw_quad_*()`, `draw_color_quad_()`.
  - Environment/feature probes: `is_warp_device()`, vendor checks, `is_d3d11_2_runtime()`, `check_*FeatureSupport()` helpers.

- **Dependencies**
  - D3D11/DXGI/Win32 COM stack: `d3d11_4.h`, `d3dcompiler.h`, `dxva.h`, `CreateWindow*`, `CreateThread`, `CreateProcessA`, etc.
  - Wine test infrastructure: `wine/test.h` (`ok`, `skip`, `todo_wine`, `winetest_push_context`).
  - Wine graphics internals include: `wine/wined3d.h`.
  - Uses precompiled shader bytecode blobs heavily (VS/PS/GS permutations, level_9 variants).

- **Integration role**
  - Acts as a high-volume behavioral spec for `dlls/d3d11` and DXGI interop in Wine.
  - Verifies D3D10 compatibility interfaces on D3D11 objects, descriptor conversions, and defaulting rules.
  - Supports cross-driver/runtime portability checks via explicit adapter selection and feature-level gated expectations.

- **Risks / fragility points**
  - Strong platform-version sensitivity (`ID3D11Device2+`, D3D10 interfaces, `ID3D11InfoQueue`) causes conditional/broken expectations.
  - Driver variability can affect format support and edge-case HRESULTs (`damavand` exceptions, `E_OUTOFMEMORY` on shared resources with WARP/REF).
  - Multi-thread test scheduler uses lock-free index increment; functionally simple but ordering is nondeterministic and can hide ordering-dependent failures.
  - `compare_float()` uses integer reinterpretation via pointer cast, which is common in test code but brittle under strict aliasing assumptions.

- **Study notes**
  - This chunk is mostly test infrastructure + broad object creation/interface tests (`device/context`, textures/buffers, SRV/RTV/DSV, shaders, states).
  - Many helper macros (`check_*`, `create_*`) encode expected canonicalization rules; these are key for understanding later chunks.
  - Chunk ends mid-`test_create_rasterizer_state()` (`ConservativeRaster` path), so remaining state-object and pipeline tests continue in next chunk.
