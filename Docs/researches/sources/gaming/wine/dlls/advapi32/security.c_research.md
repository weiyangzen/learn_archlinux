# Research: sources/gaming/wine/dlls/advapi32/security.c

Source group: `group-018425-202829f58eba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/advapi32/registry.c`

- **Purpose:** Implements many `advapi32` Win32 registry APIs as wrappers/adapters over lower-level Wine/NT primitives (`Reg*Ex*`, `Nt*`, `Rtl*`) and provides A/W thunk pairs.
- **Important symbols/configuration:**
  - `RegOverridePredefKey()` and `RegDisablePredefinedCache()` bridge to internal predefined-handle table helpers.
  - Convenience wrappers: `RegCreateKey[A/W]`, `RegOpenKey[A/W]`, `RegEnumKey[A/W]`, `RegDeleteKey[A/W]`, `RegSetValue[A/W]`, `RegQueryValue[A/W]`, `RegSaveKey[A/W]`.
  - `RegQueryMultipleValues[A/W]` performs two-pass per-value query (size then data copy) and packs data into caller buffer.
  - `RegRenameKey()` directly calls `NtRenameKey` (with optional subkey open).
- **Dependencies:** `winreg`/`ntdll` APIs (`Reg*Ex*`, `NtRenameKey`, `RtlNtStatusToDosError`, unicode conversion helpers), Wine debug macros.
- **Integration role:** Compatibility layer between app-facing classic registry APIs and newer/NT-level mechanisms; normalizes some Windows quirks (e.g., empty default value in `RegQueryValue*`).
- **Risks / gaps:**
  - Many APIs are stubs or partial (`RegCreateKeyTransacted*`, reflection APIs, `RegReplaceKeyW`, remote registry support limited).
  - `RegConnectRegistryW` only supports local machine semantics.
  - `RegDisableReflectionKey` returns success while marked stub, which can mask unsupported behavior.
- **Study notes:** Focus on wrapper patterns + Win32 error mapping behavior. Compare stub return codes (`ERROR_CALL_NOT_IMPLEMENTED` vs optimistic success) because caller behavior can diverge significantly.

## `sources/gaming/wine/dlls/advapi32/security.c`

- **Purpose:** Large security/ACL/SID implementation surface for `advapi32`: account/SID lookup, privilege name/value mapping, ACL construction, security descriptor get/set helpers, and many compatibility stubs.
- **Important symbols/configuration:**
  - Static SID/name table: `ACCOUNT_SIDS[]` maps well-known SID types to account/domain/type/alias.
  - SID debug helper: `debugstr_sid()`.
  - Local-only checks: `ADVAPI_IsLocalComputer()`, `ADVAPI_GetComputerSid()`.
  - Descriptor builder: `BuildSecurityDescriptorW()` (A version stubbed).
  - Privilege mapping table: `WellKnownPrivNames[]`, plus `LookupPrivilegeValue*` / `LookupPrivilegeName*`.
  - Account mapping core: `LookupAccountSidW`, `LookupAccountNameW`, helper split/match functions.
  - ACL mutation core: `SetEntriesInAclW` (A thunk + trustee conversion), `GetExplicitEntriesFromAclW`.
  - Security object APIs: `GetSecurityInfo`, `SetSecurityInfo`, `Get/SetNamedSecurityInfo*`.
  - File inheritance helper: `combine_dacls()` used from `SetSecurityInfo` for file DACL propagation.
- **Dependencies:** Heavy use of `ntdll` security routines (`Rtl*`, `NtQuerySecurityObject`, `NtSetSecurityObject`, `NtCreateFile`, `NtQueryObject`), SCM APIs, registry APIs, token APIs, ACL APIs, userenv APIs.
- **Integration role:** Core security translation layer connecting Win32 security APIs to Wine’s NT object model; critical for ACL/SD behavior consistency across files, services, registry, and tokens.
- **Risks / gaps:**
  - Many functions are stubs/semi-stubs (auditing APIs, safer APIs, descriptor part lookup, conditional ACEs, some encryption APIs).
  - Several APIs return success on unsupported paths (e.g., some object types), risking silent incompatibility.
  - `GetSecurityInfo` intentionally leaks descriptor when caller omits `ppSecurityDescriptor` (matches native behavior but is memory-risky for callers).
  - `SetEntriesInAclW` behavior for mixed/complex ACEs is partial and may differ from Windows edge cases.
  - `debugstr_sid()` has an unusual subauthority ordering in one case branch (`case 6`), worth verifying.
