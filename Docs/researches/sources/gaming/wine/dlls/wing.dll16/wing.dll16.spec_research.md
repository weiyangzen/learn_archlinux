# Research: sources/gaming/wine/dlls/wing.dll16/wing.dll16.spec

Source group: `group-019770-0b061d8769ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wing.dll16/Makefile.in`

- **Purpose**: Build definition for Wine’s 16-bit WinG compatibility DLL (`wing.dll16`).
- **Important symbols/configuration**:
  - `MODULE = wing.dll16`
  - `IMPORTS = gdi32` (relies on GDI APIs)
  - `EXTRADLLFLAGS = -m16` (forces 16-bit build mode)
  - `SOURCES = wing.c`
- **Dependencies**: Wine build system + `gdi32` import library.
- **Integration role**: Minimal glue that compiles and links the single implementation file into a 16-bit DLL used by legacy WinG callers.
- **Risks**:
  - Single-source module means all behavior and compatibility risk is concentrated in `wing.c`.
  - 16-bit build constraints (`-m16`) can expose segmentation/selector edge cases not seen in 32-bit code.
- **Study notes**: Start here to confirm target, import surface, and that no other source files participate in behavior.

---

## `sources/gaming/wine/dlls/wing.dll16/wing.c`

- **Purpose**: 16-bit WinG API shim for legacy game/software compatibility, implemented mostly via modern GDI calls.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(wing)` for tracing.
  - `struct dib_segptr_bits` + global `dib_segptr_list`: tracks mapping from `HBITMAP` to 16-bit selector arrays.
  - `cleanup_segptr_bits()`: removes selector mappings for dead bitmaps.
  - `alloc_segptr_bits()`: allocates selectors in 64K chunks and sets selector base/limit for DIB memory.
  - Exported API implementations:
    - DC/bitmap/palette/brush creation (`WinGCreateDC16`, `WinGCreateBitmap16`, `WinGCreateHalfTonePalette16`, `WinGCreateHalfToneBrush16`)
    - DIB format/color table helpers
    - blit wrappers (`WinGStretchBlt16`, `WinGBitBlt16`)
- **Dependencies**:
  - GDI/USER/kernel-facing APIs (`CreateDIBSection`, `SetDIBColorTable`, `StretchBlt`, etc.).
  - WOW/16-bit helpers (`AllocSelectorArray16`, `FreeSelector16`, `MAKESEGPTR`, handle conversion macros).
  - Wine list/heap/debug infrastructure.
- **Integration role**:
  - Bridges 16-bit WinG callers to 32-bit GDI internals.
  - Maintains selector-backed pointers so 16-bit code can access DIB bits.
- **Risks**:
  - Global selector list is unsynchronized (possible thread-safety issues).
  - `cleanup_segptr_bits()` runs only during new bitmap allocation; stale entries may persist otherwise.
  - `WinGGetDIBPointer16` ignores `BITMAPINFO` filling (explicit `FIXME`).
  - `WinGCreateHalfToneBrush16` ignores `type` and `winDC`; returns `CreateSolidBrush`, so behavior is simplified vs real WinG.
  - `WinGStretchBlt16` resets mode to `BLACKONWHITE` rather than restoring previous mode.
  - `GetObjectW`/size calculations not strongly validated for overflow or invalid DIB metadata.
- **Study notes**:
  - Core compatibility logic is selector mapping for DIB sections; verify selector lifetime assumptions when auditing bugs.
  - Many APIs are pass-through wrappers; fidelity gaps are in edge semantics, not basic success paths.

---

## `sources/gaming/wine/dlls/wing.dll16/wing.dll16.spec`

- **Purpose**: Export table and calling convention contract for `wing.dll16`.
- **Important symbols/configuration**:
  - Ordinal mappings `1001`–`1010` to corresponding `*16` implementations.
  - `pascal` calling convention with `-ret16` where needed.
  - Commented-out stubs for higher ordinals (`1500+`, `2000+`) indicate unimplemented/disabled historical entries.
- **Dependencies**: Wine spec loader/linker machinery; function names must match C symbols in `wing.c`.
- **Integration role**:
  - Defines ABI surface consumed by legacy 16-bit applications expecting WinG ordinals.
  - Prevents name/calling-convention drift between source and exported DLL interface.
- **Risks**:
  - Any mismatch in parameter widths/order vs implementation would break ABI compatibility.
  - Missing/commented stubs may impact rare apps expecting those ordinals.
- **Study notes**:
  - Treat this file as authoritative for external ABI; cross-check it first when debugging call crashes or wrong stack cleanup.

