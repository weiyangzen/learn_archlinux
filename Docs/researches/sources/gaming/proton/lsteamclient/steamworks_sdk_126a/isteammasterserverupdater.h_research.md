# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteammasterserverupdater.h

Source group: `group-018037-1d4b4f18a942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamapps.h`
- **Purpose:** App entitlement/runtime metadata API (subscription, DLC, language, install state, launch params).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION006`, `k_cubAppProofOfPurchaseKeyMax`, callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Steam core types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`) and callback base `k_iSteamAppsCallbacks` from `isteamclient.h`.
- **Integration role:** Used by game startup and DLC UX paths to gate content/features and react to async Steam events.
- **Risks/study notes:** Ownership vs install are separate (`BIsSubscribedApp` vs `BIsAppInstalled`); launch query keys with `@`/`_` are reserved; CD-key flow is async.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamappticket.h`
- **Purpose:** Exposes parsed offsets into a Steam app ownership ticket for DRM/ownership validation.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for integer/type definitions.
- **Integration role:** Low-level anti-tamper/entitlement checks by wrappers needing signed ticket sections.
- **Risks/study notes:** Caller must provide correct buffer and consume offset/size outputs correctly; interface is intentionally minimal/versioned.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamclient.h`
- **Purpose:** Root factory/connection interface for Steam pipes/users and all subsystem interfaces.
- **Important symbols/config:** `ISteamClient`, `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION`=`SteamClient012`; callback base ID enums (100..3600); callback reflection macros (`DEFINE_CALLBACK`, etc.); packing guards and compile-time sentinel asserts.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, forward-declared subsystem interfaces.
- **Integration role:** Central entrypoint behind `SteamAPI_Init`; all other interfaces are acquired here with version strings.
- **Risks/study notes:** ABI/packing is critical cross-platform (`VALVE_CALLBACK_PACK_SMALL/LARGE`); wrong interface version strings or callback packing breaks binary compatibility.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamcontroller.h`
- **Purpose:** Placeholder for controller API in this SDK snapshot.
- **Important symbols/config:** Empty `ISteamController` class; `STEAMCONTROLLER_INTERFACE_VERSION` (no numeric suffix).
- **Dependencies:** `isteamclient.h` for packing/callback conventions.
- **Integration role:** Structural stub so client can expose interface pointer even if functionality is absent here.
- **Risks/study notes:** No methods/callbacks implemented; callers must not assume modern Steam Input APIs exist in this version.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamfriends.h`
- **Purpose:** Friends/persona/clan/chat/overlay/rich-presence/following APIs.
- **Important symbols/config:** `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION`=`SteamFriends014`; enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, `EUserRestriction`); many callbacks (`PersonaStateChange_t`..`SetPersonaNameResponse_t`).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, `CSteamID`, chat enums.
- **Integration role:** Social layer for UI, invites, presence, lobby linkage, and overlay actions.
- **Risks/study notes:** Many methods are async and visibility-scoped (friend/lobby/server membership); avatar and persona data may be unavailable until callbacks arrive.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamgamecoordinator.h`
- **Purpose:** Lightweight message queue API for app-specific Game Coordinator traffic.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION`=`SteamGameCoordinator001`, callbacks `GCMessageAvailable_t`/`GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Bidirectional binary protocol channel between client and backend coordinator service.
- **Risks/study notes:** Caller-owned message framing/types; must handle `BufferTooSmall` and queue polling correctly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamgameserver.h`
- **Purpose:** Full game-server side Steam API: login, server listing metadata, auth, heartbeats, reputation.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION`=`SteamGameServer011`; server flags (`k_unServerFlag*`); key callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; shared auth/result enums and `CSteamID`.
- **Integration role:** Dedicated/listen server bootstrap and lifecycle with Steam backend + master server.
- **Risks/study notes:** Must set core identity fields before `LogOn`; old and new auth APIs should not be mixed; packet-share mode requires strict per-frame packet pump behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamgameserverstats.h`
- **Purpose:** Server-authoritative reads/writes of player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION`=`SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, game-server callback domains.
- **Integration role:** Trusted server pipelines for progression/leaderboard-adjacent stat updates.
- **Risks/study notes:** Writes only succeed for configured official servers/stat definitions; async store failures require re-sync of canonical values.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamhttp.h`
- **Purpose:** Async HTTP client interface with optional streaming response path.
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-game web/API calls routed through Steam client networking/caching.
- **Risks/study notes:** Request handles must be released; non-streaming vs streaming read APIs are distinct; offline mode alters behavior (cache-only semantics).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteammasterserverupdater.h`
- **Purpose:** Explicitly removed/obsolete header.
- **Important symbols/config:** Hard `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guardrail to prevent legacy inclusion.
- **Risks/study notes:** Any include of this file is a build break by design.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-browser query interfaces/callback contracts.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), filter enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), chat/lobby callbacks (`LobbyEnter_t`, `LobbyDataUpdate_t`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery/session orchestration (lobbies + legacy server list query model).
- **Risks/study notes:** Filter calls are per-request and reset each `RequestLobbyList`; many callbacks can outlive owning objects unless queries are canceled/released.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamnetworking.h`
- **Purpose:** P2P packet transport and legacy socket-style NAT traversal interfaces.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, `SNetSocket_t`, `ESNetSocketState`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`; interface version `SteamNetworking005`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback pack macros.
- **Integration role:** Real-time client connectivity where direct IP may be unavailable.
- **Risks/study notes:** MTU-sensitive packet limits (~1200 bytes); relay fallback behavior impacts latency/cost; legacy socket APIs are marked older/less preferred.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay render/input host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB macros (`STEAM_COLOR_*`).
- **Dependencies:** `cell/pad.h` (PS3 SDK types).
- **Integration role:** Game provides draw/texture primitives; Steam drives overlay render/input interception.
- **Risks/study notes:** Texture lifetime rules are strict (must not evict until told); entirely platform-specific legacy path.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs + legacy Workshop/UGC publishing/subscription interfaces.
- **Important symbols/config:** `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION012`; limits (`k_unMaxCloudFileChunkSize`, name/tag/file constants); many async result structs (`RemoteStorage*`).
- **Dependencies:** `isteamclient.h`; uses types shared with UGC/workshop domains.
- **Integration role:** Save-data sync, shared files, and content publishing workflows.
- **Risks/study notes:** Filename case normalization to lowercase; large file read/write constraints and chunking requirements; very callback-heavy with substantial payload structs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging into Steam screenshot library.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, constants (`k_ScreenshotThumbWidth`, tag limits), callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`; interface `STEAMSCREENSHOTS_INTERFACE_VERSION002`.
- **Dependencies:** `isteamclient.h`, `PublishedFileId_t` linkage for workshop tagging.
- **Integration role:** Game-triggered capture and metadata enrichment pipeline.
- **Risks/study notes:** If hooks enabled, game must fulfill screenshot writes on request; thumbnail width requirement is fixed at 200 px.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamugc.h`
- **Purpose:** UGC query/search API over published workshop items.
- **Important symbols/config:** `ISteamUGC`, `UGCQueryHandle_t`, query/list/sort enums (`EUGCQuery`, `EUserUGCList`, etc.), detail struct `SteamUGCDetails_t`, callbacks `SteamUGCQueryCompleted_t`, `SteamUGCRequestUGCDetailsResult_t`; version `STEAMUGC_INTERFACE_VERSION001`.
- **Dependencies:** `isteamclient.h`; relies on remote storage/workshop types/constants.
- **Integration role:** Discover/filter/rank user content and fetch detailed metadata.
- **Risks/study notes:** Query handles must be released; app-id constraints on requests; large detail payloads imply careful memory/serialization handling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamunifiedmessages.h`
- **Purpose:** Generic binary RPC-style service method/notification transport through Steam client.
- **Important symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Callback pack macros from `isteamclient.h`; `EResult` and fixed-width types.
- **Integration role:** Lower-level service interface, especially for non-C++ or generated protocol consumers.
- **Risks/study notes:** Manual response lifecycle (`GetMethodResponse*` + `ReleaseMethod`) can leak if not closed; binary contract correctness is entirely caller-defined.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamuser.h`
- **Purpose:** Per-user identity/session, auth tickets, voice capture, entitlement checks, and connectivity signals.
- **Important symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION`=`SteamUser017`; callback envelope `CallbackMsg_t`; key callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h`; shared auth/voice/result enums.
- **Integration role:** Core user/session backbone used by gameplay auth, P2P, and account-linked flows.
- **Risks/study notes:** Auth ticket lifecycle must be balanced (`GetAuthSessionTicket`/`CancelAuthTicket`, `BeginAuthSession`/`EndAuthSession`); voice APIs require frequent polling to avoid data loss.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamuserstats.h`
- **Purpose:** Client-side stats/achievements/leaderboards/global stats interface.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handles/types, version `STEAMUSERSTATS_INTERFACE_VERSION011`; callbacks (`UserStatsReceived_t`, `LeaderboardScoresDownloaded_t`, `GlobalStatsReceived_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (UGC handles in leaderboard entries).
- **Integration role:** Progression + ranking subsystem for both local and friend/global contexts.
- **Risks/study notes:** Heavy async model; must request stats before reads; notable callback ID collision in this header (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`) warrants verification against runtime behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/isteamutils.h`
- **Purpose:** Misc client utility API: timing, images, overlay state, async call inspection, Big Picture text input.
- **Important symbols/config:** `ISteamUtils`, `STEAMUTILS_INTERFACE_VERSION`=`SteamUtils006`; `ESteamAPICallFailure`, `ECheckFileSignature`, callback structs (`SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, etc.).
- **Dependencies:** `isteamclient.h`; overlay/callback base IDs.
- **Integration role:** Shared infrastructure used by many higher-level systems for diagnostics and user environment data.
- **Risks/study notes:** `GetServerRealTime` semantics are Unix time in PST context text (historical wording); overlay-driven rendering may require periodic presents for event-driven games.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_126a/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data types for server browser/filtering and server descriptors.
- **Important symbols/config:** size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C std headers; optional `NETADR_H`; Steam types (`CSteamID`, `uint*`).
- **Integration role:** Foundational structs used by `ISteamMatchmakingServers` queries/results.
- **Risks/study notes:** Fixed-size char arrays and `strncpy` truncation behavior; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant).

