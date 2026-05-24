# Research: sources/gaming/wine/dlls/cryptdll/cryptdll.spec

Source group: `group-018578-a609a5e959ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cryptdll/Makefile.in`

### Purpose
Build metadata for Wine’s `cryptdll.dll` shim module, with minimal local implementation and explicit linkage behavior.

### Important Symbols / Configuration
- `MODULE = cryptdll.dll`: declares output DLL name.
- `IMPORTLIB = cryptdll`: generates/imports a corresponding import library.
- `IMPORTS = advapi32`: links against Wine’s `advapi32` for delegated crypto entrypoints.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: tells Wine loader/build tooling to prefer native Windows `cryptdll` when available.

### Dependencies
- Hard dependency on `advapi32` for forwarded MD5 routines (confirmed in spec file).
- Implicit dependency on Wine build system conventions (`Makefile.in` variables + Wine build backend).

### Integration Role
Acts as a compatibility DLL layer in Wine:
- exposes `cryptdll` exports expected by Windows software,
- forwards implemented exports to `advapi32`,
- prefers native replacement at runtime when configured/available.

### Risks
- `--prefer-native` can shift behavior based on host/runtime DLL availability, increasing environment-dependent differences.
- If callers rely on currently stubbed exports, functionality gaps may surface despite successful load/link.

### Study Notes
- Cross-check with `cryptdll.spec` to map which APIs are real forwarders vs stubs.
- Runtime behavior depends on Wine DLL override/native availability policy, not only compile-time config.

---

## `sources/gaming/wine/dlls/cryptdll/cryptdll.spec`

### Purpose
Defines exported API surface for `cryptdll` and how each export is implemented (stub or forward).

### Important Symbols / Configuration
- Stubbed exports (unimplemented placeholders):
  - `CDBuildIntegrityVect`, `CDBuildVect`, `CDFindCommonCSystem`, `CDFindCommonCSystemWithKey`,
    `CDGenerateRandomBits`, `CDLocateCSystem`, `CDLocateCheckSum`, `CDLocateRng`,
    `CDRegisterCSystem`, `CDRegisterCheckSum`, `CDRegisterRng`.
- Forwarded stdcall exports to `advapi32`:
  - `MD5Final(ptr) -> advapi32.MD5Final`
  - `MD5Init(ptr) -> advapi32.MD5Init`
  - `MD5Update(ptr ptr long) -> advapi32.MD5Update`

### Dependencies
- Direct export forwarding dependency on `advapi32` MD5 APIs.
- ABI dependency on correct `stdcall` signatures and argument layouts in spec declarations.

### Integration Role
Provides a mostly skeletal `cryptdll` interface:
- enough to satisfy loader/import requirements for some applications,
- with limited real functionality via MD5 forwarding,
- leaving many legacy/auxiliary crypt provider registry/location APIs unimplemented.

### Risks
- Stubbed entries may cause runtime failures (`unimplemented` paths) in software expecting full `cryptdll` behavior.
- Signature or calling convention mismatch would break forwarded calls at ABI level.
- MD5-only forwarding suggests narrow crypto capability; callers needing broader API coverage are at risk.

### Study Notes
- Prioritize tracing consumers of `CD*` exports to estimate practical impact of stubs.
- Validate whether these exports are historical/unused in target workloads vs active dependency paths.
- If extending support, this spec is the primary contract surface to update first.

