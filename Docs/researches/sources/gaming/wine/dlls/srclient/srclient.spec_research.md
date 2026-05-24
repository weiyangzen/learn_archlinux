# Research: sources/gaming/wine/dlls/srclient/srclient.spec

Source group: `group-019484-f59dc842929b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/srclient/Makefile.in`

- **Purpose**: Declares the `srclient` Wine DLL build target.
- **Important symbols/config**:
  - `MODULE = srclient.dll`: output module name.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: asks Wine build tooling/loader behavior to prefer native implementation when available.
- **Dependencies**: No explicit library deps listed here; this file only sets module-level build flags.
- **Integration role**: Connects `srclient` into Wine’s DLL build system and influences runtime selection policy for this DLL.
- **Risks / compatibility notes**:
  - `--prefer-native` can shift behavior toward host/native DLLs, potentially improving app compatibility but increasing variance across environments.
- **Study notes**:
  - To understand full build wiring, inspect parent `dlls/*/Makefile.in` patterns and Wine build docs for `-Wb` flags.

## `sources/gaming/wine/dlls/srclient/srclient.spec`

- **Purpose**: Defines `srclient.dll` exported API surface and implementation mapping.
- **Important symbols/config**:
  - Most exports are `stub` (`SysprepCleanup`, `EnableSR`, `DisableSR`, etc.), indicating unimplemented placeholders.
  - Two implemented forwards:
    - `SRSetRestorePointA(ptr ptr)` → `sfc_os.SRSetRestorePointA`
    - `SRSetRestorePointW(ptr ptr)` → `sfc_os.SRSetRestorePointW`
  - Uses `stdcall` for the above signatures.
- **Dependencies**:
  - Runtime dependency on `sfc_os` for restore-point entrypoints.
- **Integration role**:
  - Provides Windows-compatible export names/ordinals for apps expecting System Restore client APIs.
  - Delegates actual restore-point operations to `sfc_os` while leaving many related APIs as no-op stubs.
- **Risks / compatibility notes**:
  - Stubbed APIs may cause feature gaps for installers/system tools relying on broader SR behavior.
  - Forwarded calls require correct `sfc_os` behavior; mismatches there surface as `srclient` failures.
- **Study notes**:
  - Next step: inspect `dlls/sfc_os` implementations of `SRSetRestorePointA/W` and call semantics to assess functional completeness.

