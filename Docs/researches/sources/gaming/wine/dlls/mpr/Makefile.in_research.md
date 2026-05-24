# Research: sources/gaming/wine/dlls/mpr/Makefile.in

Source group: `group-019041-368436a966e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mpr/Makefile.in`
- **Purpose:** Build definition for Wine’s `mpr.dll` (Multiprotocol Router).
- **Important symbols/config:** `MODULE = mpr.dll`, `IMPORTLIB = mpr`, imports `user32` + `advapi32`, version metadata, source list.
- **Dependencies:** Ties linker/runtime deps to Win32 UI + registry/security APIs via imported DLLs.
- **Integration role:** Assembles all MPR units (`wnet`, `pwcache`, `nps`, etc.) into one exported DLL.
- **Risks:** Build config is straightforward; correctness risk mainly comes from included source behavior, not this file.
- **Study notes:** Use this as the entry map for which C files implement which API areas.

## `sources/gaming/wine/dlls/mpr/auth.c`
- **Purpose:** Implements MPR auth/logon API surface (`WNetLogon*`, `WNetLogoff*`, `WNetVerifyPassword*`).
- **Important symbols/config:** All exposed A/W functions are stubs; each logs `FIXME`, sets `LastError` to `WN_NO_NETWORK`, returns `WN_NO_NETWORK`.
- **Dependencies:** `winnetwk.h` error codes and Wine debug macros.
- **Integration role:** Satisfies export contract from `mpr.spec` while signaling unimplemented behavior.
- **Risks:** Apps expecting actual logon/password verification may hard-fail; behavior is intentionally pessimistic.
- **Study notes:** Good indicator of incomplete legacy API coverage in Wine MPR.

## `sources/gaming/wine/dlls/mpr/mpr.rc`
- **Purpose:** Resource script for MPR UI strings/dialogs.
- **Important symbols/config:** `IDS_ENTIRENETWORK` string and `IDD_PROXYDLG` (“Enter Network Password”) dialog with username/password fields and “Save this password (insecure)” checkbox.
- **Dependencies:** `mprres.h` IDs; Win32 resource compiler.
- **Integration role:** Backing UI used by `NPSAuthenticationDialogA` in `nps.c`.
- **Risks:** Copy explicitly labels saved password option as insecure; UI text hardcoded English here.
- **Study notes:** Connect this dialog layout with dialog proc logic in `NPS_ProxyPasswordDialog`.

## `sources/gaming/wine/dlls/mpr/mpr.spec`
- **Purpose:** Defines exported ABI for `mpr.dll` (ordinals + named exports + calling conventions).
- **Important symbols/config:** Many entries are `stub`; core WNet/NPS/Pwd functions mapped to implementations in `wnet.c`, `nps.c`, `pwcache.c`, etc.
- **Dependencies:** Must match function signatures/calling conventions expected by Windows apps.
- **Integration role:** Primary contract layer between Wine and consumers of `mpr.dll`.
- **Risks:** Stubbed exports preserve load-time compatibility but can cause runtime feature gaps; signature drift here would be high-impact ABI breakage.
- **Study notes:** Use as the canonical coverage checklist when auditing implementation completeness.

## `sources/gaming/wine/dlls/mpr/mpr_main.c`
- **Purpose:** DLL lifecycle + undocumented helper exports.
- **Important symbols/config:** `MPR_Alloc`, `MPR_ReAlloc`, `MPR_Free` wrappers; `_MPR_25` stub; `DllMain` calls `wnetInit` on attach and `wnetFree` on detach.
- **Dependencies:** CRT allocation functions and private `wnetpriv.h`.
- **Integration role:** Initializes/frees global provider table that powers most WNet operations.
- **Risks:** Comment notes heap strategy is not ideal (“should use a private heap”); lifecycle correctness depends on `wnetInit/wnetFree`.
- **Study notes:** Critical startup path for provider discovery.

## `sources/gaming/wine/dlls/mpr/mprres.h`
- **Purpose:** Resource ID definitions shared between `.rc` and C code.
- **Important symbols/config:** IDs for `IDD_PROXYDLG` and its controls (`IDC_USERNAME`, `IDC_PASSWORD`, etc.), plus `IDS_ENTIRENETWORK`.
- **Dependencies:** `windef.h`, `winuser.h`.
- **Integration role:** Keeps resource/control IDs stable across UI and dialog handlers.
- **Risks:** Low; incorrect IDs would break dialog wiring.
- **Study notes:** Reference when tracing `GetDlgItem` calls in `nps.c`.

## `sources/gaming/wine/dlls/mpr/multinet.c`
- **Purpose:** Multinet helper API stubs.
- **Important symbols/config:** `MultinetGetConnectionPerformanceA/W` return `WN_NO_NETWORK`; `MultinetGetErrorTextA/W` log stub and return `0`.
- **Dependencies:** `winnetwk.h` + debug channel.
- **Integration role:** Minimal placeholder for MPR multinet exports.
- **Risks:** `GetErrorText*` returning `0` without setting meaningful error text may confuse callers expecting diagnostics.
- **Study notes:** Another incomplete API area; behavior is mostly non-functional.

