# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteammasterserverupdater.h

Source group: `group-018039-f8fd6292c25e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamapps.h`
- **Purpose:** App/license-facing client API (subscription state, DLC, install paths, launch params, beta branch, corruption reporting).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION006`, `k_cubAppProofOfPurchaseKeyMax`, callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Relies on `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, callback base `k_iSteamAppsCallbacks` from `isteamclient.h`.
- **Integration role:** Game uses this for ownership-gated features, DLC UX, branch-aware behavior, and runtime launch argument parsing.
- **Risks:** Many methods are ownership vs install sensitive (`BIsAppInstalled` != owned); launch param keys prefixed `@`/`_` are reserved; async key request requires callback handling.
- **Study notes:** Track distinction among subscription modes (`free weekend`, borrowed owner via `GetAppOwner`), and callback-driven updates while game is running.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamappticket.h`
- **Purpose:** Minimal interface for extracting ownership-ticket layout info for DRM/ownership checks.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` scalar types (`uint32`, etc.).
- **Integration role:** Consumer gets raw ticket blob + offsets for appid/steamid/signature parsing.
- **Risks:** Caller must provide correctly sized buffer and interpret offsets against versioned ticket layout.
- **Study notes:** This is intentionally narrow; signature offset/size fields indicate trust boundary handling happens outside this header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamclient.h`
- **Purpose:** Root factory/transport interface for Steam APIs (user, friends, apps, networking, HTTP, UGC, etc.).
- **Important symbols/config:** `ISteamClient`, `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback base enums (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; compile-time packing macros (`VALVE_CALLBACK_PACK_SMALL/LARGE`) and `ValvePackingSentinel_t` asserts.
- **Integration role:** Central entrypoint for interface version negotiation and multi-user/multi-pipe setups beyond `SteamAPI_Init()`.
- **Risks:** ABI packing mismatches are critical; wrong `pchVersion` strings return incompatible/null interfaces; lifecycle errors around pipes/users can break callback routing.
- **Study notes:** Callback ID base constants here define event namespace for all other headers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamcontroller.h`
- **Purpose:** Legacy native Steam Controller interface (init/frame/state/haptics/override mode).
- **Important symbols/config:** `ISteamController`, `MAX_STEAM_CONTROLLERS=8`, `ESteamControllerPad`, `STEAMCONTROLLER_INTERFACE_VERSION`.
- **Dependencies:** `isteamclient.h`, `steamcontrollerpublic.h`, packing macros.
- **Integration role:** Optional input path for Steam Controller-specific behavior and haptic feedback.
- **Risks:** Requires explicit `Init/Shutdown`; stale/incorrect VDF path can disable bindings; API appears older/minimal vs newer input stacks.
- **Study notes:** Very small surface; likely bridged/translated by Proton layer rather than game-owned complex logic.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamfriends.h`
- **Purpose:** Social graph/persona/overlay/chat/clan/follower APIs.
- **Important symbols/config:** `ISteamFriends`, `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence limits (`k_cchMaxRichPresence*`), interface `SteamFriends014`.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, many Steam IDs and chat enums, callback IDs under `k_iSteamFriendsCallbacks`.
- **Integration role:** Drives in-game friend lists, join/invite flows, overlay navigation, clan chat, and presence-based matchmaking hooks.
- **Risks:** Data is highly async (persona/avatar presence); several getters return transient `char*`; callback ordering matters for UI consistency.
- **Study notes:** Distinguish synchronous visibility checks from async fetch paths (`RequestUserInformation`, `RequestClanOfficerList`, follower calls).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamgamecoordinator.h`
- **Purpose:** Message queue interface to app-specific Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`, version `SteamGameCoordinator001`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin binary message transport for games with GC-driven features (inventory/match systems, etc.).
- **Risks:** Buffer sizing on retrieve is caller-managed; failed send does not imply retry policy; message typing is app-protocol-specific.
- **Study notes:** Poll/consume pattern: check `IsMessageAvailable` then `RetrieveMessage`, or react to callbacks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamgameserver.h`
- **Purpose:** Full dedicated/listen server Steam integration (logon, auth, server browser metadata, heartbeats, reputation).
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, server flags `k_unServerFlag*`, major callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; uses many auth/result enums from shared Steam types.
- **Integration role:** Authoritative server identity/auth path + server discovery data publication to Steam backend/master.
- **Risks:** Legacy and “new auth system” APIs coexist; comments explicitly warn not to mix; incorrect heartbeat/socket-share handling can break discoverability.
- **Study notes:** Clear pre/post-login state boundary: identity fields set before `LogOn`, mutable runtime fields afterward.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamgameserverstats.h`
- **Purpose:** Server-side stat/achievement read-write for connected users.
- **Important symbols/config:** `ISteamGameServerStats`, version `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, callback bases from both game-server-stats and user-stats domains.
- **Integration role:** Lets official servers mutate validated per-user stats/achievements and persist them.
- **Risks:** Writes are restricted to approved official servers/stat definitions; rejected uploads require reconciliation on `k_EResultInvalidParam`.
- **Study notes:** Explicitly async request/store lifecycle; avoid assuming cache freshness for non-currently-playing users.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming response mode.
- **Important symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `INVALID_HTTPREQUEST_HANDLE`, version `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t/HeadersReceived_t/DataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Non-blocking web/API requests tied into Steam callback loop and request handles.
- **Risks:** Must `ReleaseHTTPRequest` to avoid leaks; body/header buffer sizing is manual; offline mode changes behavior (cache-only semantics).
- **Study notes:** Two retrieval models: full body after completion vs streamed chunks requiring offset/size-accurate reads.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/disabled header.
- **Important symbols/config:** Only `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guard rail preventing accidental inclusion of obsolete API.
- **Risks:** Any include will hard-fail compilation.
- **Study notes:** Use server update paths exposed in `ISteamGameServer` instead.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteammatchmaking.h`
- **Purpose:** Lobby APIs + server-list query APIs + related callback interfaces.
- **Important symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, chat/member state enums.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamfriends.h`, callback base `k_iSteamMatchmakingCallbacks`.
- **Integration role:** Core multiplayer discovery/join path (favorites, lobbies, server browser requests/pings/rules/player lists).
- **Risks:** Filter state resets per `RequestLobbyList`; async callbacks can outlive objects unless canceled/released; ownership/permissions gate lobby mutations.
- **Study notes:** Includes explicit callback-interface lifecycle warnings; cancel in-flight queries before destroying handlers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamnetworking.h`
- **Purpose:** Legacy P2P and socket-style networking APIs (pre-modern networking stack).
- **Important symbols/config:** `ISteamNetworking`, `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, `SNetSocket_t`, `ESNetSocketState`, version `SteamNetworking005`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback base `k_iSteamNetworkingCallbacks`.
- **Integration role:** Transport layer for peer comms with NAT traversal/relay fallback plus older listen/connect model.
- **Risks:** Packet size constraints (~1200 bytes for UDP-like paths); session acceptance required on inbound requests; old socket API marked as legacy.
- **Study notes:** Distinguish session-less P2P channel API from older socket handles to avoid mixing patterns.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay rendering/input host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB helper macros.
- **Dependencies:** `cell/pad.h`; PS3 platform types (`DWORD`, `CellPadData`).
- **Integration role:** Game supplies texture draw/update primitives; Steam drives overlay render and input consumption.
- **Risks:** Platform-specific and not portable; texture lifecycle rules are strict (“must not evict” uploaded textures).
- **Study notes:** Useful historical context for cross-platform overlay architecture, but likely inactive in modern Linux/Proton runtime.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API + legacy Workshop publishing/subscription APIs.
- **Important symbols/config:** `ISteamRemoteStorage`, limits (`k_unMaxCloudFileChunkSize`, filename/tag/title constants), many enums (`ERemoteStoragePlatform`, `EWorkshopFileType`, `EUGCReadAction`), version `...012`.
- **Dependencies:** `isteamclient.h`, callback IDs under `k_iClientRemoteStorageCallbacks`.
- **Integration role:** Save sync, cloud UGC transfer/read, and older workshop lifecycle operations.
- **Risks:** Strict size/chunking constraints; many async calls with large callback payloads; naming is case-insensitive and normalized lowercase.
- **Study notes:** Header mixes core Cloud APIs and older workshop surfaces; newer ecosystems may use `ISteamUGC` for query/discovery patterns.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging integration with Steam overlay/library.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, limits (`k_nScreenshotMaxTaggedUsers`, `k_ScreenshotThumbWidth`), version `...002`.
- **Dependencies:** `isteamclient.h`; uses `PublishedFileId_t` (from remote storage domain).
- **Integration role:** Lets game write raw frames, import files, hook screenshot hotkey, and annotate screenshots.
- **Risks:** Hook mode transfers responsibility to game for responding to `ScreenshotRequested_t`; thumbnail sizing constraints for supplied thumbnails.
- **Study notes:** Handle validity is process-lifetime only; async `ScreenshotReady_t` gates safe tagging workflows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamugc.h`
- **Purpose:** UGC discovery/query/detail API (separate from remote storage upload flows).
- **Important symbols/config:** `ISteamUGC`, `UGCQueryHandle_t`, query/user list/sort enums, `SteamUGCDetails_t`, version `...001`.
- **Dependencies:** `isteamclient.h`; reuses remote-storage/workshop constants and types.
- **Integration role:** Search/filter/paginate workshop-like content and request detailed metadata.
- **Risks:** Query handles must be released; result fields are large and partially optional depending on query options; app ID constraints on query creation.
- **Study notes:** Clear query lifecycle: create -> set filters/options -> send -> pull indexed results -> release handle.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamunifiedmessages.h`
- **Purpose:** Generic serialized RPC/notification channel to Steam “unified messages” services.
- **Important symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, `k_InvalidUnifiedMessageHandle`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Packing macros from `isteamclient.h`; uses `EResult`.
- **Integration role:** Lower-level service-method transport for non-standard or non-C++ integrations.
- **Risks:** Caller owns binary serialization/deserialization correctness; handle release is explicit.
- **Study notes:** `SendMethod` is async with context echo; `SendNotification` is fire-and-forget.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/ticket/account API.
- **Important symbols/config:** `ISteamUser`, `CallbackMsg_t`, interface `SteamUser017`, auth/voice methods, callbacks like `ValidateAuthTicketResponse_t`, `EncryptedAppTicketResponse_t`.
- **Dependencies:** `isteamclient.h`; many shared enums/types (auth results, voice results, IDs).
- **Integration role:** Primary user-side trust/auth path used before server join and for DLC/license checks with other interfaces.
- **Risks:** Auth ticket lifecycle must be paired (`Get/Begin/End/Cancel`); voice capture requires high-frequency polling; multiple legacy and platform-specific flows coexist.
- **Study notes:** Important separation between game-server handshake (`InitiateGameConnection`) and general auth session ticket APIs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamuserstats.h`
- **Purpose:** Stats/achievements/leaderboards/global stats interfaces.
- **Important symbols/config:** `ISteamUserStats`, `LeaderboardEntry_t`, many leaderboard enums, interface `...011`, callbacks `UserStatsReceived_t`, `Leaderboard*`, `GlobalStatsReceived_t`.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` in leaderboards).
- **Integration role:** Progression data pipeline (local set/get, server store), social ranking, achievement metadata and global aggregates.
- **Risks:** Strong async sequencing (`RequestCurrentStats` before access, upload/download callbacks); duplicated callback id `+12` for `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` appears collision-prone in this SDK snapshot.
- **Study notes:** Handle/entry lifetime constraints matter (`SteamLeaderboardEntries_t` invalid after consumption).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/isteamutils.h`
- **Purpose:** Cross-cutting utility API: timing, locale, image decode, overlay status, async call introspection, Big Picture text input.
- **Important symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, `EGamepadTextInput*`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils006"`, callbacks like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `isteamclient.h`; callback base `k_iSteamUtilsCallbacks`.
- **Integration role:** Support layer used by many higher-level systems for callback plumbing and overlay coordination.
- **Risks:** Event-driven rendering apps may break overlay without `BOverlayNeedsPresent` handling; async result APIs are easy to mismatch by callback ID.
- **Study notes:** `GetSteamUILanguage` differs from per-game language in `ISteamApps`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_127/matchmakingtypes.h`
- **Purpose:** Shared data types/constants for server browser and matchmaking filter expression transport.
- **Important symbols/config:** size caps (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C std headers; conditional endian and `POSIX` helpers; optionally `NETADR_H` integration.
- **Integration role:** Backing structs used by `ISteamMatchmakingServers` request/response callbacks and server metadata presentation.
- **Risks:** Fixed-size C buffers require careful truncation handling; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe).
- **Study notes:** “key/value” is actually operation/operand for query filters; boolean-prefix filter grammar is documented in `isteammatchmaking.h`.

