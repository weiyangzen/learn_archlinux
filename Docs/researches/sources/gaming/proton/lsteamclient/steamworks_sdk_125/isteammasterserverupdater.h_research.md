# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteammasterserverupdater.h

Source group: `group-018033-be05c400f57c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamapps.h`
- **Purpose:** App/license-facing client interface: subscription checks, DLC lifecycle, install paths, beta branch, depots, proof-of-purchase keys.
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION005`, `k_cubAppProofOfPurchaseKeyMax`, callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, activation-code enums/results.
- **Dependencies:** Relies on shared Steam types (`AppId_t`, `DepotId_t`, `EResult`) and callback ID base `k_iSteamAppsCallbacks` from `isteamclient.h`.
- **Integration role:** Used by game/runtime to gate features by ownership, enumerate/install DLC, and react to async key/DLC callbacks.
- **Risks:** Buffer sizing for strings (`BGetDLCDataByIndex`, `GetAppInstallDir`), async callback handling requirements, platform-guarded APIs (`_PS3`) can cause build divergence.
- **Study notes:** Track which calls are synchronous vs callback-driven; map DLC operations to app startup/update flows.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamappticket.h`
- **Purpose:** Minimal interface for extracting ownership ticket data from Steam app tickets for stronger DRM/ownership checks.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for `uint32` and ticket-related type assumptions.
- **Integration role:** Supports low-level consumers that need raw signed ticket data plus offsets for appid/steamid/signature.
- **Risks:** Caller must manage buffer sizes and interpret offsets correctly; format/version coupling is implicit in interface version.
- **Study notes:** Treat as binary contract; verify offset semantics and signature handling in caller code.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamclient.h`
- **Purpose:** Root Steam client factory/locator interface for creating users/pipes and retrieving all subsystem interfaces.
- **Key symbols/config:** `ISteamClient`, `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback-domain base enums (`k_iSteam*Callbacks`), callback reflection macros.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; packing macros (`VALVE_CALLBACK_PACK_SMALL/LARGE`) are foundational for all callback structs.
- **Integration role:** Central dependency injection point for `ISteamUser`, `ISteamFriends`, `ISteamApps`, `ISteamNetworking`, etc.
- **Risks:** ABI fragility from packing/alignment; wrong interface version strings cause runtime retrieval failures; callback ID collisions must be avoided.
- **Study notes:** This file defines the callback ID namespace and structure-packing policy for the SDK slice.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamcontroller.h`
- **Purpose:** Placeholder controller interface in this SDK snapshot.
- **Key symbols/config:** Empty `ISteamController` class, `STEAMCONTROLLER_INTERFACE_VERSION` (no numeric suffix), commented callback stub.
- **Dependencies:** Includes `isteamclient.h` mainly for packing macros/callback base IDs.
- **Integration role:** Signals incomplete or future API area; currently not functionally usable from this header.
- **Risks:** Misleading presence can cause incorrect assumptions that controller features are implemented in this version.
- **Study notes:** Confirm controller support in other SDK versions/files before integrating features.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamfriends.h`
- **Purpose:** Social graph/persona/overlay/clan chat/rich presence/following APIs.
- **Key symbols/config:** `ISteamFriends`, `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, presence limits (`k_cchMaxRichPresence*`), `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends013"`, many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses callback base `k_iSteamFriendsCallbacks` and shared types like `CSteamID`, `EChatEntryType`, `EResult`.
- **Integration role:** Core user-facing social UX integration (friends list, invites, overlay navigation, clan chat).
- **Risks:** Heavy async/event dependency; stale persona/avatar data until callbacks arrive; chat and source-member APIs depend on lobby/group membership state.
- **Study notes:** Build explicit state machines around callbacks for persona, lobby joins, avatar loading, and rich presence refresh.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamgamecoordinator.h`
- **Purpose:** Thin message queue API between game client and Game Coordinator backend.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport primitive for app-specific protobuf/binary protocols with GC services.
- **Risks:** Manual message framing/buffer sizing; queue polling + callback interplay can race if not serialized.
- **Study notes:** Define strict message type registry and retry/error policy for `k_EGCResult*` outcomes.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamgameserver.h`
- **Purpose:** Dedicated/listen server interface: login, auth, heartbeat, server browser metadata, and player validation.
- **Key symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, server flags (`k_unServerFlag*`), auth/session methods, packet-forwarding APIs, many callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; shared enums/types from public headers (`EDenyReason`, `EResult`, `EUserHasLicenseForAppResult`).
- **Integration role:** Main server-side Steam integration path for secure multiplayer discovery and entitlement enforcement.
- **Risks:** Mixing legacy and new auth APIs is explicitly discouraged; incorrect heartbeat/query config impacts discoverability; private mode affects auth guarantees.
- **Study notes:** Separate init/login path from runtime metadata updates; track async auth callbacks before admitting users.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamgameserverstats.h`
- **Purpose:** Server-authoritative per-user stats/achievement read-write pipeline.
- **Key symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, callback bases `k_iSteamGameServerStatsCallbacks`/`k_iSteamUserStatsCallbacks`.
- **Integration role:** Lets official servers mutate validated stat fields for connected users.
- **Risks:** Writes restricted to approved server IP ranges/configured stats; async callbacks required to detect invalid/outdated stat updates.
- **Study notes:** Treat stats as eventually consistent; re-fetch after `k_EResultInvalidParam` store responses.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamhttp.h`
- **Purpose:** Asynchronous HTTP client wrapper (request construction, send, streaming response, lifecycle).
- **Key symbols/config:** `ISteamHTTP`, `HTTPRequestHandle`, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-client network utility for backend/API access without separate HTTP stack.
- **Risks:** Must call `ReleaseHTTPRequest` to avoid leaks; streaming vs non-streaming response APIs are mutually constrained; offline mode alters behavior (cache-only semantics).
- **Study notes:** Standardize wrapper with RAII-like request cleanup and status-code handling.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteammasterserverupdater.h`
- **Purpose:** Explicit deprecation marker.
- **Key symbols/config:** Hard `#error "This file isn't used any more"`.
- **Dependencies:** None (intentionally unusable).
- **Integration role:** Prevents accidental compile-time use of obsolete interface.
- **Risks:** Any include path or stale code referencing this header will hard-fail build.
- **Study notes:** Remove/redirect legacy includes to active matchmaking/server APIs.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteammatchmaking.h`
- **Purpose:** Lobby lifecycle + server list query APIs and callback interfaces for matchmaking workflows.
- **Key symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), request handles (`HServerListRequest`, `HServerQuery`), callback structs (`LobbyEnter_t`, `LobbyMatchList_t`, etc.).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery/join pipeline: favorites/history, lobby metadata/chat, game-server handoff, direct server query details.
- **Risks:** Callback-object lifetime management is critical (explicit cancel APIs to avoid callbacks into destroyed objects); filter state resets per `RequestLobbyList`.
- **Study notes:** Separate lobby-domain events from server-browser callbacks; enforce cancellation on shutdown/destruct.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamnetworking.h`
- **Purpose:** P2P networking APIs plus older socket-style abstraction over Steam transport/relay.
- **Key symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handle/types (`SNetSocket_t`, `SNetListenSocket_t`), `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks for session/socket events.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing from `isteamclient.h`.
- **Integration role:** Real-time peer communication, NAT traversal, relay fallback, and legacy listen/connect models.
- **Risks:** MTU-sensitive packet sizing; session acceptance required (`P2PSessionRequest_t`); legacy socket APIs marked as older and less preferred.
- **Study notes:** Prefer session-less `SendP2PPacket` path for new integrations; instrument `P2PSessionState_t` for diagnostics.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input handoff contract between game and Steam overlay.
- **Key symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB extraction macros.
- **Dependencies:** `cell/pad.h` and PS3 platform types (`DWORD`, `CellPadData`).
- **Integration role:** Game supplies draw/texture primitives; Steam drives overlay render/input consumption.
- **Risks:** Strict resource lifetime expectations (textures cannot be arbitrarily evicted), platform-only code path can bit-rot on non-PS3-focused projects.
- **Study notes:** Treat as platform adapter boundary; isolate in PS3-specific compilation units.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API + Workshop/UGC publishing, subscription, download, and metadata flows.
- **Key symbols/config:** `ISteamRemoteStorage`, size/limit constants (`k_unMaxCloudFileChunkSize`, filename/tag/title limits), UGC/published file handle types, numerous enums (platform, visibility, workshop type/action/vote), `STEAMREMOTESTORAGE_INTERFACE_VERSION011`, extensive callback set.
- **Dependencies:** `isteamclient.h` (and thus callback packing/assert macros), shared types like `CSteamID`, `EResult`.
- **Integration role:** Persistence layer and content-distribution integration for saves, user content, and workshop ecosystems.
- **Risks:** Large surface area with many async operations; strict file-size/chunking rules; cross-platform sync semantics differ (`_PS3`/`_SERVER` blocks); callback ID overlaps/deprecations require care.
- **Study notes:** Build narrow wrappers by use-case (cloud save vs workshop) rather than exposing full interface directly to gameplay code.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamscreenshots.h`
- **Purpose:** Screenshot capture/library insertion and tagging APIs.
- **Key symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, limits (`k_nScreenshotMaxTaggedUsers`, thumb width constant), `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`, and published file IDs from remote storage types.
- **Integration role:** Supports both Steam-handled and game-hooked screenshot workflows, with metadata/tag enrichment.
- **Risks:** Hooked mode requires game to complete capture path; thumbnail constraints and file format expectations can cause failed uploads/tagging.
- **Study notes:** Decide one canonical screenshot path (`HookScreenshots` on/off) to avoid duplicate capture logic.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamunifiedmessages.h`
- **Purpose:** Low-level Unified Messages transport for binary service methods/notifications.
- **Key symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** Depends on callback packing macros from `isteamclient.h` (not explicitly included here), and Steam scalar/result types.
- **Integration role:** Generic RPC-style path, often for non-C++ bindings or systems needing direct UM access.
- **Risks:** Header fragility if included without prior `isteamclient.h`; manual serialization/deserialization burden; explicit release lifecycle for handles.
- **Study notes:** Wrap with typed protocol layer to avoid raw buffer misuse.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamuser.h`
- **Purpose:** Per-user auth/session identity, voice capture, encrypted tickets, licensing checks, and core connectivity state.
- **Key symbols/config:** `ISteamUser`, `CallbackMsg_t`, `HSteamCall`, `STEAMUSER_INTERFACE_VERSION "SteamUser017"`, auth/ticket callbacks (`ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared auth enums/types from client public headers.
- **Integration role:** Entry point for local user identity and multiplayer auth handshake from game client side.
- **Risks:** Ticket/session API misuse can cause auth failures or stale sessions; voice APIs require frequent polling and careful buffer management.
- **Study notes:** Keep strict pairing of start/end auth operations; centralize handling for `SteamServersConnected/Disconnected` transitions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamuserstats.h`
- **Purpose:** Client stats/achievements/leaderboards/global stats API.
- **Key symbols/config:** `ISteamUserStats`, leaderboard handle types, enums for request/sort/display/upload modes, `STEAMUSERSTATS_INTERFACE_VERSION011`, callbacks for stats, leaderboard find/download/upload, global metrics.
- **Dependencies:** `isteamclient.h`, `isteamremotestorage.h` (UGC handle integration).
- **Integration role:** Progression and competitive ranking backend interface.
- **Risks:** Fully async leaderboard/stat fetch/store flows; detail array limits (`k_cLeaderboardDetailsMax`); potential callback ID conflict in file (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12`).
- **Study notes:** Verify callback ID correctness against runtime SDK behavior; enforce one outstanding flow per logical operation.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/isteamutils.h`
- **Purpose:** Misc utility interface: timing, locale, image extraction, async call status, overlay state, signature checks, Big Picture text input.
- **Key symbols/config:** `ISteamUtils`, `ESteamAPICallFailure`, `EGamepadTextInputMode/LineMode`, `STEAMUTILS_INTERFACE_VERSION006`, callbacks like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`.
- **Dependencies:** `isteamclient.h` (warning hook typedef is mirrored), callback base `k_iSteamUtilsCallbacks`.
- **Integration role:** Cross-cutting support utilities used by many other subsystems.
- **Risks:** Polling/API-call completion misuse can produce stale or mismatched callback handling; overlay-present requirements can affect event-driven render loops.
- **Study notes:** Prefer high-level callback wrappers over repeated manual `IsAPICallCompleted` polling.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_125/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data types/constants for server browser/filtering and server item representation.
- **Key symbols/config:** size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C std headers; conditional `_snprintf` compatibility on POSIX; optional `NETADR_H` integration.
- **Integration role:** Data model consumed by `ISteamMatchmakingServers` request/response APIs.
- **Risks:** Fixed-size buffers with truncation (`strncpy`); `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant).
- **Study notes:** Avoid storing `const char*` returned from `ToString` long-term; copy immediately if needed across threads.

