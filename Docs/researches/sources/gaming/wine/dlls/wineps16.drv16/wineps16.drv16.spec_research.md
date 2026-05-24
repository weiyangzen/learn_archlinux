# Research: sources/gaming/wine/dlls/wineps16.drv16/wineps16.drv16.spec

Source group: `group-019757-a4ea5d0f9db9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wineps16.drv16/Makefile.in`

**Purpose**
- Build recipe for the 16-bit PostScript driver shim module `wineps16.drv16`.

**Important symbols/config**
- `MODULE = wineps16.drv16`: names the 16-bit driver module.
- `IMPORTS = winspool`: links against spooler APIs (printing subsystem bridge).
- `EXTRADLLFLAGS = -m16`: forces 16-bit build mode.
- `SOURCES = driver.c`: single-source implementation, indicating thin wrapper behavior.

**Dependencies**
- Build-time/module dependency on `winspool`.
- Runtime behavior depends on APIs exposed/forwarded in `driver.c`.

**Integration role**
- Serves as a legacy WOW/Win16-facing entrypoint DLL for PostScript printer operations, delegating most work to modern spooler APIs.

**Risks**
- 16-bit build target is inherently niche/legacy and easy to break with toolchain changes.
- Single-file module means any ABI mismatch in `driver.c` affects the whole driver surface.

**Study notes**
- This file suggests minimal custom logic; most compatibility complexity is likely in call translation rather than rendering/printing logic.

---

### `sources/gaming/wine/dlls/wineps16.drv16/driver.c`

**Purpose**
- Implements exported Win16 PostScript driver functions and bridges them to 32-bit/Winspool functions.
- Provides compatibility stubs and type-conversion glue.

**Important symbols/config**
- `WINE_DEFAULT_DEBUG_CHANNEL(psdrv)`: routes debug traces to `psdrv`.
- `PSDRV_AdvancedSetupDialog16(...)`: stub; logs and returns `IDCANCEL`.
- `PSDRV_ExtDeviceMode16(...)`: forwards to `DocumentPropertiesA`, converting `HWND16` via `HWND_32(hwnd)`.
- `PSDRV_DeviceCapabilities16(...)`:
  - Generic forward to `DeviceCapabilitiesA`.
  - Special-case `DC_PAPERSIZE`: converts returned `POINT` array (32-bit struct) into `POINT16` for Win16 callers.
  - Uses `HeapAlloc/GetProcessHeap/HeapFree` for temporary buffer.
- `PSDRV_DeviceMode16(...)`: convenience wrapper invoking `PSDRV_ExtDeviceMode16` with `DM_PROMPT`.

**Dependencies**
- Headers: `windef.h`, `wine/winuser16.h`, `wownt32.h`, `winspool.h`, `wine/debug.h`.
- Winspool APIs: `DocumentPropertiesA`, `DeviceCapabilitiesA`.
- Heap APIs: `HeapAlloc`, `HeapFree`, `GetProcessHeap`.
- WOW helper: `HWND_32`.

**Integration role**
- Acts as a 16->32 thunk layer for printer driver UI/query operations.
- Keeps legacy Win16 ABI while relying on modern printing backend semantics.

**Risks**
- `PSDRV_DeviceCapabilities16`: no explicit `HeapAlloc` null-check before second `DeviceCapabilitiesA` call and copy loop.
- Potential truncation when mapping `POINT` to `POINT16` if coordinates exceed 16-bit range (assumed unlikely but structurally possible).
- `AdvancedSetupDialog16` is non-functional stub; callers expecting real advanced UI will get cancel behavior.
- Behavior parity depends entirely on underlying spooler API responses.

**Study notes**
- Core pattern is “thin forwarder + selective structure marshalling”.
- `DC_PAPERSIZE` branch is the key compatibility logic in this file.
- Good place to inspect when debugging old installer/print setup dialogs under Win16 apps.

---

### `sources/gaming/wine/dlls/wineps16.drv16/wineps16.drv16.spec`

**Purpose**
- Defines exported Win16 entrypoints, ordinals, calling conventions, and binding to C implementations.

**Important symbols/config**
- Ordinal `13`: `DeviceMode` -> `PSDRV_DeviceMode16` (`pascal`, `-ret16`).
- Ordinal `90`: `ExtDeviceMode` -> `PSDRV_ExtDeviceMode16` (`pascal`, `-ret16`).
- Ordinal `91`: `DeviceCapabilities` -> `PSDRV_DeviceCapabilities16`.
- Ordinal `93`: `AdvancedSetupDialog` -> `PSDRV_AdvancedSetupDialog16` (`pascal`, `-ret16`).

**Dependencies**
- Must stay consistent with function signatures in `driver.c`.
- ABI depends on Wine spec tooling for Win16 export generation.

**Integration role**
- ABI contract for legacy applications loading `WINEPS16` exports by ordinal/name.
- Connects external Win16 calls to the thunk implementations.

**Risks**
- Any signature/calling-convention drift between `.spec` and C prototypes can cause stack/return corruption in Win16 calls.
- Legacy ordinals are compatibility-sensitive; reordering/removal is high risk.

**Study notes**
- Export surface is very small (4 functions), reinforcing that this module is a compatibility shim, not a full PostScript engine.

