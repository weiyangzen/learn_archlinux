# Research: sources/gaming/proton/lsteamclient/cppISteamHTMLSurface_STEAMHTMLSURFACE_INTERFACE_VERSION_005.cpp

Source group: `group-017952-c8ded91ba1af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/cppISteamGameServer_SteamGameServer015.cpp`
- **Purpose:** Auto-generated thunk layer that forwards `ISteamGameServer` v015 calls from Proton/Wine-side call frames (`void *args`) into native Unix Steam client interface methods.
- **Important symbols/configuration:** Repeated wrapper pattern `ISteamGameServer_SteamGameServer015_*`; optional `wow64_*` variants under `#if defined(__x86_64__) || defined(__aarch64__)`; every wrapper casts `params->u_iface` to `u_ISteamGameServer_SteamGameServer015*`, invokes a method, writes return into `params->_ret` (or `*params->_ret` for struct returns), then returns `0` (`NTSTATUS`).
- **Dependencies:** `unix_private.h`; generated param structs and Unix interface structs; Steamworks types embedded in signatures (SteamID, auth tickets, app IDs).
- **Integration role:** ABI bridge between Windows game binaries and Unix Steam backend for server lifecycle, auth/session verification, server metadata, packet I/O, and deprecated compatibility endpoints.
- **Risks:** ABI/struct-layout drift breaks marshalling; `NTSTATUS` always success can hide transport/marshalling failures; pointer output paths (`*params->_ret`) are sensitive to caller-provided storage; deprecated methods still exposed can preserve legacy behavior bugs.
- **Study notes:** High-value audit points are auth/session functions (`BeginAuthSession`, `GetAuthSessionTicket`) and packet paths (`HandleIncomingPacket`, `GetNextOutgoingPacket`), since they combine binary buffers with cross-ABI boundaries.

## `sources/gaming/proton/lsteamclient/cppISteamGameStats_SteamGameStats001.cpp`
- **Purpose:** Auto-generated bridge for `ISteamGameStats` v001 session and row-stat APIs.
- **Important symbols/configuration:** Wrappers for session lifecycle (`GetNewSession`, `EndSession`), session attributes (int/string/float/int64), row creation/commit, row attributes; `wow64_*` copies gated on 64-bit host arch; typo-preserving API symbol `AddRowAtributeString` (single “t”) is forwarded as-is.
- **Dependencies:** `unix_private.h`; generated params structs; `u_ISteamGameStats_SteamGameStats001` interface.
- **Integration role:** Converts Win-call ABI to native Steam stats backend calls for telemetry persistence in Proton titles.
- **Risks:** Name typo in method contract can trip manual consumers/tools; all wrappers return `NTSTATUS 0` regardless of backend result location, so only `_ret` carries operation failure; heavy string/ID passing depends fully on generated struct correctness.
- **Study notes:** Verify consistency of 64-bit counters (`Int64` methods) and row/session ID ownership across caller/callee boundaries.

## `sources/gaming/proton/lsteamclient/cppISteamHTMLSurface_STEAMHTMLSURFACE_INTERFACE_VERSION_001.cpp`
- **Purpose:** Base thunk layer for `ISteamHTMLSurface` interface v001.
- **Important symbols/configuration:** Standard wrapper/wow64 pattern; path-sensitive methods perform conversion (`steamclient_dos_to_unix_path` for `LoadURL`, `steamclient_dos_to_unix_path_array` / `wow64_steamclient_dos_to_unix_path_array` for file dialog response); key events translate via `manual_convert_nNativeKeyCode`.
- **Dependencies:** `unix_private.h`; conversion helpers (`steamclient_*`, `manual_convert_nNativeKeyCode`); generated params/interface types.
- **Integration role:** Bridges embedded browser control/input operations (navigation, mouse/keyboard, clipboard, find, request gating/dialog responses) from Windows callers to Unix Steam HTML subsystem.
- **Risks:** Path conversion/freeing must stay paired to avoid leaks/use-after-free; keycode conversion inaccuracies can cause input bugs; ABI mismatch between normal and wow64 path-array conversion is a fragile edge.
- **Study notes:** This version is baseline feature set before cookie/zoom/background/DPI/devtools additions in later versions.

