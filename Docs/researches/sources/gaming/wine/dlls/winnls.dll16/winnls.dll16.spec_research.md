# Research: sources/gaming/wine/dlls/winnls.dll16/winnls.dll16.spec

Source group: `group-019787-43c48088291f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/winnls.dll16/Makefile.in`
- **Purpose:** Defines build metadata for Wine’s 16-bit `winnls` DLL shim.
- **Important configuration:**
  - `MODULE = winnls.dll16`
  - `IMPORTS = winnls32` (links against 32-bit NLS/IME side)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,winnls32.dll` (16-bit build + ties this module to `winnls32.dll` as main module for forwarding/thunk context)
  - `SOURCES = winnls.c`
- **Dependencies:** Wine build system, 16-bit toolchain path, and availability of `winnls32`.
- **Integration role:** Minimal compatibility layer in the WOW (Win16-on-Win32) stack, exporting legacy entry points while delegating to 32-bit implementation.
- **Risks:** Build/runtime fragility if 16-bit flags or `winnls32` linkage assumptions change; very thin module means behavior depends almost entirely on imported DLL correctness.
- **Study notes:** Confirm how `--main-module,winnls32.dll` affects loader/thunk behavior in Wine’s build tools (`winebuild`).

### `sources/gaming/wine/dlls/winnls.dll16/winnls.c`
- **Purpose:** Implements the only non-stub Win16 exports here by forwarding IME enable/status calls to Win32 equivalents.
- **Important symbols:**
  - Declarations: `WINNLS32EnableIME(HWND, BOOL)`, `WINNLS32GetEnableStatus(HWND)`
  - Implementations:
    - `WINNLSEnableIME16(HWND16 hwnd, BOOL enable)` → `WINNLS32EnableIME(HWND_32(hwnd), enable)`
    - `WINNLSGetEnableStatus16(HWND16 hwnd)` → `WINNLS32GetEnableStatus(HWND_32(hwnd))`
  - Key conversion macro: `HWND_32(hwnd)` (Win16 handle to Win32 handle conversion).
- **Dependencies:** `windef.h`, `winbase.h`, `winnls32.h`, `wownt32.h`, `wine/winuser16.h`; runtime dependency on `winnls32.dll` exports.
- **Integration role:** Thunk bridge preserving Win16 API shape while reusing Win32 IME logic.
- **Risks:** Handle conversion correctness and HWND lifetime assumptions; no local validation/error translation, so Win32 behavior leaks directly into Win16 callers.
- **Study notes:** Trace `WINNLS32EnableIME`/`WINNLS32GetEnableStatus` implementations to verify expected semantics for legacy apps.

### `sources/gaming/wine/dlls/winnls.dll16/winnls.dll16.spec`
- **Purpose:** Export table for `winnls.dll16`, defining ordinals and calling conventions for Win16 ABI compatibility.
- **Important symbols/configuration:**
  - Most exports are `stub` (unimplemented placeholders).
  - Implemented ordinals:
    - `16 pascal -ret16 WINNLSEnableIME(word word) WINNLSEnableIME16`
    - `18 pascal -ret16 WINNLSGetEnableStatus(word) WINNLSGetEnableStatus16`
  - Indicates Pascal calling convention and 16-bit return handling.
- **Dependencies:** Must match function names/signatures in `winnls.c`; consumed by Wine loader/ABI machinery.
- **Integration role:** Public contract for legacy `WINNLS` entry points; currently mostly compatibility skeleton with two active bridges.
- **Risks:** Large unimplemented surface (`stub`) may break apps expecting broader IME/NLS behavior; ordinal-based APIs are brittle if mismatched.
- **Study notes:** Prioritize identifying which stubbed ordinals are exercised by target applications; compare with native Windows WINNLS16 behavior to assess compatibility gaps.

