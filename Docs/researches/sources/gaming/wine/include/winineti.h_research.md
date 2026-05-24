# Research: sources/gaming/wine/include/winineti.h

Source group: `group-019966-6b9c4163f2fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/wininet.h`
- **Purpose:** Primary WinINet public header for Wine compatibility; defines handles, constants, structs, callbacks, and API prototypes for URL parsing, HTTP/FTP/Gopher, cache, cookies, proxy, autodial, and security.
- **Important symbols/config:** `HINTERNET`, `INTERNET_FLAG_*`, `INTERNET_OPTION_*`, `HTTP_QUERY_*`, `HTTP_STATUS_*`, `ERROR_INTERNET_*`, A/W structures (`URL_COMPONENTS`, `INTERNET_BUFFERS`, cache/cookie/proxy structs), async callback model (`INTERNET_STATUS_CALLBACK`).
- **Dependencies:** Core Win32 types/macros (`DWORD`, `FILETIME`, `WINAPI`, `TEXT`, `DECL_WINELIB_TYPE_AW`, `WINELIB_NAME_AW`) and related headers that define those.
- **Integration role:** Contract surface for `wininet.dll` implementation and for apps expecting Windows WinINet ABI/values; heavily relied on by higher-level networking code.
- **Risks:** Very large constant surface means numeric drift risk; legacy protocols (Gopher/FTP/dial-up) are easy to under-test; ANSI/Unicode pair consistency is critical; security-related ignore flags can weaken behavior if misused.
- **Study notes:** Verify flag/value parity against Windows behavior first; track callback/async semantics and handle hierarchy (`InternetOpen` → `InternetConnect` → request/file handles); confirm cache and cookie APIs for memory ownership and buffer sizing.

## `sources/gaming/wine/include/winineti.h`
- **Purpose:** Internal/extended WinINet declarations not in the main public header, especially cache configuration and security helper APIs.
- **Important symbols/config:** `INTERNET_CACHE_CONFIG_INFO(A/W)`, `WININET_SYNC_MODE`, `CACHE_CONFIG_*_FC` flags, extra `ERROR_INTERNET_*` codes, `Get/SetUrlCacheConfigInfo`, `InternetGetSecurityInfoByURL`.
- **Dependencies:** Includes `<schannel.h>` and `<sspi.h>` for certificate/security context types; depends on `INTERNET_ERROR_BASE` and WinINet types.
- **Integration role:** Bridges WinINet with TLS/cert inspection and cache container configuration behavior expected by IE-era APIs.
- **Risks:** Variable-length union layout (`ANYSIZE_ARRAY`) is ABI-sensitive; A/W struct packing mismatches can break callers; internal APIs may vary across Windows versions.
- **Study notes:** Treat as ABI-critical extension header; validate structure size/offsets and error code alignment with `wininet.h`.

## `sources/gaming/wine/include/winioctl.h`
- **Purpose:** Defines device I/O control code construction (`CTL_CODE`) and large sets of FSCTL/IOCTL constants plus storage/disk/filesystem data structures.
- **Important symbols/config:** `CTL_CODE`, `FILE_DEVICE_*`, `METHOD_*`, access flags, `FSCTL_*`, `IOCTL_STORAGE_*`, `IOCTL_DISK_*`, partition/media constants, geometry/layout structs (`DISK_GEOMETRY`, `PARTITION_INFORMATION`, etc.).
- **Dependencies:** Requires base NT/Win32 types and file-access macros (`FILE_READ_DATA`, `FILE_WRITE_DATA`), GUID support when `DEFINE_GUID` is set.
- **Integration role:** Shared contract between user-mode callers (`DeviceIoControl`) and kernel/driver emulation layers; central for filesystem, disk, pipe, and storage behavior.
- **Risks:** Incorrect IOCTL numeric values or method/access bits break interoperability; many variable-length structs (`[1]` tails) are easy to misuse; one visible macro line appears truncated (`IOCTL_AVIO_MODIFY_STREAM`), which would cause compile issues if present as-is.
- **Study notes:** Prioritize verification of heavily used IOCTL families (disk/storage/fsctl); audit struct packing and tail-array handling in call sites.

## `sources/gaming/wine/include/winldap.h`
- **Purpose:** WinLDAP API header exposing LDAP result codes, options, structures, controls, and broad A/W function prototypes for bind/search/modify/control flows.
- **Important symbols/config:** `LDAP_RETCODE` enum, `LDAP`/`LDAPMessage`/`LDAPControl`/`LDAPMod` structs, `LDAP_OPT_*`, auth constants (`LDAP_AUTH_*`), controls OIDs (paging/sort/VLV), many sync/async API variants.
- **Dependencies:** Includes `windef.h` and `schnlsp.h`; uses security cert types (`CERT_CONTEXT`, `SecPkgContext_*`) and Wine deallocation annotations/macros.
- **Integration role:** Compatibility layer for Windows LDAP client behavior (including TLS/SSPI options) used by directory/authentication-dependent applications.
- **Risks:** Memory ownership is complex (`ldap_memfree`, `ldap_value_free`, `ldap_msgfree`); duplicated declaration (`ldap_result2error` appears twice) can hide maintenance drift; UTF-8/UTF-16 conversion correctness is critical.
- **Study notes:** Map each API to allocation/free contract; separate legacy simple bind from SASL/TLS paths; validate option handling for security-sensitive flags.

