# Research: sources/gaming/wine/dlls/d2d1/device.c

Source group: `group-018596-6d45e9490e2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d2d1/device.c`

### Purpose
Implements most of Wine’s Direct2D device/device-context core for `ID2D1Device(1..6)` and `ID2D1DeviceContext(1..6)`, including drawing, text rendering, target management, shader setup, and COM lifetime plumbing on top of D3D11/DXGI/DirectWrite.

### Important Symbols and Configuration
- `d2d_device_context_vtbl`, `d2d_device_vtbl`: full COM vtables for context/device interface generations.
- `d2d_device_context_init()`: central initialization of D3D11 state, shaders, constant buffers, rasterizer state, text rendering params, clip stack, DPI defaults.
- `d2d_d3d_create_render_target()`: creates a render target context optionally bound to a DXGI surface-backed bitmap target.
- `d2d_device_init()`: compiles embedded HLSL (`vs_4_0`/`ps_4_0`) and stores precompiled blobs on the device.
- `shape_info[]`: binds shape type -> input layout + vertex shader code metadata.
- Embedded shader sources:
  - `shape_vs_code_*` for outline/bezier/arc/triangle/curve pipelines.
  - `shape_ps_code` for brush sampling (solid/linear/radial/bitmap), opacity brush support, implicit curve/arc clipping.
- State/config constants:
  - `INITIAL_CLIP_STACK_SIZE = 4`
  - `identity` transform matrix
  - default DPI behavior (`96` when 0/0)
- Error propagation:
  - `d2d_device_context_set_error()` stores HRESULT plus draw tags for `EndDraw`.

### Dependencies
- Internal: `d2d1_private.h` and many internal helpers (`d2d_bitmap_create*`, `d2d_brush_*`, `d2d_geometry_realization_init`, `d2d_command_list_*`, `d2d_array_reserve`, etc.).
- External APIs:
  - D3D11 (`ID3D11Device1`, buffers, shaders, rasterizer/blend/sampler/resource binding).
  - DXGI (`IDXGISurface`, `IDXGISurface1`, GDI interop via `GetDC/ReleaseDC`).
  - DirectWrite (`IDWriteFactory`, glyph analysis/outlines, color glyph runs, rendering params).
  - WIC references for bitmap/color-context paths.

### Integration Role
- This file is the execution hub between higher-level D2D API calls and low-level GPU draw calls.
- Supports two target modes:
  - bitmap render target (`D2D_TARGET_BITMAP`) with immediate drawing.
  - command list target (`D2D_TARGET_COMMAND_LIST`) that records operations.
- Handles text in both outline and bitmap alpha-texture modes, including optional color font layering.
- Manages resource lifetime and interface aggregation (`outer_unknown`) for COM-compatible embedding.

### Risks and Gaps
- Many APIs are `FIXME`/`E_NOTIMPL` or partial: color contexts, gradient mesh, ink, sprite batch, SVG, several effect invalidation APIs, `IsDxgiFormatSupported`, world bounds for generic images, etc.
- Some behavior is explicitly simplified:
  - stroke style mostly ignored except one transform-type adjustment.
  - perspective transform in bitmap draw ignored.
  - composite modes beyond `SOURCE_OVER` not handled.
- Potential performance concerns:
  - geometry draw/fill paths create transient D3D buffers per draw call.
  - frequent constant-buffer maps on immediate context.
- State correctness hazards:
  - many paths rely on target being correctly set; wrong-state errors are deferred via context error field.
  - clip conversion depends on current transform and DPI scaling.
- Compatibility nuance:
  - text antialias/rendering mode validation may reject combinations some apps probe.
  - command-list vs immediate-target parity is incomplete in some methods.

### Study Notes
- Follow call chain: public `Draw*/Fill*` -> command-list branch or `d2d_device_context_draw*` -> `d2d_device_context_draw()`.
- Read shader code together with `d2d_ps_cb`/`d2d_vs_cb` structs in headers for data packing assumptions.
- For text behavior, focus on:
  - `d2d_device_context_get_text_rendering_mode()`
  - `d2d_device_context_draw_glyph_run_outline()`
  - `d2d_device_context_draw_glyph_run_bitmap()`
- For target/interop semantics, inspect:
  - `SetTarget()/GetTarget()`
  - `d2d_gdi_interop_get_surface()`, `GetDC()/ReleaseDC()`
- For extension work, `FIXME` markers provide a clear backlog of missing D2D feature coverage.

