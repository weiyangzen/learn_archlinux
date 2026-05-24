# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteammasterserverupdater.h

Source group: `group-017998-05af978fcd59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamapps.h`
- Purpose: Minimal app-ownership/language/DLC interface for client-side entitlement checks.
- Important symbols/configuration: `ISteamApps`, `BIsSubscribedApp`, `BIsDlcInstalled`, `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION003"`, callback `DlcInstalled_t` (`k_iSteamAppsCallbacks + 5`), `#pragma pack(push, 8)`.
- Dependencies: Uses `AppId_t` and callback base constant `k_iSteamAppsCallbacks` from shared Steam headers.
- Integration role: Accessed through `ISteamClient::GetISteamApps(...)` / `SteamApps()` as a lightweight entitlement facade.
- Risks: Runtime breakage if interface version string mismatches; returned `const char*` lifetimes are transient; local DLC-installed state can diverge from ownership timing.
- Study notes: Track where DLC install callback is consumed and whether code distinguishes “owned” vs “installed”.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamclient.h`
- Purpose: Root factory/transport interface to obtain all other Steam subsystem interfaces.
- Important symbols/configuration: Handle types `HSteamPipe`, `HSteamUser`; interface getters (`GetISteamUser`, `GetISteamFriends`, etc.); `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient009"`; callback ID base enums (`k_iSteam*Callbacks`).
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all subsystem interfaces.
- Integration role: Central ABI boundary used by `SteamAPI_Init()` wrappers to bind versioned interfaces.
- Risks: Incorrect pipe/user lifecycle (`CreateSteamPipe`/`BReleaseSteamPipe`, `CreateLocalUser`/`ReleaseUser`) can leak or invalidate handles; wrong `pchVersion` returns null interfaces.
- Study notes: Map each callback base range to concrete callback structs in other headers to verify no ID collisions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamfriends.h`
- Purpose: Friend graph, persona, clan/source membership, overlay entrypoints, and related callbacks.
- Important symbols/configuration: Enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EAvatarSize`; constants `k_cchPersonaNameMax`, `k_cubChatMetadataMax`; `STEAMFRIENDS_INTERFACE_VERSION` = `"SteamFriends005"`; callbacks `PersonaStateChange_t`, `GameOverlayActivated_t`, join-request structs.
- Dependencies: Includes `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `CGameID`, `AppId_t`.
- Integration role: Primary social/presence API; also feeds lobby/member persona data used by matchmaking flows.
- Risks: Async persona data arrival means names/status may be stale/empty early; overlay dialogs are stringly-typed; char* return values are non-owning.
- Study notes: Check call sites for proper handling of delayed persona updates and callback-driven refresh logic.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamgamecoordinator.h`
- Purpose: Thin message-queue interface between game client and app-specific Game Coordinator service.
- Important symbols/configuration: `EGCResults`, `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`, interface version `"SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t` and `GCMessageFailed_t`.
- Dependencies: Includes `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Application-level protocol tunnel for titles that use GC-backed features (inventory/match state/etc.).
- Risks: Buffer sizing and retry handling are caller-managed; message type namespace (`unMsgType`) is app-defined and easy to mismatch.
- Study notes: Inspect higher-level protocol serializers/deserializers that wrap this raw transport.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamgameserver.h`
- Purpose: Dedicated server authentication, listing metadata, reputation/group checks, and secure policy callbacks.
- Important symbols/configuration: `ISteamGameServer`; interface version `"SteamGameServer010"`; server flags `k_unServerFlag*`; auth path `SendUserConnectAndAuthenticate`; callbacks `GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.
- Dependencies: Includes `isteamclient.h`; relies on shared enums (`EDenyReason`, `EUserHasLicenseForAppResult`, `EResult`).
- Integration role: Core server-side Steam identity and master-server presence API.
- Risks: Complex auth lifecycle (initiate/connect/disconnect) is easy to desync; stale server metadata can misrepresent state; private/LAN flags alter security assumptions.
- Study notes: Validate that implementations pair all connect/disconnect paths and handle deny/kick callbacks deterministically.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamgameserverstats.h`
- Purpose: Server-authoritative read/write access to player stats/achievements.
- Important symbols/configuration: `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; interface version `"SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `SteamAPICall_t`, `EResult`.
- Integration role: Complements `ISteamGameServer` for controlled stat mutation from official servers.
- Risks: Writes only work for allowed stat schemas and authorized server IP ranges; async callbacks required for correctness.
- Study notes: Check whether callers re-request stats after unload and reconcile invalid-param rejections.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamgamestats.h`
- Purpose: Session/row-oriented telemetry API for gameplay statistics pipelines.
- Important symbols/configuration: Session lifecycle (`GetNewSession`, `EndSession`), attribute setters, row commit APIs; interface version `"SteamGameStats001"`; callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`; account enum `EGameStatsAccountType`.
- Dependencies: Includes `isteamclient.h`; uses `RTime32`, `SteamAPICall_t`, `EResult`.
- Integration role: Lower-level structured telemetry separate from user achievements/leaderboards.
- Risks: Typoed method name `AddRowAtributeString` can cause wrapper inconsistencies; caller must enforce schema/commit ordering.
- Study notes: Confirm whether this interface is actually used in tree; many projects rely only on `ISteamUserStats`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteammasterserverupdater.h`
- Purpose: Server advertisement/update control for Steam master server browser.
- Important symbols/configuration: Active/heartbeat controls; GameSocketShare packet handoff (`HandleIncomingPacket`, `GetNextOutgoingPacket`); metadata setters; interface version `"SteamMasterServerUpdater001"`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- Dependencies: Includes `isteamclient.h`; uses fixed-size network/value parameters.
- Integration role: Bridge between dedicated server runtime and Steam server discovery index.
- Risks: Mis-implemented GameSocketShare loop breaks discoverability; key/value drift can mislead filters; restart requests must be polled.
- Study notes: Verify periodic call cadence and shutdown notification behavior in server main loop.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteammatchmaking.h`
- Purpose: Client matchmaking: favorites, lobby lifecycle/metadata/chat, plus server-list query interfaces.
- Important symbols/configuration: `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), callback interfaces for async server queries, many callback structs (`LobbyEnter_t`, `LobbyMatchList_t`, etc.); interface versions `"SteamMatchMaking008"` and `"SteamMatchMakingServers002"`.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- Integration role: Main multiplayer discovery/orchestration surface on client side.
- Risks: Heavy async/stateful API; forgetting cancel/release on server queries can callback into destroyed objects; metadata/chat payload sizing must be handled carefully.
- Study notes: Trace ownership/lifetime of callback handler objects and ensure cancellation before destruction.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamnetworking.h`
- Purpose: Legacy Steam P2P networking and socket-like transport APIs.
- Important symbols/configuration: `SendP2PPacket`/`ReadP2PPacket`, session control, `P2PSessionState_t`; older socket APIs (`CreateListenSocket`, `CreateP2PConnectionSocket`, etc.); enums `EP2PSessionError`, `EP2PSend`, `ESNetSocketState`; interface version `"SteamNetworking003"`; callbacks `P2PSessionRequest_t`, `SocketStatusCallback_t`.
- Dependencies: Includes `steamtypes.h`, `steamclientpublic.h`; uses `CSteamID`.
- Integration role: Transport layer used by games needing Steam-assisted NAT traversal.
- Risks: Marked as older/deprecated in comments; packet-size constraints and reliability mode misuse can degrade gameplay; requires callback-driven accept/fail handling.
- Study notes: Identify if project has migrated to newer networking APIs elsewhere; if not, audit for MTU-safe message framing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamremotestorage.h`
- Purpose: Simple Steam Cloud-style remote file read/write and quota queries.
- Important symbols/configuration: `FileWrite`, `FileRead`, `GetFileCount`, `GetQuota`; interface version `"STEAMREMOTESTORAGE_INTERFACE_VERSION002"`; filenames normalized to lowercase.
- Dependencies: Includes `isteamclient.h`; uses fixed-width integer types.
- Integration role: Save/config persistence backend abstraction for per-user cloud data.
- Risks: Case-insensitive normalization can surprise cross-platform code; no explicit async conflict APIs here; caller handles buffer sizes and file iteration.
- Study notes: Check whether save-system code assumes case sensitivity or atomic writes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamuser.h`
- Purpose: Per-user identity, login state, auth ticket/session management, voice capture APIs, and connectivity callbacks.
- Important symbols/configuration: `ISteamUser`, `HSteamCall`, `CallbackMsg_t`; interface version `"SteamUser013"`; auth flow methods (`GetAuthSessionTicket`, `BeginAuthSession`, `EndAuthSession`), voice methods, callbacks like `ValidateAuthTicketResponse_t`, `SteamServersDisconnected_t`.
- Dependencies: Includes `isteamclient.h`; relies on many enums/types in `steamclientpublic.h`.
- Integration role: Core client identity/auth endpoint used by multiplayer and entitlement logic.
- Risks: Auth ticket lifecycle misuse can cause false denies or leaks; voice APIs require frequent polling; many methods depend on live Steam connectivity.
- Study notes: Verify callers correctly correlate auth callbacks with active sessions and handle reconnect events.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamuserstats.h`
- Purpose: Player stats, achievements, and leaderboard APIs (self + friends).
- Important symbols/configuration: `ISteamUserStats`; name/detail limits (`k_cchStatNameMax`, `k_cLeaderboardDetailsMax`); leaderboard handles/types; interface version `"STEAMUSERSTATS_INTERFACE_VERSION007"`; callbacks for stats store/find/download/upload/player count.
- Dependencies: Includes `isteamclient.h`; uses `CSteamID`, `SteamAPICall_t`, `EResult`.
- Integration role: Gameplay progression and ranking integration surface for client titles.
- Risks: Async result handling required throughout; downloaded leaderboard entry handles become invalid after consumption; upload method semantics (`KeepBest` vs `ForceUpdate`) can be misapplied.
- Study notes: Audit if code checks `m_eResult` and `bIOFailure` on every callback/call-result path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/isteamutils.h`
- Purpose: User-independent utility services: timing, region, images, async call introspection, overlay control.
- Important symbols/configuration: `ISteamUtils`, `ESteamAPICallFailure`, `SetWarningMessageHook`, overlay APIs (`IsOverlayEnabled`, `BOverlayNeedsPresent`), interface version `"SteamUtils005"`, callbacks `SteamAPICallCompleted_t`, `SteamShutdown_t`.
- Dependencies: Includes `isteamclient.h`; shares warning hook typedef with `isteamclient.h`.
- Integration role: Cross-cutting helper API used by many higher-level systems.
- Risks: Confusion between callback-dispatch vs manual `GetAPICallResult`; overlay present polling requirements can be missed in event-driven render loops.
- Study notes: Check whether project relies on `RunFrame` here or only global `SteamAPI_RunCallbacks()`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/matchmakingtypes.h`
- Purpose: Shared structs/classes for matchmaking server queries and server item metadata.
- Important symbols/configuration: `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`; inline helpers and static rotating buffers in `ToString`.
- Dependencies: Includes C headers plus Steam types; optional `NETADR_H` interop.
- Integration role: Data model backing `ISteamMatchmakingServers` request/response APIs.
- Risks: `strncpy` may leave non-null-terminated strings when full; `servernetadr_t::ToString` uses static buffers (non-thread-safe/reentrant).
- Study notes: Any multithreaded server-browser code should avoid storing direct pointers returned from `ToString()`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/steam_api.h`
- Purpose: Public client-side Steam API entrypoints, interface accessors, and callback helper templates.
- Important symbols/configuration: Init/shutdown (`SteamAPI_Init`, `SteamAPI_Shutdown`), interface getters (`SteamUser`, `SteamFriends`, ...), callback registration, `CCallResult`/`CCallback` templates, optional `VERSION_SAFE_STEAM_API_INTERFACES` + `CSteamAPIContext`.
- Dependencies: Aggregates most `isteam*.h` headers; uses platform export macros (`S_API`).
- Integration role: Primary include for application integration, hiding `ISteamClient` plumbing.
- Risks: Callback object lifetime is critical; unregistering/cancel behavior must be correct; version-safe and non-version-safe modes must not be mixed inconsistently across modules.
- Study notes: Follow how project compiles with/without `VERSION_SAFE_STEAM_API_INTERFACES` to avoid ABI mismatch.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/steam_gameserver.h`
- Purpose: Public game-server entrypoints and server-side context wrapper.
- Important symbols/configuration: `SteamGameServer_Init`, server interface getters, `EServerMode`, callback macro `STEAM_GAMESERVER_CALLBACK`, optional `CSteamGameServerAPIContext` for version-safe mode.
- Dependencies: Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`, `isteamgameserverstats.h`.
- Integration role: Server analogue to `steam_api.h`, binding server-only interfaces from `steamclient`.
- Risks: Incorrect init parameters (ports/mode/query-share) break listing/auth; global `g_pSteamClientGameServer` dependency in version-safe path is sensitive to init ordering.
- Study notes: Verify shutdown/callback loop (`SteamGameServer_RunCallbacks`) cadence in dedicated server runtime.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/steamclientpublic.h`
- Purpose: Core shared public types/enums and ID classes used by both client and server APIs.
- Important symbols/configuration: `EResult`, auth enums (`EAuthSessionResponse`, etc.), `EUniverse`, `EAccountType`, `CSteamID`, `CGameID`, notification/chat enums, query port constants.
- Dependencies: Includes `steamtypes.h`; optional conditional helpers under various feature macros.
- Integration role: Foundational ABI contract for identity, error/status handling, and typed handles.
- Risks: Bitfield layout and packing assumptions are ABI-sensitive; many constructors/helper paths are legacy and macro-gated; invalid IDs can silently propagate if validation skipped.
- Study notes: Treat `CSteamID`/`CGameID` serialization rules as authoritative when bridging with external protocols.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_109/steamtypes.h`
- Purpose: Portable fixed-width type aliases and fundamental Steam scalar/handle typedefs.
- Important symbols/configuration: integer typedefs (`int32`, `uint64`, etc.), platform detection (`POSIX`, `X64BITS`), IDs/handles (`AppId_t`, `DepotId_t`, `SteamAPICall_t`), invalid constants (`k_uAPICallInvalid`, etc.).
- Dependencies: Standalone base header; consumed transitively by nearly all other headers.
- Integration role: Lowest-level compatibility layer enabling consistent ABI across Windows/POSIX and 32/64-bit builds.
- Risks: Compile-time platform macro assumptions (e.g., GCC/POSIX detection) can conflict with nonstandard toolchains.
- Study notes: Confirm downstream code does not redefine these primitive typedefs/macros in conflicting ways.

