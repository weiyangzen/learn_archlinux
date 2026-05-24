# Research: sources/graphics/mesa/src/gallium/winsys/d3d12/wgl/d3d12_wgl_framebuffer_xbox.cpp

Source group: `group-021353-d55a219a1a72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/winsys/d3d12/wgl/d3d12_wgl_framebuffer.cpp`

**Purpose**  
Windows (non-Xbox) WGL framebuffer backend for Gallium D3D12: creates/resizes DXGI swapchains, exposes back/front buffers as `pipe_resource`, presents frames, and handles single-buffer fallback.

**Important symbols / configuration**  
- `struct d3d12_wgl_framebuffer`: owns `IDXGISwapChain3`, optional DirectComposition objects, waitable latency handle, `buffers[2]`, optional `offscreen_buffer`.
- `num_buffers = 2`: fixed double-buffer model for swapchain resources.
- `d3d12_wgl_framebuffer_resize`: central lifecycle path; creates swapchain (`CreateSwapChainForHwnd` or `...ForComposition`), wraps swapchain buffers via `resource_from_handle`.
- `need_fillrect`: one-time black fill for alpha/composition path before first visible present.
- `single_buffered`: if no `PFD_DOUBLEBUFFER`, rendering goes to `offscreen_buffer` and copied on flush.
- `set_latency`: uses `GetFrameLatencyWaitableObject` + `SetMaximumFrameLatency`.

**Dependencies**  
- Win32/DXGI/D3D12/WRL + DirectComposition (`DComp.DLL` loaded dynamically).
- Mesa Gallium/stw: `stw_winsys_framebuffer` vtable callbacks, `pipe_context` flush/fence APIs, D3D12 resource wrapping (`resource_from_handle`).

**Integration role**  
Implements the platform-specific framebuffer object returned by `d3d12_wgl_create_framebuffer`; wired into stw/WGL swap/present flow through function pointers (`destroy/resize/present/get_resource/flush_frontbuffer/set_latency`).

**Risks / edge cases**  
- `assert(SUCCEEDED(hr))` in present can hard-fail debug builds on transient present errors.
- DirectComposition load/create failures only log and return; caller behavior must tolerate partially initialized framebuffer.
- Latency waits (`INFINITE` in some paths) can stall if synchronization breaks.
- Resource release correctness depends on flush/fence ordering; regressions here can cause resize/present use-after-free.
- Front/back mapping uses `GetCurrentBackBufferIndex` inversion logic; subtle if swapchain semantics change.

**Study notes**  
- Track alpha-format path: `util_format_has_alpha` selects composition alpha mode and initial black clear behavior.
- Understand single-buffer path (`flush_frontbuffer`) separately from normal swapchain present.
- Good file for learning Mesa’s handle-import pattern from native D3D12 resources to Gallium `pipe_resource`.

---

## `sources/graphics/mesa/src/gallium/winsys/d3d12/wgl/d3d12_wgl_framebuffer_xbox.cpp`

**Purpose**  
Xbox-specific framebuffer backend replacing DXGI swapchain usage with explicit D3D12XBOX present pipeline and frame event scheduling.

**Important symbols / configuration**  
- File-level globals: `current_backbuffer_index`, `cached_interval` (shared state across instances).
- `struct d3d12_wgl_framebuffer`: owns two committed display resources (`images`), RTV heap/handles, lazily-created wrapped `pipe_resource`s.
- `resize`: creates display-capable resources (`D3D12_HEAP_FLAG_ALLOW_DISPLAY`) and RTVs.
- `present`: uses `PresentX`, `SetFrameIntervalX`, `ScheduleFrameEventX`, `WaitFrameEventX`; interval clamped to `[1,4]` except immediate flag for `interval==0`.
- `create_framebuffer`: only allows double-buffered non-GDI pixel formats; stores command queue pointer in window user data for app suspend/resume handling.

**Dependencies**  
- Xbox D3D12 extensions (`D3D12XBOX_*` APIs) plus core D3D12.
- Gallium/stw resource wrapping and fence flush.

**Integration role**  
Platform variant selected at build time for Xbox targets; exports same winsys framebuffer interface so upper WGL/stw code can remain mostly unchanged.

