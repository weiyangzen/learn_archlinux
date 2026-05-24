## `sources/gaming/wine/dlls/d3d9/tests/device.c` (Chunk `00001/00003`, bytes `0-262144`)

### Purpose
This chunk defines the core harness and a large first set of conformance tests for `IDirect3DDevice9` behavior in Wine’s D3D9 test suite.  
It validates API semantics against Windows behavior, especially around:
- vertex declaration/FVF mapping,
- resource/refcount lifetime,
- reset/lost-device behavior,
- swapchains/backbuffers,
- cursor and window/focus handling,
- display mode transitions,
- message ordering (`WM_*`),
- edge-case draw and state behavior.

### Important symbols / configuration
- Global dynamic-entry handles/function pointers:
  - `d3d9_handle`, `d3d12_handle`, `dxgi_handle`
  - `pDirect3DCreate9On12`, `pCreateDXGIFactory2`, `pD3D12CreateDevice`
- Device creation flags / config:
  - `CREATE_DEVICE_FULLSCREEN`, `CREATE_DEVICE_NOWINDOWCHANGES`, `CREATE_DEVICE_FPU_PRESERVE`, etc.
  - `struct device_desc` (adapter/window/size/flags)
- Test utility helpers:
  - `create_window()`, `flush_events()`, `create_device()`, `reset_device()`
  - `save_display_modes()` / `restore_display_modes()`
  - `compare_elements()` (vertex declaration comparison)
- Refcount/assertion macros:
  - `CHECK_CALL`, `CHECK_RELEASE`, `CHECK_REFCOUNT`, `CHECK_SURFACE_CONTAINER`, etc.
- Message-testing infrastructure:
  - `test_proc`, `wndproc_thread`, `expect_messages`, `filter_messages`, `DEVICE_WINDOW/FOCUS_WINDOW`
- FPU control-word test support (x86/x64 non-arm64ec):
  - `set_fpu_cw()`, `get_fpu_cw()`, dummy `IUnknown` callbacks.

### Dependencies
- DirectX/Windows headers: `d3d9.h`, `d3d9on12.h`, `dxgi1_4.h`, `psapi.h`, Win32 window/display APIs.
- Wine test framework via `utils.h` (`ok`, `skip`, `todo_wine`, `flaky`, `trace`, `broken`).
- Heavy reliance on real OS/window-manager/display-driver behavior.

### Integration role in repository
- Acts as high-signal regression coverage for Wine D3D9 device correctness.
- Encodes observed native Windows quirks as expected behavior (including unstable or driver/WM-specific paths).
- Protects wined3d/d3d9 changes from silently breaking compatibility-critical app/game behavior.

### Risks / fragility
- Highly environment-sensitive:
  - multi-monitor, fullscreen mode changes, focus rules, WM policy (KDE/fvwm), DPI scaling.
- Contains many known unstable allowances (`todo_wine`, `flaky`, `broken`), so signal can be noisy.
- Some tests intentionally avoid known crash paths on old hardware/Windows.
- Global mutable test state (`expect_messages`, window globals, registry/display mode interactions) increases coupling and ordering sensitivity.
- Display mode mutation tests can interfere with subsequent tests if cleanup fails.

### Study notes
- `test_refcount()`, `test_reset()`, `test_wndproc()`, and `test_mode_change()` are the most behavior-dense sections for understanding Wine/Windows parity expectations.
- The file distinguishes “implicit” objects (swapchain/backbuffer/depth-stencil) from explicit resources with nuanced lifetime/refcount semantics.
- FVF/declaration conversion tests document compatibility assumptions that are easy to regress in vertex pipeline code.
- This chunk ends at the start of `test_set_rt_vp_scissor()`; additional behavior is likely in later chunks.
