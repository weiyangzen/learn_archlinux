# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteammasterserverupdater.h

Source group: `group-018019-1deab3f8e33f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamapps.h`
- **Purpose:** App ownership/licensing surface (subscription, DLC, language, keys).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION005"`, `k_cubAppProofOfPurchaseKeyMax=64`, callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Uses `AppId_t`, `SteamAPICall_t`, `EResult`, callback base `k_iSteamAppsCallbacks` from other SDK headers.
- **Integration role:** Used by game/client to gate content and manage optional DLC installation.
- **Risks/study notes:** Async key retrieval requires callback wiring; activation-code enum name has typo (`Activaction`), so exact symbol matching matters.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamappticket.h`
- **Purpose:** Minimal/private API for extracting ownership ticket data for stronger DRM checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData(...)`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, app/steam ID types by convention).
- **Integration role:** Consumer gets raw signed ticket buffer plus offsets for appid/steamid/signature parsing.
- **Risks/study notes:** Offset-based parsing is ABI-sensitive; caller must manage buffer sizing and validate return lengths carefully.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamclient.h`
- **Purpose:** Root factory/lifecycle interface for Steam pipes/users and all major subsystem interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback ID namespaces (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, many forward-declared subsystem interfaces.
- **Integration role:** Central dependency for `steam_api.h`/`steam_gameserver.h` wrappers and versioned `GetISteam*` acquisition.
- **Risks/study notes:** Handle lifecycle misuse (`CreateSteamPipe`/`ReleaseUser`) can break all calls; callback ID namespace is global and must stay stable.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamfriends.h`
- **Purpose:** Friends/social graph, persona, overlay actions, rich presence, clan chat, followers.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends013"`, enums for relationship/state/flags, rich presence size limits.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, types like `CSteamID`, `SteamAPICall_t`, `EChatEntryType`.
- **Integration role:** Feeds UI/presence systems and ties into lobby/join flows (`GameLobbyJoinRequested_t`, overlay activation).
- **Risks/study notes:** Many async/stateful calls; persona/avatar data often arrives later, so callers must tolerate transient empty/unknown values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API between game and Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport for app-specific protobuf/binary GC protocols.
- **Risks/study notes:** Caller owns framing/versioning; `RetrieveMessage` buffer sizing errors leave message queued.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamgameserver.h`
- **Purpose:** Dedicated server login, listing, user auth, heartbeats, reputation, compatibility.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, server flags (`k_unServerFlag*`), many server callbacks.
- **Dependencies:** `isteamclient.h` and shared auth/result enums/types from public headers.
- **Integration role:** Core server-side Steam integration for VAC/auth/master-server visibility.
- **Risks/study notes:** Header explicitly warns not to mix old and new auth APIs; packet-share mode requires strict UDP pump handling each frame.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stats/achievements editing and storage.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lets official servers update per-user stats with Steam backend validation.
- **Risks/study notes:** Writes only succeed for allowed stats and trusted server ranges; callback namespace mix (`GSStatsUnloaded_t` uses `k_iSteamUserStatsCallbacks`) is easy to misroute.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamhttp.h`
- **Purpose:** Asynchronous HTTP client abstraction within Steam runtime.
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION001`, completion callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Used for web requests without external HTTP stack dependency.
- **Risks/study notes:** Must call `ReleaseHTTPRequest`; strict pre-send mutability rules; comments around HTTP/HTTPS support are historically inconsistent, so behavior should be verified at runtime.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Important symbols/config:** Only `#error "This file isn't used any more"`.
- **Dependencies:** None.
- **Integration role:** Build-time guard to prevent legacy usage.
- **Risks/study notes:** Any include path still referencing this indicates stale code.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteammatchmaking.h`
- **Purpose:** Client favorites, lobby lifecycle/search/chat, and server-browser query interfaces.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, interface versions `"SteamMatchMaking009"` and `"SteamMatchMakingServers002"`, lobby/filter enums and callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main multiplayer discovery/join path; split between lobby backend and direct server queries.
- **Risks/study notes:** Callback object lifetime is critical (cancel before destruction); filters reset per `RequestLobbyList()` call.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamnetworking.h`
- **Purpose:** P2P messaging plus older socket-style API.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSend`, `P2PSessionState_t`, socket handles/types, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Real-time transport for peer and some server/client connectivity.
- **Risks/study notes:** Packet size and reliability semantics are strict; legacy socket API is marked older/removable, so new work should prefer session-less P2P path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only contract between game renderer/input and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum, ARGB extraction macros.
- **Dependencies:** `cell/pad.h` and PS3 platform types (`DWORD`, `CellPadData`).
- **Integration role:** Game must implement host hooks for texture upload/draw/input consumption.
- **Risks/study notes:** Resource lifetime is strict (“must not evict textures”); platform-conditional code path likely dormant on non-PS3 builds.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API + legacy Workshop/UGC publishing APIs.
- **Important symbols/config:** `ISteamRemoteStorage`, `k_unMaxCloudFileSize=100MB`, many UGC/published-file enums/types, interface version `...VERSION008`.
- **Dependencies:** `isteamclient.h`, shared IDs/results.
- **Integration role:** Save sync, user content sharing, workshop enumeration/subscription flows.
- **Risks/study notes:** Filename canonicalization to lowercase can surprise callers; broad async surface needs robust callback/state handling and quota/error recovery.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamscreenshots.h`
- **Purpose:** Add/capture/tag screenshots in Steam library.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, thumb width constant `k_ScreenshotThumbWidth=200`, interface version `...VERSION001`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Integrates in-game capture flow with overlay/hotkey and metadata tagging.
- **Risks/study notes:** Hooked mode shifts responsibility to game (`ScreenshotRequested_t`); handle validity is process-lifetime only.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamuser.h`
- **Purpose:** Logged-in user identity/session/auth tickets/voice and connectivity state.
- **Important symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, auth/ticket APIs, voice APIs, key callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and common auth/voice enums/types.
- **Integration role:** Entry point for client auth handshake with servers and per-user runtime capabilities.
- **Risks/study notes:** Buffer-size contracts are strict (auth blobs/voice); auth lifecycle (`BeginAuthSession`/`EndAuthSession`/`CancelAuthTicket`) must be paired correctly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamuserstats.h`
- **Purpose:** User stats, achievements, leaderboards, global stats/percentages.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handle types, interface version `...VERSION011`, many async result structs.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t`).
- **Integration role:** Client progression and ranking data path.
- **Risks/study notes:** Async-heavy with multiple handles; notable callback ID collision in this snapshot (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`) needs careful validation against runtime SDK.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/isteamutils.h`
- **Purpose:** Cross-cutting utility APIs: timing, app ID, images, overlay state, async-call polling.
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, `ECheckFileSignature`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Shared helper layer used by most systems for callbacks, diagnostics, and overlay behavior.
- **Risks/study notes:** Poll-style async APIs can be misused without `SteamAPI_RunCallbacks`; notification/present behavior matters for event-driven render loops.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/matchmakingtypes.h`
- **Purpose:** Shared data structures/constants for server browser and matchmaking filters.
- **Important symbols/config:** max field-size constants, `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** C std headers plus optional `NETADR_H`.
- **Integration role:** Data model consumed by `ISteamMatchmakingServers` APIs and callbacks.
- **Risks/study notes:** Fixed-size C-string fields require truncation awareness; `ToString` uses static rotating buffers (not thread-safe).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/steam_api.h`
- **Purpose:** Primary client-side public wrapper: init/shutdown, global getters, callback/callresult helper templates.
- **Important symbols/config:** `SteamAPI_Init/Shutdown`, `SteamAPI_RunCallbacks`, global `SteamUser()/SteamFriends()/...`, `CCallback`, `CCallResult`, optional `CSteamAPIContext`.
- **Dependencies:** Nearly all major interface headers.
- **Integration role:** Standard entrypoint most game code uses instead of direct `ISteamClient` plumbing.
- **Risks/study notes:** Callback registration lifetime is manual and error-prone; ABI-sensitive design avoids virtual dtor in base callback classes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_120/steam_gameserver.h`
- **Purpose:** Server-side wrapper equivalent to `steam_api.h` for game servers.
- **Important symbols/config:** `SteamGameServer_Init`, `SteamGameServer_*` getters/run loop, `EServerMode`, `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Convenience layer for dedicated/server process bootstrap and interface retrieval.
- **Risks/study notes:** In `CSteamGameServerAPIContext::Init()`, final null-check appears copy-paste wrong (`if (!m_pSteamGameServerStats)` after assigning `m_pSteamHTTP`), suggesting header bug in this SDK snapshot.