- **Study notes:** This file is behavior-critical. Prioritize reading flows for `LookupAccount*`, `SetEntriesInAclW`, and `SetSecurityInfo` inheritance logic; they define most real compatibility outcomes.

## `sources/gaming/wine/dlls/advapi32/service.c`

- **Purpose:** Implements service-control-manager-facing `advapi32` APIs, mostly via RPC to `svcctl` endpoints, with A/W conversion wrappers and exception-to-Win32 error mapping.
- **Important symbols/configuration:**
  - RPC exception handling: `rpc_filter()`, `map_exception_code()`.
  - Lock APIs: `LockServiceDatabase()`, `UnlockServiceDatabase()` call `svcctl_*`.
  - Service enumeration: `EnumServicesStatus*`, `EnumServicesStatusExA()` convert/pack W data into caller buffers.
  - Name conversion APIs: `GetServiceKeyNameA()`, `GetServiceDisplayNameA()` thunk through W versions.
  - RPC binding helpers: `rpc_wstr_bind()`, `rpc_cstr_bind()`, plus generated bind/unbind callbacks for MIDL handles.
  - MIDL allocators: `MIDL_user_allocate/free`.
- **Dependencies:** `svcctl` RPC client stubs, `winsvc`, RPC runtime (`RpcStringBindingCompose*`, `RpcBindingFromStringBinding*`), Wine exception macros.
- **Integration role:** Client-side bridge from app API calls into Wine services infrastructure (`services.exe` RPC server).
- **Risks / gaps:**
  - Several APIs are stubbed (`QueryServiceLockStatus*`, `EnumDependentServicesA`, etc.).
  - Buffer size/accounting in ANSI conversion paths is complex; potential truncation/error-path divergence is a common compatibility hotspot.
  - Some return-value quirks intentionally mimic Windows bugs (e.g., buffer length behavior comments), so refactors must preserve them.
- **Study notes:** Understand two-stage enumeration pattern (`EnumServicesStatusExW` sizing then fill) and pointer packing; this pattern recurs in SCM APIs and is error-prone.

## `sources/gaming/wine/dlls/advapi32/svcctl.idl`

- **Purpose:** Thin IDL shim to build `advapi32` client bindings from shared Wine service-control IDL.
- **Important symbols/configuration:**
  - `#pragma makedep client` indicates client-side generation dependency behavior.
  - Includes `wine/svcctl.idl` as authoritative interface definition.
- **Dependencies:** Wine IDL toolchain and shared `wine/svcctl.idl`.
- **Integration role:** Ensures this DLL links against/generated with the correct RPC client interface for SCM operations used in `service.c`.
- **Risks / gaps:** Minimal logic here; drift risk is mostly interface-version mismatch with shared IDL if changed elsewhere.
- **Study notes:** Treat as build plumbing; real behavior lives in generated stubs and `service.c`.

## `sources/gaming/wine/dlls/advapi32/wmi.c`

- **Purpose:** Exposes WMI-related `advapi32` entry points, currently mostly placeholder implementations.
- **Important symbols/configuration:**
  - Implements `WmiExecuteMethod*`, `WmiQueryAllData*`, `WmiSetSingleInstance*`, `WmiSetSingleItem*`, notification registration, MOF enumeration, etc.
  - Most functions log `FIXME` and return `ERROR_CALL_NOT_IMPLEMENTED`.
  - `WmiOpenBlock()` currently returns `ERROR_SUCCESS` despite being stub-like.
- **Dependencies:** WMI headers (`wmistr.h`, `wmium.h`), core Win32/Wine headers, `advapi32_misc.h`.
- **Integration role:** ABI surface presence for applications expecting these exports, but functional WMI behavior is largely absent.
- **Risks / gaps:**
  - Near-total stub coverage means feature-level incompatibility for apps relying on WMI data/method execution.
  - Inconsistent success/failure semantics (`WmiOpenBlock` success vs other NI responses) may cause confusing downstream failures.
- **Study notes:** Categorize this file as “API presence first, behavior pending.” Any app bug involving WMI calls should assume missing implementation before deeper investigation.

