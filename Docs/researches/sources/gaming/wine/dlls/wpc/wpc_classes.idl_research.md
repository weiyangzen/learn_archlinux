# Research: sources/gaming/wine/dlls/wpc/wpc_classes.idl

Source group: `group-019837-09c8926306d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wpc/Makefile.in`
- **Purpose**: Build definition for Wine’s `wpc.dll` (Windows Parental Controls component).
- **Important config/symbols**:
  - `MODULE = wpc.dll`
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (bias toward native DLL when available)
  - `SOURCES = wpc.c wpc_classes.idl`
- **Dependencies**: Wine build system (`makefiles`, `widl`/IDL pipeline), plus headers/types pulled by listed sources.
- **Integration role**: Declares this DLL as a COM-capable module in Wine’s DLL tree, including generated artifacts from IDL.
- **Risks**:
  - `--prefer-native` can hide Wine implementation gaps during testing (native override behavior differences).
  - Minimal source list suggests intentionally narrow functionality surface.
- **Study notes**: Check generated files from `wpc_classes.idl` to understand registry/class wiring done at build time.

### `sources/gaming/wine/dlls/wpc/wpc.c`
- **Purpose**: Minimal COM implementation for `CLSID_WindowsParentalControls` and class factory entrypoint (`DllGetClassObject`).
- **Important symbols**:
  - `WindowsParentalControls_QueryInterface/AddRef/Release`
  - `WindowsParentalControls_GetVisibility/GetUserSettings/GetWebSettings/GetWebFilterInfo/GetGamesSettings` (all `E_NOTIMPL`)
  - `WindowsParentalControlsVtbl`
  - `WindowsParentalControls_CreateInstance`
  - `WPCFactoryVtbl`, `WPCFactory`
  - `DllGetClassObject`
- **Dependencies**:
  - `wpcapi.h` (WPC interfaces/CLSIDs/IIDs)
  - `rpcproxy.h`, `initguid.h`
  - Wine debug/logging (`wine/debug.h`, `TRACE`, `FIXME`)
- **Integration role**:
  - Enables COM activation path for parental controls class in Wine.
  - Returns a static singleton-like `IWindowsParentalControls` object.
  - Supports `IUnknown`, `IWindowsParentalControlsCore`, and `IWindowsParentalControls` in `QueryInterface`.
- **Risks**:
  - Reference counting is non-real (`AddRef` always `2`, `Release` always `1`), suitable only for static object pattern.
  - Functional methods are stubs (`E_NOTIMPL`), so callers depending on policy/settings behavior will fail.
  - `CreateInstance` ignores aggregation (`outer`) semantics; no explicit `CLASS_E_NOAGGREGATION` path.
- **Study notes**:
  - This is a compatibility shim focused on interface presence/activation, not behavior.
  - Investigate callsites expecting non-stub WPC methods to prioritize future implementation.

### `sources/gaming/wine/dlls/wpc/wpc.spec`
- **Purpose**: Export table for `wpc.dll`.
- **Important symbols/config**:
  - `ApplyParentalControlsW` marked `stub`.
  - Private exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
  - Comments note register/unregister are “not exported by native”.
- **Dependencies**: Wine spec-to-export generation and PE entrypoint wiring.
- **Integration role**:
  - Defines externally visible ABI surface and compatibility behavior.
  - Ensures COM loader can call `DllGetClassObject`.
- **Risks**:
  - Stubbed `ApplyParentalControlsW` means direct API consumers get no real functionality.
  - Export differences vs native (noted in comments) may affect edge-case app compatibility/tests.
- **Study notes**: Compare with native DLL exports for exact compatibility expectations in targeted Windows versions.

### `sources/gaming/wine/dlls/wpc/wpc_classes.idl`
- **Purpose**: IDL glue for WPC class/registration metadata generation.
- **Important symbols/config**:
  - `#pragma makedep register` indicates registration dependency generation in build.
  - `#include "wpcapi.idl"` imports interface/class definitions.
- **Dependencies**: `wpcapi.idl` and Wine IDL toolchain (`widl`).
- **Integration role**:
  - Connects WPC API IDL definitions to Wine’s registration/build pipeline.
  - Likely source for generated registry/class artifacts used by COM activation.
- **Risks**:
  - If `wpcapi.idl` changes without corresponding implementation updates in `wpc.c`, interface activation may succeed while behavior remains incomplete.
- **Study notes**: Review `wpcapi.idl` to map all declared interfaces/classes against current stub coverage.

