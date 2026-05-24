# Research: sources/gaming/wine/dlls/d2d1/bitmap_render_target.c

Source group: `group-018595-c00940c38bcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d2d1/Makefile.in`
- **Purpose**: Build recipe for Wine’s `d2d1.dll` (Direct2D implementation).
- **Important config**:  
  - `MODULE = d2d1.dll`, `IMPORTLIB = d2d1`.  
  - Static imports: `d3d10_1`, `dxguid`, `uuid`, `gdi32`, `user32`, `advapi32`, `d3dcompiler`.  
  - Delay-load imports: `dwrite`, `xmllite`, `ole32`.
- **Source composition**: Core rendering pieces are split across bitmap, brushes, geometries, targets (`dc/hwnd/wic/bitmap`), effects, command list, state/stroke/layer/mesh.
- **Integration role**: Central link point declaring all translation units that form the Direct2D runtime surface inside Wine.
- **Risks**: Delay imports can shift failures to runtime; missing implementations in any listed unit still build but fail behaviorally.
- **Study notes**: Good entrypoint to map module scope before drilling into object types in `d2d1_private.h`.

## `sources/gaming/wine/dlls/d2d1/bitmap.c`
- **Purpose**: Implements `ID2D1Bitmap1` plus bitmap creation paths from raw memory, shared resources, and WIC bitmaps.
- **Important symbols**: `d2d_bitmap_vtbl`, `d2d_bitmap_create()`, `d2d_bitmap_create_shared()`, `d2d_bitmap_create_from_wic_bitmap()`, `d2d_bitmap_Map/Unmap()`, `format_supported()`, `check_bitmap_options()`.
- **Dependencies**: D3D11 resources (`ID3D11Resource`, SRV/RTV, mapping APIs), DXGI surface interop, WIC (`IWICBitmapSource`), D2D factory/context internals.
- **Integration role**: Bridges D2D bitmap semantics to D3D11 texture objects; also supplies resources consumed by brushes and render targets.
- **Risks**:  
  - `GetColorContext()` is stubbed.  
  - `Map()` allows only CPU-read option gate and normalizes map failures to `E_INVALIDARG` (can hide underlying HRESULT).  
  - Limited WIC format table; unsupported formats hard-fail.  
  - Shared bitmap path is strict on factory/device identity.
- **Study notes**: Follow `bitmapOptions` to texture `Usage/BindFlags/CPUAccessFlags` mapping; this explains many runtime capability constraints.

## `sources/gaming/wine/dlls/d2d1/bitmap_render_target.c`
- **Purpose**: Implements `ID2D1BitmapRenderTarget` as a wrapper/aggregator around an inner DXGI-based `ID2D1RenderTarget`.
- **Important symbols**: `d2d_bitmap_render_target_vtbl`, `d2d_bitmap_render_target_init()`, `d2d_bitmap_render_target_ops` (currently mostly null).
- **Dependencies**: `d2d_d3d_create_render_target()`, `ID2D1DeviceContext` target bitmap creation, parent context DPI/pixel format propagation.
- **Integration role**: Provides “compatible render target” semantics by creating an offscreen bitmap target and forwarding nearly all draw/state APIs to inner target.
- **Risks**:  
  - `D2D1_COMPATIBLE_RENDER_TARGET_OPTIONS` currently ignored (`FIXME`).  
  - Aggregation ownership is delicate; comments note release hazards in error paths.  
  - Error cleanup depends on correct `dxgi_inner` lifetime handling.
- **Study notes**: This file is mostly delegation glue; behavior differences are concentrated in `init()` sizing/DPI/pixel format logic.

## `sources/gaming/wine/dlls/d2d1/brush.c`
- **Purpose**: Implements gradient-stop collection and brush types (`solid`, `linear`, `radial`, `bitmap`, `image`) plus GPU binding/cbuffer fill helpers.
- **Important symbols**:  
  - Gradient: `d2d_gradient_create()`, `d2d_gradient_bind()`.  
  - Brush creation: `d2d_*_brush_create()` family.  
  - Render prep: `d2d_brush_fill_cb()`, `d2d_brush_bind_resources()`.
- **Dependencies**: D3D11 shader resource views and sampler states, D2D brush/gradient COM interfaces, bitmap internals.
- **Integration role**: Converts high-level brush state into shader-consumable data and bound resources per draw call.
- **Risks**:  
  - Gradient gamma/extend mode largely ignored (`FIXME`).  
  - Image brush path supports only images QI-able to `ID2D1Bitmap`.  
  - Advanced interpolation modes accepted but not fully handled (logged `FIXME`).  
  - Sampler cache indexing depends on modulo against fixed enum counts.
