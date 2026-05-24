# Research: sources/gaming/wine/dlls/advapi32/advapi32_misc.h

Source group: `group-018424-91fe678f0f6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/advapi32/Makefile.in`
- **Purpose:** Build definition for `advapi32.dll` in Wine.
- **Important symbols/config:** `MODULE=advapi32.dll`, `IMPORTLIB=advapi32`, `EXTRADEFS=-D_ADVAPI32_`, version tuple `10,0,10240,16384`.
- **Dependencies:** Static imports `kernelbase`, `sechost`, `msvcrt`; delay imports `cryptsp`, `rpcrt4`, `user32`, `userenv`.
- **Integration role:** Aggregates core ADVAPI implementation units (`advapi.c`, `cred.c`, `crypt.c`, `eventlog.c`, `lsa.c`, etc.) and IDL (`svcctl.idl`) into the DLL/export surface.
- **Risks:** Delay-loaded DLLs can shift failures to runtime; behavior depends on correctness of export declarations in `.spec`.
- **Study notes:** This is the module boundary map; use it first to identify which source owns a failing API.

### `sources/gaming/wine/dlls/advapi32/advapi.c`
- **Purpose:** Misc ADVAPI entrypoints not belonging to larger subsystems (user name, shutdown, wait-chain, perf, logon wrappers, MSI descriptor helper).
- **Important symbols/config:** `GetUserNameA/W` from `WINEUSERNAME`; `LogonUserA/W`; shutdown APIs; wait-chain stubs; perf APIs (`PerfOpenQueryHandle`, `PerfAddCounters`, `PerfQueryCounterData`).
- **Dependencies:** `kernel32` env/time/perf calls, `ntdll` via `RtlIsTextUnicode`, optional runtime load of `msi` (`MsiProvideComponentFromDescriptorW`).
- **Integration role:** Fills many exported functions with either lightweight implementations or compatibility stubs.
- **Risks:**  
  - `LogonUserA` appears to convert `lpszDomain` incorrectly (`strdupAW(lpszUsername)`), likely a bug.  
  - Several APIs return success with fake handles (`0xdeadbeef`) or no-op semantics, risking app misbehavior.  
  - `GetCurrentHwProfileW` unimplemented while `A` version returns synthetic data.
- **Study notes:** Treat this file as “compat glue + stubs”; verify caller expectations around real security semantics.

### `sources/gaming/wine/dlls/advapi32/advapi32.spec`
- **Purpose:** Export table contract for `advapi32.dll` (calling convention, forwarded imports, stubs).
- **Important symbols/config:** `@ stdcall`, `-import`, `stub`, forwarded entries to `ntdll`, `kernel32`, `cryptbase`, `cryptsp`; massive API coverage declaration.
- **Dependencies:** Directly binds this module to many other DLLs and Wine internal implementations.
- **Integration role:** Defines ABI/public surface and where each API is implemented/forwarded.
- **Risks:**  
  - Stubbed exports exist in large numbers; runtime feature gaps are expected.  
  - Incorrect prototype/signature here can break stack/call ABI even if C code is correct.
- **Study notes:** For any function behavior question, confirm in this file first whether it is local, forwarded, imported, or stubbed.

### `sources/gaming/wine/dlls/advapi32/advapi32_misc.h`
- **Purpose:** Shared internal declarations/utilities for advapi32 sources.
- **Important symbols/config:** `debugstr_sid`, `ADVAPI_IsLocalComputer`, `ADVAPI_GetComputerSid`, lookup helpers, `get_wellknown_privilege_name`, inline `strdupAW`.
- **Dependencies:** LSA/Service/NLS headers; `MultiByteToWideChar`; heap allocation via `malloc`.
- **Integration role:** Common helper bridge used by eventlog/lsa/other units for SID/domain/ANSI↔Unicode support.
- **Risks:** `strdupAW` uses `CP_ACP` (locale-dependent conversion); can cause non-roundtrip behavior.
- **Study notes:** Central helper header; many “local-only” and name/SID resolution paths depend on these declarations.

### `sources/gaming/wine/dlls/advapi32/cred.c`
- **Purpose:** Credential Manager API implementation (`CredRead/Write/Delete/Enumerate`, marshaling helpers, ANSI/Wide converters).
- **Important symbols/config:**  
  - Storage root: `HKCU\Software\Wine\Credential Manager`.  
  - Key naming: `"Generic: "` / `"DomPasswd: "` + sanitized target name.  
  - Encryption: `KEY_SIZE 8`, `SystemFunction032` over blob.  
  - Host integration: mount manager IOCTLs (`IOCTL_MOUNTMGR_*_CREDENTIAL`).