## `sources/gaming/wine/include/winnetwk.h`
- **Purpose:** Windows network provider (WNet) API declarations for connection management, browsing/enumeration, dialogs, universal naming, and status/error mappings.
- **Important symbols/config:** `NETRESOURCE(A/W)`, `CONNECTDLGSTRUCT`, `DISCDLGSTRUCT`, `WNetAddConnection*`, `WNetOpenEnum/WNetEnumResource`, `WNetGetUniversalName`, `WN_*` status mappings, provider type constants (`WNNC_NET_*`).
- **Dependencies:** Win32 GUI and base types (`HWND`, `HANDLE`, `DWORD`, `LPWSTR/LPSTR`), plus Wine A/W mapping macros.
- **Integration role:** Interface between apps/shell components and network redirector/provider subsystem semantics.
- **Risks:** Old password cache APIs are legacy-sensitive (`WNetEnumCachedPasswords` etc.); provider-dependent behaviors can vary; many functions require careful buffer-size retry patterns (`ERROR_MORE_DATA`).
- **Study notes:** Focus on enum/connect/disconnect paths first; validate Windows error-code compatibility and remembered-connection semantics.

## `sources/gaming/wine/include/winnls.h`
- **Purpose:** Main National Language Support header for locale, code page, calendar, normalization, collation, string conversion/mapping, MUI, and geographic APIs.
- **Important symbols/config:** Massive `LOCALE_*`, `CAL_*`, `CP_*`, `LCMAP_*`, `NORM_*`, `MUI_*` constants; key structs (`CPINFOEX`, `NUMBERFMT`, `CURRENCYFMT`, `NLSVERSIONINFO`); callback typedefs; core APIs like `GetLocaleInfoEx`, `LCMapStringEx`, `MultiByteToWideChar`, `NormalizeString`.
- **Dependencies:** Core Win32 types plus normalize API export macro (`WINNORMALIZEAPI`), Unicode/text macros, callback signatures.
- **Integration role:** Foundational cross-cutting contract used by kernel32/user32 and nearly all Unicode/locale-aware app code.
- **Risks:** Huge surface area with alias constants increases drift risk; locale-name/LCID dual model can create subtle behavior mismatches; conversion flags (`MB_ERR_INVALID_CHARS`, `WC_NO_BEST_FIT_CHARS`) are security/correctness sensitive.
- **Study notes:** Treat this as high-impact ABI header; prioritize Unicode conversion, collation, and locale-info APIs with strict flag behavior tests.

## `sources/gaming/wine/include/winnls32.h`
- **Purpose:** Small legacy IME/NLS32 API header for enabling/querying IME state and hotkey retrieval.
- **Important symbols/config:** `WINNLSGetIMEHotkey`, `WINNLSEnableIME`, `WINNLSGetEnableStatus`.
- **Dependencies:** Basic Win32 GUI/window types (`HWND`, `UINT`, `BOOL`).
- **Integration role:** Compatibility stubs for older applications expecting NLS32-era IME control entry points.
- **Risks:** Legacy-only APIs may have thin coverage and platform/version behavior differences.
- **Study notes:** Confirm whether implementations are functional vs stubs and how they map to modern IME subsystems.

## `sources/gaming/wine/include/winnt.rh`
- **Purpose:** Resource/header constants for NT language and sublanguage IDs, sort IDs, and `TEXT` macro behavior for resource compilation contexts.
- **Important symbols/config:** `TEXT`/`__TEXT` macro branch logic, `LANG_*`, `SUBLANG_*`, `SORT_*` definitions.
- **Dependencies:** Preprocessor configuration (`UNICODE`, `WINE_UNICODE_NATIVE`, compiler macros), no runtime code.
- **Integration role:** Provides canonical language identifiers used in resources, localization metadata, and locale-related APIs.
- **Risks:** Any constant mismatch affects resource lookup/localization; macro branch differences across toolchains can alter wide-string literal expansion.
- **Study notes:** Verify values against corresponding runtime headers to avoid split-brain locale IDs between `.rh` and C headers.

## `sources/gaming/wine/include/winperf.h`
- **Purpose:** Performance counter data format header (PerfMon): bitfield constants, perf data/object/counter/instance structs, and provider callback typedefs.
- **Important symbols/config:** `PERF_*` type/size/timer/display flags, `PERF_DATA_BLOCK`, `PERF_OBJECT_TYPE`, `PERF_COUNTER_DEFINITION`, `PERF_INSTANCE_DEFINITION`, `PM_*_PROC`.
- **Dependencies:** Win32 base/time types (`SYSTEMTIME`, `LARGE_INTEGER`, `LPWSTR`) and packing rules (`#pragma pack(push,8)`).
- **Integration role:** Shared binary schema for registry-based performance data (`HKEY_PERFORMANCE_DATA`) and collection providers.
- **Risks:** Struct alignment/packing errors corrupt parser interoperability; constants are duplicated in-file (maintenance drift hazard); 32/64-bit pointer/title fields require careful handling.
- **Study notes:** Validate packing and offsets first; test both WOW64 and native 64-bit consumers for counter definition parsing.

## `sources/gaming/wine/include/winppi.h`
- **Purpose:** GDI print pipeline/spool interfaces for EMF document/page operations via spool file handles.
- **Important symbols/config:** `GdiGetSpoolFileHandle`, `GdiStartDocEMF`/`GdiStartPageEMF`/`GdiPlayPageEMF`/`GdiEndPageEMF`/`GdiEndDocEMF`, page handle/count and devmode retrieval/reset functions.
- **Dependencies:** Printing/GDI types (`HANDLE`, `HDC`, `DOCINFOW`, `DEVMODEW`, `RECT`).
- **Integration role:** Boundary between print subsystem and EMF playback/rendering logic; enables page-wise spool processing.
- **Risks:** Handle lifecycle correctness is critical; page-type and devmode-per-page transitions can be stateful and fragile; newer header (2023) may have less ecosystem coverage.
- **Study notes:** Trace expected call sequence and ownership rules (`GetSpoolFileHandle`/`DeleteSpoolFileHandle`); verify behavior with multi-page and devmode-changing documents.

