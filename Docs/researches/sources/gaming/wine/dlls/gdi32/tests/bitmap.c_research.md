# Research: sources/gaming/wine/dlls/gdi32/tests/bitmap.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/gdi32/tests/bitmap.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/gdi32/tests/bitmap.c/chunk-63ebb06a6d11-00001-of-00002_research.md` |
| 2 | 262144-286379 | `Docs/researches/chunks/sources/gaming/wine/dlls/gdi32/tests/bitmap.c/chunk-63ebb06a6d11-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-63ebb06a6d11-00001-of-00002`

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

### Chunk 2: `chunk-63ebb06a6d11-00002-of-00002`

## `sources/gaming/wine/dlls/gdi32/tests/bitmap.c` (chunk `chunk-63ebb06a6d11-00002-of-00002`)

- **Purpose:** This chunk covers late-stage validation for GDI bitmap behavior, especially `D3DKMTCreateDCFromMemory`/`D3DKMTDestroyDCFromMemory`, geometric drawing (`Arc`, `RoundRect`), and `GdiTransparentBlt` alpha/colorkey semantics on DIB sections. It ends with `START_TEST(bitmap)`, showing this file is a broad regression suite for `gdi32` bitmap and blit paths.

- **Important symbols/configuration:**  
  - `test_D3DKMTCreateDCFromMemory()` (tail): checks object types (`OBJ_MEMDC`, `OBJ_BITMAP`), `GetObjectA(DIBSECTION)` fields, bitmasks, blit results, selection constraints (cannot swap bitmap on D3DKMT DC), destroy idempotency/parameter validation, and backing-memory lifetime via `VirtualQuery`.  
  - `test_arcs()`: pixel-boundary assertions for `Arc`/`RoundRect` across normal mode, `AD_CLOCKWISE`, flipped rect coords, `GM_ADVANCED`, and world transform (`SetWorldTransform`).  
  - `test_GdiTransparentBlt()`: verifies transparent-color compare ignores source alpha for DIB pixels (`0xffffffff` treated as `0x00ffffff` for colorkey).  
  - `todo_wine` / `todo_wine_if`: known Wine/native divergences are explicitly documented in assertions.

- **Dependencies:** Heavy Win32 GDI surface area: `CreateCompatibleDC`, `CreateDIBSection`, `CreateCompatibleBitmap`, `SelectObject`, `BitBlt`, `GetPixel`, `Arc`, `RoundRect`, `SetArcDirection`, `SetGraphicsMode`, `SetWorldTransform`, `GdiTransparentBlt`; memory APIs `VirtualAlloc/VirtualFree/VirtualQuery`; dynamic binding via `GetProcAddress` for `D3DKMT*`, `GdiAlphaBlend`, `GdiGradientFill`.

- **Integration role:** `START_TEST(bitmap)` registers this with Wine’s test harness and runs many bitmap/blit scenarios in sequence. This chunk provides coverage for edge-case rendering geometry and D3DKMT-backed memory DC interoperability, complementing the earlier bitmap format/transfer tests in the same file.

- **Risks and brittle points:**  
  - Pixel-exact checks are intentionally limited, but boundary checks can still be sensitive to rasterization differences across drivers/backends.  
  - `GM_ADVANCED` + transformed coordinates expose implementation differences (already marked with `todo_wine`).  
  - D3DKMT tests depend on runtime export presence and behavior parity with Windows kernel-mode graphics interfaces; failures may vary by platform support.  
  - The “cannot select a different bitmap on D3DKMT DCs” rule is a strict behavioral contract likely to regress if DC ownership semantics change.

- **Study notes:**  
  - This file encodes expected Windows behavior as executable spec; `todo_wine` lines are the fastest map of known incompatibilities.  
  - The `Arc`/`RoundRect` sections are useful references for coordinate inclusivity/exclusivity (`<` vs `<=`) under different graphics modes.  
  - `GdiTransparentBlt` test clarifies an easy-to-miss rule: colorkey comparison for DIB source should ignore alpha channel bits.
