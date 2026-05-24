# Research: sources/gaming/wine/dlls/msimg32/msimg32_main.c

Source group: `group-019110-f1a31264060a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msimg32/Makefile.in`

- **Purpose**: Build definition for Wine’s `msimg32.dll` module and its import library.
- **Important symbols/config**:
  - `MODULE = msimg32.dll`: declares produced DLL.
  - `IMPORTLIB = msimg32`: generates import lib for link-time consumers.
  - `IMPORTS = gdi32`: links against `gdi32` for forwarded/used graphics APIs.
  - `SOURCES = msimg32_main.c`: only local C implementation unit.
- **Dependencies**: Hard dependency on Wine `gdi32` module.
- **Integration role**: Minimal shim DLL build config; most functionality is expected from forwarding to `gdi32` rather than local implementation.
- **Risks**:
  - Single-source module means behavior surface is mostly in spec forwarding and one local stub.
  - Any missing forward or ABI mismatch will directly affect app compatibility.
- **Study notes**:
  - Pair this with `.spec` to understand exported API behavior.
  - Build-time simplicity suggests runtime behavior is almost entirely delegation-based.

---

### FILE: `sources/gaming/wine/dlls/msimg32/msimg32.spec`

- **Purpose**: Export table/ABI contract for `msimg32.dll`.
- **Important symbols/config**:
  - `1 stdcall vSetDdrawflag()`: explicit ordinal export for local stub.
  - `AlphaBlend(...) gdi32.GdiAlphaBlend`: forwarded export to `gdi32`.
  - `GradientFill(...) gdi32.GdiGradientFill`: forwarded export to `gdi32`.
  - `TransparentBlt(...) gdi32.GdiTransparentBlt`: forwarded export to `gdi32`.
  - `DllInitialize(... ) DllMain` marked `-private`: internal init aliasing.
- **Dependencies**: Runtime/API dependency on `gdi32` implementations of blending/fill/blit.
- **Integration role**: Defines compatibility-facing `msimg32` API while reusing `gdi32` code paths for core drawing operations.
- **Risks**:
  - Forwarded signatures must exactly match stdcall parameter contracts.
  - Private/init export handling can be fragile if loader expectations differ.
- **Study notes**:
  - This file is the authoritative source for what is implemented locally vs forwarded.
  - The mix of ordinal and named exports can matter for legacy app compatibility.

---

### FILE: `sources/gaming/wine/dlls/msimg32/msimg32_main.c`

- **Purpose**: Local implementation file for non-forwarded `msimg32` pieces (currently `vSetDdrawflag` stub).
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(msimg32)`: logging channel setup.
  - `void WINAPI vSetDdrawflag(void)`: exported function implementation.
  - Static local `vDrawflag=1` only used for debug print.
  - Calls `FIXME(...)` and `SetLastError(ERROR_CALL_NOT_IMPLEMENTED)`.
- **Dependencies**:
  - Win32 headers: `windef.h`, `winbase.h`, `wingdi.h`, `winerror.h`.
  - Wine debug infra via `wine/debug.h`.
- **Integration role**: Provides placeholder behavior for API surface not delegated via `.spec` forwarding.
- **Risks**:
  - Stub always reports not implemented, potentially breaking software expecting effective DirectDraw-related state change.
  - `vDrawflag` is never externally set/used, so current behavior is diagnostic only.
- **Study notes**:
  - Function name/comment mismatch (`vSetDdrawflag` vs log text `vSetDrawFlag`) is minor but notable for trace clarity.
  - If compatibility issues arise, this stub is a likely candidate for real implementation work.

