# Research: sources/gaming/proton/lsteamclient/winISteamGameServerStats.c

Source group: `group-017975-6579f2c00043`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/winISteamGameServer.c`

- **Purpose:** Auto-generated Wine/Proton bridge for multiple `ISteamGameServer` interface versions (`SteamGameServer002` through `015`), converting Windows-side `thiscall` ABI calls into unified backend calls via `STEAMCLIENT_CALL`.
- **Important symbols/config:** `DEFINE_THISCALL_WRAPPER`, per-method `*_params` structs, `STEAMCLIENT_CALL(...)`, `__ASM_VTABLE(...)`, `DEFINE_RTTI_DATA0(...)`, `create_winISteamGameServer_*`, and `init_winISteamGameServer_rtti` gated by `__x86_64__ || __aarch64__`.
- **Dependencies:** `steamclient_private.h`, Wine debug channel macros, shared wrapper/runtime helpers (`alloc_mem_for_iface`, `alloc_vtable`), Steam types (`CSteamID`, `SteamIPAddress_t`, `SteamNetworkingIdentity_144`), and Windows API pointer/string probe `IsBadStringPtrA`.
- **Integration role:** This is a compatibility shim layer between Windows game binaries and Proton’s underlying Steam client interface dispatch. It preserves per-version method order/signatures with exact vtable layouts and wrapper stack-size declarations.
- **API evolution captured in-file:**  
  - Older server APIs (`002/003`) use legacy connect/status methods.  
  - Mid versions (`004`–`010`) add auth/session/license/group/public-IP/reputation/gameplay APIs.  
  - Newer versions (`011`–`015`) shift to init/config-first server model with richer metadata, packet IO, clan compatibility, and deprecations.  
  - Signature drift is explicit (for example `LogOn` forms, `GetPublicIP` return type changes, `GetAuthSessionTicket` extra identity arg in `015`).
- **Risks:** ABI breakage if wrapper byte counts, vtable order, or method signatures diverge from Steam headers; deprecation coexistence can cause wrong-call-site binding if interface versioning is mishandled; `IsBadStringPtrA` is weak as safety validation and can hide deeper ownership/lifetime issues.
- **Study notes:** Treat this file as generated ABI contract, not logic. For debugging behavior, trace into `STEAMCLIENT_CALL` dispatch and generated `*_params` definitions. When auditing regressions, verify per-version vtable entry count/order first.

## `sources/gaming/proton/lsteamclient/winISteamGameServerStats.c`

- **Purpose:** Auto-generated bridge for `ISteamGameServerStats` version `SteamGameServerStats001`.
- **Important symbols/config:** Wrappers for user stat/achievement read-write flow (`RequestUserStats`, `GetUserStat` int/float overloads, `SetUserStat` int/float, `StoreUserStats`), plus vtable/RTTI creators and `init_winISteamGameServerStats_rtti` architecture gate.
- **Dependencies:** Same wrapper framework (`steamclient_private.h`, `STEAMCLIENT_CALL`, `w_iface/u_iface`, alloc helpers), Steam ID types, and `IsBadStringPtrA` for stat/achievement name pointers.
- **Integration role:** Enables Windows game server binaries to invoke Steam backend stat APIs through Proton with correct calling convention and method slot mapping.
- **Risks:** Overload ordering is critical (`GetUserStat_2` and `SetUserStat_2` positions matter); pointer-based outputs (`pData`, `pbAchieved`) rely on caller-valid memory; string-pointer probes do not guarantee semantic validity.
- **Study notes:** Focus on async call-result IDs (`uint64_t` returns from request/store) and method order in the vtable, since those are common interop failure points.

## `sources/gaming/proton/lsteamclient/winISteamGameStats.c`

- **Purpose:** Auto-generated bridge for `ISteamGameStats` version `SteamGameStats001`, covering session/row-based telemetry submission.
- **Important symbols/config:** Session lifecycle (`GetNewSession`, `EndSession`), attribute writers (int/string/float/int64 for session and rows), row commit APIs, vtable/RTTI setup, and arch-gated RTTI init.
- **Dependencies:** Shared steamclient wrapper infrastructure, `CSteamID`-adjacent Steam types for this module’s IDs and handles, `IsBadStringPtrA` for attribute/table names and string payloads.
- **Integration role:** Acts as transport-facing adapter for game stats ingestion APIs from Windows ABI into Proton’s internal Steam dispatch path.
- **Risks:** Typo-preserved symbol `AddRowAtributeString` indicates strict adherence to upstream naming; changing it would break ABI/vtable slot expectations. Wrong ID lifecycle usage (`sessionID`/`rowID`) is not checked here and must be handled upstream.
- **Study notes:** This layer is pass-through only; correctness depends on call sequencing by the caller and backend implementation behind `STEAMCLIENT_CALL`. Use it to confirm signature/slot compatibility, not business rules.

