# Research: sources/gaming/wine/dlls/jsproxy/jsproxy.spec

Source group: `group-018942-989b49a142ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/jsproxy/Makefile.in`
- **Purpose:** Build definition for `jsproxy.dll` and its import library `jsproxy`.
- **Important configuration:**  
  - `MODULE = jsproxy.dll`  
  - `IMPORTLIB = jsproxy`  
  - `SOURCES = main.c, rsrc.rc`
  - `IMPORTS = uuid oleaut32 ole32 ws2_32` (COM/OLE + Winsock runtime deps).
- **Dependencies:** Links against COM/OLE and networking libs needed by script engine hosting and DNS resolution.
- **Integration role:** Registers this DLL in Wine’s build graph and ensures PAC utility JS (`rsrc.rc`) is compiled into resources.
- **Risks/study notes:** Any missing import here will fail link/runtime dispatch paths in `main.c` (ActiveScript, BSTR/VARIANT, socket APIs).

## `sources/gaming/wine/dlls/jsproxy/jsproxy.spec`
- **Purpose:** Export table for the DLL’s WinInet auto-proxy entrypoints.
- **Important symbols:**  
  - `InternetInitializeAutoProxyDll` -> `JSPROXY_InternetInitializeAutoProxyDll`  
  - `InternetDeInitializeAutoProxyDll`  
  - `InternetGetProxyInfo`
  - `...Ex` variants are `stub`.
- **Dependencies:** ABI compatibility with callers expecting these ordinal/stdcall exports.
- **Integration role:** Connects external WinInet-style API calls to implementations in `main.c`.
- **Risks/study notes:** `Ex` APIs are unimplemented; software requiring those may fail or degrade behavior.

## `sources/gaming/wine/dlls/jsproxy/main.c`
- **Purpose:** Core PAC execution engine wrapper: load PAC script, host JScript ActiveScript, call `FindProxyForURL`, return proxy string.
- **Important symbols/configuration:**  
  - Global state: `global_script->text`, protected by `cs_jsproxy`.  
  - Entry points: `JSPROXY_InternetInitializeAutoProxyDll`, `InternetDeInitializeAutoProxyDll`, `InternetGetProxyInfo`.  
  - Helpers: `load_script`, `run_script`, `include_pac_utils`, `dns_resolve`, `strdupAW/strdupWA`.  
  - COM host shims: custom `IDispatchEx` (`global_dispex`) exposing `dns_resolve`, and `IActiveScriptSite` (`script_site`).
- **Dependencies:** Win32 file APIs, NLS conversion, COM (`IActiveScript`, `IActiveScriptParse`), OLE automation (`BSTR/VARIANT`), Winsock `getaddrinfo`.
- **Integration role:** Bridges WinInet proxy API requests to JS PAC evaluation; prepends built-in PAC helper JS (`pac.js` resource) before executing caller script.
- **Risks:**  
  - Single global PAC script: process-wide mutable state; no per-session isolation.  
  - Many COM interface methods return `E_NOTIMPL`; only minimal host behavior is implemented.  
  - `dns_resolve` only returns IPv4 (`AF_INET`), potentially mismatching IPv6 environments.  
  - `callbacks` parameter is explicitly unsupported (`FIXME`), reducing compatibility.
- **Study notes:** Focus on call flow `InternetInitialize...` -> store script -> `InternetGetProxyInfo` -> `run_script`; and resource injection path `include_pac_utils()`.

## `sources/gaming/wine/dlls/jsproxy/pac.js`
- **Purpose:** PAC standard helper function library injected before user PAC code.
- **Important symbols:** `myIpAddress`, `dnsResolve`, `dnsDomainIs`, `isInNet`, `shExpMatch`, `weekdayRange`, `dateRange`, `timeRange`, etc.
- **Dependencies:** Relies on host-provided native `dns_resolve()` function (from `main.c` via `global_funcs` object).
- **Integration role:** Provides expected Mozilla-style PAC helpers so only `FindProxyForURL` must be supplied by loaded PAC script.
- **Risks:**  
  - Date/time helpers are complex and edge-case sensitive (`GMT` handling, argument overloading).  
  - `isInNet` and conversions assume IPv4 dotted quad semantics.
- **Study notes:** This file is resource-embedded and concatenated before runtime PAC text, so helper behavior affects all scripts globally.

## `sources/gaming/wine/dlls/jsproxy/rsrc.rc`
- **Purpose:** Resource script embedding `pac.js` into the DLL.
- **Important configuration:** `pac.js 40 "pac.js"` and `@makedep: pac.js` for build dependency tracking.
- **Dependencies:** Resource type/id `40` is hardcoded and matched in `main.c` (`FindResourceW(..., (LPCWSTR)40)`).
- **Integration role:** Enables runtime retrieval of PAC utility JS via module resources.
- **Risks/study notes:** Resource ID/type coupling is implicit; changing `40` here without updating `main.c` breaks helper injection.

