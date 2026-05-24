# Research: sources/gaming/wine/dlls/wing32/wing32.spec

Source group: `group-019771-0fce52aed989`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wing32/Makefile.in`
- **Purpose:** Declares the Wine `wing32.dll` build unit and its source list.
- **Important symbols/configuration:**
  - `MODULE = wing32.dll`
  - `IMPORTLIB = wing32`
  - `IMPORTS = user32 gdi32`
  - `SOURCES = wing32.c`
- **Dependencies:** Links against Wine’s `user32` and `gdi32` import libs; function implementations are in `wing32.c`.
- **Integration role:** Build-system glue that ensures this DLL is produced and wired to the expected Win32 graphics/user APIs.
- **Risks:** If import list diverges from real API usage, link/runtime resolution issues can appear.
- **Study notes:** Minimal Makefile; behavior is almost entirely determined by `wing32.c` + `wing32.spec`.

### `sources/gaming/wine/dlls/wing32/wing32.c`
- **Purpose:** Implements legacy WinG API entry points as thin wrappers over standard GDI/User32 calls.
- **Important symbols/configuration:**
  - `WinGCreateDC` → `CreateCompatibleDC(0)`.
  - `WinGRecommendDIBFormat` fills `BITMAPINFOHEADER` with fixed defaults (`320x1`, `8bpp`, `BI_RGB`).
  - `WinGCreateBitmap` → `CreateDIBSection`.
  - `WinGGetDIBPointer` extracts `DIBSECTION` via `GetObjectW`, optionally copies header.
  - `WinGSetDIBColorTable`/`WinGGetDIBColorTable` pass through to DIB palette APIs.
  - `WinGCreateHalftonePalette` acquires screen DC, creates halftone palette, releases DC.
  - `WinGCreateHalftoneBrush` currently returns `CreateSolidBrush(color)`; ignores `hdc` and `type`.
  - `WinGStretchBlt` enforces `COLORONCOLOR` mode temporarily and uses `SRCCOPY`.
  - `WinGBitBlt` uses `BitBlt(..., SRCCOPY)`.
- **Dependencies:** `windef.h`, `winbase.h`, `wingdi.h`, `winuser.h`; runtime reliance on GDI/User32 object and blit APIs.
- **Integration role:** Compatibility layer for apps expecting WinG semantics, mapped onto more common Win32 graphics primitives.
- **Risks:**
  - Semantics are simplified vs original WinG (notably halftone brush behavior and hardcoded recommended DIB format).
  - Limited parameter validation (mostly delegated to underlying APIs).
  - Temporary stretch mode switching assumes destination DC state can be safely modified/restored.
- **Study notes:** This is intentionally lightweight compatibility code, not a full WinG reimplementation.

### `sources/gaming/wine/dlls/wing32/wing32.spec`
- **Purpose:** Declares exported `WING32` stdcall API surface and signatures for Wine’s loader/ABI layer.
- **Important symbols/configuration:**
  - Exports: `WinGBitBlt`, `WinGCreateBitmap`, `WinGCreateDC`, `WinGCreateHalftoneBrush`, `WinGCreateHalftonePalette`, `WinGGetDIBColorTable`, `WinGGetDIBPointer`, `WinGRecommendDIBFormat`, `WinGSetDIBColorTable`, `WinGStretchBlt`.
  - Uses `@ stdcall ...` with `long`/`ptr` argument descriptors.
- **Dependencies:** Must stay aligned with C implementations in `wing32.c` and expected Windows WinG ABI.
- **Integration role:** Defines the DLL’s callable contract for external consumers and Wine’s export generation.
- **Risks:** Signature drift between `.spec` and C prototypes can cause stack/ABI issues on 32-bit calling conventions.
- **Study notes:** Export list matches the implemented wrapper set, indicating a deliberately narrow WinG surface.

