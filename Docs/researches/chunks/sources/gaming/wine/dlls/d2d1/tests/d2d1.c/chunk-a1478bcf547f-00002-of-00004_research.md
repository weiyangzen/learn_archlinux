## `sources/gaming/wine/dlls/d2d1/tests/d2d1.c` (chunk `a1478bcf547f-00002-of-00004`)

### Purpose
This chunk is a dense conformance/regression test block for Wine’s `d2d1` implementation, focused on bitmap semantics, render target variants, GDI interop, geometry rasterization, and device-context behavior. It checks both API return codes and rendered output fidelity.

### Important symbols / configuration under test
- `test_bitmap_updates()`, `test_bitmap_copy_from_render_target()`: bitmap mutation/copy paths (`CopyFromMemory`, `CopyFromBitmap`, `CopyFromRenderTarget`).
- `test_opacity_brush()`: opacity-mask brush behavior and incompatible brush-type failure (`D2DERR_INCOMPATIBLE_BRUSH_TYPES`).
- `test_create_target()`: DPI validation for `CreateDxgiSurfaceRenderTarget`.
- `test_draw_text_layout()`: D2D text AA mode × DirectWrite rendering mode compatibility matrix; wrong-factory effect-brush checks.
- `test_dc_target()`, `test_dc_target_gdi_interop()`, `test_hwnd_target*_gdi_interop()`, `test_dxgi_surface_target_gdi_interop()`, `test_wic_gdi_interop()`: GDI interop contract (GetDC/ReleaseDC state rules, usage flags, BindDC semantics, DC type acceptance).
- `test_bitmap_target()`, `test_bitmap_surface()`, `test_device_context()`: target bitmap options/surface availability, `SetTarget` behavior, per-target differences (DXGI/WIC/HWND/DC).
- `test_draw_geometry()`, `test_fill_geometry()`, `test_bezier_intersect()`: exhaustive rasterization checks using encoded expected figure signatures.
- `test_command_list()`: command list recording semantics, resource lifetime/reference behavior, close-state rules.
- `test_dpi()`, `test_unit_mode()`, `test_desktop_dpi()`: DPI inheritance/validation and unit mode behavior.
- `test_wic_bitmap_format()`: WIC pixel format → D2D pixel format/alpha mode mapping.
- `test_max_bitmap_size()`: max bitmap size across D3D10 driver types (`HW`, `WARP`, `REF`) and target types.

### Dependencies
- Direct2D COM interfaces: `ID2D1*` (factory/device/context/render targets/bitmaps/brushes/geometries/layers/command list).
- DXGI / D3D10(/11) interop: `IDXGISurface`, `IDXGIDevice`, `ID3D10Device1`, swapchains/textures.
- DirectWrite: `IDWriteFactory`, `IDWriteTextLayout`, rendering params.
- WIC: `IWICImagingFactory`, `IWICBitmap`, `IWICBitmapLock`.
- Win32 GDI/windowing: `HDC`, `CreateDIBSection`, metafile DCs, `CreateWindow`, `GetPixel`, `FillRect`.
- Test harness helpers/macros: `ok`, `todo_wine`, `broken`, `compare_surface`, `compare_figure`, `check_bitmap_surface`, `init_test_context`, `release_test_context`.

### Integration role
This is a core behavioral oracle for Wine’s D2D1 backend. It captures Windows-compatible edge behavior (errors, defaults, format coercion, DPI inheritance, interop state machines) and image-level raster correctness, helping prevent regressions across renderer backends and OS-specific code paths.

### Risks / fragile areas
- Heavy pixel-signature assertions are sensitive to rasterization differences and backend drift.
- Many `todo_wine`/`broken(...)` branches document known divergence; changing implementation may flip expected outcomes.
- COM refcount assertions are strict and can fail with subtle ownership changes.
- Platform variance is explicitly acknowledged (Vista/Win7 paths); tests are brittle if run outside expected graphics stack assumptions.

### Study notes
- Read these alongside helper implementations (`compare_figure`, `check_bitmap_surface_`, context setup) to understand expected rendering tolerances.
- `todo_wine` marks are effectively a roadmap of parity gaps.
- The chunk includes repeated geometry cases (open/closed figures, extreme radii, transforms) designed to probe fill/stroke edge conditions, not just happy paths.

