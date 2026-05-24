# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteammasterserverupdater.h

Source group: `group-018017-343e909ae08a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamapps.h`
- **Purpose:** App ownership/license surface (subscription, DLC, language, free weekend, proof-of-purchase keys).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION005`, `k_cubAppProofOfPurchaseKeyMax=64`, callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, activation-code result enum.
- **Dependencies:** Uses `AppId_t`, `EResult`, and callback base constants from core Steam headers (`k_iSteamAppsCallbacks`).
- **Integration role:** Client gameplay gating (DLC checks), store/license UX, async key retrieval via callback pump.
- **Risks + study notes:** Pointer/buffer APIs (`BGetDLCDataByIndex`, key arrays) need strict size handling; async ownership changes require callback handling; enum name typo (`ERegisterActivactionCodeResult`) is part of ABI, don’t “fix” in compatibility layers.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamappticket.h`
- **Purpose:** Minimal private interface to fetch raw app ownership ticket data with offsets to key fields.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, app IDs).
- **Integration role:** DRM/ownership verification path that needs signed ticket bytes plus parsed offsets.
- **Risks + study notes:** Caller must provide buffer and trust version-implied field widths (appid/steamid); offset/size misuse can break validation.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamclient.h`
- **Purpose:** Root factory/transport interface for Steam pipes, users, and all subsystem interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback ID ranges (`k_iSteam*Callbacks`), callback-introspection macros/classes.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, forward-declared subsystem interfaces.
- **Integration role:** Central bootstrap for versioned interface retrieval in complex multi-module setups.
- **Risks + study notes:** Pipe/user lifecycle must be exact; wrong version string returns null interfaces; callback ID constants are cross-header contract and must stay stable.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamfriends.h`
- **Purpose:** Friends/persona/clan/presence/overlay/chat/following APIs.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends012"`, enums (`EFriendRelationship`, `EPersonaState`, `EPersonaChange`, restrictions), rich-presence limits, many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h` (`CSteamID`, `EChatEntryType`, async call types).
- **Integration role:** Social graph + in-game overlay/chat workflows, lobby-related social entry points.
- **Risks + study notes:** Returned `const char*` values are transient; many operations are async and require callback/callresult plumbing; membership/visibility assumptions can yield empty or stale persona data.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamgamecoordinator.h`
- **Purpose:** Message queue interface to per-app Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Low-level request/response transport for game-specific backend protocols.
- **Risks + study notes:** Must poll/retrieve carefully with correct buffer sizing; queue head remains on `k_EGCResultBufferTooSmall`, so bad sizing can deadlock processing.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamgameserver.h`
- **Purpose:** Dedicated/listen server identity, auth, listing, heartbeats, and player validation.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, server flags (`k_unServerFlag*`), callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.), `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** `isteamclient.h` plus shared auth/network types.
- **Integration role:** Core server runtime integration with Steam backend and master-server ecosystem.
- **Risks + study notes:** Do not mix old/new auth APIs (explicit warning); init/set static properties before `LogOn`; host-order IP/port expectations in GameSocketShare can cause subtle networking bugs.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamgameserverstats.h`
- **Purpose:** Server-authoritative per-user stats/achievement edits and storage.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, shared result/ID types.
- **Integration role:** Trusted server-side progression updates for official servers.
- **Risks + study notes:** Writes only succeed for stats server is allowed to modify; async callbacks required for consistency/retry logic.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamhttp.h`
- **Purpose:** Async HTTP request/response interface through Steam client.
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION001`, `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-client network requests with queueing/prioritization and callback completion.
- **Risks + study notes:** Handle lifecycle must end with `ReleaseHTTPRequest`; header/body getters require size-first pattern; comments are slightly inconsistent on `http` vs `https` wording, so runtime behavior should be validated.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteammasterserverupdater.h`
- **Purpose:** Explicit tombstone header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None (compile-stop).
- **Integration role:** Prevents accidental usage of deprecated updater header.
- **Risks + study notes:** Any include path that reaches this file is a build breaker and indicates stale codepaths.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-list query interfaces/callback protocols.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums/filters (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), interface versions `"SteamMatchMaking009"` and `"SteamMatchMakingServers002"`, many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery/join flow (lobbies + server browsers).
- **Risks + study notes:** Strong async model; callback handler lifetime must be managed (`CancelQuery`/`CancelServerQuery`) to avoid use-after-free crashes (explicitly documented).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamnetworking.h`
- **Purpose:** P2P packet transport plus older socket-style APIs.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types/states, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks (`P2PSessionRequest_t`, `SocketStatusCallback_t`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Real-time peer connectivity with NAT traversal/relay fallback.
- **Risks + study notes:** Packet size constraints and channel semantics are easy to misuse; old socket-style APIs are marked as legacy; session-accept flow must be honored to prevent dropped traffic.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamps3overlayrenderer.h`
- **Purpose:** PS3 overlay rendering/input host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum/macros for ARGB extraction.
- **Dependencies:** `cell/pad.h`.
- **Integration role:** Platform-specific overlay composition and input interception path.
- **Risks + study notes:** Texture lifetime contract is strict (“must not evict” uploaded textures); input-consumption semantics must gate game input correctly.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamremotestorage.h`
- **Purpose:** Steam Cloud file IO + Workshop/UGC publishing/subscription/voting APIs.
- **Important symbols/config:** `ISteamRemoteStorage`, `k_unMaxCloudFileSize` (100MB), many UGC/published-file handle typedefs, platform flags, visibility/file-type enums, interface version `"STEAMREMOTESTORAGE_INTERFACE_VERSION007"`, extensive callback set.
- **Dependencies:** `isteamclient.h`, shared Steam ID/result types.
- **Integration role:** Persistence and user-generated-content backbone for saves/sharing/workshop.
- **Risks + study notes:** Filenames are case-insensitive and normalized to lowercase; many operations are async with large callback surface; PS3/server-specific sync APIs are conditional and behaviorally different from PC/Mac.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging integration with Steam library/overlay.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, `k_ScreenshotThumbWidth=200`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`, interface version `"STEAMSCREENSHOTS_INTERFACE_VERSION001"`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** In-game screenshot pipeline and metadata tagging.
- **Risks + study notes:** Hook mode changes control flow (game must respond to request callback); thumbnail width/aspect requirements matter for manual imports.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamuser.h`
- **Purpose:** User identity/session state, game auth tickets, voice capture, encrypted app tickets.
- **Important symbols/config:** `ISteamUser`, `CallbackMsg_t`, `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, auth and connectivity callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Client-side account/auth foundation used by gameplay, networking, commerce, and voice.
- **Risks + study notes:** Auth handshake APIs require strict sequencing and buffer sizing; voice APIs are frame-driven and lossy if not polled; disconnect/reconnect callbacks should reset dependent state.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamuserstats.h`
- **Purpose:** Client stats/achievements, friend stats, leaderboards, global stats.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handle/types/enums, name/detail limits, interface version `"STEAMUSERSTATS_INTERFACE_VERSION011"`, callback structs (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t`).
- **Integration role:** Progression and ranking systems with async backend synchronization.
- **Risks + study notes:** Must request/sync stats before reliable reads/writes; leaderboard access is async and handle-lifetime sensitive; header shows callback ID collision (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`) which is compatibility-sensitive and worth validating in runtime bindings.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/isteamutils.h`
- **Purpose:** User-independent utility layer (time, region, images, overlay status, async call introspection).
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, `ECheckFileSignature`, interface version `"SteamUtils005"`, callbacks (`IPCountry_t`, `SteamShutdown_t`, `CheckFileSignature_t`, PS3-specific events).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Shared support services used across many Steam subsystems.
- **Risks + study notes:** Async call polling/result-type mismatch handling is critical; overlay-present edge case (`BOverlayNeedsPresent`) matters for event-driven render loops.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/matchmakingtypes.h`
- **Purpose:** Common matchmaking data types for server browser/query surfaces.
- **Important symbols/config:** fixed-size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, response enum.
- **Dependencies:** `<stdio.h>`, `<string.h>`, optional `NETADR_H`.
- **Integration role:** Shared ABI structs/classes consumed by matchmaking and server APIs.
- **Risks + study notes:** `servernetadr_t::ToString` uses static rotating buffers (not thread-safe); fixed field sizes are explicit compatibility constraints and should not be altered.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steam_api.h`
- **Purpose:** Primary client-side Steam C API entrypoints and callback helper templates.
- **Important symbols/config:** `SteamAPI_Init/Shutdown`, `SteamAPI_RunCallbacks`, interface accessors (`SteamUser()`, etc.), `CCallbackBase`, `CCallback`, `CCallResult`, optional `CSteamAPIContext` for version-safe mode.
- **Dependencies:** Most interface headers (`isteam*.h`), platform/export macros.
- **Integration role:** Public integration facade apps compile against; mediates callback dispatch and interface versioning.
- **Risks + study notes:** Callback object lifetime/registration correctness is essential; `CCallbackBase` intentionally lacks virtual destructor for ABI reasons, so ownership patterns must stay disciplined.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steam_gameserver.h`
- **Purpose:** Game-server-side convenience facade over `ISteamGameServer` and related interfaces.
- **Important symbols/config:** `SteamGameServer_Init`, `EServerMode`, accessor functions (`SteamGameServer()`, `SteamGameServerStats()`, etc.), `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Server bootstrap/runtime callback entrypoint parallel to client `steam_api.h`.
- **Risks + study notes:** Init parameters/ordering govern master-server visibility/auth mode; in version-safe context `Init()` has a likely copy-paste check bug (`m_pSteamHTTP` assigned, but null-check tests `m_pSteamGameServerStats` again), so wrappers should verify behavior.

