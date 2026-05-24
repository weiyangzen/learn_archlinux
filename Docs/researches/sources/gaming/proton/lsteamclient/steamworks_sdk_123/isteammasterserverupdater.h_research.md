# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteammasterserverupdater.h

Source group: `group-018027-0a6381df1392`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamapps.h`
- **Purpose:** App ownership/licensing/DLC interface (`ISteamApps`) plus related callbacks for DLC install, activation codes, and proof-of-purchase keys.
- **Important symbols/config:** `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION005"`, `k_cubAppProofOfPurchaseKeyMax`, callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `EResult`, callback base IDs from `isteamclient.h` (`k_iSteamAppsCallbacks`), platform guards (`_PS3`).
- **Integration role:** Queried via `ISteamClient::GetISteamApps`; used for entitlement checks, DLC lifecycle control, install-dir/depot introspection, beta branch and file integrity signaling.
- **Risks:** Ownership checks are asynchronous in parts; string buffer sizing must be correct; legacy key APIs imply sensitive data handling; callback pack alignment must match compile target.
- **Study notes:** Distinguish “subscribed app” vs “DLC installed”; `MarkContentCorrupt` and `GetInstalledDepots` are operational hooks likely used by patch/repair flows.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamappticket.h`
- **Purpose:** Minimal private interface to fetch signed app ownership ticket blobs for DRM/ownership validation.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` (`uint32`, app/steam ID types implied).
- **Integration role:** Supplies raw ticket buffer + offsets for app ID, steam ID, signature for external verification logic.
- **Risks:** Caller must manage buffer sizes and parse offsets correctly; interface docs imply version-dependent field sizes.
- **Study notes:** Designed as “future-proof view” rather than exposing full ticket schema directly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamclient.h`
- **Purpose:** Root factory/transport interface for obtaining all Steam subsystem interfaces and managing user/pipe handles.
- **Important symbols/config:** `ISteamClient`, `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback base ID ranges (`k_iSteam*Callbacks`), callback reflection macros.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; compile-time packing asserts via `ValvePackingSentinel_t`.
- **Integration role:** Core entry from `SteamClient()`/`SteamAPI_Init`; every interface retrieval is version-string based.
- **Risks:** ABI break risk from packing/size mismatch; invalid pipe/user lifetime handling causes global failures; callback IDs must remain unique/stable.
- **Study notes:** Header also defines callback introspection helpers (`DEFINE_CALLBACK` macro family), useful for tooling/logging.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamfriends.h`
- **Purpose:** Social graph, persona state, overlay activation, clan/chat, rich presence, follows, avatars.
- **Important symbols/config:** `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends013"`, enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence limits, many friend/chat callbacks.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`, callback packing macros.
- **Integration role:** Drives in-game social UX, invites/lobby join entry points, clan chat state, overlay-based flows.
- **Risks:** Heavy async behavior (persona/avatar/rich presence) can race UI assumptions; some APIs require membership context; buffer/path rules for overlay URLs.
- **Study notes:** `RequestUserInformation` and avatar calls are intentionally staged; callback-driven refresh is mandatory for correctness.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamgamecoordinator.h`
- **Purpose:** Message queue interface to game-specific coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Low-level app protocol transport (send/retrieve by message type).
- **Risks:** Buffer management on retrieve; queue polling + callback sync needed; transient GC outages signaled by failure callback.
- **Study notes:** Pattern is explicit dequeue semantics, not stream-oriented API.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamgameserver.h`
- **Purpose:** Dedicated server-facing Steam interface: login, server metadata, auth, heartbeats, reputation, matchmaking metadata.
- **Important symbols/config:** `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, server flags (`k_unServerFlag*`), auth functions (old/new), query/heartbeat controls, server callbacks.
- **Dependencies:** `isteamclient.h` plus shared types from public headers.
- **Integration role:** Central control plane for Steam-registered servers and player validation lifecycle.
- **Risks:** Mixing legacy/new auth APIs explicitly forbidden; incorrect heartbeat/socket-share handling breaks server listing; callback handling required for auth decisions.
- **Study notes:** `HandleIncomingPacket`/`GetNextOutgoingPacket` implement GameSocketShare mode for firewall-friendly deployments.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievements editing for connected users.
- **Important symbols/config:** `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, shared callback ID enums.
- **Integration role:** Complements `ISteamGameServer` for trusted stat writes and persistence.
- **Risks:** Writes only valid for approved official servers/allowed stats; stale/out-of-constraint writes return invalid param and require re-sync.
- **Study notes:** `RequestUserStats` precedes reads/writes; store is async (`SteamAPICall_t`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamhttp.h`
- **Purpose:** Steam-managed HTTP client request/response API.
- **Important symbols/config:** `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION002`, request setup/send methods, streaming callbacks (`HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`).
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`, callback base IDs.
- **Integration role:** In-client networking utility with Steam offline/cache semantics.
- **Risks:** Must release request handles; non-streaming vs streaming response APIs are distinct; header/body buffer sizing is caller-managed.
- **Study notes:** Supports queue priority/defer and context values for callback correlation.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/unused stub.
- **Important symbols/config:** Hard `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Build-time guard preventing accidental use.
- **Risks:** Any include will fail compilation.
- **Study notes:** Server updater functionality moved/embedded elsewhere (e.g., in `ISteamGameServer` flows).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteammatchmaking.h`
- **Purpose:** Client matchmaking/lobbies plus server browser query interfaces and callback contracts.
- **Important symbols/config:** `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking009"`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION "SteamMatchMakingServers002"`, lobby/search enums, callback interfaces (`ISteamMatchmaking*Response`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Primary lobby discovery/creation/chat plus full server list query subsystem.
- **Risks:** Callback object lifetime is critical (must cancel/release queries before destruction); per-request filters reset each `RequestLobbyList`; async call-result usage required.
- **Study notes:** Includes rich filter expression model (`and/or/nand/nor`) for server lists and separate Steam callback-based lobby events.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session and socket-style networking APIs.
- **Important symbols/config:** `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, `EP2PSend`, `P2PSessionState_t`, `SNetSocket_t`, callbacks for session request/fail/socket status.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Enables packet exchange and NAT traversal/relay fallback between clients.
- **Risks:** Packet size/channel semantics easy to misuse; accept/close session lifecycle must be explicit; old socket API marked as legacy and less robust.
- **Study notes:** Relay allowed by default; per-channel routing is logical over shared underlying session.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay rendering/input host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color extraction macros, `EOverlayGradientDirection`.
- **Dependencies:** `cell/pad.h`, PS3-specific types (`CellPadData`, `DWORD` usage).
- **Integration role:** Game provides rendering primitives/texture lifecycle; Steam drives overlay rendering and input interception.
- **Risks:** Texture lifetime guarantees are strict (“must not evict” after upload); input suppression logic must honor overlay active state.
- **Study notes:** Entirely platform-gated; irrelevant on non-PS3 builds.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs + Workshop/UGC publish/subscribe/vote/enumeration.
- **Important symbols/config:** `STEAMREMOTESTORAGE_INTERFACE_VERSION010`, max sizes (`k_unMaxCloudFileSize`, name/tag limits), platform flags, large callback set for cloud/workshop lifecycle.
- **Dependencies:** `isteamclient.h`, compile-time assert macro from `isteamclient.h`.
- **Integration role:** Persistent user data sync and content distribution layer for game + community assets.
- **Risks:** Filename case normalization can surprise callers; extensive async handle/callback orchestration; platform-specific sync flows differ on PS3/server.
- **Study notes:** API surface spans both simple cloud saves and full workshop publishing pipeline.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamscreenshots.h`
- **Purpose:** Screenshot capture, ingestion, tagging metadata/users/published files.
- **Important symbols/config:** `STEAMSCREENSHOTS_INTERFACE_VERSION002`, `ScreenshotHandle`, thumbnail width constant, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (for shared types including `PublishedFileId_t`).
- **Integration role:** Integrates game-side screenshot handling with Steam library/upload ecosystem.
- **Risks:** Hook mode shifts responsibility to game (must respond to request callback); expected image formats/dimensions must match API contract.
- **Study notes:** Tagging requires valid handle from write/add calls.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamunifiedmessages.h`
- **Purpose:** Binary RPC-style service method/notification interface via Steam client.
- **Important symbols/config:** `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, `ClientUnifiedMessageHandle`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Uses common scalar/result types and callback ID base from `isteamclient.h`.
- **Integration role:** Generic transport for service endpoints, mainly for non-C++ or specialized integrations.
- **Risks:** Caller must manage handle lifecycle (`ReleaseMethod`); response readiness polling required before data fetch.
- **Study notes:** Header notes this is niche and typically unnecessary for standard game integrations.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/ticket APIs and connectivity callbacks.
- **Important symbols/config:** `STEAMUSER_INTERFACE_VERSION016`, `CallbackMsg_t`, auth/session ticket APIs, voice capture/decompress APIs, encrypted app ticket APIs.
- **Dependencies:** `isteamclient.h`; relies on many enums/types from `steamclientpublic.h`.
- **Integration role:** Core local user object for login state, multiplayer auth handshake, voice and account-linked operations.
- **Risks:** Auth handshake requires strict client-server sequencing; voice APIs require frequent polling to avoid data loss; multiple PS3-only login variants add branching complexity.
- **Study notes:** Includes both modern auth session ticket flow and older `InitiateGameConnection` path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamuserstats.h`
- **Purpose:** Player stats, achievements, leaderboards, global stats/percentages.
- **Important symbols/config:** `STEAMUSERSTATS_INTERFACE_VERSION011`, leaderboard handles/types, `LeaderboardEntry_t`, many async result callbacks.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (UGC handle linkage).
- **Integration role:** Persistent progression layer; links social data (friends) and UGC to leaderboard entries.
- **Risks:** Async ordering is critical (`RequestCurrentStats` before access, call results for leaderboard operations); callback ID collision risk visible (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12` in this header).
- **Study notes:** Supports both local stats and remote/friend/global aggregation; attachment of shared UGC to scores is explicit.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/isteamutils.h`
- **Purpose:** User-independent utility APIs: timing, region, image decode, API-call polling, overlay state, signature checks, gamepad text input.
- **Important symbols/config:** `STEAMUTILS_INTERFACE_VERSION005`, `ESteamAPICallFailure`, `ECheckFileSignature`, callbacks like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `isteamclient.h`; defines its own warning hook typedef consistent with client.
- **Integration role:** Common helper interface used across game subsystems for diagnostics, async call plumbing, and overlay support.
- **Risks:** Duplicate responsibilities with `ISteamClient` (`RunFrame`, warning hook) can cause confusion; API call-result type mismatches yield explicit failure reason.
- **Study notes:** `BOverlayNeedsPresent` is important for event-driven render loops.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/matchmakingtypes.h`
- **Purpose:** Shared data types/constants for server browser and matchmaking filters.
- **Important symbols/config:** Max field sizes (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** C stdlib headers, platform macros (`POSIX`, endianness guards), `CSteamID` from broader SDK includes.
- **Integration role:** Struct-level contract used by `ISteamMatchmakingServers` and related callbacks.
- **Risks:** Fixed-size buffers require truncation awareness; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe).
- **Study notes:** “key/value” is effectively operator/operand filter encoding, not strict map semantics.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_123/steam_api.h`
- **Purpose:** Public façade for init/shutdown, global interface accessors, callback/callresult registration helpers, and compatibility context wrapper.
- **Important symbols/config:** `SteamAPI_Init`/`Shutdown`/`RunCallbacks`, `S_API` export macro, `CCallbackBase`, templates `CCallResult` and `CCallback`, interface getter functions, optional `VERSION_SAFE_STEAM_API_INTERFACES`.
- **Dependencies:** Includes nearly all interface headers; platform-specific export/PS3 guards.
- **Integration role:** Main include used by games; binds runtime steamclient interfaces and dispatches async callbacks into game objects.
- **Risks:** Callback registration lifetime bugs can cause crashes or stale calls; wrong interface versions fail init/context binding; mixed DLL interface boundaries rely on strict ABI stability.
- **Study notes:** `CSteamAPIContext::Init` shows exact interface-version negotiation path and required subsystem availability.