- **Study notes**: `d2d_brush_fill_cb()` is key for understanding coordinate transforms, premultiplication, and radial brush ellipse math.

## `sources/gaming/wine/dlls/d2d1/command_list.c`
- **Purpose**: Records D2D draw/state commands into a serialized buffer and replays them through `ID2D1CommandSink`.
- **Important symbols**:  
  - Core types: `enum d2d_command_type`, `struct d2d_command_list`, per-command structs.  
  - API: `d2d_command_list_begin_draw()`, `..._draw_*`, `..._push/pop_*`, `Stream()`, `Close()`.  
  - Helpers: `d2d_command_list_require_space()`, `d2d_command_list_reference_object()`, `d2d_command_list_create_brush()`.
- **Dependencies**: D2D command sink versions (`ID2D1CommandSink/1/4`), brush cloning via device context, heap-managed variable-sized payloads.
- **Integration role**: Enables deferred/replayable rendering and target type `D2D_TARGET_COMMAND_LIST` in device context architecture.
- **Risks**:  
  - `Close()` is marked stub and notes missing “reset as target” behavior.  
  - `require_space()` return value is not null-checked by callers (possible crash on OOM).  
  - Command compatibility fallback for primitive blend silently downgrades on older sink interfaces.
- **Study notes**: In this provided chunk, serialization of variable data (`glyph runs`, optional rects/transforms) and object ref-retention model are the most critical mechanisms.

## `sources/gaming/wine/dlls/d2d1/d2d1.spec`
- **Purpose**: Wine spec exports for `d2d1.dll` entry points.
- **Important symbols**: Factory/device creation (`D2D1CreateFactory`, `D2D1CreateDevice`, `D2D1CreateDeviceContext`), matrix/math helpers (`D2D1MakeRotateMatrix`, `D2D1InvertMatrix`, etc.), color space conversion.
- **Dependencies**: Export ABI surface used by Windows apps loading `d2d1`.
- **Integration role**: Defines callable API boundary between app code and this module implementation.
- **Risks**: Export presence does not imply full feature parity internally; behavioral gaps are possible behind stable ABI.
- **Study notes**: Cross-check with implementation files to spot unimplemented exports early.

## `sources/gaming/wine/dlls/d2d1/d2d1_private.h`
- **Purpose**: Internal backbone header defining all private structs, enums, helpers, and cross-file function contracts for Wine D2D1.
- **Important symbols/config**:  
  - Core runtime objects: `d2d_device_context`, `d2d_device`, `d2d_factory`, `d2d_bitmap`, `d2d_brush`, `d2d_geometry`, `d2d_command_list`.  
  - Target typing (`D2D_TARGET_*`), command list states, brush/shape enums.  
  - Utility helpers: `d2d_array_reserve()`, matrix/point helpers, debug formatters.
- **Dependencies**: D2D1/DWrite/D3D11/DXGI COM headers; Wine debug/list utilities.
- **Integration role**: Shared contract layer coordinating compilation units; encodes ownership/lifetime and render pipeline state layout.
- **Risks**:  
  - Many `unsafe_impl_from_*` helpers rely on strict vtable assertions; ABI drift or misuse can hard-fail.  
  - `d2d_array_reserve()` is central allocator primitive; unchecked callers can propagate OOM bugs.  
  - Large struct coupling increases regression surface when extending interfaces.
- **Study notes**: Start here to understand object graphs and per-file responsibilities before tracing call paths.

## `sources/gaming/wine/dlls/d2d1/dc_render_target.c`
- **Purpose**: Implements `ID2D1DCRenderTarget` with GDI/DC binding and presentation via DXGI surface + BitBlt.
- **Important symbols**: `d2d_dc_render_target_vtbl`, `d2d_dc_render_target_present()`, `BindDC()`, `d2d_dc_render_target_init()`.
- **Dependencies**: GDI APIs (`BitBlt`, `GetObjectType`), `IDXGISurface1::GetDC/ReleaseDC`, inner DXGI render target aggregation.
- **Integration role**: Provides Direct2D drawing to legacy HDC-backed destinations, including readback/copy flow between bound DC and GPU surface.
- **Risks**:  
  - Format support is narrow (primarily `B8G8R8A8_UNORM` with limited alpha modes).  
  - `BeginDraw()`/present paths rely on DC acquisition success; failures degrade silently in places.  
  - Correct `BindDC()` sequence is mandatory; otherwise size/pixel APIs return zeroed values and present may fail state checks.
- **Study notes**: Lifecycle is “BindDC -> BeginDraw (copy-in) -> draw -> EndDraw -> present callback (copy-out)”; that flow explains most behavior.

