# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteammasterserverupdater.h

Source group: `group-017999-3c2b3ea3ef52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamapps.h`
- **Purpose:** Minimal app-entitlement interface (`ISteamApps`) for subscription status, language, and DLC ownership/install checks.
- **Important symbols/config:** `STEAMAPPS_INTERFACE_VERSION003`; callback `DlcInstalled_t` with ID `k_iSteamAppsCallbacks + 5`.
- **Dependencies:** Uses `AppId_t` and callback base constants from shared Steam headers (`steamtypes.h`/`isteamclient.h` transitively).
- **Integration role:** Client game checks whether user owns base game/related app/DLC and reacts to async DLC install callback.
- **Risks:** `const char*` return values are likely transient; caching pointers is unsafe. Ownership vs installation can be confused (`BIsSubscribedApp` vs `BIsDlcInstalled`).
- **Study notes:** Keep interface-version string matching exact when obtaining via `ISteamClient::GetISteamApps`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamclient.h`
- **Purpose:** Root factory/connection interface to Steam client (`ISteamClient`) for creating pipe/user handles and retrieving all other interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient009"`; callback ID namespaces (`k_iSteam*Callbacks`).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all interface classes.
- **Integration role:** Central dependency injection point; gameservers and clients resolve versioned interfaces through this.
- **Risks:** Wrong `pchVersion` string returns null interfaces. Lifetime/order issues around pipe/user creation/release can break callback dispatch.
- **Study notes:** Callback-base enum block is foundational; many other headers depend on these numeric ranges.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamfriends.h`
- **Purpose:** Friends/persona/clan/lobby-social overlay API surface.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EAvatarSize`, `k_cchPersonaNameMax`, `k_cubChatMetadataMax`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends006"`.
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `CGameID`, callback bases.
- **Integration role:** Social graph queries, overlay activation, lobby invite flows, and persona state callbacks for UI/game state sync.
- **Risks:** Async persona/lobby data arrival can produce temporary empty/unknown names. Many APIs require membership/visibility constraints; misuse causes false assumptions.
- **Study notes:** Track callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, join-request callbacks) for event-driven architecture.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamgamecoordinator.h`
- **Purpose:** App-specific message queue interface to a Game Coordinator backend.
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** Includes `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin send/poll/retrieve transport for custom protocol messages between game client and GC service.
- **Risks:** Buffer sizing errors (`k_EGCResultBufferTooSmall`) can stall message consumption if not retried correctly.
- **Study notes:** Message framing is caller-defined (`unMsgType` + payload); protocol contract lives outside this header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamgameserver.h`
- **Purpose:** Dedicated/listen server API for auth, status publication, policy, and master-server presence.
- **Important symbols/config:** `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`; server flags (`k_unServerFlag*`); callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`; relies on many enums/types from `steamclientpublic.h` (`EDenyReason`, `EResult`, `EUserHasLicenseForAppResult`).
- **Integration role:** Authoritative server identity/auth path paired with client `InitiateGameConnection`; publishes metadata for browser/matchmaking.
- **Risks:** Auth flow is multi-step and async; accepting players before approval callback is unsafe. Misconfigured server flags/ports hurt visibility or VAC signaling.
- **Study notes:** `BSetServerType` comments indicate legacy/awkward API evolution; likely compatibility surface in Proton shims.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamgameserverstats.h`
- **Purpose:** Server-side per-user stats/achievement read-write API.
- **Important symbols/config:** `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `SteamAPICall_t`, `CSteamID`, `EResult`.
- **Integration role:** Official servers update player progression centrally, complementary to client `ISteamUserStats`.
- **Risks:** Writes only succeed for allowed stats and authorized official server IP ranges; silent false returns possible if misconfigured.
- **Study notes:** Request-then-read pattern is mandatory (`RequestUserStats` before `GetUserStat`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamgamestats.h`
- **Purpose:** Session/row telemetry API for gameplay analytics ingestion.
- **Important symbols/config:** `STEAMGAMESTATS_INTERFACE_VERSION "SteamGameStats001"`, `EGameStatsAccountType`, callbacks `GameStatsSessionIssued_t` and `GameStatsSessionClosed_t`.
- **Dependencies:** Includes `isteamclient.h`; uses `RTime32`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Structured event/session logging separate from achievements/leaderboards.
- **Risks:** Typo in method name `AddRowAtributeString` is ABI-significant; wrappers must preserve exact signature.
- **Study notes:** Sequence matters: open session, add attributes/rows, commit rows, close session.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteammasterserverupdater.h`
- **Purpose:** Game server master-list advertisement and query-response helper.
- **Important symbols/config:** `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`; `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION "SteamMasterServerUpdater001"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Lets server publish metadata/rules and optionally multiplex traffic on game UDP socket.
- **Risks:** In GameSocketShare mode, caller must correctly forward `0xFFFFFFFF` packets and drain outgoing queue each frame; mishandling breaks listing.
- **Study notes:** Distinguish startup data (`SetBasicServerData`) vs dynamic key/value updates.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteammatchmaking.h`
- **Purpose:** Lobby/favorites matchmaking plus server-list query callback interfaces.
- **Important symbols/config:** `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, `k_nMaxLobbyKeyLength`, `STEAMMATCHMAKING_INTERFACE_VERSION`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** End-to-end multiplayer discovery stack: lobby creation/join/chat/metadata and direct server browser querying.
- **Risks:** Heavy async callback lifecycle; failing to cancel/release requests before callback owner destruction can crash (explicitly warned in comments).
- **Study notes:** Request filters reset per `RequestLobbyList`; must reapply every call.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/network sockets API (sessionless P2P + older socket model).
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, `SNetSocket_t`, `ESNetSocketState`, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking003"`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer for peer/game-server data before newer SteamNetworkingSockets era.
- **Risks:** MTU/packet-size limits and reliability choices can cause drops/stalls; callback comment has naming mismatch (`AcceptP2PPacketsFromUser` vs method `AcceptP2PSessionWithUser`), indicating doc drift.
- **Study notes:** API explicitly marks listen/connect socket subset as older and eventually removable.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamremotestorage.h`
- **Purpose:** Small cloud-file API for read/write/list/quota.
- **Important symbols/config:** `STEAMREMOTESTORAGE_INTERFACE_VERSION002`; filename normalization note (case-insensitive, lowercased).
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Save/config persistence synced via Steam remote storage cache.
- **Risks:** Case-folding may collide files unexpectedly on case-sensitive local assumptions.
- **Study notes:** API is intentionally minimal in this SDK version (no async/conflict APIs here).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamuser.h`
- **Purpose:** Local user identity, auth tickets/sessions, connection state, voice capture, and legacy usage hooks.
- **Important symbols/config:** `CallbackMsg_t`, `HSteamCall`, `STEAMUSER_INTERFACE_VERSION "SteamUser013"`, multiple connection/auth callbacks.
- **Dependencies:** Includes `isteamclient.h`; uses many types/enums from `steamclientpublic.h`.
- **Integration role:** Core authentication path for joining servers and validating peers; foundational for most gameplay flows.
- **Risks:** Ticket/session lifecycle must be paired (`GetAuthSessionTicket`/`CancelAuthTicket`, `BeginAuthSession`/`EndAuthSession`); leaks or stale auth can block joins.
- **Study notes:** `InitiateGameConnection`/`TerminateGameConnection` must align with server-side `SendUserConnectAndAuthenticate`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamuserstats.h`
- **Purpose:** Client stats, achievements, and leaderboard API.
- **Important symbols/config:** stat/leaderboard size limits, leaderboard enums, `LeaderboardEntry_t`, `STEAMUSERSTATS_INTERFACE_VERSION007`, rich callback set.
- **Dependencies:** Includes `isteamclient.h`; integrates with friends API for leaderboard persona display.
- **Integration role:** Persistent progression and ranking for client experience.
- **Risks:** Many operations are async; mismanaging call results vs callbacks can produce stale UI/state. Entry handles become invalid after consumption per comments.
- **Study notes:** Clear split between local user stats and remote user stats (`RequestUserStats` + getters).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/isteamutils.h`
- **Purpose:** User-independent utility surface: timing, locale, images, overlay, async call polling, file signature check.
- **Important symbols/config:** `ESteamAPICallFailure`, `SteamAPIWarningMessageHook_t`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`, `ECheckFileSignature`.
- **Dependencies:** Includes `isteamclient.h`; shares warning-hook typedef with `isteamclient.h`.
- **Integration role:** Cross-cutting runtime helpers and low-level callback/result plumbing.
- **Risks:** Duplicate hook typedef across headers can create include-order/ODR friction in strict builds if altered.
- **Study notes:** `RunFrame`/`GetIPCCallCount` duplicated conceptually in `ISteamClient`; wrappers should keep behavior consistent.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/matchmakingtypes.h`
- **Purpose:** Value types for matchmaking/server browser (key-value filters, server address, server item struct).
- **Important symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C std headers (`stdio.h`, `string.h`), `CSteamID` type assumed from broader include graph.
- **Integration role:** Shared DTO layer between `ISteamMatchmakingServers` APIs and caller callbacks.
- **Risks:** `strncpy` use without explicit null termination can produce non-terminated buffers if input is max-length or larger.
- **Study notes:** `ToString` uses rotating static buffers (`s[4][64]`), not thread-safe/reentrant.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/steam_api.h`
- **Purpose:** Public C API entrypoint/wrapper around Steam client interfaces and callback helper templates.
- **Important symbols/config:** `S_API` export macro, `SteamAPI_Init/Shutdown/RunCallbacks`, `SteamXXXX()` accessors, `CCallback`/`CCallResult` templates, optional `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Aggregates most interface headers.
- **Integration role:** Main integration surface used by game code; hides direct pipe/user management in common cases.
- **Risks:** ABI-sensitive templates and callback registration lifecycle; unregistering/canceling is required to avoid dangling callbacks.
- **Study notes:** Version-safe mode forces explicit `CSteamAPIContext::Init()` and per-interface version negotiation.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/steam_gameserver.h`
- **Purpose:** Game-server-side convenience wrapper analogous to `steam_api.h`.
- **Important symbols/config:** `EServerMode`, `SteamGameServer_Init`, accessors for server interfaces, server callback macro `STEAM_GAMESERVER_CALLBACK`.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Single include for dedicated server bootstrap and callback pump.
- **Risks:** Correct port/mode setup is critical (especially `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE` behavior).
- **Study notes:** Version-safe context (`CSteamGameServerAPIContext`) mirrors client context pattern.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/steamclientpublic.h`
- **Purpose:** Core shared public types/enums/classes used across all interfaces.
- **Important symbols/config:** `EResult`, auth/deny/voice enums, `EUniverse`, `EAccountType`, `EChatEntryType`, `CSteamID`, `CGameID`, constants for IDs/ports.
- **Dependencies:** Includes `steamtypes.h`; intentionally designed as portable low-level header.
- **Integration role:** Canonical ABI contract for IDs, callbacks, result codes, and account modeling.
- **Risks:** Bitfield layout in `CSteamID` and packed structs are ABI-sensitive across compilers/platforms; wrapper must preserve packing assumptions.
- **Study notes:** Includes hidden/legacy constructors and compatibility constants (`k_steamIDOutofDateGS`, etc.) useful for edge-case interpretation.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_110/steamtypes.h`
- **Purpose:** Fundamental fixed-width typedefs, platform detection, and base Steam scalar/handle types.
- **Important symbols/config:** `uint8..uint64`, `intp/uintp`, `AppId_t`, `DepotId_t`, `RTime32`, `SteamAPICall_t`, invalid constants.
- **Dependencies:** Platform/compiler macros (`_WIN32`, `__GNUC__`, `POSIX`, `X64BITS`).
- **Integration role:** Lowest-level type foundation for all other SDK headers.
- **Risks:** Macro-driven platform branching can conflict with external build defines; incorrect `POSIX`/compiler assumptions could alter ABI types.
- **Study notes:** `AppId_t`/`DepotId_t` comments explicitly warn these are protocol-baked integer sizes.

