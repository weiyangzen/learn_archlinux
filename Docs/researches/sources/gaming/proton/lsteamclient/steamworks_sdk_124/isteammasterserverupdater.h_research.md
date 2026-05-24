# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteammasterserverupdater.h

Source group: `group-018031-489bd6d0f188`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamapps.h`
- **Purpose:** App ownership/licensing surface (subscription state, DLC, install dirs, beta branch, proof-of-purchase keys).
- **Important symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION005"`; `k_cubAppProofOfPurchaseKeyMax`; callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Relies on `AppId_t`, `DepotId_t`, `EResult`, and callback base IDs from `isteamclient.h`.
- **Integration role:** Game/client checks entitlement + DLC state and responds to async callbacks after key requests or DLC install events.
- **Risks:** Legacy CD-key/proof-of-purchase path; async ownership changes; platform-gated activation code API (`_PS3`).
- **Study notes:** Track ownership logic separately from “installed” state; callback IDs are fixed ABI contract.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamappticket.h`
- **Purpose:** Minimal interface to extract ownership ticket data for DRM/ownership validation.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; version `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width types.
- **Integration role:** Supplies raw signed ticket bytes plus offsets to appid/steamid/signature fields.
- **Risks:** Buffer/offset misuse can corrupt validation; assumes interface-version-defined field widths.
- **Study notes:** Treat as low-level binary contract, not a rich parsed model.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamclient.h`
- **Purpose:** Root factory/session interface for acquiring all Steam subsystem interfaces.
- **Important symbols/config:** `ISteamClient`; handles `HSteamPipe/HSteamUser`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`; callback namespace base IDs (`k_iSteam*Callbacks`); callback reflection macros.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; many forward declarations.
- **Integration role:** Central ABI gateway used by `steam_api.h` wrappers and direct versioned interface retrieval.
- **Risks:** ABI packing differences (`VALVE_CALLBACK_PACK_SMALL/LARGE`), incorrect version strings, lifecycle bugs around pipe/user creation/release.
- **Study notes:** This header defines callback ID ranges used across the SDK; packing sentinel asserts are critical for cross-platform binary compatibility.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamcontroller.h`
- **Purpose:** Placeholder/stub for controller API in this SDK snapshot.
- **Important symbols/config:** Empty `ISteamController` class; `STEAMCONTROLLER_INTERFACE_VERSION`.
- **Dependencies:** Includes `isteamclient.h` mainly for packing/callback constants.
- **Integration role:** Exists for interface completeness in `steam_api.h` includes.
- **Risks:** No callable methods; consumers expecting newer controller APIs will fail at compile/runtime assumptions.
- **Study notes:** Indicates this SDK revision predates meaningful controller interface exposure here.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamfriends.h`
- **Purpose:** Social graph, persona state, clan/lobby chat, rich presence, overlay actions, followers.
- **Important symbols/config:** `ISteamFriends`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; limits like `k_cchPersonaNameMax`, rich presence sizes; interface `"SteamFriends013"`.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, callback ID base.
- **Integration role:** Powers friend lists, invites, overlay navigation, in-game chat bridging, avatar lookup.
- **Risks:** Heavy async behavior (name/avatar/presence/lobby events), string lifetime rules (returned `char*` not persistent), permission/restriction edge cases.
- **Study notes:** Many APIs only valid when user context visibility exists (friend/lobby/server membership).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API to game coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`; `EGCResults`; version `"SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Request/response transport for game-specific protobuf/binary protocols.
- **Risks:** Manual buffer sizing and queue polling; no schema safety in this layer.
- **Study notes:** Caller owns message framing and typed decode based on `unMsgType`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamgameserver.h`
- **Purpose:** Dedicated/listen server login, identity, auth, master-server heartbeat, server metadata.
- **Important symbols/config:** `ISteamGameServer`; version `"SteamGameServer011"`; server flags `k_unServerFlag*`; callbacks `GSClientApprove_t`, `GSReputation_t`, etc.
- **Dependencies:** `isteamclient.h` and shared enums/types from `steamclientpublic.h`.
- **Integration role:** Server-side Steam identity + anti-cheat/auth integration + browser discoverability.
- **Risks:** Old/new auth API mixing explicitly forbidden; strict call ordering before `LogOn`; heartbeat/socket-share misconfiguration can make servers undiscoverable.
- **Study notes:** Distinguish authentication flows (`SendUserConnectAndAuthenticate` vs ticket-based session APIs).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamgameserverstats.h`
- **Purpose:** Game server authority path for mutating/querying player stats and achievements.
- **Important symbols/config:** `ISteamGameServerStats`; version `"SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`.
- **Dependencies:** `isteamclient.h`; callback bases from `isteamclient.h`.
- **Integration role:** Server-trusted stat writes for official servers/IP ranges.
- **Risks:** Writes rejected when server not authorized or stats violate constraints; async consistency handling required.
- **Study notes:** `StoreUserStats` may return corrected authoritative values on invalid params.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming callbacks.
- **Important symbols/config:** `ISteamHTTP`; `HTTPRequestHandle`; version `"STEAMHTTP_INTERFACE_VERSION002"`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-client network requests tied into Steam callback loop.
- **Risks:** Must `ReleaseHTTPRequest`; buffer-size preflight required (`Get...Size`); docs mention offline cache behavior and mixed http/https wording.
- **Study notes:** Supports prioritization/defer and raw POST body; callback context value helps correlate responses.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None.
- **Integration role:** Build-time guard preventing legacy include usage.
- **Risks:** Any transitive include of this file hard-fails compilation.
- **Study notes:** Use `ISteamGameServer` heartbeat/query paths instead.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteammatchmaking.h`
- **Purpose:** Lobby/favorites APIs and server-browser query interfaces/callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`; enums `ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`, `EChatMemberStateChange`; versions `"SteamMatchMaking009"` and `"SteamMatchMakingServers002"`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamfriends.h`.
- **Integration role:** Core client matchmaking: lobby discovery/membership/metadata/chat plus internet/LAN/favorites server list querying.
- **Risks:** Callback-interface lifetime hazards (must cancel queries before handler destruction), async ordering, mutable lobby ownership/joinability races.
- **Study notes:** Filter language for server queries is expressive (boolean/prefix operators) but stringly-typed.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamnetworking.h`
- **Purpose:** Legacy P2P packet transport and older socket-style networking APIs.
- **Important symbols/config:** `ISteamNetworking`; enums `EP2PSend`, `EP2PSessionError`, `ESNetSocketState`; version `"SteamNetworking005"`; callbacks `P2PSessionRequest_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** NAT traversal/relay-backed peer messaging plus deprecated listen/connect abstraction.
- **Risks:** MTU-sensitive packet limits, relay/connection-state ambiguity, callback-driven session acceptance needed, API marked as older and eventually removable.
- **Study notes:** Separate channel concept multiplexes on one underlying P2P session.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input bridge between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; gradient enum and ARGB helper macros.
- **Dependencies:** `cell/pad.h` (PS3 SDK).
- **Integration role:** Game provides texture draw/update primitives; Steam invokes overlay render and pad handling.
- **Risks:** Platform-locked; texture lifetime rules strict (“must not evict” while owned by Steam).
- **Study notes:** This is host/renderer split, unlike other single-interface Steam subsystems.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O + Workshop/UGC publishing/subscription APIs.
- **Important symbols/config:** `ISteamRemoteStorage`; large enum/set around platform sync, visibility, workshop file/vote/action/enumeration; `k_unMaxCloudFileSize` (100MB); interface `"STEAMREMOTESTORAGE_INTERFACE_VERSION010"`.
- **Dependencies:** `isteamclient.h`; callback packing macros and compile-time asserts from client header.
- **Integration role:** Local cache + remote sync + content-sharing workflow (FileShare, UGC download, publish/update/enumerate).
- **Risks:** Huge async surface with many result structs; filename canonicalization to lowercase can surprise callers; platform-conditional sync behavior (`_PS3/_SERVER`).
- **Study notes:** Mixes two domains (cloud saves and workshop UGC) in one interface, so usage boundaries should be explicit in callers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots and optionally hook screenshot hotkey flow.
- **Important symbols/config:** `ISteamScreenshots`; `ScreenshotHandle`; limits for tags; thumb width constant; version `"STEAMSCREENSHOTS_INTERFACE_VERSION002"`.
- **Dependencies:** `isteamclient.h` (and `PublishedFileId_t` via included chain).
- **Integration role:** Integrates game-generated screenshots with Steam library and upload metadata.
- **Risks:** Hook mode transfers responsibility to game (`ScreenshotRequested_t`); handle lifetime only for process duration.
- **Study notes:** `AddScreenshotToLibrary` supports JPEG/TGA/PNG in this revision.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamunifiedmessages.h`
- **Purpose:** Generic service-method RPC/notification transport via Steam client.
- **Important symbols/config:** `ISteamUnifiedMessages`; `ClientUnifiedMessageHandle`; version `"STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001"`; callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Uses callback packing and `EResult` from shared headers.
- **Integration role:** Low-level binary serialized calls for products using non-C++ or custom protocol stacks.
- **Risks:** Manual response buffer management + explicit handle release; no schema typing.
- **Study notes:** `SendMethod` carries caller-defined context echoed in callback.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamuser.h`
- **Purpose:** Logged-in user identity, auth tickets/sessions, voice capture/compression, encrypted app tickets.
- **Important symbols/config:** `ISteamUser`; `CallbackMsg_t`; interface `"SteamUser017"`; major callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`).
- **Dependencies:** `isteamclient.h` and shared auth/voice enums/types.
- **Integration role:** Core user session + security token exchange for multiplayer and platform services.
- **Risks:** Voice APIs require frequent polling and careful buffer sizing; auth ticket lifecycle misuse can leak/invalid sessions; PS3 login variants add complexity.
- **Study notes:** Contains both legacy (`InitiateGameConnection`) and newer auth session ticket flows.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamuserstats.h`
- **Purpose:** Player stats/achievements + leaderboards + global stat/achievement telemetry.
- **Important symbols/config:** `ISteamUserStats`; leaderboard handles/types; version `"STEAMUSERSTATS_INTERFACE_VERSION011"`; callbacks `UserStatsReceived_t`, `LeaderboardScoreUploaded_t`, etc.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t`).
- **Integration role:** Client-side progression state management and ranked score workflows.
- **Risks:** Mostly async call-results; entry handles become invalid after consumption; duplicate callback ID bug risk here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12` in this header).
- **Study notes:** Strong coupling to `SteamAPI_RunCallbacks` cadence and correct callback type matching.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/isteamutils.h`
- **Purpose:** Misc utility layer (time, locale, images, overlay state, API call introspection, gamepad text input).
- **Important symbols/config:** `ISteamUtils`; `ESteamAPICallFailure`, `ECheckFileSignature`; version `"SteamUtils006"`; callbacks like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Shared helper services used by multiple feature areas and debug/perf instrumentation (`GetIPCCallCount`).
- **Risks:** Requires correct async-result struct IDs; overlay-present requirements can affect event-driven render loops.
- **Study notes:** Some APIs are platform-specific or absent on PS3/non-PS3 builds.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data types for server browser/list APIs.
- **Important symbols/config:** Size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** C std headers; optional `NETADR_H` integration.
- **Integration role:** Data model for query filters and server entries consumed by `ISteamMatchmakingServers`.
- **Risks:** Fixed buffer sizes and C-string copies (`strncpy`) can truncate silently; static rotating buffer in `ToString` is not thread-safe.
- **Study notes:** IP string formatting handles endian differences via `VALVE_BIG_ENDIAN`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_124/steam_api.h`
- **Purpose:** Public C/C++ entrypoint wrapper: init/shutdown, global interface getters, callback registration templates/macros.
- **Important symbols/config:** `SteamAPI_Init/Shutdown`, `SteamAPI_RunCallbacks`, `SteamXXXX()` accessors, `CCallback`/`CCallResult`, interface retrieval context (`CSteamAPIContext` under `VERSION_SAFE_STEAM_API_INTERFACES`).
- **Dependencies:** Aggregates all major interface headers; platform export macro `S_API`.
- **Integration role:** Main integration surface most games call instead of direct `ISteamClient` plumbing.
- **Risks:** Mismanaged callback object lifetime causes crashes; wrong callback type/size leads runtime failures; version-safe vs non-version-safe path divergence.
- **Study notes:** `CSteamAPIContext::Init()` hard-codes interface version strings and fails fast if any retrieval mismatches.