- **Dependencies:** Registry APIs, `mountmgr` device control, `crypt.h` `ustring` + `SystemFunction032`, string conversion APIs.
- **Integration role:** Blends two backends: host credential path for domain password creds, registry fallback for generic/unsupported cases.
- **Risks:**  
  - Encryption key is per-user registry-stored, 8-byte blob; protection model is weak vs modern secret storage.  
  - Many features partial (`Attributes` mostly FIXME, domain-credential read stubbed).  
  - Complex packed-buffer arithmetic in enumerate/read/write paths is error-prone.
- **Study notes:** Good file for backend behavior differences; test both host-supported and fallback-registry paths.

### `sources/gaming/wine/dlls/advapi32/crypt.c`
- **Purpose:** Classic CryptoAPI (`Crypt*`) dispatcher layer wrapping provider DLLs (CSP model).
- **Important symbols/config:**  
  - Handle validation via magic values (`MAGIC_CRYPTPROV/KEY/HASH`) and guarded pointer dereference.  
  - Provider loading from registry (`...Cryptography\Defaults\Provider...`, `Image Path`).  
  - `CRYPT_LoadProvider` function-table binding to CSP entrypoints (`CP*`).  
  - Creates `MachineGuid` if missing.
- **Dependencies:** Registry, dynamic module loading, CSP DLL exports, RPC UUID creation, Win32 crypto types.
- **Integration role:** Core bridge between Win32 CryptoAPI callers and pluggable provider implementations.
- **Risks:**  
  - Multiple FIXME notes: not thread-safe architecture comments, partial behavior mismatches (`A` sizing comments, legacy semantics).  
  - Many APIs trust CSP behavior after minimal validation.  
  - EFS raw file APIs are mostly stubs returning `ERROR_CALL_NOT_IMPLEMENTED`.
- **Study notes:** This is a dispatcher, not crypto primitive implementation; debugging usually requires checking provider DLL and registry config.

### `sources/gaming/wine/dlls/advapi32/crypt.h`
- **Purpose:** Internal crypt dispatcher types and contracts used by `crypt.c`.
- **Important symbols/config:** `PROVFUNCS` vtable of CSP entrypoints, `CRYPTPROV/CRYPTKEY/CRYPTHASH` wrapper structs, magic constants, `MAXPROVTYPES`, `ustring`, `SystemFunction032` prototype.
- **Dependencies:** `wincrypt.h` types, Win32 base/windef.
- **Integration role:** Defines the in-memory ABI between advapi32 wrapper handles and loaded CSP modules.
- **Risks:** Any mismatch between this interface and provider expectations causes runtime failures; opaque-handle safety relies on magic checks only.
- **Study notes:** Essential for understanding lifecycle/refcount and how public `HCRYPT*` handles map to private provider handles.

### `sources/gaming/wine/dlls/advapi32/eventlog.c`
- **Purpose:** Event Log and ETW-related APIs, mostly compatibility stubs with minimal parameter/error behavior.
- **Important symbols/config:** Stubbed `OpenEventLog*`, `ReadEventLog*`, `Backup/Clear/Close`, `EnableTrace*`, `QueryTrace*`; `ReportEventW` logs lines to Wine debug channel by type.
- **Dependencies:** Win32 event/trace headers (`evntrace.h`, `evntprov.h`), debug channels (`advapi`, `eventlog`).
- **Integration role:** Provides expected API presence and some tracing/logging passthrough, but little persistent event-log functionality.
- **Risks:**  
  - Returns dummy handles (`0xcafe4242`) and success in many stub paths.  
  - Remote server scenarios explicitly unsupported in several open/register paths.  
  - Read paths return `ERROR_HANDLE_EOF`, so consumers expecting real logs may fail.
- **Study notes:** Behavior is primarily compatibility surface; not a full event log backend.

### `sources/gaming/wine/dlls/advapi32/lsa.c`
- **Purpose:** Local Security Authority API implementation, partly functional (lookup/query) with many stubs.
- **Important symbols/config:**  
  - Local-only guard macro `ADVAPI_ForceLocalComputer`.  
  - Implemented/partially implemented: `LsaGetUserName`, `LsaLookupNames2`, `LsaLookupSids`, selected `LsaQueryInformationPolicy` classes, `LsaLookupPrivilegeName`.  
  - Domain/SID helpers via `advapi32_misc.h`.
- **Dependencies:** Registry (for workgroup/domain defaults), SID/account APIs (`LookupAccountSidW`, `GetWindowsAccountDomainSid`), NTSTATUS mappings.
- **Integration role:** Supplies identity/domain translation needed by higher-level security/account code while deferring many policy-management operations.
- **Risks:**  
  - Large stub surface returns success/failure placeholders that may mislead callers.  
  - Local-only assumptions reject/ignore remote policy semantics.  
  - Complex buffer layout logic in SID/name translation is fragile.
- **Study notes:** Focus on implemented lookup/query paths first; most mutation/admin policy APIs are not complete.

