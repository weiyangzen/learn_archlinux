# Research: sources/gaming/wine/dlls/d2d1/hwnd_render_target.c

Source group: `group-018599-0bfad659c5a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d2d1/hwnd_render_target.c`
- **Purpose:** Implements `ID2D1HwndRenderTarget` as a thin COM wrapper over an internal DXGI-backed `ID2D1RenderTarget` plus an `IDXGISwapChain`.
- **Key symbols/config:**
  - `d2d_hwnd_render_target_vtbl`: full hwnd render-target vtable; most methods forward directly to `render_target->dxgi_target`.
  - `d2d_hwnd_render_target_present()`: calls `IDXGISwapChain_Present(sync_interval, 0)`.
  - `d2d_hwnd_render_target_ops`: hooks present callback into device-context layer.
  - `d2d_hwnd_render_target_init()`: validates HWND, builds swapchain, creates D2D device/render target, acquires `dxgi_inner` and `dxgi_target`.
  - Present config: `sync_interval = 0` for `D2D1_PRESENT_OPTIONS_IMMEDIATELY`, else `1`.
  - Defaults: desktop DPI if both 0; `DXGI_FORMAT_B8G8R8A8_UNORM` and `D2D1_ALPHA_MODE_IGNORE` when unknown; rejects `ALPHA_MODE_STRAIGHT`.
  - Swapchain choices: `SEQUENTIAL` for `RETAIN_CONTENTS`, else `DISCARD`; optional `DXGI_SWAP_CHAIN_FLAG_GDI_COMPATIBLE`.
- **Dependencies:** D2D1, DXGI, D3D10.1, COM helpers from `d2d1_private.h`, Wine debug/log macros.
- **Integration role:** Window-presenting render target bridge; exposes public D2D hwnd API while delegating rendering behavior to the DXGI/D2D core target.
- **Risks/quirks:**
  - `d2d_hwnd_render_target_present()` logs failure but returns `S_OK` unconditionally (error masking).
  - `Resize()` assumes device-context QI path succeeds; limited defensive checks.
  - Hardcoded refresh rate `60/1` at swapchain creation may diverge from real mode.
- **Study notes:** Best read as adapter glue: only `IsSupported`, `CheckWindowState`, `Resize`, and `init` contain substantive logic; rest are pass-throughs.

### `sources/gaming/wine/dlls/d2d1/layer.c`
- **Purpose:** Implements minimal `ID2D1Layer` object with factory ownership and optional size metadata.
- **Key symbols/config:**
  - `d2d_layer_vtbl`: `QueryInterface`, refcounting, `GetFactory`, `GetSize`.
  - `d2d_layer_create()`: allocates layer, sets vtbl/refcount, stores factory (AddRef), copies size if provided.
- **Dependencies:** D2D1 factory interface, COM lifetime primitives, libc allocation.
- **Integration role:** Resource object used by render targets for `PushLayer`/`PopLayer`; this file only models identity + size.
- **Risks/quirks:** No backend allocation tied to size; behavior depends on consuming render-target implementation.
- **Study notes:** Straightforward resource holder; useful baseline for Wine’s lightweight COM resource patterns.

### `sources/gaming/wine/dlls/d2d1/mesh.c`
- **Purpose:** Implements `ID2D1Mesh` plus `ID2D1TessellationSink` to collect tessellated triangles.
- **Key symbols/config:**
  - Dual-interface object (`ID2D1Mesh_iface`, `ID2D1TessellationSink_iface`).
  - Mesh state machine: `INITIAL -> OPEN -> CLOSED` enforced in `Open()` and `Close()`.
  - `d2d_mesh_sink_AddTriangles()`: grows dynamic triangle buffer via `d2d_array_reserve`, appends with `memcpy`.
  - `d2d_mesh_create()`: alloc/init and factory AddRef.
- **Dependencies:** D2D1 mesh/sink interfaces, helper allocator `d2d_array_reserve`, libc memory routines.
- **Integration role:** Geometry container used by render targets (`FillMesh`) after tessellation phase.
- **Risks/quirks:**
  - `AddTriangles()` does not check sink state; can append regardless of OPEN/CLOSED if caller violates protocol.
  - Allocation growth failure only logs warning; API cannot report failure (void method), so data loss is silent to caller.
