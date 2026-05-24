# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_113/isteammasterserverupdater.h

Source group: `group-018004-7b883e406c45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `isteamapps.h`
- **Purpose:** App entitlement/context interface (subscription, DLC, language, license mode).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION004`, callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- **Dependencies:** `AppId_t`, callback base constants from `isteamclient.h`.
- **Integration role:** Retrieved through `ISteamClient::GetISteamApps`; used by client runtime/license gating.
- **Risks:** Entitlement checks are stateful; DLC install ownership timing is async; returned `char*` values are transient.
- **Study notes:** Track how DLC APIs pair with `DlcInstalled_t` and purchase-time semantics.

## `isteamappticket.h`
- **Purpose:** Versioned access to raw app ownership ticket internals for stronger ownership validation/DRM.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, `AppId_t`-style indices).
- **Integration role:** Likely consumed by DRM wrappers, not general gameplay logic.
- **Risks:** Buffer/index contract is brittle; field widths are version-implicit (appid/steamid layout assumptions).
- **Study notes:** Verify signature/index interpretation against exact SDK version.

## `isteamclient.h`
- **Purpose:** Root factory/transport interface to all Steam subsystems.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient010"`, callback domain base IDs (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, forward-declared subsystem interfaces.
- **Integration role:** Core object behind `SteamAPI_Init()` wrappers; controls interface version lookup per subsystem.
- **Risks:** Pipe/user lifetime misuse, wrong `pchVersion` strings, callback pump omissions.
- **Study notes:** Map callback ID ranges here to callback structs in other headers.

## `isteamfriends.h`
- **Purpose:** Friends/persona/clan/social overlay/rich presence APIs.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence limits, `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends009"`, many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, types like `CSteamID`, `CGameID`.
- **Integration role:** Social layer feeding UI, lobbies, invites, avatars, presence join flows.
- **Risks:** Persona/avatar data is asynchronous; callback ordering matters; transient string pointers.
- **Study notes:** Follow lobby/invite join paths across `ISteamFriends` + `ISteamMatchmaking`.

## `isteamgamecoordinator.h`
- **Purpose:** Message queue interface to per-game Game Coordinator backend.
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t` / `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Custom backend protocol transport for titles with GC architecture.
- **Risks:** Queue handling must size buffers correctly; failed sends need retry/backoff logic.
- **Study notes:** Correlate `unMsgType` mapping with game-specific protocol definitions (not in this file).

## `isteamgameserver.h`
- **Purpose:** Server-side authentication, presence, listing, and server reputation controls.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`, server flags (`k_unServerFlag*`), callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`, shared enums from `steamclientpublic.h`.
- **Integration role:** Main dedicated/listen server Steam contract, paired with `steam_gameserver.h`.
- **Risks:** Explicit warning not to mix old/new auth flows; heavy async callback dependency; auth/session cleanup symmetry required.
- **Study notes:** Document end-to-end connect flow: ticket acquisition -> validate -> approve/deny -> disconnect.

## `isteamgameserverstats.h`
- **Purpose:** Server-authoritative user stats/achievements read/write API.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, `CSteamID`, `EResult`.
- **Integration role:** Complements `ISteamGameServer` for official server-managed progression.
- **Risks:** Writes limited to approved stats/IP ranges; `k_EResultInvalidParam` means server-side correction/resync needed.
- **Study notes:** Note callback domain quirk (`GSStatsUnloaded_t` uses `k_iSteamUserStatsCallbacks + 8`).

## `isteamgamestats.h`
- **Purpose:** Session/row-oriented gameplay telemetry ingestion API.
- **Important symbols/config:** `ISteamGameStats`, `STEAMGAMESTATS_INTERFACE_VERSION "SteamGameStats001"`, `EGameStatsAccountType`, callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h` for `EResult`, `RTime32`, `SteamAPICall_t`.
- **Integration role:** Backend analytics/event table recording separate from player-facing user stats.
- **Risks:** Manual row/session commit discipline required; API typo (`AddRowAtributeString`) is ABI-fixed.
- **Study notes:** Clarify operational difference vs `ISteamUserStats` before implementing telemetry.

## `isteamhttp.h`
- **Purpose:** Asynchronous HTTP request/response client wrapper.
- **Important symbols/config:** `HTTPRequestHandle`, `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION001`, callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Network utility for web-backed game features.
- **Risks:** Must `ReleaseHTTPRequest` to avoid leaks; response reads require exact buffer sizing; offline mode modifies behavior (cache-only header).
- **Study notes:** Comment notes support ambiguity around `http/https`; treat by runtime testing/version docs.

## `isteammasterserverupdater.h`
- **Purpose:** Server advertisement heartbeat/update protocol to Steam master servers.
- **Important symbols/config:** `ISteamMasterServerUpdater`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION "SteamMasterServerUpdater001"`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Feeds server browser discoverability and rules data.
- **Risks:** GameSocketShare mode requires strict packet pump sequence (`HandleIncomingPacket` then `GetNextOutgoingPacket` loop).
- **Study notes:** Preserve host-order IP/port assumptions in packet forwarding code.

