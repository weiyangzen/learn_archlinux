# Research: sources/gaming/wine/dlls/diasymreader/diasymreader_private.h

Source group: `group-018738-a4d57635e998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/diasymreader/Makefile.in`
- Purpose: Wine build recipe for `diasymreader.dll`.
- Important symbols/config: `MODULE = diasymreader.dll`, `IMPORTS = uuid rpcrt4`, `EXTRADLLFLAGS = -Wb,--prefer-native`, sources (`idl`, `rc`, `main.c`, `writer.c`).
- Dependencies: Wine build system, RPC/UUID runtime libs.
- Integration role: Defines how this COM DLL is built and linked into Wine’s DLL set.
- Risks: `--prefer-native` can bias runtime behavior toward native implementation and hide/shift compatibility issues.
- Study notes: Track how `.idl` output (`diasymreader.h`/proxy artifacts) feeds C compilation and COM registration behavior.

### `sources/gaming/wine/dlls/diasymreader/diasymreader.idl`
- Purpose: Declares undocumented COM interface `IPdbWriter` used by .NET DiaSymReader writer flows.
- Important symbols/config: `uuid(98ecee1e-752d-11d3-8d56-00c04f680b2b)`, methods `SetPath`, `OpenMod`, `CloseMod`, `GetPath`, `GetSignatureAge`; `pointer_default(unique)`.
- Dependencies: `unknwn.idl`, `objidl.idl`, `oaidl.idl` for COM base types/interfaces.
- Integration role: Contract layer enabling QueryInterface exposure and ABI compatibility with consumers expecting this IID.
- Risks: Interface is marked undocumented; behavior mismatches vs real implementation may surface late.
- Study notes: Compare method semantics against current `writer.c` implementations (many are `E_NOTIMPL`).

### `sources/gaming/wine/dlls/diasymreader/diasymreader.rc`
- Purpose: Resource script wiring registry script into DLL resources.
- Important symbols/config: `2 WINE_REGISTRY diasymreader.rgs`.
- Dependencies: Wine resource tooling; `windef.h`.
- Integration role: Supplies registration data for `DllRegisterServer`/`DllUnregisterServer` workflows.
- Risks: Registry resource ID/content drift can break COM activation.
- Study notes: Keep `.rc` and `.rgs` synchronized with CLSID/ProgID and server name.

### `sources/gaming/wine/dlls/diasymreader/diasymreader.rgs`
- Purpose: COM registry template for class/progid registration.
- Important symbols/config: CLSID `{0ae2deb0-f901-478b-bb9f-881ee8066788}`, ProgID `CorSymWriter_SxS`, `InProcServer32 = mscoree.dll`, `Server = diasymreader.dll`, `ThreadingModel = Both`, version key `4.0.30319`.
- Dependencies: Windows COM registry conventions, mscoree hosting behavior.
- Integration role: Bridges managed-style activation (via `mscoree.dll`) to Wine’s `diasymreader.dll`.
- Risks: `InProcServer32` pointing to `mscoree.dll` plus custom `Server` value is nontrivial; incorrect expectations by loaders could break activation.
- Study notes: Verify this pattern against other Wine .NET COM components for consistency.

### `sources/gaming/wine/dlls/diasymreader/diasymreader.spec`
- Purpose: Export table definition for DLL entry points.
- Important symbols/config: private stdcall exports `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`; several stubs (`CreateNGenPdbWriter`, `DllCanUnloadNow`, etc.).
- Dependencies: Wine spec-loader/export machinery.
- Integration role: Defines externally visible ABI used by COM/runtime callers.
- Risks: Stubbed exports may satisfy load-time checks but fail functional scenarios.
- Study notes: Prioritize non-stub completion based on real caller paths (`DllCanUnloadNow`, internal class object helpers).

### `sources/gaming/wine/dlls/diasymreader/diasymreader_private.h`
- Purpose: Internal shared header for diasymreader implementation.
- Important symbols/config: includes `corhdr.h`, `cordebug.h`, `corsym.h`, generated/public `diasymreader.h`; declares `HRESULT SymWriter_CreateInstance(REFIID iid, void **ppv);`
- Dependencies: .NET symbol/debug metadata headers and generated IDL headers.
- Integration role: Central compile-time bridge between COM factory (`main.c`) and writer object (`writer.c`).
- Risks: Tight coupling to CLR/CorSym headers; interface/version drift can cause build or ABI issues.
- Study notes: Map which symbols come from `corsym.h` vs custom IDL (`IPdbWriter`).

### `sources/gaming/wine/dlls/diasymreader/main.c`
- Purpose: COM class factory and `DllGetClassObject` implementation for this DLL.
- Important symbols/config: `classes[]` maps `CLSID_CorSymWriter_SxS -> SymWriter_CreateInstance`; `ClassFactoryImpl` with standard `QueryInterface/AddRef/Release/CreateInstance`; `LockServer` returns `E_NOTIMPL`.
- Dependencies: COM base (`objbase.h`, `ocidl.h`), Wine debug macros, private header constructor symbol.
- Integration role: Entry point for COM activation; resolves CLSID and returns class factory/object instance.
- Risks: `LockServer` unimplemented, no global server lock/unload accounting, only one CLSID supported.
- Study notes: Confirm CLSID source (`initguid.h` + headers) aligns with `.rgs` registration.

### `sources/gaming/wine/dlls/diasymreader/writer.c`
- Purpose: Core implementation of `ISymUnmanagedWriter5` plus auxiliary `IPdbWriter` and document writer objects.
- Important symbols/config: `SymWriter` state (`pdb_guid`, `pdb_timestamp`, `pdb_age`, `pdb_filename`, `CRITICAL_SECTION`); `SymWriter_CreateInstance`; `SymWriter_GetDebugInfo` emits RSDS (`OMFSignatureRSDS`); `IPdbWriter::GetSignatureAge` implemented.
- Dependencies: COM/runtime headers, Wine `mscvpdb.h`, `UuidCreate`, `_time32`, `WideCharToMultiByte`, CorSym interfaces/types.
- Integration role: Provides symbol writer surface expected by managed/native toolchains; currently mostly a compatibility skeleton.
- Risks: Many methods return `S_OK` while only logging `FIXME`, which can cause silent functional degradation; several `IPdbWriter` methods return `E_NOTIMPL`; potential null-pointer issue in `OpenScope` (`*pRetVal` written without null check).
- Study notes: Current meaningful behavior is mainly metadata stamping (`Initialize`) and CodeView debug blob generation (`GetDebugInfo`); this file is the primary target for functional parity work.

