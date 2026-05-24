# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteammasterserverupdater.h

Source group: `group-018043-fdbaaf26ecdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamapplist.h`
- Purpose: Restricted interface for enumerating locally installed Steam apps and app metadata (name/install dir/build ID).
- Important symbols/configuration: `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` (`+1`) and `SteamAppUninstalled_t` (`+2`) under `k_iSteamAppListCallbacks`.
- Dependencies: `isteamclient.h` (callback IDs/macros/packing), `steamtypes.h` (`AppId_t`).
- Integration role: Optional side-interface exposed from `ISteamClient::GetISteamAppList` for specially approved apps/tools.
- Risks: Access is permission-gated; behavior may be absent in normal titles. Requires strict callback packing compatibility.
- Study notes: Treat this as tooling/debug API, not core gameplay API.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamapps.h`
- Purpose: Per-app entitlement/runtime API (ownership, DLC, install state, language, depots, launch params).
- Important symbols/configuration: `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION006`, constant `k_cubAppProofOfPurchaseKeyMax`, callbacks/structs like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- Dependencies: Uses `AppId_t`, `DepotId_t`, `CSteamID`, `EResult` from shared Steam types.
- Integration role: Retrieved via `ISteamClient::GetISteamApps`; frequently used by game bootstrap and DLC feature gating.
- Risks: Many APIs are async or backend-dependent; ownership/install state can differ (owned but not installed). Reserved query param prefixes (`@`, `_`) can cause subtle integration bugs.
- Study notes: Map every method to either synchronous state-read or callback/callresult flow before implementation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamappticket.h`
- Purpose: Minimal private interface to extract indexed ownership ticket data for DRM/ownership checks.
- Important symbols/configuration: `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- Dependencies: `steamtypes.h` for fixed-width types/app IDs.
- Integration role: Low-level ticket parsing surface used by wrappers that need signed ticket internals.
- Risks: Caller must manage buffer/index offsets correctly; format assumptions are version-sensitive.
- Study notes: Treat returned offsets as ABI contract; avoid hardcoding beyond documented fields.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamclient.h`
- Purpose: Root factory/connection interface for all Steam subsystem interfaces and callback ID namespace owner.
- Important symbols/configuration: `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient013"`, pipe/user handles (`HSteamPipe`, `HSteamUser`), packing macros (`VALVE_CALLBACK_PACK_SMALL/LARGE`), callback base enums (`k_iSteam*Callbacks`), callback helper macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, etc.).
- Dependencies: `steamtypes.h`, `steamclientpublic.h`; all interface forward declarations.
- Integration role: Central entry point for acquiring versioned interface pointers and coordinating multi-user/multi-pipe contexts.
- Risks: ABI-critical packing and vtable order; callback ID collisions would be catastrophic. Some `END_DEFINE_CALLBACK_*` macro counts look inconsistent and are fragile for reflection/logging.
- Study notes: For compatibility layers, this header is the anchor: interface version strings + callback bases must match exactly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamcontroller.h`
- Purpose: Legacy/native Steam Controller API (init, per-frame pump, state poll, haptics, mode override).
- Important symbols/configuration: `ISteamController`, `MAX_STEAM_CONTROLLERS 16`, `ESteamControllerPad`, `STEAMCONTROLLER_INTERFACE_VERSION` (no numeric suffix in macro value).
- Dependencies: `isteamclient.h`, `steamcontrollerpublic.h`.
- Integration role: Optional input subsystem exposed by `ISteamClient::GetISteamController`.
- Risks: Old interface surface; modern controller stacks may diverge. Requires explicit `Init`/`Shutdown`.
- Study notes: Compare against newer Steam Input APIs when evaluating migration paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamfriends.h`
- Purpose: Social graph, persona data, overlay entry points, rich presence, clan/lobby chat, follower APIs.
- Important symbols/configuration: Large enum set (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends014"`, many callbacks (`PersonaStateChange_t` through `SetPersonaNameResponse_t`).
- Dependencies: `isteamclient.h`, `steamclientpublic.h`; shared chat/ID/result types.
- Integration role: Core social/overlay bridge used across UI, matchmaking invites, presence-driven joins.
- Risks: Heavy async/event-driven behavior; persona/avatar data freshness is eventual. Pointer-returned strings are transient.
- Study notes: Document callback sequencing for overlay joins/invites and rich presence updates to avoid race bugs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamgamecoordinator.h`
- Purpose: Client messaging channel to app-specific Game Coordinator backend.
- Important symbols/configuration: `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- Dependencies: `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Low-level packet queue interface used by titles with custom GC protocols (e.g., inventory/match services).
- Risks: Buffer sizing and queue handling are manual; dropped/failed message handling required.
- Study notes: Build robust message framing and retry policy around `RetrieveMessage` + callbacks.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamgameserver.h`
- Purpose: Full dedicated/listen server-facing Steam API: login, auth, server browser metadata, heartbeats, compatibility checks.
- Important symbols/configuration: `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`, server flags (`k_unServerFlag*`), many GS callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- Dependencies: `isteamclient.h` and shared auth/result/account types.
- Integration role: Server runtime’s primary Steam integration point; also ties into matchmaking and VAC/auth flows.
- Risks: Mixing deprecated and new auth APIs can break sessions. Requires strict lifecycle ordering (configure before `LogOn`).
- Study notes: Separate concerns: login state, player auth pipeline, and master-server advertisement loop.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamgameserverstats.h`
- Purpose: Server-authoritative stats/achievements access for connected users.
- Important symbols/configuration: `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- Dependencies: `isteamclient.h`, shared `SteamAPICall_t`, `CSteamID`, `EResult`.
- Integration role: Companion to game server auth/session pipeline for writing approved stats.
- Risks: Writes only allowed for officially configured server ranges; rejected stores (`InvalidParam`) require reconciliation.
- Study notes: Treat stats calls as async transactions with retry/reload semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamhttp.h`
- Purpose: Async HTTP client abstraction with optional streaming callbacks.
- Important symbols/configuration: `ISteamHTTP`, `HTTPRequestHandle`, `INVALID_HTTPREQUEST_HANDLE`, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- Dependencies: `isteamclient.h`, `steamhttpenums.h`.
- Integration role: In-client network utility for game/backend web requests without external HTTP stack.
- Risks: Handle lifecycle is manual (`ReleaseHTTPRequest` required). Offline mode behavior changes request semantics (cache-only).
- Study notes: Distinguish non-streaming vs streaming response paths early in design.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteammasterserverupdater.h`
- Purpose: Explicitly deprecated/disabled header.
- Important symbols/configuration: Single `#error "This file isn't used any more"`.
- Dependencies: None usable.
- Integration role: Sentinel to prevent legacy include usage.
- Risks: Any accidental include hard-fails compilation.
- Study notes: Remove stale references; use `ISteamGameServer` heartbeat/socket-share APIs instead.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteammatchmaking.h`
- Purpose: Lobby + favorites + server browser APIs, plus callback interfaces for list/ping/player/rules queries.
- Important symbols/configuration: `ISteamMatchmaking`, `ISteamMatchmakingServers`, enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, `EChatMemberStateChange`), version macros `SteamMatchMaking009` / `SteamMatchMakingServers002`, large callback set (`Lobby*`, `Favorites*`).
- Dependencies: `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- Integration role: Multiplayer discovery and lobby state backbone; bridges to friends/overlay and dedicated server listings.
- Risks: Async-heavy with multiple callback models (Steam callbacks vs custom response interfaces). Must cancel outstanding queries before destroying responders.
- Study notes: Keep a strict state machine for lobby ownership, metadata, and join/leave events.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteammusic.h`
- Purpose: Control Steam client music playback and observe status/volume changes.
- Important symbols/configuration: `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- Dependencies: `isteamclient.h` for callback macros and packing.
- Integration role: Optional UX integration for in-game media controls.
- Risks: Client capability dependent; not guaranteed enabled.
- Study notes: Treat as non-critical feature with graceful fallback.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamnetworking.h`
- Purpose: Legacy P2P and socket-style networking APIs over Steam transport/relay.
- Important symbols/configuration: `ISteamNetworking`, enums `EP2PSessionError`, `EP2PSend`, `ESNetSocketState`, `ESNetSocketConnectionType`, struct `P2PSessionState_t`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`, version `SteamNetworking005`.
- Dependencies: `steamtypes.h`, `steamclientpublic.h`.
- Integration role: Transport layer for peer sessions and older virtual-socket workflows.
- Risks: Legacy interface, NAT/relay complexities, strict packet sizing, and manual session acceptance/cleanup.
- Study notes: Prefer sessionless P2P path over old listen/connect APIs unless compatibility demands otherwise.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamps3overlayrenderer.h`
- Purpose: PS3-only overlay render/input bridge between game engine and Steam overlay.
- Important symbols/configuration: `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color macros (`STEAM_COLOR_*`), gradient enum.
- Dependencies: `cell/pad.h` (PS3 SDK types).
- Integration role: Platform-specific contract for texture upload/draw calls and input interception.
- Risks: Platform-locked and tightly coupled to frame/input timing; incorrect input reset handling can trap controls.
- Study notes: Relevant only for archival/legacy console support analysis.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamremotestorage.h`
- Purpose: Steam Cloud file I/O + Workshop publishing/subscription + UGC download/read pipeline.
- Important symbols/configuration: `ISteamRemoteStorage`, file/workshop constants (`k_unMaxCloudFileChunkSize`, name/tag sizes), handle types (`UGCHandle_t`, `PublishedFileId_t`, `UGCFileWriteStreamHandle_t`), many enums (`ERemoteStoragePlatform`, `EWorkshopFileType`, `EUGCReadAction`), version `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, extensive callback set.
- Dependencies: `isteamclient.h`; uses compile-time pack assertions from client header.
- Integration role: Persistence and content-distribution subsystem, shared with user stats/UGC workflows.
- Risks: Many async operations and large payloads; chunking requirements for big files. Filename case-normalization can surprise callers.
- Study notes: Separate “cloud save” path from “workshop/UGC” path in architecture docs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamscreenshots.h`
- Purpose: Add/tag screenshots and optionally hook screenshot capture flow.
- Important symbols/configuration: `ISteamScreenshots`, limits (`k_nScreenshotMaxTaggedUsers`, `k_ScreenshotThumbWidth`), `ScreenshotHandle`, version `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- Dependencies: `isteamclient.h`, and `PublishedFileId_t` type from remote-storage domain.
- Integration role: Overlay/media integration point for user-generated captures.
- Risks: Hook mode shifts responsibility to game; missed callback handling can drop user screenshots.
- Study notes: Ensure file format and thumbnail constraints are validated before submission.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamugc.h`
- Purpose: Query-oriented modern UGC discovery/details API (separate from direct remote storage publish flow).
- Important symbols/configuration: `ISteamUGC`, handles (`UGCQueryHandle_t`, `UGCUpdateHandle_t`), query/list enums (`EUGCQuery`, `EUserUGCList`, `EUGCMatchingUGCType`), `SteamUGCDetails_t`, version `STEAMUGC_INTERFACE_VERSION002`, callbacks `SteamUGCQueryCompleted_t`, `SteamUGCRequestUGCDetailsResult_t`.
- Dependencies: `isteamclient.h`; structurally depends on remote-storage types/constants.
- Integration role: Read/query layer for workshop content browsing and detail fetch.
- Risks: Must release query handles; paging starts at 1. Cache-age settings can return stale data.
- Study notes: Use clear policy for cache tolerance vs freshness per UI surface.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamunifiedmessages.h`
- Purpose: Generic binary RPC/notification transport to Steam services (“unified messages”).
- Important symbols/configuration: `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, version `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- Dependencies: Relies on shared `EResult` and callback packing macros from client include chain.
- Integration role: Cross-service messaging substrate, especially for non-C++ or custom bindings per comments.
- Risks: Binary serialization responsibility on caller; manual response buffer sizing and handle release required.
- Study notes: Define strict schema/versioning externally; this interface is transport-only.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamuser.h`
- Purpose: Local user identity, auth tickets/sessions, voice capture, encrypted app ticket, and connection state.
- Important symbols/configuration: `ISteamUser`, `STEAMUSER_INTERFACE_VERSION "SteamUser017"`, callback envelope `CallbackMsg_t`, numerous user/auth callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- Dependencies: `isteamclient.h` and shared auth/voice/game ID types.
- Integration role: Core client identity/auth anchor used by networking, game servers, and commerce/microtxn callbacks.
- Risks: Auth lifecycle misuse (ticket begin/end/cancel) causes session leaks or invalidation. Voice APIs are timing-sensitive and lossy if not polled.
- Study notes: Model auth and voice as independent state machines with explicit teardown paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamuserstats.h`
- Purpose: Player stats/achievements plus leaderboard and global stat APIs.
- Important symbols/configuration: `ISteamUserStats`, leaderboard handles/types, `STEAMUSERSTATS_INTERFACE_VERSION011`, callbacks (`UserStatsReceived_t`, `Leaderboard*`, `GlobalStatsReceived_t`, etc.).
- Dependencies: `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` linkage in leaderboard attachments).
- Integration role: Progression/telemetry-facing gameplay API with both sync getters and async backend operations.
- Risks: Async ordering is critical (`RequestCurrentStats` before reads/writes). Header shows callback ID overlap at `+12` (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t`) which is a compatibility hazard.
- Study notes: Centralize callback dispatch mapping to avoid ID/type mismatches in mixed platform builds.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/isteamutils.h`
- Purpose: Misc client utilities (time/country/images/power/app ID), async call introspection, overlay helpers, text input.
- Important symbols/configuration: `ISteamUtils`, `ESteamAPICallFailure`, `EGamepadTextInputMode`, `EGamepadTextInputLineMode`, `ECheckFileSignature`, version `SteamUtils007`, callbacks (`IPCountry_t`, `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, etc.).
- Dependencies: `isteamclient.h`.
- Integration role: Shared helper API used broadly by UI, diagnostics, and callback/callresult handling.
- Risks: Some APIs are environment-dependent (overlay/VR/signature checks). Misusing `GetAPICallResult` callback type causes explicit mismatch failures.
- Study notes: Use as utility companion, not state authority; authoritative ownership/licensing lives in other interfaces.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_128x/matchmakingtypes.h`
- Purpose: Shared data types and constants for matchmaking/server browser operations.
- Important symbols/configuration: server field size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- Dependencies: C std headers; optional `NETADR_H`; uses Steam ID and integer typedefs via include chain in consumers.
- Integration role: Value-type backbone for `ISteamMatchmakingServers` filters and server detail payloads.
- Risks: Fixed-size buffers and `strncpy` truncation semantics can silently cut data. `ToString` uses rotating static buffers (not thread-safe/reentrant).
- Study notes: Preserve struct layouts and constants exactly to maintain wire/ABI compatibility across older clients.

