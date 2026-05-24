## `sources/gaming/wine/dlls/gdi32/tests/bitmap.c` (chunk `00001/00002`)

**Purpose**
- Large Wine conformance test suite for GDI bitmap/DIB behavior, validating Windows-compatible semantics for creation, metadata, pixel transfer, color mapping, ROPs, scanline direction, and edge/error handling.

**Important symbols / configuration**
- Function pointers loaded at runtime for optional APIs: `pD3DKMTCreateDCFromMemory`, `pD3DKMTDestroyDCFromMemory`, `pGdiAlphaBlend`, `pGdiGradientFill`.
- Core stride helpers: `get_bitmap_stride()`, `get_dib_stride()`, `get_dib_image_size()`.
- Reusable validators: `test_bitmap_info()`, `test_dib_info()`, `test_color()` family.
- Major test groups in this chunk:
- `test_createdibitmap`, `test_dibsections`, `test_dib_formats`, `test_mono_dibsection`, `test_bitmap`, `test_mono_bitmap`, `test_bmBits`
- `test_GetDIBits*`, `test_SetDIBits*`, `test_SetDIBitsToDevice*` (including RLE4/RLE8 and top-down/bottom-up variants)
- `test_BitBlt`, `test_StretchBlt`, `test_StretchDIBits`
- `test_GdiAlphaBlend`, `test_GdiGradientFill`, `test_clipping`, `test_32bit_ddb`
- Begins `test_D3DKMTCreateDCFromMemory` matrix (chunk ends mid-function).

**Dependencies**
- Win32 GDI/User headers (`wingdi.h`, `winuser.h`, `winbase.h`, etc.).
- NT/driver interfaces (`ntstatus.h`, `winternl.h`, `ddk/d3dkmthk.h`).
- Wine test framework macros (`ok`, `broken`, `todo_wine`, `win_skip`, `winetest_push_context`).

**Integration role**
- Acts as a regression/conformance contract for Wine’s `gdi32` implementation.
- Encodes many Windows-version quirks explicitly (`broken(...)`, special-case expectations), guiding compatibility decisions and preventing behavioral drift.

**Risks / fragility**
- Highly platform/device dependent (screen depth, palette behavior, driver paths, mapping modes).
- Some checks are intentionally version-specific and may mask real regressions if overused (`broken`, `todo_wine`).
- Large exhaustive loops (`bpp/planes/compression/format` combinations) can be expensive and hard to debug.
- Uses legacy APIs (`GetBitmapBits`, `SetBitmapBits`-style flows) with nuanced, non-intuitive behavior.
- Chunk is partial; `test_D3DKMTCreateDCFromMemory` logic and final test registration are incomplete here.

**Study notes**
- Key recurring theme: distinguish DDB vs DIB semantics (alignment, color table ownership, `bmBits` visibility, conversion rules).
- Orientation handling is central: many tests verify top-down (`biHeight < 0`) vs bottom-up transformations in both get/set paths.
- ROP validation is explicit and pixel-level for `BitBlt`/`StretchBlt`/`StretchDIBits`, useful as a behavioral oracle.
- Palette-indexed paths (`DIB_PAL_COLORS`, `DIBINDEX`, `PALETTEINDEX`, `PALETTERGB`) are heavily exercised and easy to regress.
- Good entry points for focused reading: `test_dib_info`, `test_dib_formats`, `test_GetDIBits_scanlines`, `test_SetDIBitsToDevice`.
