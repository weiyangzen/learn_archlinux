# Research: sources/gaming/wine/dlls/xinputuap/xinputuap.spec

Source group: `group-019899-db54ddab65a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/xinputuap/Makefile.in`

### Purpose
Build definition for Wine’s `xinputuap.dll`, a UAP-flavored XInput module exposing controller APIs.

### Important Symbols / Configuration
- `MODULE = xinputuap.dll`: output DLL name.
- `IMPORTS = hid setupapi advapi32 user32`: linked Wine/Win32 dependencies for device access, setup/enumeration, registry/security support, and user-layer interactions.
- `PARENTSRC = ../xinput1_3`: indicates source sharing/inheritance from `xinput1_3` implementation tree.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine Common Controller API"`
  - `VER_PRODUCTVERSION = 10,0,19041,746` (Windows 10-era compatibility signaling).
- `SOURCES = main.c`: only local compilation unit listed here.

### Dependencies
- Runtime import dependencies: `hid`, `setupapi`, `advapi32`, `user32`.
- Build/source dependency on parent source directory `../xinput1_3`.

### Integration Role
Acts as a compatibility shim DLL in Wine’s gaming/input stack, likely reusing core XInput logic from `xinput1_3` while exporting a UAP-specific module identity (`xinputuap.dll`) for app compatibility.

### Risks
- Tight coupling to `xinput1_3` parent source can introduce drift/regression if parent behavior changes.
- Minimal local source (`main.c` only) suggests wrapper-heavy behavior; missing edge handling may surface only at runtime.
- Version stamping may affect app compatibility heuristics if mismatched with expected Windows builds.

### Study Notes
- Next step: inspect `main.c` and compare with `dlls/xinput1_3` entrypoints to confirm how much is forwarded vs. reimplemented.
- Verify whether import set is actually used or inherited transitively.

---

## FILE: `sources/gaming/wine/dlls/xinputuap/xinputuap.spec`

### Purpose
Defines exported symbols and calling conventions for `xinputuap.dll` ABI compatibility.

### Important Symbols / Configuration
Exports (ordinals 1–8):
1. `DllMain` (`-private`)
2. `XInputEnable`
3. `XInputGetAudioDeviceIds` (`stub`)
4. `XInputGetBatteryInformation`
5. `XInputGetCapabilities`
6. `XInputGetKeystroke`
7. `XInputGetState`
8. `XInputSetState`

Notable:
- `stdcall` calling convention throughout functional exports.
- `XInputGetAudioDeviceIds` marked `stub` (declared but not implemented behaviorally).

### Dependencies
- API surface aligns with standard XInput family; implementation likely depends on HID and setup stacks declared in `Makefile.in`.
- `DllMain` private export indicates internal lifecycle hook not intended as public API usage.

### Integration Role
Provides binary interface expected by games/apps loading `xinputuap.dll`; enables controller state/capabilities/rumble path and feature gating (`XInputEnable`).

### Risks
- Stubbed `XInputGetAudioDeviceIds` may break titles that require controller headset/audio routing.
- Ordinal/export mismatches vs native Windows could cause subtle loader/runtime failures.
- `stdcall` signature correctness is critical; any mismatch corrupts stack and causes hard-to-debug crashes.

### Study Notes
- Validate implementation parity of each exported function in corresponding C source (likely forwarded to shared `xinput1_3` logic).
- Confirm expected behavior for stubbed API (return code semantics) against Wine tests/native traces.

