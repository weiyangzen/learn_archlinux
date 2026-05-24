# Research: sources/gaming/wine/dlls/win32u/driver.c

Source group: `group-019632-4a17d23cc7e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/win32u/dib.c`

- **Purpose**
  - Core DIB handling layer for win32u: validates/sanitizes incoming bitmap headers, manages palette/color-table semantics, converts/compresses/decompresses bit data, and bridges high-level `NtGdi*DIB*` APIs to low-level driver `pPutImage` / `pStretchDIBits` paths.
- **Important symbols / configuration**
  - Header normalization and validation: `bitmapinfoheader_from_user_bitmapinfo()`, `bitmapinfo_from_user_bitmapinfo()`, `is_valid_dib_format()`, `bitmap_info_size()`.
  - Palette/color-table helpers: `fill_color_table_from_palette()`, `fill_color_table_from_pal_colors()`, `copy_color_info()`, `get_default_color_table()`, `fill_default_color_table()`.
  - RLE decode path: `build_rle_bitmap()` (RLE4/RLE8 expansion + optional clip-region generation).
  - API entry points: `NtGdiStretchDIBitsInternal()`, `NtGdiSetDIBitsToDeviceInternal()`, `NtGdiGetDIBitsInternal()`, `NtGdiCreateDIBitmapInternal()`, `NtGdiCreateDIBSection()`.
  - DIB object lifetime: `DIB_GetObject()`, `DIB_DeleteObject()`, plus `dib_funcs`/`memory_dib_funcs`.
  - D3DKMT interop: `NtGdiDdDDICreateDCFromMemory()` / `NtGdiDdDDIDestroyDCFromMemory()`.
- **Dependencies**
  - Heavy use of `ntgdi_private.h` helpers (`get_dib_stride`, `get_dib_image_size`, `convert_bits`, `stretch_bits`, `put_image_into_bitmap`, etc.).
  - GDI object/handle APIs (`GDI_GetObjPtr`, `alloc_gdi_handle`, `NtGdiDeleteObjectApp`, `NtGdiGetDCObject`).
  - NT memory/section APIs for DIB sections (`NtMapViewOfSection`, `NtAllocateVirtualMemory`, `NtFreeVirtualMemory`).
- **Integration role**
  - Acts as the compatibility/safety boundary for all DIB-facing public calls, especially mixed header formats (`BITMAPCOREHEADER` vs `BITMAPINFOHEADER+`) and palette modes (`DIB_RGB_COLORS`, `DIB_PAL_COLORS`, `DIB_PAL_INDICES`).
  - Provides fallback conversion when backend driver rejects source format (`ERROR_BAD_FORMAT`) or transform (`ERROR_TRANSFORM_NOT_SUPPORTED`).
- **Risks / gotchas**
  - Variable-size header math is subtle; wrong color-table pointer usage can corrupt parsing.
  - RLE decode logic is complex and intentionally preserves some Windows quirks (notably off-by-one comments), so refactors are high-risk.
  - Multiple coordinate systems (top-down vs bottom-up, RTL mirroring, source/destination clipping) create edge-case-heavy control flow.
  - Fixed local `BITMAPINFO` buffers assume up to 256 palette entries; callers extending expectations need care.
- **Study notes**
  - Best reading order: header sanitization -> RLE decode -> `nulldrv_*DIBits*` data flow -> `NtGdi*` entrypoints -> DIB section creation/deletion.
  - Track when `biSizeImage`, `biClrUsed`, and bitfields are rewritten; many downstream behaviors depend on these normalized values.

---

## `sources/gaming/wine/dlls/win32u/driver.c`

- **Purpose**
  - Central graphics/user-driver dispatch and fallback management for win32u.
  - Provides the null GDI driver (`null_driver`) and lazy-loading user driver bootstrap (`lazy_load_driver`).