## `sources/gaming/wine/dlls/mpr/netspi.h`
- **Purpose:** Private header for Network Provider Services (NPS), intentionally separated due conflicts with `npapi.h`.
- **Important symbols/config:** `AUTHDLGSTRUCTA`, notify enums/structs (`NOTIFYINFO`, `NOTIFYADDA`, etc.), NPS function prototypes, callback types.
- **Dependencies:** `windef.h`, `winnetwk.h`; comments note Win98-era semantics and A-only bias.
- **Integration role:** Internal contract for `nps.c` APIs.
- **Risks:** Duplicate macro block for `AUTHDLG_*` flags appears twice (maintenance smell); potential confusion mixing with Platform SDK headers.
- **Study notes:** Important for understanding old provider-notify API surface even when implementations are stubbed.

## `sources/gaming/wine/dlls/mpr/nps.c`
- **Purpose:** NPS API implementations + proxy auth dialog behavior.
- **Important symbols/config:** `NPS_ProxyPasswordDialog` handles `WM_INITDIALOG`/`IDOK`/`IDCANCEL`; `NPSAuthenticationDialogA` validates struct and opens `IDD_PROXYDLG`; many `NPS*` functions stub to `WN_NOT_SUPPORTED`; `Pwd*Status*` and `PwdChangePassword*` mostly return `WN_SUCCESS` with no real backend.
- **Dependencies:** `winuser`, `netspi.h`, `mprres.h`, Wine debug/error codes.
- **Integration role:** Provides UI-based credential prompt path and compatibility shims for legacy NPS/Pwd exports.
- **Risks:** Several functions report success without implementing real password/provider logic; may create false-positive success for callers.
- **Study notes:** Real behavior is concentrated in dialog flow; most other exports are placeholders.

## `sources/gaming/wine/dlls/mpr/pwcache.c`
- **Purpose:** Implements MPR password cache APIs.
- **Important symbols/config:** Registry key `HKCU\Software\Wine\Wine\Mpr\`; value naming scheme `X-%02X-<hex(resource)>`; functions `WNetCachePassword`, `WNetGetCachedPassword`, `WNetRemoveCachedPassword`, `WNetEnumCachedPasswords`.
- **Dependencies:** Win32 registry APIs, `PASSWORD_CACHE_ENTRY`/`ENUMPASSWORDPROC` types from `winnetwk`.
- **Integration role:** Supplies legacy cache semantics used by exported MPR cache APIs.
- **Risks:** Explicitly insecure design (plaintext-ish binary blobs in registry, enumerable by callback); comments call out malware risk. Also appears to miss `RegCloseKey` in `WNetRemoveCachedPassword` (handle leak).
- **Study notes:** Security behavior is intentionally weak for compatibility; high-priority audit target if hardening.

## `sources/gaming/wine/dlls/mpr/wnet.c`
- **Purpose:** Core MPR/WNet implementation: provider discovery, enumeration, connection management, metadata queries, and many wrappers.
- **Important symbols/config:** Global `providerTable`; provider loader `_tryLoadProvider` reads `HKLM\...\NetworkProvider\Order` and service `ProviderPath`/`Name`; enumerator model (`GLOBAL`, `PROVIDER`, `CONTEXT`, `CONNECTED`, `REMEMBERED`); thunk helpers between A/W `NETRESOURCE`; connection path via `wnet_use_connection`; remembered connections in `HKCU\Network\<DriveLetter>`; remote drive resolution via mount manager IOCTL.
- **Dependencies:** `npapi.h` provider callbacks (`NPGetCaps`, `NPOpenEnum`, etc.), registry APIs, `user32`, `mountmgr` IOCTL interface, wide/ANSI conversion APIs.
- **Integration role:** Main operational engine of `mpr.dll`; most non-stub exports route here.
- **Risks:** Large mixed-coverage file with many stubs and `FIXME`s; global provider state is effectively unsynchronized (commented assumption about initialization/threading); complex buffer/thunk code is error-prone; behavior may diverge from Windows in edge cases.
- **Study notes:** Key flows to study first: `wnetInit` provider loading, `WNetOpenEnum*` + `WNetEnumResource*`, `WNetUseConnection*`, `WNetCancelConnection2W`, and remembered connection registry handling.

## `sources/gaming/wine/dlls/mpr/wnetpriv.h`
- **Purpose:** Private declarations for WNet module lifecycle.
- **Important symbols/config:** `wnetInit(HINSTANCE)` and `wnetFree(void)`.
- **Dependencies:** Consumed by `mpr_main.c` and implemented in `wnet.c`.
- **Integration role:** Minimal bridge linking DLL entrypoint to provider-table initialization/cleanup.
- **Risks:** Low; correctness depends on matching implementation semantics.
- **Study notes:** Tiny but central to init ordering of the whole module.