## `isteammatchmaking.h`
- **Purpose:** Matchmaking/lobby/favorites/server-list APIs plus callback interfaces.
- **Important symbols/config:** `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, `ISteamMatchmaking`, `ISteamMatchmakingServers`, interface versions (`SteamMatchMaking008`, `SteamMatchMakingServers002`), extensive lobby/server callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery and lobby orchestration layer.
- **Risks:** Many async handles/callback lifetimes; `CancelQuery`/`ReleaseRequest` requirements to avoid callback into destroyed objects.
- **Study notes:** Lobby filter calls are one-shot per `RequestLobbyList`; reapply each query.

## `isteamnetworking.h`
- **Purpose:** P2P transport plus legacy socket-like networking API.
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket state/type enums, `ISteamNetworking`, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks for session/socket events.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Gameplay packet transport (primarily P2P path).
- **Risks:** Packet size/ordering constraints; explicit session acceptance/closure required; legacy socket API marked older/deprecation-prone.
- **Study notes:** Prefer modern P2P methods; keep channel usage consistent between send/read.

## `isteamps3overlayrenderer.h`
- **Purpose:** PS3-only rendering/input contract for Steam overlay.
- **Important symbols/config:** `EOverlayGradientDirection`, `STEAM_COLOR_*` macros, `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`.
- **Dependencies:** `cell/pad.h`.
- **Integration role:** Game engine implements host renderer; Steam drives overlay drawing/input capture.
- **Risks:** Texture lifetime rule is strict (no eviction after upload); input must be suppressed while overlay consumes pad events.
- **Study notes:** Render hook timing is explicit: call near buffer flip after game rendering.

## `isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs + UGC share/download interfaces.
- **Important symbols/config:** `UGCHandle_t`, platform sync flags, `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION004`, sync/share/download callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Save sync and content-sharing backbone; linked to leaderboards UGC attachment.
- **Risks:** Filenames are case-insensitive/lowercased automatically; pointer lifetimes for returned metadata are limited.
- **Study notes:** Track `FileShare` -> `RemoteStorageFileShareResult_t` -> UGC handle consumption path.

## `isteamuser.h`
- **Purpose:** Local user identity, authentication tickets, voice, connectivity, encrypted tickets.
- **Important symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, callback structs for connection/auth/payment/tickets.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Core per-user interface used by most client auth flows.
- **Risks:** Multiple paired lifecycle APIs must be balanced (`Begin/EndAuthSession`, `Get/CancelAuthTicket`, `Initiate/TerminateGameConnection`).
- **Study notes:** Voice API drops unread captured data; polling cadence matters.

## `isteamuserstats.h`
- **Purpose:** Player stats, achievements, and leaderboard management.
- **Important symbols/config:** stat/leaderboard limits, leaderboard enums/handles, `ISteamUserStats`, `STEAMUSERSTATS_INTERFACE_VERSION009`, callbacks for stats and leaderboard operations.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (`UGCHandle_t`).
- **Integration role:** Progression and ranking layer integrated with friends/community.
- **Risks:** Async sequencing strictness (`RequestCurrentStats` before local reads/writes); downloaded leaderboard entry handles are ephemeral.
- **Study notes:** Distinguish leaderboard metadata APIs vs score upload/download call results.

## `isteamutils.h`
- **Purpose:** User-independent utility surface (time, images, overlay, async call inspection).
- **Important symbols/config:** `ESteamAPICallFailure`, `ISteamUtils`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`, callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`, etc.).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Cross-cutting helper for callback plumbing and platform/runtime state.
- **Risks:** `GetAPICallResult` needs matching callback ID/size; event-driven render loops must honor `BOverlayNeedsPresent`.
- **Study notes:** Compare utility callback pump usage against `SteamAPI_RunCallbacks`.

