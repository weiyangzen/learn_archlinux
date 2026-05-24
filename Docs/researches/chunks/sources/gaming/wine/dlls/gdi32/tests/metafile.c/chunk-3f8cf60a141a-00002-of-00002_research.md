## CHUNK Notes: `sources/gaming/wine/dlls/gdi32/tests/metafile.c` (bytes 262144–504859)

- **Purpose**
  - This chunk is a large regression suite for Wine’s metafile backends (`enhmfdrv` for EMF, `mfdrv` for WMF), centered on **exact record serialization** and **playback behavior**.
  - It defines many golden byte blobs (`EMF_*`, `MF_*`) and compares generated metafiles against them with helpers like `compare_emf_bits()` / `compare_mf_bits()`.

- **Important symbols / configuration**
  - High-volume expected blobs for:
    - `StretchDIBits` / `SetDIBitsToDevice` across `bpp={1,4,8,16,24,32}`, `compression={BI_RGB, BI_BITFIELDS}`, and “sized vs no-size-image” header variants.
    - Path, clipping, world-transform, polybezier/polyline, gradient fill, alphablend, layout, and MF↔EMF conversion cases.
  - Core test drivers:
    - `test_emf_StretchDIBits()`, `test_emf_SetDIBitsToDevice()`
    - `test_emf_ExtTextOut_on_path()`, `test_mf_ExtTextOut_on_path()`
    - `test_emf_clipping()`, `test_mf_clipping()`
    - `test_mf_conversions()`, `test_SetWinMetaFileBits()`, `test_GetWinMetaFileBits()`
    - `test_emf_WorldTransform()`, `test_emf_AlphaBlend()`, `test_emf_paths()`, etc.
  - Notable knobs:
    - `infomode` controls `BITMAPINFOHEADER`/`BITMAPCOREHEADER` and whether `biSizeImage` is set.
    - Many tests explicitly validate `biClrUsed=0` behavior and bitfield masks.
    - Mapping/world-transform behavior validated via enumeration callbacks (`EnumEnhMetaFile`, `PlayEnhMetaFileRecord`).

- **Dependencies**
  - Win32 GDI APIs (`CreateEnhMetaFile*`, `CloseEnhMetaFile`, `StretchDIBits`, `SetDIBitsToDevice`, `SetWinMetaFileBits`, `GetWinMetaFileBits`, `Enum*MetaFile`, clipping/path APIs, font/text APIs).
  - Wine test framework (`ok`, `winetest_push_context`, `broken`, `todo_wine`, tracing/dump helpers).
  - Device-dependent values (`GetDeviceCaps`, screen metrics) and font availability (`Tahoma`) are used in assertions.

- **Integration role**
  - This is effectively the **backend conformance matrix** for metafile record writing and replay semantics.
  - `START_TEST(metafile)` wires these tests into the full `gdi32` test run, covering both EMF and WMF plus conversion paths.

- **Risks / fragility**
  - Golden-byte tests are very strict; small serialization/order/padding differences cause failures.
  - Platform variance is acknowledged (`broken(...)`, `todo_wine`, Win9x notes), especially around clipping region types, visibility requirements, and record content.
  - Large static blobs are hard to maintain/review; accidental edits are easy to miss.
  - Some tests depend on runtime environment (device caps, fonts), so non-determinism risk is non-zero.

- **Study notes**
  - Best entry points: `test_emf_StretchDIBits()` and `test_emf_SetDIBitsToDevice()` for DIB record layout rules.
  - For playback semantics and transform state: read `enum_emf_WorldTransform()` and `clip_emf_enum_proc()`.
  - For MF/EMF conversion logic and header/frame expectations: `create_converted_emf()`, `test_SetWinMetaFileBits()`, `test_GetWinMetaFileBits()`.
