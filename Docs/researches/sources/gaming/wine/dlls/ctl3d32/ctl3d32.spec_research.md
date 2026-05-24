# Research: sources/gaming/wine/dlls/ctl3d32/ctl3d32.spec

Source group: `group-018593-17a4c795cf01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ctl3d32/Makefile.in`
- **Purpose:** Build definition for Wine’s `ctl3d32.dll` compatibility module.
- **Important configuration:**
  - `MODULE = ctl3d32.dll`
  - `IMPORTS = user32` (links against `user32` APIs)
  - `SOURCES = ctl3d32.c` (single implementation unit)
- **Dependencies:** Wine build system + `user32` import only.
- **Integration role:** Minimal DLL packaging to satisfy legacy CTL3D32 linkage/runtime presence.
- **Risks:** Single-source stub module means behavior depends entirely on placeholder implementation quality.
- **Study notes:** Check whether additional imports (e.g., `gdi32`) are intentionally avoided because APIs are mostly no-op.

### `sources/gaming/wine/dlls/ctl3d32/ctl3d32.c`
- **Purpose:** Stubbed CTL3D32 API surface for old Win16/Win9x-era 3D control theming hooks.
- **Important symbols/behavior:**
  - `static BOOL CTL3D_is_auto_subclass` is the only persistent state.
  - `Ctl3dAutoSubclass*` set state to `TRUE`; `Ctl3dIsAutoSubclass` reports it.
  - `Ctl3dUnAutoSubclass` clears state but returns `FALSE` (notably asymmetric).
  - `Ctl3dGetVer` returns `MAKEWORD(31,2)` (version compatibility signal).
  - Most core APIs are stubs/no-ops:
    - `Ctl3dEnabled` returns `FALSE`
    - `Ctl3dCtlColor*` return `0` brush
    - subclass/unsubclass APIs mostly return `FALSE`
    - `Ctl3dWinIniChange` empty
  - `Ctl3dDlgFramePaint` forwards to `DefWindowProcA`.
  - Legacy class proc exports (`BtnWndProc3d`, `EditWndProc3d`, etc.) all return `0`.
- **Dependencies:** `windef.h`, `winbase.h`, `winuser.h`; runtime dependency on `user32` (`DefWindowProcA`).
- **Integration role:** ABI/loader compatibility so apps that import CTL3D32 can start, even without actual 3D control rendering/subclass behavior.
- **Risks:**
  - Functional gaps can break apps expecting real subclassing/paint behavior.
  - Returning `0` in exported wndprocs may swallow messages unexpectedly.
  - Global state is process-wide and unsynchronized (likely fine for stub, but semantically weak).
  - ANSI proc call (`DefWindowProcA`) may differ from Unicode expectations in edge cases.
- **Study notes:** Validate against native CTL3D semantics for return codes and subclass side effects; inspect Wine app bug reports/tests for CTL3D-dependent installers/UI flows.

### `sources/gaming/wine/dlls/ctl3d32/ctl3d32.spec`
- **Purpose:** Export table/ABI contract for `ctl3d32.dll` (ordinal + calling convention + signatures).
- **Important symbols/configuration:**
  - Exports ordinals `1..27` with gaps (`14`, `15` absent).
  - Most exports are `stdcall` and mapped to implemented C entry points.
  - `19 stub Ctl3dSetStyle` explicitly marked unimplemented.
  - Includes both utility APIs and wndproc-style exports (`BtnWndProc3d`, etc.).
- **Dependencies:** Wine spec loader/generator; must stay synchronized with `ctl3d32.c` symbols and signatures.
- **Integration role:** Critical for binary compatibility, especially for apps importing by ordinal instead of name.
- **Risks:**
  - Signature/ordinal drift would cause hard runtime failures.
  - Stubbed ordinal 19 may fail apps that require style configuration.
- **Study notes:** Cross-check ordinals/signatures against native DLL exports and any Wine conformance tests to ensure ABI fidelity even when behavior is stubbed.