## `matchmakingtypes.h`
- **Purpose:** Shared data models for matchmaking server queries/items.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C std headers; optionally `NETADR_H`; uses `CSteamID`.
- **Integration role:** Type bridge between `ISteamMatchmakingServers` queries and server browser UI/state.
- **Risks:** Fixed-size buffers + `strncpy` truncation; address `ToString` uses rotating static buffers (not thread-safe).
- **Study notes:** Query vs connection port distinction is central for correct connect behavior.

## `steam_api.h`
- **Purpose:** Main public Steam client API entrypoint and callback helper templates.
- **Important symbols/config:** `S_API` export macro, `SteamAPI_Init/Shutdown`, global interface getters, `CCallback`/`CCallResult`, version-safe `CSteamAPIContext`.
- **Dependencies:** Includes all primary client interface headers.
- **Integration role:** Typical application-facing integration layer around `ISteamClient`.
- **Risks:** Callback object lifetime/registration mistakes can crash; ABI note avoids virtual dtor in callback base.
- **Study notes:** `VERSION_SAFE_STEAM_API_INTERFACES` path pins interface-version fetches per module.

## `steam_gameserver.h`
- **Purpose:** Public game-server bootstrap/wrapper API.
- **Important symbols/config:** `EServerMode`, `SteamGameServer_Init` variants, gameserver getter functions, `STEAM_GAMESERVER_CALLBACK`, version-safe `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- **Integration role:** Server counterpart to `steam_api.h`, including callback loop and interface context.
- **Risks:** Wrong server mode/query-port setup impacts auth/listing/VAC behavior.
- **Study notes:** Trace context `Init()` version lookups against interface version constants.

## `steamclientpublic.h`
- **Purpose:** Core shared public contracts: result codes, auth enums, ID classes, common constants.
- **Important symbols/config:** `EResult`, `EVoiceResult`, auth enums, `CSteamID`, `CGameID`, notification/chat/account enums, utility constants/macros.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Foundational type system used across all Steamworks headers.
- **Risks:** Bitfield layout/endian assumptions in ID unions; misuse of sentinel IDs/account instances can create subtle logic bugs.
- **Study notes:** `CSteamID::IsValid()` rules are important for sanitizing external IDs.

## `steamencryptedappticket.h`
- **Purpose:** C-style helpers to decrypt and inspect encrypted app tickets.
- **Important symbols/config:** `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`, decrypt/validation/accessor APIs.
- **Dependencies:** `steam_api.h` types (`CSteamID`, `AppId_t`, `RTime32`).
- **Integration role:** Companion utilities for `ISteamUser::RequestEncryptedAppTicket` flows.
- **Risks:** Key length/format must match exactly; decrypted buffer ownership/size management is caller responsibility.
- **Study notes:** Header snippet lacks include guard; check inclusion strategy in surrounding build tree.

## `steamhttpenums.h`
- **Purpose:** Shared HTTP method/status enums for client/server UI code.
- **Important symbols/config:** `EHTTPMethod` (currently GET/HEAD/POST usable), `EHTTPStatusCode` full range.
- **Dependencies:** None beyond basic preprocessor guards.
- **Integration role:** Enum dependency for `ISteamHTTP`.
- **Risks:** Unsupported methods are explicitly omitted; apps should not assume full RFC verb support.
- **Study notes:** Treat `k_EHTTPStatusCodeInvalid` distinctly from transport/network failure.

## `steamps3params.h`
- **Purpose:** PS3-specific initialization and memory hook configuration structures.
- **Important symbols/config:** `SteamPS3Params_t`, path/field max constants, nested init blocks, `SteamPS3Memory_t` and allocation mode constants.
- **Dependencies:** Uses basic integer types from surrounding Steam headers.
- **Integration role:** Required argument payload for PS3 Steam API init paths.
- **Risks:** Fixed-size buffers and platform init flags demand strict bounds/consistency; allocator hooks can destabilize runtime if mismatched.
- **Study notes:** Separate persistent (`GameData`) vs temp (`SystemCache`) path usage when auditing PS3 support.

## `steamtypes.h`
- **Purpose:** Base cross-platform primitive and Steam-specific typedef/constants.
- **Important symbols/config:** integer typedefs, `POSIX`/`X64BITS`/`VALVE_BIG_ENDIAN` macro handling, ID typedefs (`AppId_t`, `SteamAPICall_t`, etc.), invalid constants.
- **Dependencies:** None external; designed as lowest-level include.
- **Integration role:** Universal type foundation for all SDK headers in this group.
- **Risks:** Platform/compiler assumptions (notably GCC checks, endian flags) can break portability if mirrored incorrectly.
- **Study notes:** `AppId_t` invalid value is `0`; keep that convention consistent in wrappers and tests.

