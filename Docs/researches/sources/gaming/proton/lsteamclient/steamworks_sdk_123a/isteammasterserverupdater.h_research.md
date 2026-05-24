# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteammasterserverupdater.h

Source group: `group-018029-67a16e34f6b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamapps.h`
- **Purpose:** Declares `ISteamApps` for app ownership, DLC state, install paths, beta branch, and content integrity.
- **Important symbols/config:** `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION005"`, `k_cubAppProofOfPurchaseKeyMax`, callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `EResult`, callback base IDs from `isteamclient.h`; optional PS3 method behind `_PS3`.
- **Integration role:** Game/client uses this to gate content/features by license/DLC and to request proof-of-purchase keys asynchronously.
- **Risks:** Many APIs are async/callback-driven; install/ownership checks can be stale if callbacks are ignored. Buffer-size misuse risk on string outputs.
- **Study notes:** Track callback ID offsets from `k_iSteamAppsCallbacks`; note distinction between “owned” and “installed” DLC semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamappticket.h`
- **Purpose:** Private interface to extract structured portions of signed app ownership tickets.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for integer types and app ID types.
- **Integration role:** DRM/license-verification layers can parse appid/steamid/signature offsets from one “future-proof” entrypoint.
- **Risks:** Caller must provide valid buffer and interpret returned offsets correctly; this is low-level binary parsing surface.
- **Study notes:** Only one method; most behavior is contract-by-comment, so implementation headers/callers matter for full semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamclient.h`
- **Purpose:** Root factory/connection interface (`ISteamClient`) for obtaining all other Steam interfaces per user/pipe/version.
- **Important symbols/config:** Handle types `HSteamPipe`, `HSteamUser`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`; callback namespace base constants (`k_iSteam*Callbacks`); packing macros `VALVE_CALLBACK_PACK_SMALL/LARGE`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations for all sub-interfaces.
- **Integration role:** Central ABI boundary: create/release pipe/user, request typed interfaces by version string, run frame/callback plumbing, expose HTTP/unified messages.
- **Risks:** Version-string mismatch breaks interface fetch; packing/alignment must match across platforms; incorrect pipe/user lifecycle causes invalid handles.
- **Study notes:** This file defines callback ID ranges used across nearly every other header; also defines callback reflection macros used for logging/introspection.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamfriends.h`
- **Purpose:** Social graph/persona/clan/chat/overlay/rich-presence APIs via `ISteamFriends`.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence limits (`k_cchMaxRichPresence*`), interface version `SteamFriends013`, many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** Includes `isteamclient.h` and `steamclientpublic.h` for IDs/enums/callback bases.
- **Integration role:** Powers friend list UI, lobby join flows, overlay actions, clan chat, presence, avatar fetches.
- **Risks:** Heavy async behavior and eventual consistency (persona/avatar/clan data arrives later); pointer-returned strings are non-owning/transient.
- **Study notes:** Many features depend on visibility context (friend/lobby/server/shared source). Validate all index ranges and callback-triggered refresh paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamgamecoordinator.h`
- **Purpose:** Minimal messaging API to app-specific Game Coordinator (GC).
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator::{SendMessage,IsMessageAvailable,RetrieveMessage}`, `SteamGameCoordinator001`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin queued transport for protobuf/binary messages between game client and backend GC service.
- **Risks:** Caller-managed buffering and polling discipline required; buffer-too-small keeps message queued, so bad consumers can deadlock message processing.
- **Study notes:** This is transport-only; message schema/versioning is external and critical.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamgameserver.h`
- **Purpose:** Dedicated/server-side Steam interface for login, server listing, auth, player/session state, and heartbeat.
- **Important symbols/config:** `ISteamGameServer` methods spanning init/login/auth/networking; `SteamGameServer011`; flags like `k_unServerFlagSecure`; callbacks `GSClientApprove_t`, `GSReputation_t`, etc.
- **Dependencies:** `isteamclient.h` and shared Steam types/enums.
- **Integration role:** Core for authoritative game servers to authenticate clients, publish metadata, interact with master servers, and manage anti-cheat posture.
- **Risks:** Mix-up between legacy/new auth APIs is explicitly warned against; incorrect heartbeat/query packet handling can delist server; security-sensitive lifecycle.
- **Study notes:** Socket-share mode (`HandleIncomingPacket`/`GetNextOutgoingPacket`) is an operational integration hotspot for firewall-friendly deployments.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamgameserverstats.h`
- **Purpose:** Server-authoritative per-user stats/achievements updates.
- **Important symbols/config:** `ISteamGameServerStats`, interface `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` plus shared callbacks/EResult/CSteamID.
- **Integration role:** Lets official game servers read/update user stats and commit them to Steam backend.
- **Risks:** Works only for authorized official server ranges; stale stats unless refreshed; invalid param on store requires reconciliation.
- **Study notes:** Mirrors client stats patterns but with server trust constraints; callback IDs span both game-server-stats and user-stats namespaces.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamhttp.h`
- **Purpose:** Async HTTP client API via Steam client with optional streaming responses.
- **Important symbols/config:** `HTTPRequestHandle`, `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-game network requests without bundling separate HTTP stack; supports request prioritization/defer and progress tracking.
- **Risks:** Manual resource lifecycle (`ReleaseHTTPRequest`) required; strict call ordering (set headers/body before send); streaming offset/size must exactly match callbacks.
- **Study notes:** Offline mode behavior adds cache-only semantics; callers must not assume remote request actually happened.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteammasterserverupdater.h`
- **Purpose:** Explicitly disabled legacy header.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Build-time guard preventing accidental use of removed API.
- **Risks:** Any include immediately fails compilation.
- **Study notes:** Use `ISteamGameServer` master-server/heartbeat APIs instead.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteammatchmaking.h`
- **Purpose:** Client matchmaking: favorites, lobbies, and server-browser query interfaces/callback interfaces.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), interface versions `SteamMatchMaking009` and `SteamMatchMakingServers002`, many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main multiplayer discovery/join/invite/lobby metadata flow and server query pipeline.
- **Risks:** Async call + callback object lifetime hazards are documented (must cancel queries before destroying handlers); filter stack resets each request; metadata size/keys constrained.
- **Study notes:** Distinguish Steam callback structs from custom callback interfaces (`ISteamMatchmaking*Response`) used for large server lists.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamnetworking.h`
- **Purpose:** Legacy Steam networking API for P2P packets and older socket-style communication.
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, `SNetSocket_t/SNetListenSocket_t`, `ESNetSocketState`, `SteamNetworking005`, callbacks for session request/failure/socket status.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, packing macros from `isteamclient.h`.
- **Integration role:** Peer messaging and NAT traversal fallback; also older listen/connect abstraction.
- **Risks:** MTU-sensitive packet limits, relay/NAT/firewall behavior, and deprecated socket model likely brittle; comments note preference for newer APIs.
- **Study notes:** Channelized P2P packets share one underlying session; accept/close semantics are crucial for resource control.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input bridge between game engine and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color extraction macros, gradient enum.
- **Dependencies:** `cell/pad.h` and PS3-specific types.
- **Integration role:** Game implements render host callbacks; Steam overlay calls into engine to draw/update textures and consume pad input.
- **Risks:** Platform-specific and stateful; incorrect texture lifetime handling or input-reset handling can break overlay UX.
- **Study notes:** No generic PC role; only relevant for PS3 build paths guarded elsewhere.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamremotestorage.h`
- **Purpose:** Steam Cloud + Workshop/UGC interface for files, sync, publishing, subscriptions, votes, and enumeration.
- **Important symbols/config:** `k_unMaxCloudFileSize` (100MB), many handle typedefs (`UGCHandle_t`, `PublishedFileId_t`), enums for platform/visibility/workshop types, interface `STEAMREMOTESTORAGE_INTERFACE_VERSION010`, extensive callback set.
- **Dependencies:** `isteamclient.h`; relies on compile-time packing/assert macros from client header.
- **Integration role:** Save-game cloud sync plus creator ecosystem workflows (publish/update/subscribe/download).
- **Risks:** Very broad async API surface; handle lifecycle and pagination complexity; platform-specific sync behavior differs (`_PS3/_SERVER` methods).
- **Study notes:** Filenames are case-insensitive and normalized to lowercase; several fixed-size buffers and result caps shape consumer design.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging integration with Steam screenshot library.
- **Important symbols/config:** `ScreenshotHandle`, tag limits (`k_nScreenshotMaxTaggedUsers`, etc.), `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`/`ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (for types like `PublishedFileId_t`, `CSteamID`, `EResult`).
- **Integration role:** Lets game own screenshot flow (`HookScreenshots`) or trigger overlay capture; annotate uploads with location/user/workshop tags.
- **Risks:** Thumbnail dimension requirements and handle validity constraints; if hooked, game must reliably fulfill requested captures.
- **Study notes:** Supports RGB buffer writes and file-based import; async readiness callback gates tagging safety.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamunifiedmessages.h`
- **Purpose:** Generic unified message RPC/notification channel, mainly for non-C++ integrations.
- **Important symbols/config:** `ClientUnifiedMessageHandle`, `ISteamUnifiedMessages`, invalid handle constant, interface `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Shared Steam types (`uint32`, `EResult`) and callback base IDs.
- **Integration role:** Service method invocation with binary payloads and explicit response retrieval/release.
- **Risks:** Manual polling and release discipline required; binary serialization contract is external and easy to mismatch.
- **Study notes:** Comments explicitly say most products should not need this interface.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamuser.h`
- **Purpose:** Per-user account/session/auth/voice/encrypted-ticket interface.
- **Important symbols/config:** `ISteamUser`, `CallbackMsg_t`, `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, auth callbacks (`ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`) and connectivity callbacks.
- **Dependencies:** `isteamclient.h` and shared enums/types (`HAuthTicket`, `EVoiceResult`, `EResult`, `CSteamID`).
- **Integration role:** Core identity and authentication path for client-to-server trust, plus voice capture/codec helpers and launch/session info.
- **Risks:** Auth ticket lifecycle errors can create security bugs; voice API requires tight per-frame draining; many flows depend on async callbacks.
- **Study notes:** Contains legacy and PS3-specific login variants; differentiate `InitiateGameConnection` path vs newer auth session ticket path.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamuserstats.h`
- **Purpose:** Stats, achievements, leaderboards, and global aggregate stats.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handles/types/enums, `STEAMUSERSTATS_INTERFACE_VERSION011`, callbacks for stats, achievements, leaderboard find/download/upload, global metrics.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` attachment).
- **Integration role:** Gameplay progression/telemetry persistence and competitive ranking integration.
- **Risks:** Asynchronous sequencing is strict (`RequestCurrentStats` before reads, call result handling for leaderboards); callback ID collision bug risk: both `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` use `+12` in this header.
- **Study notes:** Includes both local-user and arbitrary-user stat access; leaderboard entry handles are ephemeral after enumeration.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/isteamutils.h`
- **Purpose:** Cross-cutting utility API: timing, region, images, async call inspection, overlay state, signature checks, gamepad text input.
- **Important symbols/config:** `ESteamAPICallFailure`, text-input enums, `STEAMUTILS_INTERFACE_VERSION005`, callbacks like `SteamAPICallCompleted_t`, `SteamShutdown_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `isteamclient.h`; optional PS3-only callback structs.
- **Integration role:** Common support layer used by many systems for polling, diagnostics, overlays, and user-input dialogs.
- **Risks:** Misuse of async call APIs can cause mismatched callback parsing; overlay-present integration required for event-driven render loops.
- **Study notes:** Duplicates some client-level functions (`RunFrame`, `GetIPCCallCount`, warning hook) for convenience through utils interface.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data structures and helper classes.
- **Important symbols/config:** Server field max constants, `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** Standard C headers; optional `NETADR_H`; Steam types like `CSteamID`.
- **Integration role:** Type contract for `ISteamMatchmakingServers` request filters and server result records.
- **Risks:** Uses fixed-size C buffers and `strncpy`; static rotating buffer in `ToString` is not thread-safe/reentrant.
- **Study notes:** Key/value filter “key” is operation code, not plain metadata key; important for correct query semantics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_123a/steam_api.h`
- **Purpose:** Public Steam API entrypoint/wrapper header: init/shutdown, global accessors, callback registration helpers, call-result templates.
- **Important symbols/config:** Export macro `S_API`, `SteamAPI_Init/Shutdown/RunCallbacks`, global interface getters, `CCallbackBase`, templates `CCallResult`/`CCallback`, optional `VERSION_SAFE_STEAM_API_INTERFACES` with `CSteamAPIContext`.
- **Dependencies:** Includes most interface headers directly; platform/export conditionals for Win/GNUC/PS3.
- **Integration role:** Main integration surface games include; abstracts dynamic linking and callback multiplexing.
- **Risks:** ABI/version mismatch if interface versions drift; callback objects require strict lifetime management; game/server callback flag misuse can misroute callbacks.
- **Study notes:** `CSteamAPIContext::Init()` shows exact version strings expected for each interface and is a practical map of client composition.

