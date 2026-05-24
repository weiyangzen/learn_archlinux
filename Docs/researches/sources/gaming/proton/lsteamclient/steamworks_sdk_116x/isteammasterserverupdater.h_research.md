# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteammasterserverupdater.h

Source group: `group-018009-16c4de87b9de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamapps.h`
- **Purpose:** App ownership/state interface for client runtime: subscription, DLC presence, purchase timing, language, and (PS3-only) activation code flow.
- **Important symbols/configuration:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION004"`; callback/data types `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `ERegisterActivactionCodeResult`.
- **Dependencies:** Uses `AppId_t`, `SteamAPICall_t`, and callback base IDs (`k_iSteamAppsCallbacks`) defined elsewhere.
- **Integration role:** Consumed by game bootstrap/entitlement checks and DLC UX; tied into callback pump for async events.
- **Risks:** Typoed enum name (`Activaction`) is part of ABI; callback IDs must stay aligned; DLC checks combine ownership + install state (easy to misinterpret).
- **Study notes:** Map each call to async/sync semantics and verify callback handling path for DLC install notifications.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamappticket.h`
- **Purpose:** Minimal/private API to expose app ownership ticket bytes and offsets for appid/steamid/signature.
- **Important symbols/configuration:** `ISteamAppTicket::GetAppOwnershipTicketData`; interface version `"STEAMAPPTICKET_INTERFACE_VERSION001"`.
- **Dependencies:** `steamtypes.h` for fixed-width types and app ID types.
- **Integration role:** Likely used by DRM/ownership verification wrappers needing structured access to signed ticket blobs.
- **Risks:** Buffer/offset misuse can break validation; interface comment implies implicit field sizes tied to version.
- **Study notes:** Track who consumes `piAppId/piSteamId/piSignature` offsets and whether bounds checks are enforced downstream.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamclient.h`
- **Purpose:** Core factory/router interface for obtaining all Steam sub-interfaces and managing `HSteamPipe`/`HSteamUser`.
- **Important symbols/configuration:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION` = `"SteamClient012"`; global callback base enums (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations for all subsystem interfaces.
- **Integration role:** Central dispatch point used by `SteamAPI_Init` context creation and versioned interface retrieval.
- **Risks:** Wrong interface version strings cause null interface pointers; mishandled pipe/user lifetime can invalidate all sub-APIs.
- **Study notes:** Trace all `GetISteam*` call sites and verify release order (`ReleaseUser`/`BReleaseSteamPipe`) in shutdown paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamfriends.h`
- **Purpose:** Social graph/persona/clan/lobby-adjacent chat and overlay interaction API.
- **Important symbols/configuration:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION` = `"SteamFriends010"`; rich presence limits/constants; many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `EChatEntryType`, `SteamAPICall_t`.
- **Integration role:** Feeds UI presence, avatar/name lookups, invites, clan chat, and overlay navigation.
- **Risks:** Heavy async behavior (persona/avatar/lists) can race with UI assumptions; message buffers and key/value limits must be respected.
- **Study notes:** Build a callback-to-API matrix (which callback unlocks which data) to avoid premature reads.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamgamecoordinator.h`
- **Purpose:** Message queue interface for app-specific Game Coordinator traffic.
- **Important symbols/configuration:** `ISteamGameCoordinator`; `EGCResults`; interface version `"SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Used by games with GC-backed features (inventory/match/state) over Steam transport.
- **Risks:** Buffer sizing and queue-drain logic are critical (`k_EGCResultBufferTooSmall` keeps message queued).
- **Study notes:** Confirm framing of `unMsgType` and payload schema in higher-level protocol code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamgameserver.h`
- **Purpose:** Dedicated/authenticated game server control surface: login, server metadata, auth, heartbeats, reputation.
- **Important symbols/configuration:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION` = `"SteamGameServer011"`; server flags `k_unServerFlag*`; numerous GS callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared Steam enums/types (`EResult`, `EDenyReason`, auth ticket types).
- **Integration role:** Backbone for server listing/auth/VAC status and master-server interaction.
- **Risks:** Mixing old/new auth APIs is explicitly forbidden; heartbeat/socket-share misuse can hide server or break listing.
- **Study notes:** Validate initialization ordering (set immutable fields before `LogOn*`) and callback handling for deny/kick paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamgameserverstats.h`
- **Purpose:** Server-authoritative read/write of user stats/achievements for connected players.
- **Important symbols/configuration:** `ISteamGameServerStats`; interface version `"SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`; uses `CSteamID`, `SteamAPICall_t`, `EResult`.
- **Integration role:** Lets official servers update user progression with server trust constraints.
- **Risks:** Writes only allowed for approved official servers/ranges; stale or rejected uploads require resync handling.
- **Study notes:** Audit server code for proper `RequestUserStats` -> mutate -> `StoreUserStats` lifecycle.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamgamestats.h`
- **Purpose:** Session/row telemetry API for gameplay statistics collection.
- **Important symbols/configuration:** `ISteamGameStats`; interface version `"SteamGameStats001"`; account-type enum `EGameStatsAccountType`; callbacks `GameStatsSessionIssued_t`, `GameStatsSessionClosed_t`.
- **Dependencies:** `isteamclient.h` for `SteamAPICall_t`, `EResult`, `RTime32`.
- **Integration role:** Structured event/session logging model with attributes and row commits.
- **Risks:** Requires strict session/row lifecycle discipline; typoed `AddRowAtributeString` is ABI-stable but error-prone in wrappers.
- **Study notes:** Check whether this API is actively used versus newer telemetry systems.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamhttp.h`
- **Purpose:** Async HTTP client interface exposed through Steam runtime.
- **Important symbols/configuration:** `ISteamHTTP`; `HTTPRequestHandle`; interface version `"STEAMHTTP_INTERFACE_VERSION001"`; callback `HTTPRequestCompleted_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Used for network calls tied into Steam callback/call-result model.
- **Risks:** Handle lifecycle leaks if `ReleaseHTTPRequest` not called; request mutators invalid after send; comments note offline-mode cache behavior.
- **Study notes:** Verify all call sites pair send completion with body/header extraction and explicit release.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteammasterserverupdater.h`
- **Purpose:** Explicitly retired header.
- **Important symbols/configuration:** Hard `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guard to prevent legacy include usage.
- **Risks:** Any accidental include will hard-fail compile.
- **Study notes:** Ensure build system/code does not reference this obsolete path.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-browser query interfaces and callback contracts.
- **Important symbols/configuration:** `ISteamMatchmaking`, `ISteamMatchmakingServers`; versions `"SteamMatchMaking009"` and `"SteamMatchMakingServers002"`; lobby/search enums; many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Central for lobby creation/joining, metadata chat, favorites/history servers, and direct server queries.
- **Risks:** Callback-object lifetime hazards are documented (must cancel before object destruction); metadata/key/value limits and async ordering are easy failure points.
- **Study notes:** Focus on ownership/permissions semantics (`SetLobbyOwner`, joinable/type flags) and callback-driven state machine correctness.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P and socket-style transport APIs.
- **Important symbols/configuration:** `ISteamNetworking`; interface version `"SteamNetworking005"`; `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, `ESNetSocketState`; callbacks for session/socket events.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Provides both modern-for-era sessionless P2P packet API and older listen/connect socket abstraction.
- **Risks:** MTU constraints and reliability mode misuse can degrade latency; explicit warning that old socket model is deprecated; channel/session close handling impacts resource leaks.
- **Study notes:** Identify whether code uses `SendP2PPacket` path or legacy sockets; verify robust handling of connect-fail callbacks.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific bidirectional interface between game renderer/input and Steam overlay.
- **Important symbols/configuration:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; gradient enum and ARGB helper macros.
- **Dependencies:** `cell/pad.h` and PS3 platform types (`DWORD`, `CellPadData`).
- **Integration role:** Game must host texture upload/draw hooks; Steam side calls into host each frame.
- **Risks:** Texture lifetime contract is strict (“must not evict/remove” until delete call); input ownership handoff can break gameplay if ignored.
- **Study notes:** Mostly archival/platform-conditional for this SDK snapshot; verify build guards exclude on non-PS3.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API + early Workshop/UGC publish/subscribe interfaces.
- **Important symbols/configuration:** `ISteamRemoteStorage`; version `"STEAMREMOTESTORAGE_INTERFACE_VERSION005"`; `UGCHandle_t`, `PublishedFileId_t`; `RemoteStorageUpdatePublishedFileRequest_t`; many result callbacks.
- **Dependencies:** `isteamclient.h`; shared IDs/enums (`EResult`, `CSteamID`, `SteamAPICall_t`).
- **Integration role:** Save sync, cloud toggles, shared content download, and published-file lifecycle.
- **Risks:** Filename normalization to lowercase can surprise callers; many async operations need callback correlation; PS3/server-specific sync path diverges from PC.
- **Study notes:** Review conflict/sync callbacks and quota checks around write paths; inspect Workshop API evolution compatibility.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamscreenshots.h`
- **Purpose:** Screenshot capture/library tagging interface via Steam overlay.
- **Important symbols/configuration:** `ISteamScreenshots`; `ScreenshotHandle`; constants for tagged users/thumb width; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lets game hook hotkey flow and submit raw/disk screenshots with metadata/user tags.
- **Risks:** If hooking enabled, game must fulfill capture path; thumbnail dimension rules may reject/regen previews.
- **Study notes:** Verify screenshot hook integration with render pipeline and overlay callback loop.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamuser.h`
- **Purpose:** Core local-user identity, connection status, auth tickets, voice capture, encrypted tickets, and callbacks.
- **Important symbols/configuration:** `ISteamUser`; version `"SteamUser016"`; `CallbackMsg_t`; auth/voice methods; key callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and many shared enums/types from public headers.
- **Integration role:** Entry point for player identity and secure session establishment with servers/peers.
- **Risks:** Auth lifecycle misuse (`BeginAuthSession`/`EndAuthSession`/`CancelAuthTicket`) can leak state or break trust; voice buffer sizing/timing sensitive.
- **Study notes:** Map both legacy `InitiateGameConnection` and newer auth-session APIs in codebase to ensure they are not mixed incorrectly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamuserstats.h`
- **Purpose:** Player stats, achievements, leaderboards, global stats/achievement percentages.
- **Important symbols/configuration:** `ISteamUserStats`; version `"STEAMUSERSTATS_INTERFACE_VERSION010"`; leaderboard handle/types/enums; extensive callback set.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` leaderboard attachments).
- **Integration role:** Progression and ranking subsystem with async fetch/store/upload workflows.
- **Risks:** Callback ID collision in this header (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`) is notable and could be version-specific bug/quirk; one-call-at-a-time constraints on some leaderboard requests.
- **Study notes:** Confirm actual runtime SDK behavior around `+12` callback mapping and existing wrapper safeguards.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/isteamutils.h`
- **Purpose:** Misc utility layer: timing, region/country, image extraction, async call inspection, overlay status, signature check.
- **Important symbols/configuration:** `ISteamUtils`; version `"SteamUtils005"`; `ESteamAPICallFailure`, `ECheckFileSignature`; utility callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`).
- **Dependencies:** `isteamclient.h`; shared callback infrastructure.
- **Integration role:** Cross-cutting support used by multiple subsystems (overlay positioning, callback troubleshooting, app ID, IPC count).
- **Risks:** Misusing `GetAPICallResult` with wrong callback type triggers explicit mismatch failure; overlay-present polling needed for event-driven render loops.
- **Study notes:** Good file to study callback plumbing and diagnostics primitives.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/matchmakingtypes.h`
- **Purpose:** Shared data types/helpers for server list and matchmaking server details.
- **Important symbols/configuration:** field-size constants; `MatchMakingKeyValuePair_t`; `servernetadr_t`; `gameserveritem_t`; `EMatchMakingServerResponse`.
- **Dependencies:** C std headers; `CSteamID` and optional `netadr_t` if `NETADR_H` present.
- **Integration role:** DTO layer for `ISteamMatchmakingServers` query/filter and server-browser representation.
- **Risks:** Fixed-size C-string fields can truncate silently; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe).
- **Study notes:** Track where server name/address strings are consumed concurrently.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steam_api.h`
- **Purpose:** Main public API façade: init/shutdown, global accessors, callback registration templates/macros, optional version-safe contexts.
- **Important symbols/configuration:** `SteamAPI_Init`, `SteamAPI_RunCallbacks`, `SteamUser()/SteamFriends()/...`; `CCallbackBase`, `CCallResult`, `CCallback`; `VERSION_SAFE_STEAM_API_INTERFACES` path with `CSteamAPIContext`.
- **Dependencies:** Includes most interface headers and platform export macros.
- **Integration role:** Canonical include for clients; mediates access to `ISteamClient` and callback/event dispatch.
- **Risks:** Callback object lifetime/unregistration correctness is critical; binary ABI constraints (non-virtual destructors) are intentional and fragile.
- **Study notes:** Essential for understanding how async call results are wired to class methods in this SDK generation.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steam_gameserver.h`
- **Purpose:** Game-server-side façade parallel to `steam_api.h` for init, accessors, callbacks, and version-safe context.
- **Important symbols/configuration:** `SteamGameServer_Init`, `SteamGameServer_RunCallbacks`, `EServerMode`; optional `CSteamGameServerAPIContext`; interface getters for game server, stats, networking, HTTP.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Entry header for dedicated server binaries integrating Steam auth/listing functionality.
- **Risks:** Init parameters (ports/mode/version) affect listing/auth behavior; context `Init` has a suspicious final check (`if (!m_pSteamGameServerStats) return false` after setting HTTP) indicating probable copy/paste bug.
- **Study notes:** Verify wrapper implementation/source to confirm that potential bug and assess runtime impact.