## `sources/gaming/proton/lsteamclient/cppISteamHTMLSurface_STEAMHTMLSURFACE_INTERFACE_VERSION_002.cpp`
- **Purpose:** v002 HTMLSurface thunk set, mostly same as v001 with incremental API growth.
- **Important symbols/configuration:** Adds wrappers for `SetCookie` and `SetPageScaleFactor`; retains `LoadURL` DOS→Unix path conversion and keycode conversion logic; same wow64 duplication model.
- **Dependencies:** Same as v001 plus additional cookie/page-scale params structs.
- **Integration role:** Extends browser bridge to support cookie injection and zoom scaling while preserving earlier control/input operations.
- **Risks:** Cookie parameter handling (`hostname/key/value/path/expires/secure/httpOnly`) is security-sensitive; wrong marshalling here can affect auth/session behavior in embedded web flows.
- **Study notes:** Compare against v001 to isolate true API deltas; useful when debugging versioned interface negotiation.

## `sources/gaming/proton/lsteamclient/cppISteamHTMLSurface_STEAMHTMLSURFACE_INTERFACE_VERSION_003.cpp`
- **Purpose:** v003 HTMLSurface thunk layer continuing additive evolution.
- **Important symbols/configuration:** Adds `SetBackgroundMode` on top of v002 API surface; keeps identical forwarding structure, path conversion, keycode conversion, and wow64 variants.
- **Dependencies:** Same helper stack from prior versions.
- **Integration role:** Enables embedded browser background-mode control (likely performance/visibility behavior) through Proton’s ABI bridge.
- **Risks:** Behavior differences across versions can be subtle because wrappers are near-identical; incorrect interface version binding can silently drop expected functionality.
- **Study notes:** Version-diff review is efficient here: only newly introduced wrapper(s) typically matter for regressions.

## `sources/gaming/proton/lsteamclient/cppISteamHTMLSurface_STEAMHTMLSURFACE_INTERFACE_VERSION_004.cpp`
- **Purpose:** v004 HTMLSurface wrapper file with another additive method.
- **Important symbols/configuration:** Adds `SetDPIScalingFactor`; otherwise mirrors v003 layout and helper usage.
- **Dependencies:** Same generated infrastructure and conversion helpers.
- **Integration role:** Provides DPI scaling control passthrough for embedded browser rendering/input alignment in mixed-DPI environments.
- **Risks:** DPI scaling mismatches can produce coordinate/input drift (mouse position vs rendered content) even if wrapper code is simple; wow64 parity must remain exact.
- **Study notes:** When triaging UI misalignment bugs, inspect this version boundary and host architecture path (`normal` vs `wow64` wrapper).

## `sources/gaming/proton/lsteamclient/cppISteamHTMLSurface_STEAMHTMLSURFACE_INTERFACE_VERSION_005.cpp`
- **Purpose:** v005 HTMLSurface bridge with latest additions in this group.
- **Important symbols/configuration:** Adds `OpenDeveloperTools`; `KeyDown` signature changes to include `bIsSystemKey` and wrapper forwards it; retains prior methods including cookie, page scale, background mode, DPI scaling.
- **Dependencies:** Same core helper/util stack; updated generated param structs for changed `KeyDown`.
- **Integration role:** Exposes richer embedded-browser debugging and more accurate keyboard event semantics to Windows-side callers under Proton.
- **Risks:** `KeyDown` ABI/signature change is a major compatibility edge across versions; wrong interface-version selection can corrupt call frames or lose system-key behavior; devtools exposure may have security/policy implications depending on caller context.
- **Study notes:** For keyboard regressions, check whether caller binds v004 vs v005 and whether `bIsSystemKey` semantics are expected by the downstream HTML engine.

