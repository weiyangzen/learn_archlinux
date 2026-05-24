# Research: sources/gaming/wine/dlls/kernelbase/security.c

Source group: `group-018965-168fe94318c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernelbase/registry.c`

- **Purpose:** Implements a large portion of Win32 registry APIs in Wine `kernelbase`, including key/value CRUD, enumeration, security operations, MUI string loading, perf data queries, computer-name registry plumbing, and `SHReg*` helpers.
- **Important symbols/configuration:** `root_key_names[]`, `special_root_keys[]`, `cache_disabled[]` (predefined HKEY mapping/cache); WOW64 path helpers (`is_wow6432node`, `open_wow6432node`, `open_key`, `create_key`); perf-path handling (`is_perf_key`, `query_perf_data`, provider loader); MUI cache (`reg_mui_cs`, `reg_mui_cache`, `REG_MUI_CACHE_SIZE`); Win9x compatibility branches via `is_version_nt()`.
- **Dependencies:** Heavy use of NT natives (`NtOpenKeyEx`, `NtCreateKey`, `NtQueryValueKey`, `NtEnumerateKey`, `NtNotifyChangeKey`, `NtSetSecurityObject`, etc.), RTL string conversion helpers, heap APIs, `LoadLibrary*`/`GetProcAddress` for perflib providers, and shell-style APIs (`SHReg*` family expectations).
- **Integration role:** Core compatibility layer translating Win32 registry behavior to Wine server/NT semantics, including subtle behavior emulation (ANSI/Unicode conversion, null-termination quirks, predefined-handle behavior, WOW64 redirection behavior).
- **Risks/quirks:** Multiple semi-stubs/stubs (`RegRestoreKeyW`, `RegOpenUserClassesRoot`, `RegLoadAppKey*`, several `SHReg*` operations); perf name/help data hardcoded (`FIXME` notes); recursive delete/copy logic is correctness-sensitive; mixed Win9x/NT branches can diverge from modern expectations; handle lifetime complexity in WOW64/open recursion.
- **Study notes:** Trace entry flow from public APIs (`RegOpenKeyEx*`, `RegCreateKeyEx*`, `RegQueryValueEx*`) into `open_key`/`create_key`; separately map perf special-hkey path (`HKEY_PERFORMANCE_*`); review MUI cache lock discipline and eviction counter logic.

## `sources/gaming/wine/dlls/kernelbase/security.c`

- **Purpose:** Implements security/token/SID/ACL/security-descriptor APIs for `kernelbase`, mostly as wrappers over NT/RTL security primitives, plus well-known SID construction logic.
- **Important symbols/configuration:** `WellKnownSids[]` and `WellKnownRids[]` tables drive `CreateWellKnownSid`; `debugstr_sid()` for SID tracing; `open_file()` helper for file-security APIs; token helpers (`CheckTokenMembership`, `CreateRestrictedToken`, `DuplicateTokenEx`).
- **Dependencies:** NT natives (`NtQueryInformationToken`, `NtAdjustPrivilegesToken`, `NtSetSecurityObject`, `NtAccessCheck`, etc.), RTL SID/ACL/security-descriptor routines (`Rtl*` family), and Win32 token/file handle APIs.
- **Integration role:** Provides the contract many subsystems rely on for access checks, impersonation, ACL editing, and SID generation, while translating NTSTATUS to Win32 errors (`set_ntstatus` pattern).
- **Risks/quirks:** Several APIs are stubs or semi-stubs returning success (`SetPrivateObjectSecurity*`, multiple audit-alarm functions, `SetAclInformation`, signing-level API); `GetWindowsAccountDomainSid` is marked semi-stub and simplified; behavior mismatches may surface in software depending on deep Windows security semantics.
- **Study notes:** Focus on which functions are true wrappers vs custom logic; verify error semantics around token type checks and buffer sizing; catalog stubbed security/auditing calls if debugging app privilege issues.

## `sources/gaming/wine/dlls/kernelbase/string.c`

- **Purpose:** Implements many legacy Win32/Shlwapi string helpers (compare/search/copy/trim/case conversion/parse/resource string load) for ANSI/Unicode and DBCS-aware behavior.
- **Important symbols/configuration:** `char_compare()` centralizes DBCS-aware char compare; `KERNELBASE_lstrcpyn*`/`KERNELBASE_lstrlen*` include SEH page-fault guards; `StrToInt64Ex*` parsing logic with `STIF_SUPPORT_HEX`; `LoadStringA/W` and `SHLoadIndirectString` implement resource-string retrieval.
- **Dependencies:** NLS APIs (`CompareString*`, `LCMapStringW`, `MultiByteToWideChar`, `WideCharToMultiByte`), DBCS helpers (`IsDBCSLeadByte*`, `CharNextA/PrevA`), resource APIs (`FindResourceW`, `LoadResource`, `LockResource`), heap/local allocators.
- **Integration role:** Supplies compatibility string semantics used broadly across Wine DLLs and Windows apps, especially around locale-sensitive comparisons and old shell utility routines.
- **Risks/quirks:** Subtle locale/DBCS behaviors can diverge from native Windows; some functions intentionally preserve historical oddities (`LoadStringW` `buflen==0` pointer behavior, `StrCmpLogicalW` simplistic numeric parsing); ANSI conversion paths may truncate/transform unexpectedly in multibyte edge cases.
- **Study notes:** When debugging app text behavior, check whether code path uses `CompareString*` vs raw CRT functions; pay special attention to DBCS iteration (`CharNextA`) and case-insensitive operations that depend on current thread locale.