**Risks / edge cases**  
- Global backbuffer/interval state is not per-framebuffer; multi-window/multi-context behavior may conflict.
- `rtvHeap->Release()` assumes heap exists during destroy.
- No explicit release for `images[i]` COM pointers outside wrapper release path; relies on wrapper/resource ownership behavior.
- `has_signaled_first_time` is unused (dead state suggests drift).
- Interval 0 still computes/clamps interval for frame scheduling cache logic; behavior coupling should be validated.

**Study notes**  
- Compare with non-Xbox file to understand abstraction boundary: same Gallium interface, very different present/sync primitives.
- Inspect ownership semantics of wrapped `ID3D12Resource*` in D3D12 Gallium resource code to verify COM lifetime assumptions.

---

## `sources/graphics/mesa/src/gallium/winsys/d3d12/wgl/d3d12_wgl_public.h`

**Purpose**  
Public C interface for the D3D12 WGL winsys bridge.

**Important symbols / configuration**  
- `d3d12_wgl_create_screen(struct sw_winsys*, HDC)`: create D3D12 Gallium screen.
- `d3d12_wgl_present(...)`: helper to present a `pipe_resource` via frontbuffer flush.
- `d3d12_wgl_create_framebuffer(...)`: instantiate platform framebuffer object.
- `extern "C"` guards for C++ compilation units.

**Dependencies**  
- Win32 handles (`HDC`, `HWND`) and Gallium forward declarations.

**Integration role**  
Shared contract consumed by both C and C++ implementation files and likely by stw/WGL integration code.

**Risks / edge cases**  
- Minimal API surface; correctness risk is mostly ABI/signature drift between declaration and platform implementations.

**Study notes**  
- This header defines the primary seam between WGL frontend and D3D12 winsys internals.

---

## `sources/graphics/mesa/src/gallium/winsys/d3d12/wgl/d3d12_wgl_winsys.c`

**Purpose**  
Thin glue for screen creation and present dispatch in WGL+D3D12 winsys.

**Important symbols / configuration**  
- `d3d12_wgl_create_screen`: optionally queries adapter LUID from `stw_dev->callbacks.pfnGetAdapterLuid(hDC, ...)` and passes it to `d3d12_create_dxgi_screen`.
- `d3d12_wgl_present`: calls `screen->flush_frontbuffer(...)` with `hDC`.

**Dependencies**  
- `d3d12_create_dxgi_screen` (D3D12 winsys factory), `stw_dev` callback plumbing, Gallium `pipe_screen` frontbuffer API.

**Integration role**  
Connects WGL device selection context (HDC) to D3D12 adapter selection and presentation pathway.

**Risks / edge cases**  
- If callback is absent or returns unexpected LUID, adapter selection falls back to default; could mismatch display GPU in multi-adapter systems.
- Present path assumes `flush_frontbuffer` implementation handles synchronization/ownership.

**Study notes**  
- Key place to trace adapter selection policy for WGL-on-D3D12.

---

## `sources/graphics/mesa/src/gallium/winsys/d3d12/wgl/meson.build`

**Purpose**  
Build wiring for `libd3d12winsys` static library and platform file selection.

**Important symbols / configuration**  
- Source switch:
  - Xbox target (`target_machine.system().startswith('Gaming.Xbox')`) -> `d3d12_wgl_framebuffer_xbox.cpp`
  - else -> `d3d12_wgl_framebuffer.cpp`
- Optional flag: `-DHAVE_GALLIUM_D3D12_GRAPHICS` when `gallium-d3d12-graphics` option enabled.
- Declares `winsys_d3d12_wgl` dependency from `libd3d12winsys`.

**Dependencies**  
- Includes and deps: DX headers, NIR headers, DXIL compiler, Mesa util libs.

**Integration role**  
Controls which framebuffer backend is compiled and exposes the resulting winsys library to the rest of Mesa build graph.

**Risks / edge cases**  
- Platform detection via `target_machine.system()` string prefix is brittle if toolchain naming changes.
- Macro-gated behavior can diverge across configurations; test matrix needs both graphics-enabled and disabled option states.

**Study notes**  
- This file is the compile-time fork point for Windows vs Xbox framebuffer implementations.

