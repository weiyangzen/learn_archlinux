## `sources/gaming/wine/dlls/d3d9/tests/device.c` (chunk `00002-of-00003`)

**Purpose**
- This chunk is a large conformance block for D3D9 device/resource behavior: viewport/scissor resets, volume/surface container semantics, lock/unlock rules, query behavior, shader creation/constant limits, mipmap/autogen behavior, texture/surface format handling, and stateblock capture/apply semantics.
- It encodes Windows behavior (including version/driver quirks) as executable expectations for Wine’s D3D9 implementation.

**Important symbols / configuration**
- Core test entry points here include: `test_volume_get_container`, `test_volume_resource`, `test_vb_lock_flags`, `test_vertex_buffer_alignment`, `test_query_support`, `test_occlusion_query`, `test_timestamp_query`, `test_unsupported_shaders`, `test_mipmap_gen`, `test_filter`, `test_lockrect_invalid`, `test_surface_blocks`, `test_volume_blocks`, `test_lockbox_invalid`, `test_shared_handle`, `test_begin_end_state_block`, `test_shader_constant_apply`, `test_vdecl_apply`, `test_resource_type`, etc.
- Common harness/macros: `ok`, `skip`, `broken`, `todo_wine`, `win_skip`, `trace`, `winetest_push_context/pop_context`.
- Capability gating is pervasive via `IDirect3DDevice9_GetDeviceCaps()` and flags like `D3DPTEXTURECAPS_*`, shader version fields, and format checks via `IDirect3D9_CheckDeviceFormat()`.
- Device creation modes are explicitly varied (`CREATE_DEVICE_SWVP_ONLY`, `CREATE_DEVICE_MIXED_ONLY`, fullscreen flags, unknown backbuffer format, lockable backbuffer) to test HWVP/SWVP differences.
- Many assertions validate strict HRESULT contracts and pointer side effects (e.g., output pointer must remain unchanged on failure, expected NULLing, refcount deltas).

**Dependencies**
- Direct3D9 COM interfaces and resource families: textures (2D/cube/volume), surfaces, buffers, queries, shaders, stateblocks, declarations.
- Win32/windowing and GDI paths (`HWND`, `HDC`, `GetDC`, pixel format APIs, `DIBSECTION`) for `GetDC` and pixel format behavior.
- Timing/perf APIs (`QueryPerformanceCounter/Frequency`) for query throughput and timeout-avoidance checks.
- Local helpers not shown in this chunk but required: `create_window`, `create_device`, `wait_query`, `get_refcount`, `adapter_is_warp`, globals like `registry_mode`.

**Integration role**
- This is compatibility-spec coverage: it documents and enforces edge-case D3D9 behavior that real games/drivers depend on, including odd legacy behaviors (XP vs Win7 divergences, undocumented query enum `0x16`, WARP differences, driver-specific high-byte outputs).
- It protects Wine from regressions in state management, resource lifetime/refcounting, memory layout, and API validation logic.

**Risks / fragility**
- Several tests are intentionally driver/OS-sensitive and use `broken()`/`todo_wine`; behavior may differ across GPUs/runtime versions.
- Timing-dependent logic (occlusion query loops, skip thresholds) can be flaky under load.
- Some noted Windows crash paths are guarded with `if (0)`; accidental enablement would destabilize runs.
- This chunk is partial (starts/ends mid-function), so exact call ordering and surrounding fixtures are incomplete in this view.

**Study notes**
- Useful mental grouping:
  - Query semantics: support probing, data-size/partial-buffer writes, begin/end ordering, overflow behavior.
  - Lock semantics: valid/invalid rect/box geometry, double-lock/unlock behavior, block-compressed alignment/offset math.
  - Shader limits: supported model validation, constant register boundaries, SWVP vs HWVP differences.
  - State capture semantics: `BeginStateBlock/EndStateBlock`, shader constants/declarations capture vs apply behavior.
- This chunk is a good reference for “what D3D9 actually does” rather than what headers/spec text alone imply.
