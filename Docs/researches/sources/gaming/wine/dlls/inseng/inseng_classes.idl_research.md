# Research: sources/gaming/wine/dlls/inseng/inseng_classes.idl

Source group: `group-018920-19e460d90046`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/inseng/Makefile.in`
- **Purpose**: Wine build recipe for `inseng.dll`.
- **Important symbols/config**:
  - `MODULE = inseng.dll`
  - `IMPORTS = uuid ole32 advapi32` (links against COM/GUID and Win32 service libs)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (bias toward native Windows DLL when available)
  - `SOURCES = inseng_classes.idl inseng_main.c`
- **Dependencies**: Wine build system (`Makefile.in` conventions), generated IDL artifacts, COM-related imports.
- **Integration role**: Declares this DLL as a Wine module and wires source + import libs into the build pipeline.
- **Risks**:
  - `--prefer-native` can hide Wine implementation gaps in mixed native/builtin environments.
  - If IDL registration/gen steps drift, class/object activation can break at runtime.
- **Study notes**:
  - Confirm how `inseng_classes.idl` expands into registration/proxy artifacts in this Wine tree.
  - Check if any tests assert native-vs-builtin loading behavior.

### `sources/gaming/wine/dlls/inseng/inseng.spec`
- **Purpose**: Export table definition for `inseng.dll` entry points.
- **Important symbols/config**:
  - COM exports: `DllGetClassObject`, `DllCanUnloadNow` (declared), `DllRegisterServer`, `DllUnregisterServer`.
  - Installer/trust exports: `CheckTrustEx` (implemented in C), plus several `stub` exports (`CheckForVersionConflict`, `CheckTrust`, `DownloadFile`, etc.).
  - `-private` marks some exports as internal/private in Wine spec handling.
- **Dependencies**: Must match actual C implementations/signatures in `inseng_main.c`; relies on Wine spec tooling.
- **Integration role**: ABI contract for callers expecting INSENG functions by ordinal/name.
- **Risks**:
  - Several exports are stubs, so callers may succeed only superficially or fail feature flows.
  - Potential mismatch risk: `DllCanUnloadNow` is exported in spec but not visible in provided C chunk.
- **Study notes**:
  - Verify full source set includes missing exported functions or forwarders.
  - Map which external apps actually call each stubbed function.

### `sources/gaming/wine/dlls/inseng/inseng_classes.idl`
- **Purpose**: COM class registration IDL anchor for INSENG.
- **Important symbols/config**:
  - `#pragma makedep register` signals generation of registration-related build dependencies.
  - Includes `inseng.idl` for interface/class definitions.
- **Dependencies**: `inseng.idl` content (not provided), Wine IDL compiler pipeline.
- **Integration role**: Bridges interface/class metadata into build-time generated registration/type artifacts.
- **Risks**:
  - If `inseng.idl` changes without corresponding registration updates, COM activation can break.
  - Minimal file means behavior is fully dependent on included IDL and toolchain outputs.
- **Study notes**:
  - Read `inseng.idl` next to identify CLSIDs/IIDs and coclass layout.
  - Inspect generated registry/type library outputs to confirm expected class mapping.

### `sources/gaming/wine/dlls/inseng/inseng_main.c`
- **Purpose**: Core INSENG DLL implementation with COM class factory and `IInstallEngine2` object skeleton.
- **Important symbols/config**:
  - `struct InstallEngine` containing `IInstallEngine2_iface` + refcount.
  - Full COM lifetime/query plumbing:
    - `InstallEngine_QueryInterface/AddRef/Release`
    - `InstallEngine2Vtbl` with many methods.
  - Most engine methods return `E_NOTIMPL` with `FIXME` traces.
  - Class factory:
    - `InstallEngineCF_CreateInstance` allocates object and QI’s requested interface.
    - Static factory object `InstallEngineCF`.
  - DLL entrypoint behavior:
    - `DllGetClassObject` only supports `CLSID_InstallEngine`.
    - `CheckTrustEx` logs and returns `TRUE` (permissive stub-like behavior).
    - `DllInstall` logs and returns `S_OK` stub.
- **Dependencies**:
  - Win32/COM headers (`ole2.h`, `rpcproxy.h`, `inseng.h`, etc.).
  - Wine debug infra (`WINE_DEFAULT_DEBUG_CHANNEL(inseng)`).
  - CLSID/IID definitions from included headers/IDL.
- **Integration role**:
  - Provides enough COM surface for object creation and interface negotiation.
  - Acts primarily as compatibility scaffold rather than functional installer engine.
- **Risks**:
  - Functional gap: almost all operational methods are unimplemented (`E_NOTIMPL`).
  - `CheckTrustEx` always `TRUE` may bypass expected trust semantics for callers.
  - `CreateInstance` ignores COM aggregation rules (`outer` not validated), potential COM conformance issue.
  - Class factory refcount methods are constant/non-owning, acceptable for static factory but easy to misuse if assumptions change.
- **Study notes**:
  - Identify app call paths that rely on specific `IInstallEngine2` methods to prioritize implementation.
  - Verify whether `IInstallEngine`/`IInstallEngine2` ANSI signatures (`char*`) match native behavior expectations.
  - Cross-check with spec exports for completeness (`DllCanUnloadNow` presence in full module).

