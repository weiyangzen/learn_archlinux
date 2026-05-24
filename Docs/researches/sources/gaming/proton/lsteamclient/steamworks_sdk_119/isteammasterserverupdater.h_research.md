# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteammasterserverupdater.h

Source group: `group-018015-0132b457326c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamapps.h`
- **Purpose:** App ownership/license/DLC surface (`ISteamApps`) plus related callbacks.
- **Important symbols/config:** `STEAMAPPS_INTERFACE_VERSION005`, `k_cubAppProofOfPurchaseKeyMax=64`, DLC and key APIs (`BIsDlcInstalled`, `RequestAppProofOfPurchaseKey`), callback structs (`DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`).
- **Dependencies:** Uses shared Steam types (`AppId_t`, `SteamAPICall_t`, `EResult`) and callback base offsets from `isteamclient.h`.
- **Integration role:** Consumed by game runtime to gate features by ownership, language, free weekend state, and optional DLC install flow.
- **Risks/notes:** Async callback handling is required for key requests; comments indicate special Valve-side packaging constraints for free weekends; enum/type names include legacy typo (`ERegisterActivactionCodeResult`) that must be preserved for ABI compatibility.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamappticket.h`
- **Purpose:** Private versioned interface to read app ownership ticket data used for stronger ownership validation.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData(...)`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width types.
- **Integration role:** DRM/auth-related code can inspect appid/steamid/signature offsets in returned ticket blob.
- **Risks/notes:** Caller manages buffer sizing and index interpretation; API exposes offsets, not parsed structs, so misuse can cause invalid parsing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamclient.h`
- **Purpose:** Root factory/connection interface for acquiring all other Steam interfaces via pipe/user handles.
- **Important symbols/config:** Handle typedefs (`HSteamPipe`, `HSteamUser`), `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback ID base enums (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward-declared interface classes.
- **Integration role:** Central bridge between process and Steam client IPC; required for multi-user/multi-version setups.
- **Risks/notes:** Must manage pipe/user lifecycle correctly (`CreateSteamPipe`, `ReleaseUser`, `BShutdownIfAllPipesClosed`); wrong interface version strings return null pointers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamfriends.h`
- **Purpose:** Friends/social identity/presence/lobby-chat overlay APIs.
- **Important symbols/config:** `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends011"`, relationship/state/flag enums, rich presence limits, follower APIs, many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; uses many shared enums/types (`CSteamID`, `EChatEntryType`, `SteamAPICall_t`).
- **Integration role:** Social graph, overlay actions, clan/member introspection, in-game chat interception, invite/join flows.
- **Risks/notes:** Many calls are async or data-latent; persona/avatar data may not be immediately available; several APIs require membership/visibility constraints and careful callback-driven state updates.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamgamecoordinator.h`
- **Purpose:** Message queue interface between game and Steam Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator` send/retrieve methods, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t` and `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Used by titles with GC protocol (inventory/match/session systems) via typed message payloads.
- **Risks/notes:** Buffer management is caller-owned; `RetrieveMessage` can return `BufferTooSmall` and leave message queued, so consumers must retry correctly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamgameserver.h`
- **Purpose:** Dedicated/listen server API: login, auth, browser metadata, heartbeats, master-server and policy flows.
- **Important symbols/config:** `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, server flags (`k_unServerFlag*`), auth APIs (old and new), GameSocketShare packet hooks.
- **Dependencies:** Includes `isteamclient.h`; relies heavily on shared auth/result enums and callback IDs.
- **Integration role:** Core server-side Steam integration for player validation, server listing, reputation, and compatibility queries.
- **Risks/notes:** Header explicitly warns not to mix old/new auth systems; ordering matters (set immutable server metadata before `LogOn`); async callbacks are authoritative for approval/denial state.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stat/achievement read-write API.
- **Important symbols/config:** `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, request/get/set/store methods, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` and shared stats/result types.
- **Integration role:** Lets approved official servers update allowed stats/achievements for connected users.
- **Risks/notes:** Writes can be rejected (`k_EResultInvalidParam`) and need re-sync; API is permission-scoped by Steamworks server configuration.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamhttp.h`
- **Purpose:** Steam-managed async HTTP request API.
- **Important symbols/config:** `HTTPRequestHandle`, `INVALID_HTTPREQUEST_HANDLE`, `STEAMHTTP_INTERFACE_VERSION001`, request construction/headers/body methods, completion callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-process networking utility with Steam client mediation, context tagging, and callback completion.
- **Risks/notes:** Must release request handles; method/body rules enforced (`RawPostBody` on POST only); offline mode behavior changes request semantics (cache-only note).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteammasterserverupdater.h`
- **Purpose:** Deprecated placeholder.
- **Important symbols/config:** Contains only `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Hard stop to prevent legacy include/use.
- **Risks/notes:** Any include of this header breaks build by design.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-list query interfaces/callback contracts.
- **Important symbols/config:** `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking009"`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION "SteamMatchMakingServers002"`, lobby enums/filters, server query interfaces and callback structs.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary client matchmaking surface for favorites/history, lobby creation/join/state, and server browser querying.
- **Risks/notes:** Callback object lifetime is critical (explicit cancel/release APIs to avoid callbacks to destroyed objects); filters reset each `RequestLobbyList`; many operations are async and stateful.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P and socket-style networking APIs.
- **Important symbols/config:** `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, `EP2PSend`, `EP2PSessionError`, socket handles/types, callbacks (`P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer messaging and older listen/connect abstraction for game traffic via NAT traversal/relay.
- **Risks/notes:** Packet size limits and reliability semantics are easy to misuse; comments mark listen/connect API as older and eventually removable; explicit session/channel close needed to avoid resource leaks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay rendering host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color macros (`STEAM_COLOR_*`), gradient enum.
- **Dependencies:** `cell/pad.h` (PS3 SDK type `CellPadData`).
- **Integration role:** Game provides texture/render primitives; Steam overlay calls into game render path and consumes input when active.
- **Risks/notes:** Platform-specific and tightly coupled to frame/input timing; host must preserve Steam-uploaded textures correctly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamremotestorage.h`
- **Purpose:** Steam Cloud + UGC/Workshop publishing and enumeration APIs.
- **Important symbols/config:** `STEAMREMOTESTORAGE_INTERFACE_VERSION006`, cloud file size cap (`k_unMaxCloudFileSize`), many workshop enums/handle typedefs, extensive callback result structs.
- **Dependencies:** `isteamclient.h` and shared types (`CSteamID`, `SteamAPICall_t`, `EResult`).
- **Integration role:** Local file sync abstraction and content publishing/subscription workflow integration.
- **Risks/notes:** Heavy async surface with many result types; platform-conditional sync workflow on PS3/server builds; filename normalization to lowercase can surprise callers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging interface.
- **Important symbols/config:** `STEAMSCREENSHOTS_INTERFACE_VERSION001`, `ScreenshotHandle`, thumb width constant (`k_ScreenshotThumbWidth=200`), callbacks `ScreenshotReady_t`/`ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lets game defer to overlay or hook screenshot hotkey and submit image assets with metadata/tags.
- **Risks/notes:** Format and thumbnail constraints apply; if hooking is enabled, game must complete write/add flow on request callback.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/ticket interface.
- **Important symbols/config:** `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, auth session ticket APIs, voice capture/decompress APIs, encrypted app ticket APIs, key callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Client authentication anchor and account/session state provider for gameplay and networking.
- **Risks/notes:** Multiple auth flows require strict lifecycle matching (begin/end/cancel); voice APIs are pull-based and drop unread data; callback handling is required for connection and ticket outcomes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamuserstats.h`
- **Purpose:** Player stats, achievements, leaderboards, and global stats.
- **Important symbols/config:** `STEAMUSERSTATS_INTERFACE_VERSION010`, leaderboard handles/enums, `LeaderboardEntry_t`, broad async callback set (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t`).
- **Integration role:** Core progression/telemetry layer for both local and friend/global leaderboard workflows.
- **Risks/notes:** Strong async dependency for most non-trivial operations; one notable callback ID collision in this header (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both use `+12`) indicates legacy/version quirk risk.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/isteamutils.h`
- **Purpose:** Misc utility APIs: timing, image decode, overlay status, async call interrogation, file signature checks.
- **Important symbols/config:** `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`, `ESteamAPICallFailure`, `ECheckFileSignature`, callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`, etc.).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Shared runtime helper layer used by many systems for diagnostics, overlay behavior, and async result plumbing.
- **Risks/notes:** Some APIs are polling/per-frame sensitive (`RunFrame`, overlay present needs); callback/event handling needed to react to shutdown/power/network state changes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data types/constants for server browser and filters.
- **Important symbols/config:** server field size constants, `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** C std headers (`stdio.h`, `string.h`), optional `NETADR_H` integration.
- **Integration role:** Data model used by `ISteamMatchmakingServers` query interfaces and result callbacks.
- **Risks/notes:** Fixed-size buffers and C-string ops require truncation awareness; `servernetadr_t::ToString` uses rotating static buffers, so returned pointers are transient and not thread-safe.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/steam_api.h`
- **Purpose:** Primary client-side Steamworks public entrypoint and callback helper framework.
- **Important symbols/config:** `S_API` export macro logic, `SteamAPI_Init/Shutdown`, interface accessors (`SteamUser()`, etc.), callback framework (`CCallbackBase`, `CCallResult`, `CCallback`), optional `VERSION_SAFE_STEAM_API_INTERFACES` context wrapper.
- **Dependencies:** Includes most major `isteam*` headers.
- **Integration role:** Binding layer apps actually call; owns callback registration plumbing and interface version dispatch.
- **Risks/notes:** Version-safe and non-version-safe paths differ materially; callback object lifetime and `Cancel()` correctness are essential; ABI is intentionally non-virtual-destructor-sensitive.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/steam_gameserver.h`
- **Purpose:** Game-server bootstrap wrapper around `ISteamGameServer` and related server-side interfaces.
- **Important symbols/config:** `EServerMode`, `SteamGameServer_Init*`, server accessor functions, game-server callback macro, optional `CSteamGameServerAPIContext` for version-safe mode.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Canonical entrypoint for dedicated server processes to initialize/login/run callbacks and access server interfaces.
- **Risks/notes:** Correct init order and mode selection impacts auth/security behavior; in `CSteamGameServerAPIContext::Init`, final null-check appears to test `m_pSteamGameServerStats` instead of `m_pSteamHTTP`, likely a copy-paste bug worth confirming in implementation.

