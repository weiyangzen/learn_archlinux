# Research: sources/gaming/wine/dlls/wow32/Makefile.in

Source group: `group-019832-6a4ac96911b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wow32/Makefile.in`

### Purpose
Build definition for Wine’s `wow32.dll` module and its import library.

### Important symbols/configuration
- `MODULE = wow32.dll`: declares the produced DLL.
- `IMPORTLIB = wow32`: builds an import library named `wow32` for link-time resolution.
- `IMPORTS = kernel`: this DLL links against Wine’s `kernel` module (likely where target implementations live).

### Dependencies
- Direct build/runtime dependency on `kernel`.
- Indirect dependency on exported symbol mapping in `wow32.spec`.

### Integration role
- Acts as a thin compatibility DLL in the Wine DLL graph.
- Provides an ABI surface (`wow32.dll`) while forwarding behavior to kernel-side implementations.

### Risks
- Very minimal local config; correctness depends almost entirely on matching exports/signatures in `.spec` and target symbols in `kernel`.
- Any name/calling-convention mismatch will fail at load/link/runtime.

### Study notes
- Next validation point is whether every `.spec` forward target (`K32...`) is present and signature-compatible in `kernel`.
- Useful to compare with other Wine forwarding DLL Makefiles for consistency.

---

## FILE: `sources/gaming/wine/dlls/wow32/wow32.spec`

### Purpose
Defines `wow32.dll` export table and forwards almost all exports to `kernel` (`K32...` targets), exposing WOW (Windows-on-Windows/16-bit bridge) APIs.

### Important symbols/configuration
- Explicit ordinal export:
  - `1 stdcall -import WOWGetDescriptor(long ptr) K32WOWGetDescriptor`
- Additional named `stdcall -import` forwards:
  - `WOWCallback16`, `WOWCallback16Ex`
  - `WOWDirectedYield16`, `WOWYield16`
  - `WOWGetVDMPointer`, `WOWGetVDMPointerFix`, `WOWGetVDMPointerUnfix`
  - `WOWGlobalAlloc16`, `WOWGlobalAllocLock16`, `WOWGlobalFree16`
  - `WOWGlobalLock16`, `WOWGlobalLockSize16`, `WOWGlobalUnlock16`, `WOWGlobalUnlockFree16`
  - `WOWHandle16`, `WOWHandle32`
- `-import` indicates import-forwarding rather than local implementation in this DLL.
- `stdcall` and parameter type list (`long`, `ptr`) define ABI contract.

### Dependencies
- Hard dependency on `kernel` exporting all `K32WOW*` targets.
- ABI dependency on callers expecting legacy WOW entrypoints and (at least one) stable ordinal mapping.

### Integration role
- Compatibility facade: keeps `wow32.dll` exports available while centralizing logic in kernel-side handlers.
- Bridges legacy 16/32-bit interaction paths (pointer conversion, global memory, callbacks/yield behavior).

### Risks
- ABI fragility: wrong calling convention or arg shape breaks compatibility.
- Ordinal stability risk: changing/removing ordinal `1` can break binaries importing by ordinal.
- Forward target drift: if `K32WOW*` symbols are renamed/removed in kernel, load failures occur.

### Study notes
- Verify ordinal/name parity against native Windows expectations and Wine tests.
- Check kernel implementations for edge-case handling of 16-bit pointer/memory semantics.
- Trace where these APIs are consumed (VDM/WOW subsystems) to assess real runtime coverage.

