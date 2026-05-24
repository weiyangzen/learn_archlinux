# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteammasterserverupdater.h

Source group: `group-018007-aa88613bf26f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamapps.h`
- **Purpose:** App entitlement/runtime metadata API (subscription, DLC, language, free-weekend state).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION004`; callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`; enum `ERegisterActivactionCodeResult` (note spelling).
- **Dependencies:** Relies on shared Steam types (`AppId_t`, `SteamAPICall_t`, callback ID base from `isteamclient.h`).
- **Integration role:** Gate gameplay/features by ownership and install state; trigger DLC install/uninstall and react via callbacks.
- **Risks/study notes:** Pointer-returned strings are transient; callback ID coupling is strict; PS3-only activation code path is conditionally compiled.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamappticket.h`
- **Purpose:** Minimal interface to fetch raw app ownership ticket bytes plus offsets for app/steam/signature fields.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` only; caller must understand ticket layout implied by interface version.
- **Integration role:** Used by DRM/ownership validation code needing stronger proof than simple entitlement checks.
- **Risks/study notes:** Buffer/offset misuse is easy; format assumptions are version-sensitive and undocumented beyond comments.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamclient.h`
- **Purpose:** Root factory/transport interface for all Steam subsystem interfaces via user/pipe handles.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`; `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient011"`; callback base enums (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, forward-declared subsystem interfaces.
- **Integration role:** Central ABI entrypoint used by wrappers (`steam_api.h`, `steam_gameserver.h`) to resolve versioned interfaces.
- **Risks/study notes:** Handle lifecycle correctness is critical; wrong `pchVersion` returns null/mismatch; callback ID constants are cross-header contract.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamfriends.h`
- **Purpose:** Social graph/persona/overlay/rich-presence/clan APIs.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends009"`; many callback structs.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h` (`CSteamID`, chat enums, callback ranges).
- **Integration role:** Drives in-game social UI, invites, overlay actions, lobby-friend context, avatar loading.
- **Risks/study notes:** Heavy async behavior (persona/avatar/clan data) requires callback-driven state machine; many returned `char*` are non-owning/transient.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamgamecoordinator.h`
- **Purpose:** Thin message queue interface to app-specific Game Coordinator backend.
- **Important symbols/config:** `EGCResults`; `ISteamGameCoordinator`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Foundation for titles that implement protobuf/custom GC protocols over Steam transport.
- **Risks/study notes:** Caller-managed buffers and message typing; `RetrieveMessage` preserves queue head on too-small buffer, so loops must handle retry correctly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamgameserver.h`
- **Purpose:** Dedicated/listen server auth, session, listing, policy, reputation, and server-side tickets.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`; server flags `k_unServerFlag*`; callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared auth/licensing enums in `steamclientpublic.h`.
- **Integration role:** Authoritative multiplayer server integration with Steam identity, VAC signals, and master-server exposure.
- **Risks/study notes:** Legacy auth APIs coexist with “new auth system” APIs (must not mix); async approval/deny callbacks are authoritative after initial ticket parse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` types/callback IDs.
- **Integration role:** Used by official servers to mutate whitelisted stats and persist to Steam backend.
- **Risks/study notes:** Writes only succeed for approved server IP ranges/stat definitions; failure path (`k_EResultInvalidParam`) implies reconciliation logic needed.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamgamestats.h`
- **Purpose:** Session/row-oriented telemetry API (gameplay stats tables) distinct from user stats/achievements.
- **Important symbols/config:** `ISteamGameStats`; `STEAMGAMESTATS_INTERFACE_VERSION "SteamGameStats001"`; `EGameStatsAccountType`; callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h` (`SteamAPICall_t`, `EResult`, `RTime32`).
- **Integration role:** Structured analytics pipeline (session attributes + row commits).
- **Risks/study notes:** No schema here; correctness depends on backend table conventions and strict call ordering (`GetNewSession` → attributes/rows → commit/end).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamhttp.h`
- **Purpose:** Async HTTP request/response interface inside Steam runtime.
- **Important symbols/config:** `HTTPRequestHandle`; `ISteamHTTP`; `STEAMHTTP_INTERFACE_VERSION001`; callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-game web API access with Steam-managed queueing/callback model.
- **Risks/study notes:** Must `ReleaseHTTPRequest` to avoid leaks; buffer-size handshake methods required; comments mention offline-mode cache behavior and mixed wording on http/https support.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteammasterserverupdater.h`
- **Purpose:** Server advertisement/update interface to Steam master servers, including GameSocketShare mode.
- **Important symbols/config:** `ISteamMasterServerUpdater`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`; `STEAMMASTERSERVERUPDATER_INTERFACE_VERSION "SteamMasterServerUpdater001"`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Publishes server visibility/metadata and handles master heartbeat/query packet flow.
- **Risks/study notes:** In GameSocketShare mode, packet pump ordering matters (`HandleIncomingPacket` then drain `GetNextOutgoingPacket` each frame).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteammatchmaking.h`
- **Purpose:** Lobby lifecycle, favorites/history servers, and server-list query callback interfaces.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`; enums `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`; `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking008"` and servers `"SteamMatchMakingServers002"`; many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary multiplayer discovery + pre-game coordination layer.
- **Risks/study notes:** Async-heavy; callback object lifetime/cancel requirements are explicit to avoid crashes; lobby filters reset per `RequestLobbyList()` call.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P transport + older socket-style API.
- **Important symbols/config:** `ISteamNetworking`; `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`; socket handles/types; `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`; callbacks for session request/fail/socket status.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer connectivity, NAT traversal/relay fallback, plus deprecated listen/connect abstraction.
- **Risks/study notes:** Two paradigms in one interface (sessionless P2P vs old sockets); packet size limits and reliability semantics are nuanced; channel/session cleanup required to avoid stale resources.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only contract between game renderer/input and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; color macros `STEAM_COLOR_*`; gradient enum.
- **Dependencies:** `cell/pad.h` and PS3 toolchain types (`DWORD`, `CellPadData`).
- **Integration role:** Lets Steam draw overlay via host-provided texture/quad callbacks and consume pad input.
- **Risks/study notes:** Strict texture lifetime rules (“must not evict”); platform-specific and likely irrelevant outside legacy PS3 compatibility paths.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O and UGC download/share APIs.
- **Important symbols/config:** `ISteamRemoteStorage`; `UGCHandle_t`; `EResolveConflict`, `ERemoteStoragePlatform`; interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION004`; sync/share/download callbacks.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Save/config cloud sync and lightweight UGC distribution.
- **Risks/study notes:** Filenames normalized to lowercase (case-insensitive behavior); mix of sync-state callbacks and platform-specific PS3/manual sync branches; transient filename pointer in UGC result.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots and hook screenshot key behavior.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; limits (`k_nScreenshotMaxTaggedUsers`, thumbnail width); version `STEAMSCREENSHOTS_INTERFACE_VERSION001`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Integrates game captures into Steam screenshot library and metadata.
- **Risks/study notes:** Hook mode shifts capture responsibility fully to game; handle lifetime is process-local only.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/ticket APIs.
- **Important symbols/config:** `ISteamUser`; `STEAMUSER_INTERFACE_VERSION "SteamUser016"`; auth/ticket methods (`GetAuthSessionTicket`, `BeginAuthSession`), voice methods, callbacks (`SteamServers*`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` plus many shared enums/types from `steamclientpublic.h`.
- **Integration role:** Core user binding for client runtime and multiplayer authentication handshake.
- **Risks/study notes:** Multiple auth paths (legacy handshake and ticket APIs) require disciplined usage; voice APIs are frame-driven and lossy if unread; PS3 login/link variants add divergent flows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamuserstats.h`
- **Purpose:** Client stats/achievements plus leaderboards/global stats.
- **Important symbols/config:** `ISteamUserStats`; leaderboard handles/types and enums; `STEAMUSERSTATS_INTERFACE_VERSION010`; numerous callback structs (`UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.).
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (`UGCHandle_t`).
- **Integration role:** Player progression and competitive ranking layer, including async leaderboard operations.
- **Risks/study notes:** Many APIs require prior async fetch success; callback ID collision risk visible (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12` in this header).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/isteamutils.h`
- **Purpose:** User-independent utility services: timing, images, async call inspection, overlay state, signature checks.
- **Important symbols/config:** `ISteamUtils`; `ESTeamAPICallFailure`; `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`; callbacks like `SteamAPICallCompleted_t`, `SteamShutdown_t`, `CheckFileSignature_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Cross-cutting runtime support and diagnostics used by many subsystems.
- **Risks/study notes:** Overlay/present coupling can affect event-driven render loops; APICall result APIs are low-level and easy to misuse without exact callback type.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data types and small inline utilities.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`; `servernetadr_t`; `gameserveritem_t`; `EMatchMakingServerResponse`.
- **Dependencies:** C stdlib headers, plus optional `NETADR_H`; implicit `CSteamID` use in `gameserveritem_t`.
- **Integration role:** Data model for `ISteamMatchmakingServers` queries and server metadata presentation.
- **Risks/study notes:** Fixed-size C buffers with `strncpy` truncation; static rotating buffers in `ToString` are not thread-safe.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/steam_api.h`
- **Purpose:** Public client-side Steam API loader/wrapper and callback helper templates.
- **Important symbols/config:** lifecycle funcs (`SteamAPI_Init`, `Shutdown`, `RunCallbacks`), global accessors (`SteamUser()` etc.), `CCallback`/`CCallResult`, optional `VERSION_SAFE_STEAM_API_INTERFACES` with `CSteamAPIContext`.
- **Dependencies:** Pulls most interface headers; platform/export macros.
- **Integration role:** Main SDK surface most games compile against; maps async call results/callbacks into user objects.
- **Risks/study notes:** ABI safety depends on interface version strings and init path choice; callback registration lifetime errors can cause use-after-free style crashes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/steam_gameserver.h`
- **Purpose:** Server-side wrapper API parallel to `steam_api.h`.
- **Important symbols/config:** `SteamGameServer_Init*`, `SteamGameServer_RunCallbacks`, accessor funcs (`SteamGameServer()`, `SteamMasterServerUpdater()`), `EServerMode`, `CSteamGameServerAPIContext`.
- **Dependencies:** `steam_api.h`, server interfaces (`isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`).
- **Integration role:** Canonical bootstrap/access layer for dedicated server binaries.
- **Risks/study notes:** Query-port GameSocketShare behavior is configuration-sensitive; version-safe path depends on global `g_pSteamClientGameServer` setup.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/steamclientpublic.h`
- **Purpose:** Fundamental shared types/enums and ID classes for Steam client protocol-facing APIs.
- **Important symbols/config:** `EResult`, auth/voice/license enums, `EAccountType`, `CSteamID`, `CGameID`, callback helper typedefs/constants.
- **Dependencies:** `steamtypes.h`; optional compile-time hooks (`STEAM`, `CHECKSUM_CRC_H`, `NETADR_H` etc.).
- **Integration role:** Core ABI substrate used by nearly every other header.
- **Risks/study notes:** Bitfield layout/endian assumptions are critical; many values are persistence/protocol-stable (“do not renumber”), so forks must preserve exact numeric constants.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/steamencryptedappticket.h`
- **Purpose:** Utility C API for decrypting/parsing encrypted app tickets from `ISteamUser`.
- **Important symbols/config:** `k_nSteamEncryptedAppTicketSymmetricKeyLen`; functions `SteamEncryptedAppTicket_BDecryptTicket`, `_BIsTicketForApp`, ownership/VAC checks, accessors for issue time/SteamID/AppID/user data.
- **Dependencies:** Includes `steam_api.h` for types (`AppId_t`, `CSteamID`, `RTime32`).
- **Integration role:** Post-auth verification path for titles using encrypted app tickets/server validation.
- **Risks/study notes:** Header has no include guard in snippet; strict key length and caller-managed buffers make misuse likely if size checks are weak.

