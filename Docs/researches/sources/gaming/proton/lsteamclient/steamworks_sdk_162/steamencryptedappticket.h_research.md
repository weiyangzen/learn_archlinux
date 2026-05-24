# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_162/steamencryptedappticket.h

Source group: `group-018187-adc4da40321d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steam_api_flat.h`
- **Purpose:** Auto-generated flat C ABI for Steamworks interfaces, intended for FFI/language bindings rather than C++ virtual-interface use.
- **Important symbols/config:** `uint64_steamid` / `uint64_gameid` typedefs; `SteamAPI_ISteam*_*` wrapper naming; versioned accessors (`SteamAPI_SteamUser_v023`) plus inline unversioned helpers; very broad subsystem coverage (User, Friends, UGC, Networking, RemotePlay, Timeline, etc.).
- **Dependencies:** Pulls core interface/type definitions from `steam/steam_api.h`, `steam/isteamgameserver.h`, `steam/isteamgameserverstats.h` and transitive SDK headers.
- **Integration role:** Primary ABI surface for Proton/lsteamclient codegen and cross-language consumers that cannot use C++ interface binaries directly.
- **Risks:** ABI/version drift (function set + version strings), deprecated endpoints still exposed, handle/pointer lifetime mistakes, and async call misuse (`SteamAPICall_t` + callback plumbing) can cause subtle runtime failures.
- **Study notes:** Read by subsystem; track which calls are sync vs async; map flat functions back to canonical `ISteam*` methods for docs parity.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steam_api_internal.h`
- **Purpose:** Internal SDK glue for interface lookup/context caching, callback registration, and higher-level callback/call-result templates.
- **Important symbols/config:** `SteamInternal_*` interface find/create functions; `STEAM_DEFINE_*_INTERFACE_ACCESSOR` macros; callback macros (`_STEAM_CALLBACK_*`); `CCallResult`/`CCallback` template implementations; callback ID base enums (`k_iSteamUserCallbacks`, etc.); API-gen annotation macros (`STEAM_CLANG_ATTR`, `STEAM_OUT_*`).
- **Dependencies:** Meant to be included via `steam_api_common.h`; relies on callback base classes/types/macros defined there and on packing mode defines.
- **Integration role:** Connects public C++ wrappers to runtime interface instances and callback dispatch; also supplies metadata used to generate flat APIs.
- **Risks:** Macro/layout contract is fragile (`SteamInternal_ContextInit` expects exact data layout); incorrect packing/flags can break callback ABI; manual registration lifecycle errors can cause dangling callback targets.
- **Study notes:** Treat this as infrastructure, not gameplay API; focus on accessor macro expansion and callback lifecycle (`Register`/`Unregister`/`Cancel`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steam_gameserver.h`
- **Purpose:** Game server bootstrap/lifecycle header for initializing Steam game-server mode and accessing server interfaces safely.
- **Important symbols/config:** `EServerMode`; `STEAMGAMESERVER_QUERY_PORT_SHARED`; `SteamGameServer_InitEx`/`SteamGameServer_Init`; `SteamGameServer_Shutdown`; internal init check via `SteamInternal_GameServer_Init_V2` with concatenated interface-version string list.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`, and interface-version macros.
- **Integration role:** Canonical entry point before using `ISteamGameServer*` APIs; enforces interface version compatibility at startup.
- **Risks:** Wrong mode/ports/version string impacts listing/auth/VAC behavior; using shared query port requires caller-owned packet pump (`HandleIncomingPacket`/`GetNextOutgoingPacket`); legacy bool init hides detailed errors.
- **Study notes:** Expected order is init -> configure server fields -> `LogOn`/`LogOnAnonymous` -> run callbacks -> shutdown.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steamclientpublic.h`
- **Purpose:** Core public type system for Steamworks: result/error enums, auth/chat/account enums, ID classes, packing rules, and callback ABI constants.
- **Important symbols/config:** Large `EResult` table; `EVoiceResult`, auth/session enums, account/chat enums; `CSteamID` bitfield layout + validity logic; `CGameID`; callback pack selection (`VALVE_CALLBACK_PACK_SMALL/LARGE`) and `ValvePackingSentinel_t` compile-time size checks.
- **Dependencies:** `steamtypes.h`, `steamuniverse.h`, platform/compiler macros.
- **Integration role:** Shared ABI contract across almost all interfaces and callback payloads.
- **Risks:** Bitfield/packing/endian sensitivity; accidental 32-bit ID-to-`CSteamID` misuse (guarded by private ctors); permissive parsing (`SetFromString`) vs strict parsing differences; enum numeric stability is critical.
- **Study notes:** Learn `CSteamID` composition (account ID/instance/type/universe) and `IsValid` rules first; many higher-level APIs rely on these invariants.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steamencryptedappticket.h`
- **Purpose:** Utility API for decrypting and validating encrypted app tickets returned by `ISteamUser` ticket functions.
- **Important symbols/config:** `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`; decrypt/validate/accessor functions (`BDecryptTicket`, `BIsTicketForApp`, issue time, SteamID, app ownership, VAC flag, signature check, borrowed/temporary license flags).
- **Dependencies:** `steam_api.h` for `AppId_t`, `CSteamID`, `RTime32`, basic Steam types.
- **Integration role:** Post-auth verification layer for trusting user ticket claims in game/backend logic.
- **Risks:** Symmetric key handling is security-critical; buffer sizing is caller-managed; all downstream accessors are invalid unless decrypt succeeds.
- **Study notes:** Typical flow: obtain encrypted ticket -> decrypt -> verify app/signature/license state -> consume optional user payload.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steamhttpenums.h`
- **Purpose:** Shared HTTP enums used by Steam HTTP APIs on client/server sides.
- **Important symbols/config:** `EHTTPMethod`; `EHTTPStatusCode` (including explicit unknown buckets and Steam-usage notes); `BIsHTTPStatusSuccess` helper (2xx check).
- **Dependencies:** None beyond basic language/runtime; standalone enum header with include guards.
- **Integration role:** Common semantic layer for `ISteamHTTP` request/response handling in flat and C++ APIs.
- **Risks:** Method support is intentionally limited; “unknown” bucket codes can mask exact upstream statuses if overused; 401/403 semantics matter (comment explicitly warns).
- **Study notes:** Preserve numeric status values for wire/log compatibility; use helper only for broad success checks, not detailed policy decisions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steamnetworkingfakeip.h`
- **Purpose:** Defines FakeIP/FakeUDP abstraction for porting UDP-style networking onto Steam Networking Sockets.
- **Important symbols/config:** MTU constants (`k_cbSteamNetworkingSocketsFakeUDPPortRecommendedMTU=1200`, max message 4096); `ISteamNetworkingFakeUDPPort` methods (`SendMessageToFakeIP`, `ReceiveMessages`, `ScheduleCleanup`, `DestroyFakeUDPPort`); callback `SteamNetworkingFakeIPResult_t`; interface version string `SteamNetworkingFakeUDPPort001`.
- **Dependencies:** `steamnetworkingtypes.h`, `steam_api_common.h`, callback packing/callback ID constants.
- **Integration role:** Compatibility bridge for existing datagram code while still using Steam relay/identity systems.
- **Risks:** Not all send modes supported (reliable disallowed here), initial route/signaling can reorder/delay packets, destroy is not threadsafe against concurrent method calls, fake/local address reuse can lead to `k_EResultIPNotFound`.
- **Study notes:** Keep payloads near 1200 bytes to avoid fragmentation behavior; watch allocation callback state before use; map FakeIP back to real identity when auth/audit is needed.

