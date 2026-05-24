# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_152/steam_api_internal.h

Source group: `group-018144-f47ed3c371c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamuser.h`
- **Purpose:** Defines `ISteamUser` (`"SteamUser021"`) for client-side account identity, auth/session tickets, voice capture, security/phone status, store auth URLs, market eligibility, and duration-control APIs.
- **Important symbols/config:** `GetAuthSessionTicket`/`BeginAuthSession`/`EndAuthSession`/`CancelAuthTicket`; deprecated `InitiateGameConnection_DEPRECATED` pair; voice pipeline (`StartVoiceRecording`, `GetVoice`, `DecompressVoice`); callback structs like `ValidateAuthTicketResponse_t`, `StoreAuthURLResponse_t`, `DurationControl_t`.
- **Dependencies:** `steam_api_common.h` types/macros (`CSteamID`, `SteamAPICall_t`, `STEAM_CALL_RESULT`, callback ID bases).
- **Integration role:** Core per-user interface used by gameplay login/auth handshake, anti-cheat-aware server joins, voice chat capture, and compliance features (market/duration control).
- **Risks:** Deprecated APIs still exposed; multiple buffer-size-sensitive calls (tickets/voice) can fail silently if undersized; many async methods require callback plumbing; duration control/state APIs are region-policy sensitive.
- **Study notes:** Track auth lifecycle strictly (ticket issue -> begin auth -> response callback -> end/cancel). For voice, poll frequently and treat uncompressed path as legacy.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamuserstats.h`
- **Purpose:** Defines `ISteamUserStats` (`"STEAMUSERSTATS_INTERFACE_VERSION012"`) for stats, achievements, leaderboards, friend stats, and global aggregated stats.
- **Important symbols/config:** Limits (`k_cchStatNameMax`, `k_cLeaderboardDetailsMax`), leaderboard enums/handles, `LeaderboardEntry_t`, async flows (`FindLeaderboard`, `DownloadLeaderboardEntries`, `UploadLeaderboardScore`), callbacks like `UserStatsReceived_t`.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (UGC handles attached to leaderboard entries).
- **Integration role:** Main telemetry/progression surface plus competitive ranking and community stats exposure.
- **Risks:** Heavy async contract; entry-handle lifecycle is transient after readback; `DownloadLeaderboardEntriesForUsers` notes single outstanding call; callback ID `+12` reused by both `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` (potential compatibility hazard).
- **Study notes:** Always `RequestCurrentStats()` before local stat operations; handle `StoreStats()` invalid-param resync path; separate local/friend/global stat semantics.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamutils.h`
- **Purpose:** Defines `ISteamUtils` (`"SteamUtils010"`) for app/system utility features: time/country, overlay state, API-call completion helpers, text input/filtering, VR/Deck/Big Picture checks.
- **Important symbols/config:** `ESteamAPICallFailure`, text input/filter enums, `IsAPICallCompleted`/`GetAPICallResult`, overlay functions (`IsOverlayEnabled`, `BOverlayNeedsPresent`), `InitFilterText`/`FilterText`.
- **Dependencies:** `steam_api_common.h`; callback base `k_iSteamUtilsCallbacks`.
- **Integration role:** Shared utility layer used by UI, diagnostics, async call handling, and platform-mode behavior.
- **Risks:** Event-driven render loops must honor overlay present requirements; filtering output buffer sizing is caller responsibility; deprecated/private APIs gated by `STEAM_PRIVATE_API`.
- **Study notes:** Distinguish notification callbacks vs call-results; use proper callback dispatch loop to avoid dropped async completions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamvideo.h`
- **Purpose:** Defines `ISteamVideo` (`"STEAMVIDEO_INTERFACE_V002"`) for Steam video URL retrieval, broadcast status, and OPF settings for 360 playback.
- **Important symbols/config:** `GetVideoURL`, `IsBroadcasting`, `GetOPFSettings`, `GetOPFStringForApp`; callback structs `GetVideoURLResult_t`, `GetOPFSettingsResult_t`.
- **Dependencies:** `steam_api_common.h`, client video callback ID base.
- **Integration role:** Narrow media subsystem interface for in-client video/broadcast integrations.
- **Risks:** Request methods return via callbacks (not direct return handles), so missing callback wiring means silent functional failure.
- **Study notes:** `GetOPFStringForApp` is buffer-size negotiated via in/out size pointer.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/matchmakingtypes.h`
- **Purpose:** Defines foundational matchmaking/server-browser data types and constants (server name/map/tag sizes, key/value filters, server address/item models).
- **Important symbols/config:** `k_cbMaxGameServer*` constants, `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib headers; optional `NETADR_H`; Steam scalar types (`uint16`, `CSteamID`).
- **Integration role:** Shared DTO layer used by matchmaking server list/ping/rules APIs and flat wrappers.
- **Risks:** `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant); fixed-size `strncpy` truncation possible; byte-order handling differs by `VALVE_BIG_ENDIAN`.
- **Study notes:** Size constants are wire/API-compatibility sensitive and explicitly warned as hard to change.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/steam_api.h`
- **Purpose:** Umbrella include for all Steam interfaces plus high-level lifecycle/control APIs (`SteamAPI_Init`, shutdown, restart checks, manual dispatch APIs).
- **Important symbols/config:** Init/shutdown/restart/thread-memory functions; manual dispatch (`SteamAPI_ManualDispatch_*`); deprecated `CSteamAPIContext::Init` implementation.
- **Dependencies:** Includes virtually all `isteam*.h` headers and `steam_api_common.h`.
- **Integration role:** Primary entry point for game-side Steam integration and callback loop configuration.
- **Risks:** Manual dispatch mode is mutually exclusive with `SteamAPI_RunCallbacks`/`STEAM_CALLBACK` family; misuse can double-dispatch or lose callbacks.
- **Study notes:** `SteamAPI_RestartAppIfNecessary` is intended early in startup; `CSteamAPIContext` kept for backward compatibility only.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/steam_api_common.h`
- **Purpose:** Minimal shared API foundation: export macros, core handle typedefs, callback/call-result helper templates, and callback loop declarations.
- **Important symbols/config:** `S_API`, `STEAM_PRIVATE_API`, `HSteamPipe/HSteamUser`, `STEAM_CALLBACK` macros, `CCallback`, `CCallResult`, `SteamAPI_RunCallbacks`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, and internal implementation via `steam_api_internal.h`.
- **Integration role:** ABI and callback contract backbone used by all higher-level interface headers.
- **Risks:** Cross-DLL callback lifetime correctness depends on register/unregister behavior; callbacks may execute on any thread if run-callbacks invoked multi-threaded.
- **Study notes:** Macro behavior changes under compile flags (`STEAM_API_EXPORTS`, `API_GEN`), affecting visibility/private API exposure.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/steam_api_flat.h`
- **Purpose:** Auto-generated flat C API surface for non-C++ bindings, mirroring Steam interfaces as `SteamAPI_ISteam*_*` functions.
- **Important symbols/config:** C aliases (`uint64_steamid`, `uint64_gameid`), versioned factory functions (`SteamAPI_SteamUser_v021`, etc.), wrappers for helper structs (`servernetadr_t`, `gameserveritem_t`).
- **Dependencies:** `steam/steam_api.h`, gameserver headers; generated from annotated interface metadata.
- **Integration role:** Interop boundary for FFI/language bindings and compatibility shims (e.g., lsteamclient layers).
- **Risks:** Version lock to interface strings; very large surface increases mismatch risk with C++ headers; ownership/lifetime for returned pointers/handles must be externally disciplined.
- **Study notes:** Treat as generated artifact; prefer regenerating from annotated headers rather than manual edits.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/steam_api_internal.h`
- **Purpose:** Internal mechanics behind accessors/callback macros/template implementations; not intended as public API surface.
- **Important symbols/config:** `STEAM_DEFINE_INTERFACE_ACCESSOR` macros; internal register/unregister functions; callback struct `CallbackMsg_t`; global callback ID namespace enums (`k_iSteam*Callbacks`); `CSteamAPIContext`/`CSteamGameServerAPIContext`.
- **Dependencies:** Included by `steam_api_common.h`; uses `SteamInternal_*` exported internals.
- **Integration role:** Bridges compile-time interface versioning to runtime interface creation and callback dispatch behavior.
- **Risks:** Callback ID uniqueness is critical across all enums; macro/offset-based callback wiring is fragile if class layout assumptions break.
- **Study notes:** This file explains how `STEAM_CALLBACK` expands and why manual dispatch callback IDs map to struct `k_iCallback`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_152/steam_gameserver.h`
- **Purpose:** Game-server bootstrap/control header: server init/shutdown helpers, server mode enum, and gameserver API context setup.
- **Important symbols/config:** `EServerMode`, `STEAMGAMESERVER_QUERY_PORT_SHARED`, `SteamGameServer_Init`, `SteamInternal_GameServer_Init`, `SteamGameServer_ReleaseCurrentThreadMemory`.
- **Dependencies:** Pulls in `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Canonical dedicated-server entrypoint before calling `ISteamGameServer::LogOn*` and per-interface server APIs.
- **Risks:** Incorrect `EServerMode` changes auth/VAC/listing behavior; query-port shared mode requires app-managed packet forwarding (`HandleIncomingPacket`/`GetNextOutgoingPacket`).
- **Study notes:** `SteamGameServer_Init` wrapper currently passes legacy steam port as `0`; context `Init()` validates all required gameserver interfaces before use.

