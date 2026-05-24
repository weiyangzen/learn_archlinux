# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteammasterserverupdater.h

Source group: `group-018006-9c6c4b2c637a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamapps.h`
- Purpose: app/license/DLC surface (`ISteamApps`) for entitlement checks and install state.
- Important symbols/config: `STEAMAPPS_INTERFACE_VERSION004`, DLC APIs (`GetDLCCount`, `BGetDLCDataByIndex`, `InstallDLC`), callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`).
- Dependencies: `AppId_t`, `SteamAPICall_t`, callback base IDs from shared headers.
- Integration role: gameplay gating (ownership, region mode, language), optional DLC management.
- Risks/study notes: entitlement checks are async-sensitive in practice; treat returned `const char*` as non-owning/ephemeral; callback ID must align with shared callback enum set.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamappticket.h`
- Purpose: minimal interface to fetch ownership ticket bytes and offsets for appid/steamid/signature.
- Important symbols/config: `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- Dependencies: `steamtypes.h` (`uint32`, `AppId_t`).
- Integration role: DRM/ownership verification path outside normal high-level APIs.
- Risks/study notes: API is low-level and offset-based; caller must size/manage buffers correctly and understand ticket binary layout assumptions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamclient.h`
- Purpose: root factory/broker (`ISteamClient`) for all user/server interface pointers and lifecycle handles.
- Important symbols/config: `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient010"`, global callback-domain base constants (`k_iSteam*Callbacks`).
- Dependencies: `steamtypes.h`, `steamclientpublic.h`, forward declarations for all interfaces.
- Integration role: foundational ABI entrypoint used by `SteamAPI_Init` wrappers to fetch versioned interfaces.
- Risks/study notes: strict handle lifecycle (`CreateSteamPipe`/`ReleaseUser`/`BReleaseSteamPipe`); wrong version strings return null interface pointers; callback base enum changes are high-impact ABI breaks.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamfriends.h`
- Purpose: friends/social graph, presence, overlay launch, clan info, rich presence, invites.
- Important symbols/config: `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich-presence limits (`k_cchMaxRichPresence*`), `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends009"`, many callback structs.
- Dependencies: `isteamclient.h`, `steamclientpublic.h` (`CSteamID`, callback IDs, chat enums).
- Integration role: social UX glue for invites/lobbies/avatar loading and presence-driven join flows.
- Risks/study notes: many APIs are async-populated (names/avatars/officer lists); callback handling order matters; comments explicitly warn `const char*` pointer lifetime is transient.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamgamecoordinator.h`
- Purpose: message queue interface between game client and game coordinator backend.
- Important symbols/config: `EGCResults`, `SendMessage/IsMessageAvailable/RetrieveMessage`, `SteamGameCoordinator001`, callbacks `GCMessageAvailable_t` and `GCMessageFailed_t`.
- Dependencies: `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- Integration role: custom protocol transport for title-specific backend logic (inventory/match flow/etc.).
- Risks/study notes: queue semantics require correct polling + buffer sizing (`k_EGCResultBufferTooSmall` leaves message queued).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamgameserver.h`
- Purpose: game-server auth/session/presence/VAC/server-browser publication APIs.
- Important symbols/config: `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer010"`, server flags (`k_unServerFlag*`), auth APIs old/new, callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- Dependencies: `isteamclient.h`, shared enums/types from `steamclientpublic.h`.
- Integration role: authoritative server identity + player auth + server listing/metadata.
- Risks/study notes: header warns not to mix old/new auth flows; sequence correctness is critical (`SendUserConnectAndAuthenticate` then callbacks then `BUpdateUserData`); NAT/public-IP nuances affect discoverability.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamgameserverstats.h`
- Purpose: server-authoritative read/write of user stats/achievements.
- Important symbols/config: `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, request/store callbacks (`GSStatsReceived_t`, `GSStatsStored_t`).
- Dependencies: `isteamclient.h` and shared `CSteamID/EResult`.
- Integration role: official servers update player progression through Steam backend.
- Risks/study notes: writes only succeed for partner-authorized servers/stat fields; must refresh on invalid-param responses to stay in sync.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamgamestats.h`
- Purpose: session/row-based telemetry API for gameplay statistics ingestion.
- Important symbols/config: `SteamGameStats001`, `EGameStatsAccountType`, session callbacks (`GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`).
- Dependencies: `isteamclient.h` types (`SteamAPICall_t`, `EResult`, `RTime32`).
- Integration role: structured analytics pipeline (session attrs + row attrs + commits).
- Risks/study notes: caller-managed lifecycle (`GetNewSession` -> attrs/rows -> commit -> `EndSession`); typo `AddRowAtributeString` is part of ABI and must be used as-is.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamhttp.h`
- Purpose: asynchronous HTTP request/response interface exposed by Steam client.
- Important symbols/config: `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION001`, request builder/send/response read APIs, callback `HTTPRequestCompleted_t`.
- Dependencies: `isteamclient.h`, `steamhttpenums.h`.
- Integration role: in-client network calls tied into Steam callback system.
- Risks/study notes: must `ReleaseHTTPRequest` to avoid leaks; header text is inconsistent about HTTP/HTTPS support and should be validated against runtime behavior.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteammasterserverupdater.h`
- Purpose: server-side publishing heartbeats/rules to Steam master servers.
- Important symbols/config: `SteamMasterServerUpdater001`, GameSocketShare constant `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, packet pump methods, key/value rules.
- Dependencies: `isteamclient.h`.
- Integration role: enables discoverability in server browser and coordinates heartbeat/restart requests.
- Risks/study notes: GameSocketShare mode requires strict per-frame packet forwarding contract; bad query/update cadence harms listing freshness.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteammatchmaking.h`
- Purpose: favorites, lobbies, server-list APIs, and callback interfaces for matchmaking.
- Important symbols/config: lobby enums (`ELobbyType`, filters), `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking008"`, `ISteamMatchmakingServers`, many lobby/server callbacks.
- Dependencies: `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- Integration role: client discovery/join orchestration across lobby metadata, invites, and direct server query paths.
- Risks/study notes: many async call-result and callback lifetimes; docs repeatedly warn to cancel queries before callback host destruction to avoid use-after-free crashes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamnetworking.h`
- Purpose: legacy P2P/sessionless packet APIs plus older socket-style networking over Steam relay/NAT traversal.
- Important symbols/config: `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket state/type enums, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, P2P/socket callbacks.
- Dependencies: `steamtypes.h`, `steamclientpublic.h`.
- Integration role: transport layer for peer and server communication in older titles.
- Risks/study notes: first-packet/session acceptance behavior is easy to misuse; channel/session cleanup is mandatory to avoid stale state; API itself is marked as legacy in comments.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamps3overlayrenderer.h`
- Purpose: PS3-only host/render contract for Steam overlay drawing/input consumption.
- Important symbols/config: `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color extraction macros, gradient enum.
- Dependencies: `cell/pad.h`.
- Integration role: bidirectional bridge where game supplies render backend and Steam drives overlay frame/input flow.
- Risks/study notes: texture lifetime guarantees are strict (“must not evict/remove” once uploaded); input suppression rules can break game controls if ignored.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamremotestorage.h`
- Purpose: Steam Cloud file APIs plus UGC share/download primitives.
- Important symbols/config: `UGCHandle_t`, platform sync flags (`ERemoteStoragePlatform`), `STEAMREMOTESTORAGE_INTERFACE_VERSION004`, sync/share/download callbacks.
- Dependencies: `isteamclient.h`.
- Integration role: save/config sync and content exchange tied to app/account cloud settings.
- Risks/study notes: filenames are normalized to lowercase (cross-platform collision risk); pointer fields in callbacks (e.g., filename pointer) are non-permanent.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamuser.h`
- Purpose: user identity/login state, auth tickets, voice capture/compression, app ticket operations.
- Important symbols/config: `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, callback envelope `CallbackMsg_t`, auth methods (`GetAuthSessionTicket`, `BeginAuthSession`), many user/system callbacks.
- Dependencies: `isteamclient.h`, shared enums/types from `steamclientpublic.h`.
- Integration role: core per-user access point for multiplayer auth and session presence.
- Risks/study notes: voice API requires high-frequency polling and careful buffer sizing; auth ticket flow must pair begin/end/cancel correctly to avoid stale validation state.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamuserstats.h`
- Purpose: stats, achievements, leaderboards, global percentages/stats.
- Important symbols/config: name/detail limits, leaderboard handle typedefs, `STEAMUSERSTATS_INTERFACE_VERSION010`, comprehensive callback set.
- Dependencies: `isteamclient.h`, `isteamremotestorage.h` (UGC attachment).
- Integration role: progression + ranking subsystem with async read/write patterns.
- Risks/study notes: heavy async contract (find/download/upload callbacks); callback ID collision risk here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12` in this header).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/isteamutils.h`
- Purpose: utility layer (time/country/image decode/IPC call results/overlay state/signature checks).
- Important symbols/config: `ESteamAPICallFailure`, `STEAMUTILS_INTERFACE_VERSION005`, warning hook type, utility callbacks (`SteamAPICallCompleted_t`, `LowBatteryPower_t`).
- Dependencies: `isteamclient.h`.
- Integration role: cross-cutting runtime services used by both game and wrapper layers.
- Risks/study notes: IPC call-result APIs are easy to mismatch by callback type; overlay present-needs logic is critical for event-driven render loops.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/matchmakingtypes.h`
- Purpose: shared data structures for matchmaking filters, server addresses, and server item metadata.
- Important symbols/config: `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, server response enum.
- Dependencies: C std headers + `CSteamID` from broader SDK context.
- Integration role: data model consumed by `ISteamMatchmakingServers` query APIs.
- Risks/study notes: uses fixed-size char buffers and `strncpy`; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/steam_api.h`
- Purpose: primary client-side public API wrapper, exports, init/shutdown, callback helper templates.
- Important symbols/config: `S_API` export macro, `SteamAPI_Init/Shutdown/RunCallbacks`, interface getters, callback helpers (`CCallback`, `CCallResult`), optional `VERSION_SAFE_STEAM_API_INTERFACES`.
- Dependencies: nearly all major interface headers.
- Integration role: canonical front door for game code; maps raw `ISteamClient` + callback registry into ergonomic API.
- Risks/study notes: template callback system intentionally avoids virtual dtor for ABI reasons; in `CSteamAPIContext::Clear`, `m_pSteamHTTP` is not cleared in this snapshot (stale pointer risk on reuse).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/steam_gameserver.h`
- Purpose: game-server-side wrapper around Steam APIs, init modes, callbacks, and context helper.
- Important symbols/config: `EServerMode`, `SteamGameServer_Init*`, game-server getters, `STEAM_GAMESERVER_CALLBACK`, `CSteamGameServerAPIContext`.
- Dependencies: `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- Integration role: mirrors `steam_api.h` but scoped to dedicated/listed server processes.
- Risks/study notes: version-safe context depends on global `g_pSteamClientGameServer`; init parameter mismatches (ports/mode) directly affect auth and listing behavior.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/steamclientpublic.h`
- Purpose: foundational shared public types/enums (`EResult`, auth enums, `CSteamID`, `CGameID`, chat/account constants).
- Important symbols/config: enormous enum surface, bitfield-packed `CSteamID`, validity rules, `CGameID` type-encoded union.
- Dependencies: `steamtypes.h`.
- Integration role: type backbone for all other interfaces and callback payloads.
- Risks/study notes: bitfield layout/endian handling is delicate ABI territory; account/universe/type invariants in `CSteamID::IsValid` should be reviewed when debugging ID bugs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/steamencryptedappticket.h`
- Purpose: helper C API for decrypting/parsing encrypted app tickets from `ISteamUser`.
- Important symbols/config: symmetric key length `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`, decrypt + accessors (`BDecryptTicket`, ownership/VAC checks, user data extraction).
- Dependencies: `steam_api.h` types.
- Integration role: offline/local ticket validation/parsing utility layer.
- Risks/study notes: this header lacks include guards in the provided snapshot; safe in many builds but still a maintainability hazard for repeated includes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/steamhttpenums.h`
- Purpose: shared HTTP method and status-code enums.
- Important symbols/config: `EHTTPMethod` (GET/HEAD/POST currently), `EHTTPStatusCode` mapping to RFC2616 values.
- Dependencies: none beyond platform guards.
- Integration role: common enum contract used by `ISteamHTTP`.
- Risks/study notes: limited method support in this SDK vintage; callers should not assume modern verb coverage.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/steamps3params.h`
- Purpose: PS3-specific initialization and memory-allocator parameter structs.
- Important symbols/config: `SteamPS3Params_t` path/id size constants, subsystem init flags, `SteamPS3Memory_t` allocator hooks.
- Dependencies: primitive types from SDK headers.
- Integration role: bootstraps Steam on PS3 with filesystem, NP IDs, optional subsystem init, and custom memory strategy.
- Risks/study notes: multiple fixed-size buffers require strict bounds discipline; allocator contract (`single allocation` mode) impacts fragmentation/perf/debugging behavior.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_115/steamtypes.h`
- Purpose: lowest-level portable typedefs/constants/IDs used across all headers.
- Important symbols/config: integer typedefs, platform/endian macros (`POSIX`, `VALVE_BIG_ENDIAN`, `X64BITS`), ID typedefs (`AppId_t`, `SteamAPICall_t`, etc.).
- Dependencies: none (root type header).
- Integration role: ABI foundation; everything else depends on these exact widths/values.
- Risks/study notes: cross-platform assumptions are centralized here; any drift in type size/alignment breaks binary compatibility across the whole SDK surface.

