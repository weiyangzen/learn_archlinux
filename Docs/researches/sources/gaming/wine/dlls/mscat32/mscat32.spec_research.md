# Research: sources/gaming/wine/dlls/mscat32/mscat32.spec

Source group: `group-019055-328897a09901`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mscat32/Makefile.in`

**Purpose**
- Defines the Wine build target for `mscat32.dll` as a thin DLL module, not a standalone implementation-heavy component.

**Important symbols / configuration**
- `MODULE = mscat32.dll`: output binary name.
- `IMPORTS = wintrust`: links this DLL to Wine’s `wintrust` implementation for actual functionality.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: marks DLL to prefer native Windows version when available.

**Dependencies**
- Hard dependency on `wintrust` for exported API behavior.
- Build/loader behavior depends on Wine’s DLL resolution policy plus `prefer-native` hint.

**Integration role**
- Acts as a compatibility facade so apps importing `mscat32` can resolve expected entry points, while core logic is delegated to `wintrust`.
- Supports Wine’s modular split where catalog/security APIs are centralized in one subsystem.

**Risks**
- `prefer-native` can create behavior differences across systems (native override vs builtin forwarding path).
- If `wintrust` exports/signatures drift, this wrapper DLL can break ABI expectations.

**Study notes**
- Treat this file as linkage policy, not business logic.
- For behavior questions, inspect `dlls/wintrust` implementation and runtime DLL override settings first.

---

## `sources/gaming/wine/dlls/mscat32/mscat32.spec`

**Purpose**
- Declares `mscat32.dll` exports and maps most of them directly to `wintrust.*` symbols.
- Provides ABI surface expected by Windows software using catalog APIs.

**Important symbols / configuration**
- Forwarded exports (examples):  
  - `CryptCATAdminAcquireContext -> wintrust.CryptCATAdminAcquireContext`  
  - `CryptCATOpen -> wintrust.CryptCATOpen`  
  - `IsCatalogFile -> wintrust.IsCatalogFile`
- Private COM registration hooks:  
  - `DllRegisterServer -> wintrust.mscat32DllRegisterServer`  
  - `DllUnregisterServer -> wintrust.mscat32DllUnregisterServer`
- Stubbed/unimplemented exports:  
  - `CryptCATVerifyMember`, `CryptCATCDFEnumAttributes`, `CryptCATCDFEnumMembers`, `MsCatConstructHashTag`, `MsCatFreeHashTag`  
  - Plus commented `#@ stub CatalogCompactHashDatabase` (disabled/non-exported stub declaration).
- Calling convention metadata (`stdcall`, parameter type tokens like `long`, `ptr`, `wstr`) defines marshaling/ABI contract.

**Dependencies**
- Direct runtime dependency on `wintrust` for nearly all callable behavior.
- Consumers rely on exact export names, ordinals/visibility, and calling conventions from this spec.

**Integration role**
- Primary shim layer: `mscat32` API compatibility is achieved by forwarding to `wintrust`.
- Keeps legacy module identity (`mscat32.dll`) while consolidating implementation in one subsystem.

**Risks**
- Stubbed functions can cause app feature gaps or failures where those APIs are required.
- ABI mismatches in signatures/calling convention would be high-impact and hard to diagnose.
- Private registration exports must stay aligned with `wintrust` internals to avoid install/registration issues.

**Study notes**
- For each forwarded symbol, trace corresponding `wintrust` function to understand real behavior.
- Prioritize reviewing call sites that hit stubbed APIs; they represent likely compatibility edge cases.
- Confirm whether any app depends on `CatalogCompactHashDatabase`, since it is commented out rather than active.

