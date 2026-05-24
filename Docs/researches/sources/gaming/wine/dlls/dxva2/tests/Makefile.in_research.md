# Research: sources/gaming/wine/dlls/dxva2/tests/Makefile.in

Source group: `group-018820-a08962c45320`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dxva2/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `dxva2` and its build inputs.

**Important symbols/configuration**
- `TESTDLL = dxva2.dll`: ties this test to the `dxva2` test DLL target.
- `IMPORTS = dxva2 user32 d3d9 ole32`: explicit runtime link dependencies for test execution.
- `SOURCES = dxva2.c`: single compilation unit for this test set.

**Dependencies**
- `dxva2`: API under test (`IDirect3DDeviceManager9`, video services/processors).
- `d3d9`: device creation/surface operations.
- `user32`: window creation (`CreateWindowA`, geometry helpers).
- `ole32`: COM allocation/free patterns (`CoTaskMemFree`) and COM runtime conventions.

**Integration role**
- Hooks this test source into Wine’s conformance test harness for DXVA2 behavior validation.

**Risks**
- Minimal build-file risk; primary failure mode is missing/disabled D3D9/DXVA2 dependencies in environment.

**Study notes**
- This file is the dependency contract; behavior details are entirely in `dxva2.c`.

---

## FILE: `sources/gaming/wine/dlls/dxva2/tests/dxva2.c`

**Purpose**
- Conformance tests for Wine’s DXVA2-on-D3D9 implementation:
  - Device manager lifecycle/locking semantics.
  - Video acceleration service surface creation behavior.
  - Video processor creation/caps/query behavior.
  - Progressive device GUID/RT-format support checks.

**Important symbols/configuration**
- Helpers:
  - `get_refcount()` probes COM refcounts via `AddRef/Release`.
  - `create_window()` + `create_device()` build D3D9 test context (`640x480`, windowed HAL, depth stencil).
  - `init_video_desc()` standardizes `DXVA2_VideoDesc` setup.
  - `test_surface_desc()` asserts expected `D3DSURFACE_DESC` fields for created RT surfaces.
  - `check_format_list()` membership helper for RT format validation.
- Main test blocks:
  - `test_device_manager()`
  - `test_video_processor()`
  - `test_progressive_device()`
  - `START_TEST(dxva2)` pre-checks `Direct3DCreate9()` then runs all blocks.
- Key expected HRESULT contracts:
  - Init/state errors: `DXVA2_E_NOT_INITIALIZED`, `E_HANDLE`, `E_INVALIDARG`.
  - Device reset change signaling: `DXVA2_E_NEW_VIDEO_DEVICE`.
  - Locking conflict: `DXVA2_E_VIDEO_DEVICE_LOCKED`.
  - Unsupported render-target formats: `E_FAIL`.
- Format/GUID coverage:
  - Tests both RGB and YUV FOURCC paths (`YUY2`, `NV12`, `AYUV`, etc.).
  - Uses `DXVA2_VideoProcSoftwareDevice` and optional `DXVA2_VideoProcProgressiveDevice`.

**Dependencies**
- Headers/APIs: `wine/test.h`, `d3d9.h`, `dxva2api.h`, COM patterns.
- Runtime requires functional D3D9 device creation; progressive-device path may be absent and is explicitly skippable.

**Integration role**
- Acts as regression/spec test for Wine DXVA2 COM object behavior and API compatibility with Windows-like semantics.
- Validates not just success paths but edge/error behavior and object identity/reuse across handles/services.

**Risks**
- Environment sensitivity:
  - GPU/driver/backend differences can alter progressive device support and format availability.
  - Some expectations are marked `todo_wine_if` (notably `AYUV`), signaling known divergence.
- Refcount assertions can be brittle if implementation ownership changes.
- Window/device creation failures skip major coverage, potentially hiding regressions in CI without proper graphics setup.

**Study notes**
- Most valuable behavior contracts are around handle lifecycle + lock/unlock semantics and “new video device” invalidation after `ResetDevice`.
- Progressive-device tests are capability-discovery driven; they intentionally degrade to `win_skip` instead of hard-failing unsupported platforms.
- Memory ownership pattern is explicit: arrays/GUID lists from service queries are released with `CoTaskMemFree`.

