# Research: sources/graphics/mesa/src/gallium/targets/libgl-gdi/tests/wgl_tests.cpp

Source group: `group-021226-af840d02d3e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/targets/libgl-gdi/tests/wgl_tests.cpp`

### Purpose
Validates Windows WGL behavior for Mesa `libgl-gdi`, with extra backend-specific checks when built with `GALLIUM_D3D12`.

### Important symbols and configuration
- `class window`
  - Small RAII test helper for `HWND` + `HDC` + `HGLRC`.
  - Constructor:
    - Creates a Win32 window (`CreateWindowW` with `STATIC` class).
    - Sets `D3D12_DEBUG=singleton,debuglayer` via `os_set_option(...)`.
    - Chooses/sets pixel format (`ChoosePixelFormat` / `SetPixelFormat`).
    - Creates and binds WGL context (`wglCreateContext`, `wglMakeCurrent`).
  - `valid()` checks all three handles are non-null.
  - `recreate_attribs(const int*)` recreates context via `wglCreateContextAttribsARB`.
- `TEST(wgl, basic_create)`
  - Asserts context creation succeeds and `GL_VERSION` contains `"Mesa"`.
- `#ifdef GALLIUM_D3D12` test fixture `d3d12`
  - `SetUp()` skips suite unless active renderer contains `"D3D12"`.
- `info_queue_has_swapchain(...)`
  - Uses `ID3D12DebugDevice::ReportLiveDeviceObjects` + `ID3D12InfoQueue` messages to detect live swapchain objects.
- `TEST_F(d3d12, swapchain_cleanup)`
  - Verifies swapchain appears after rendering/present and disappears after window/context destruction.
- `TEST_F(d3d12, context_reset)`
  - Recreates context with reset strategy attrs:
    - `WGL_CONTEXT_RESET_NOTIFICATION_STRATEGY_ARB`
    - `WGL_LOSE_CONTEXT_ON_RESET_ARB`
  - Calls `ID3D12Device5::RemoveDevice()` and expects `glGetGraphicsResetStatusARB()` to transition from `NO_ERROR` to reset error, then verifies a fresh context starts clean.

### Dependencies
- Test framework: `gtest`.
- Platform/API: Win32 (`windows.h`), WGL/OpenGL (`GL/gl.h`).
- Mesa utility: `util/os_misc.h` for runtime option injection.
- Optional D3D12 path: `directx/d3d12.h`, `dxguids`, WRL `ComPtr`.

### Integration role
Acts as backend-facing regression coverage for the Windows Gallium `libgl-gdi` target, especially lifecycle correctness (context/swapchain cleanup) and robustness/reset semantics on D3D12-backed OpenGL.

### Risks / edge cases
- Tests are environment-sensitive and intentionally skip when D3D12 debug interfaces or renderer conditions are unavailable.
- `recreate_attribs` can leave `_hglrc` null; callers must re-check `valid()` (some paths use `EXPECT_TRUE`, not `ASSERT_TRUE`).
- Swapchain detection relies on debug message text containing `"SwapChain"`; fragile to message format changes.
- Global option set (`D3D12_DEBUG`) may affect behavior/perf of test runs.

### Study notes
- Good reference for minimal WGL context bring-up/teardown on Windows.
- Shows practical use of D3D12 info queue for leak/lifetime assertions.
- Demonstrates OpenGL robustness reset flow bridged through WGL + D3D12 device removal.

