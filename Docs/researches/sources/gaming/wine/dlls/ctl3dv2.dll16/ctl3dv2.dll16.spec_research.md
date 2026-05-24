# Research: sources/gaming/wine/dlls/ctl3dv2.dll16/ctl3dv2.dll16.spec

Source group: `group-018594-1bb3b2486e87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ctl3dv2.dll16/Makefile.in`
- **Purpose**: Build recipe for Wine’s 16-bit `ctl3dv2` compatibility DLL.
- **Important configuration**:
  - `MODULE = ctl3dv2.dll16`
  - `IMPORTS = user32` (relies on USER APIs)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,ctl3d32.dll` (16-bit build; tied to `ctl3d32.dll` as main module)
  - `SOURCES = ctl3d.c` (single implementation unit)
- **Dependencies**: Wine build system + `user32` import.
- **Integration role**: Declares a thin 16-bit facade that is paired with 32-bit `ctl3d32.dll` in Wine’s legacy Windows support stack.
- **Risks**: If main-module linkage assumptions change, 16/32 interop behavior may break silently.
- **Study notes**: Trace how `--main-module,ctl3d32.dll` is used in other Wine 16-bit DLLs for expected forwarding/loader behavior.

### `sources/gaming/wine/dlls/ctl3dv2.dll16/ctl3d.c`
- **Purpose**: 16-bit CTL3D/CTL3DV2 API stub implementation for compatibility, not full 3D-control rendering behavior.
- **Important symbols/state**:
  - `static BOOL16 CTL3D16_is_auto_subclass`
  - State toggled by `Ctl3dAutoSubclass16`, `Ctl3dAutoSubclassEx16`, `Ctl3dUnAutoSubclass16`, `Ctl3dUnregister16`
  - Version API: `Ctl3dGetVer16()` returns `MAKEWORD(31,2)`
- **Behavior pattern**:
  - Many APIs return fixed success/failure (`TRUE`, `FALSE`, or `0`) with no real work.
  - Window-proc style exports (`BtnWndProc3d16`, `EditWndProc3d16`, etc.) all return `0`.
  - Color/paint helpers (`Ctl3dCtlColor16`, `Ctl3dCtlColorEx16`, `Ctl3dDlgFramePaint16`) are no-op returns.
- **Dependencies**:
  - `wine/winbase16.h`
  - `wine/winuser16.h`
- **Integration role**: Lets legacy 16-bit apps load/link CTL3DV2 entry points in Wine, likely sufficient for apps that only probe presence/version.
- **Risks**:
  - Apps expecting real subclassing/painting can misbehave visually or functionally.
  - Return-value semantics may not match native expectations for all callers.
- **Study notes**:
  - Compare with Wine’s 32-bit CTL3D side to see intended fallback path.
  - Check call sites where `Ctl3dEnabled16`/subclass APIs gate UI behavior.

### `sources/gaming/wine/dlls/ctl3dv2.dll16/ctl3dv2.dll16.spec`
- **Purpose**: Export/ordinal map for 16-bit `CTL3DV2` API surface.
- **Important symbols/configuration**:
  - Ordinal-based exports `1..27` (with gaps), Pascal calling convention.
  - Many use `-ret16`, matching 16-bit return conventions.
  - Direct bindings to `*16` C functions in `ctl3d.c`.
  - `19 stub Ctl3dSetStyle` explicitly left unimplemented.
- **Dependencies**: Wine spec-driven export generation and ABI compatibility rules for 16-bit DLLs.
- **Integration role**: ABI contract for legacy binaries importing CTL3DV2 by name/ordinal.
- **Risks**:
  - Ordinal/signature mismatch would break binary compatibility immediately.
  - Stubbed ordinal 19 may affect apps relying on style customization.
- **Study notes**:
  - Validate ordinals/signatures against historical CTL3DV2 docs/import libs.
  - Check whether any tests assert these ordinals and `-ret16` semantics.

