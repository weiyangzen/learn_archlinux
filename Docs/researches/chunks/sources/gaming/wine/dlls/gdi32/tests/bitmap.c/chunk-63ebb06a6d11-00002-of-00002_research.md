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