- **Study notes:** Good example of COM interface multiplexing and protocol state handling constraints from D2D API shape.

### `sources/gaming/wine/dlls/d2d1/state_block.c`
- **Purpose:** Implements `ID2D1DrawingStateBlock1` storage for drawing-state snapshot + optional `IDWriteRenderingParams`.
- **Key symbols/config:**
  - `d2d_state_block_vtbl`: D2D1 v1 and v1.1 description getters/setters + text rendering params.
  - `d2d_state_block_init()`: sets vtbl/refcount/factory; copies provided description or sets identity transform fallback.
  - `unsafe_impl_from_ID2D1DrawingStateBlock()`: vtbl-checked downcast helper.
- **Dependencies:** D2D1 drawing-state structs, DWrite rendering params, COM lifetime.
- **Integration role:** Shared state capsule for render-target `SaveDrawingState`/`RestoreDrawingState`.
- **Risks/quirks:**
  - If `desc == NULL`, only `transform` is explicitly set; other fields rely on caller-zeroed storage.
  - `unsafe_impl_*` rejects unexpected vtbls, limiting interop with foreign implementations (intentional but strict).
- **Study notes:** Emphasizes reference discipline around replaceable `text_rendering_params` and ABI-safe downcasting by vtbl identity.

### `sources/gaming/wine/dlls/d2d1/stroke.c`
- **Purpose:** Implements `ID2D1StrokeStyle1` object and initialization/validation of stroke and dash settings.
- **Key symbols/config:**
  - `d2d_stroke_style_vtbl`: getters for caps, join, miter, dash metadata, transform type.
  - `d2d_stroke_style_init()`:
    - Validates `dashStyle` range.
    - Custom dash style requires non-null `dashes` and nonzero `dash_count` (heap copy).
    - Builtin dash styles map to static patterns (`SOLID`, `DASH`, `DOT`, etc.).
    - Logs FIXME for non-`NORMAL` `transformType` but still stores value.
  - `unsafe_impl_from_ID2D1StrokeStyle()`: asserts expected vtbl.
- **Dependencies:** D2D1 stroke-style types, factory ownership, libc memory.
- **Integration role:** Immutable style resource consumed by draw calls requiring stroke semantics.
- **Risks/quirks:**
  - Non-normal transform types are accepted with FIXME (possible behavioral mismatch).
  - `GetDashes()` zero-fills requested tail beyond stored dash count; callers depending on exact count should use `GetDashesCount()`.
- **Study notes:** Separation between builtin static dash storage and heap-backed custom dashes is central to lifetime/free logic.

### `sources/gaming/wine/dlls/d2d1/wic_render_target.c`
- **Purpose:** Implements WIC-backed render target adapter: render via DXGI surface, then copy GPU output into an `IWICBitmap`.
- **Key symbols/config:**
  - `d2d_wic_render_target_present()`: copy render surface -> staging texture -> lock WIC bitmap -> row-by-row memcpy.
  - `d2d_wic_render_target_vtbl` (`IUnknown` only): forwards QI to `dxgi_inner`.
  - `d2d_wic_render_target_ops`: present callback for device-context integration.
  - `d2d_wic_resolve_pixel_format()`: maps selected WIC formats to D2D pixel format defaults.
  - `d2d_wic_render_target_init()`: validates bitmap size/format, creates render + staging textures, creates D2D device/target, stores WIC bitmap ref.
- **Dependencies:** WIC (`IWICBitmap`, locks, pixel GUIDs), D3D10.1 textures/map, DXGI surface/device, D2D device/render-target creation helpers.
- **Integration role:** Offscreen/image-render path for D2D operations targeting bitmaps instead of HWND swapchains.
- **Risks/quirks:**
  - Present path returns `S_OK` even after internal failures (logs `ERR` only).
  - Pixel format support is narrow (four 32bpp formats); others reject with `D2DERR_UNSUPPORTED_PIXEL_FORMAT`.
  - Readback copy is CPU-side and per-row, likely expensive for frequent presents.
- **Study notes:** Core distinction vs HWND target: explicit readback/bitmap writeback in present callback; otherwise uses same shared DXGI/D2D render-target core.