- **Important symbols / configuration**
  - `null_driver`: large `gdi_dc_funcs` table of default no-op / minimal implementations.
  - `lazy_load_driver`: user-driver trampoline table; first call loads real display driver then forwards.
  - Global dispatch pointer: `const struct user_driver_funcs *user_driver`.
  - Loader and install logic: `load_desktop_driver()`, `load_display_driver()`, `load_driver()`, `__wine_set_user_driver()`.
  - Failure path for missing display driver: `nodrv_CreateWindow()` emits `winediag` once and blocks normal window creation.
  - Registry lookup uses `HKLM\System\CurrentControlSet\Control\Video\{GUID}\0000` values (`GraphicsDriver`, `DriverError`).
- **Dependencies**
  - `ntgdi_private.h` / `ntuser_private.h` for DC, windowing, messaging, display cache, and capability helpers.
  - Registry and atom/query APIs (`reg_open_key`, `query_reg_ascii_value`, `NtQueryInformationAtom`).
  - User-mode callback handoff to load actual driver (`KeUserModeCallback(NtUserLoadDriver, ...)`).
- **Integration role**
  - Ensures win32u remains callable before a real graphics backend is present.
  - Guarantees every user-driver slot is non-NULL via `__wine_set_user_driver()` fallback fill-in (`SET_USER_FUNC` macro).
  - Supplies baseline capability values and behavior for headless/service/misconfigured environments.
- **Risks / gotchas**
  - Many null implementations return success/neutral values; this can hide backend absence until later functional checks.
  - Driver-load race is handled with interlocked exchange/compare-exchange, but behavior depends on timely first-load calls.
  - Capability defaults (resolution/depth/refresh) are heuristic/fallback driven and may diverge from real hardware.
- **Study notes**
  - For debugging startup/display issues, focus on: `load_desktop_driver()` registry path, `driver_load_error`, and `nodrv_CreateWindow()` diagnostics.
  - For dispatch correctness, audit `__wine_set_user_driver()` whenever user-driver interface grows.

---

## `sources/gaming/wine/dlls/win32u/emfdrv.c`

- **Purpose**
  - EMF metafile DC backend that tracks drawing bounds and exposes device caps for metafile recording contexts.
- **Important symbols / configuration**
  - Device wrapper: `EMFDRV_PDEVICE` with cached `dev_caps`.
  - Bounds tracking core: `emfdrv_update_bounds()` (LP->DP conversion + mirrored-coordinate normalization + union).
  - Implemented geometry updates: `EMFDRV_LineTo`, `EMFDRV_Arc/ArcTo/Pie/Chord` (shared `EMFDRV_ArcChordPie`), `EMFDRV_Rectangle`, `EMFDRV_Ellipse`, `EMFDRV_RoundRect`, `EMFDRV_SetPixel`.
  - Driver table: `emfdrv_driver` (many callbacks intentionally `NULL` or stubbed true).
  - Creation path: `NtGdiCreateMetafileDC()` allocates EMF physdev, pushes driver, snapshots valid device caps from a reference DC.
- **Dependencies**
  - win32u DC stack utilities (`alloc_dc_ptr`, `push_dc_driver`, `GET_NEXT_PHYSDEV`, `NtGdiGetDeviceCaps`, `NtGdiSetVirtualResolution`).
  - Math helpers (`atan2`, `cos`, `sin`, `M_PI`) for arc/chord/pie bound estimation.
- **Integration role**
  - Inserts into DC driver chain for enhanced-metafile DCs; not a rasterizer, but metadata/bounds provider influencing metafile extents and recorded behavior.
- **Risks / gotchas**
  - Many callbacks have `FIXME: update bounding rect` yet return success; bounds can be incomplete for text, poly primitives, regions, path ops, alpha/patblt.
  - `EMFDRV_SelectBitmap()` returns `0` (minimal behavior), so bitmap-selection semantics are limited.
  - Accuracy depends on graphics mode (`GM_COMPATIBLE` right/bottom adjustments) and transform handling.
- **Study notes**
  - If EMF clipping/extents bugs appear, start with missing-bound `FIXME` sites.
  - `devcap_is_valid()` + `NtGdiCreateMetafileDC()` explain which caps are persisted into EMF contexts and why some queries return zero.

