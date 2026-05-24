# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteammasterserverupdater.h

Source group: `group-018051-af3dc2df04d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamapplist.h`

- **Purpose:** Restricted API for enumerating locally installed Steam apps, mainly for approved tooling/debug scenarios.
- **Key symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` on `k_iSteamAppListCallbacks + {1,2}`.
- **Dependencies:** `isteamclient.h` (callback base IDs/macros/packing), `steamtypes.h` (`AppId_t`).
- **Integration role:** Accessed via `ISteamClient::GetISteamAppList`; offers install count/list/name/path/buildid queries.
- **Risks:** Access is policy-gated by Valve; callback packing must match `VALVE_CALLBACK_PACK_*`; app install/build state can change asynchronously.
- **Study notes:** Useful for local inventory snapshots and change notifications, not ownership/security decisions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamapps.h`

- **Purpose:** Runtime app/license/DLC metadata and app-launch context for the current user/app.
- **Key symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION006`, constants like `k_cubAppProofOfPurchaseKeyMax`, callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Steam core types (`AppId_t`, `DepotId_t`, `CSteamID`, `EResult`) and callback IDs from `isteamclient.h`.
- **Integration role:** Used for entitlement checks, DLC lifecycle, depots/install dir, beta branch, launch query params.
- **Risks:** Ownership/install state may change during runtime; proof-of-purchase key path is sensitive; parameter names with `@`/`_` are reserved.
- **Study notes:** Distinguish “owned” vs “installed” APIs carefully (`BIsSubscribedApp`, `BIsDlcInstalled`, `BIsAppInstalled`).

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamappticket.h`

- **Purpose:** Private/versioned access to app ownership ticket data for DRM/ownership verification.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` integer/app ID types.
- **Integration role:** Returns raw ticket buffer plus offsets for appid/steamid/signature fields.
- **Risks:** Raw buffer/offset API is easy to misuse; caller must handle sizes/offset bounds and signature parsing externally.
- **Study notes:** Treat as low-level ABI contract rather than convenience API.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamclient.h`

- **Purpose:** Central factory/entry interface to all Steam subsystem interfaces and callback ABI definitions.
- **Key symbols/config:** `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient016"`, handle types `HSteamPipe/HSteamUser`, callback base enums (`k_iSteam*Callbacks`), callback macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`), packing selection (`VALVE_CALLBACK_PACK_SMALL/LARGE`) plus compile-time sentinel assertions.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; referenced by nearly every other header.
- **Integration role:** Creates/releases pipes/users, retrieves interface pointers by version string, installs warning hooks, drives frame callbacks and internal helper hooks.
- **Risks:** ABI/packing mismatch is catastrophic; wrong interface version string yields incompatible vtables; callback ID collisions would break dispatch.
- **Study notes:** This header is the ABI anchor for the whole SDK slice and must stay internally consistent with all callback structs/macros.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamcontroller.h`

- **Purpose:** Legacy/native Steam Controller support (init, poll state, haptics, mode override).
- **Key symbols/config:** `ISteamController`, `MAX_STEAM_CONTROLLERS=16`, `ESteamControllerPad`, `STEAMCONTROLLER_INTERFACE_VERSION` (unversioned suffix style).
- **Dependencies:** `isteamclient.h`, `steamcontrollerpublic.h`.
- **Integration role:** Controller runtime path separate from newer input APIs; called through `ISteamClient::GetISteamController`.
- **Risks:** Requires explicit `Init/Shutdown`; sparse callback definitions imply mostly polling design; likely superseded in newer SDK generations.
- **Study notes:** Minimal surface area makes it easy to shim, but feature-limited versus modern Steam Input.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamfriends.h`

- **Purpose:** Social graph/persona/overlay/chat/rich-presence API for users, clans, and lobby-adjacent flows.
- **Key symbols/config:** Large enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, restrictions), `ISteamFriends`, `SteamFriends014`, many callbacks (`PersonaStateChange_t` through follower APIs and `SetPersonaNameResponse_t`).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h` for IDs/types/chat enums/result codes.
- **Integration role:** Core for friends UI state, in-game overlay actions, clan chat ops, rich presence and invite/join handshakes.
- **Risks:** Heavy async behavior and eventual consistency (persona/avatar/rich presence); many pointer-returned strings with lifetime caveats; privacy/restriction flags must be respected.
- **Study notes:** Separate “can query” vs “must request first” paths (`RequestUserInformation`, `RequestClanOfficerList`) to avoid stale/empty reads.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamgamecoordinator.h`

- **Purpose:** Message-queue interface to game-specific backend coordinator service.
- **Key symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Send typed binary messages, poll availability, retrieve queued payloads.
- **Risks:** Buffer-size management is manual; queue head remains on `BufferTooSmall`; requires robust retry/dispatch loop.
- **Study notes:** Typical pattern is callback wake-up + pull loop until `NoMessage`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamgameserver.h`

- **Purpose:** Dedicated/listen server-side Steam integration: login, browser metadata, user auth, VAC/licensing, heartbeats.
- **Key symbols/config:** `ISteamGameServer`, `SteamGameServer012`, server flags (`k_unServerFlag*`), many server callbacks (`GSClientApprove_t`, deny/kick/group/reputation/compatibility).
- **Dependencies:** `isteamclient.h` and shared auth/session/result types.
- **Integration role:** Full server lifecycle from init/logon to per-player authentication and master server advertisement.
- **Risks:** Must obey sequencing (set static metadata before logon); old/new auth APIs should not be mixed; socket-share packet forwarding is easy to mis-handle.
- **Study notes:** Critical boundary between gameplay server and Steam trust model; callback handling drives auth decisions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamgameserverstats.h`

- **Purpose:** Server-authoritative access to player stats/achievements for connected users.
- **Key symbols/config:** `ISteamGameServerStats`, `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h` for IDs, results, callback bases.
- **Integration role:** Request/read/update/store stats on server side for official servers.
- **Risks:** Writes constrained by backend config/IP allowlists; stale/out-of-date values can be rejected (`k_EResultInvalidParam` flow).
- **Study notes:** Read-modify-write cycle should handle correction callbacks and reloads.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamhtmlsurface.h`

- **Purpose:** Off-screen HTML renderer embedded into game textures with full input + callback model.
- **Key symbols/config:** `ISteamHTMLSurface`, `HHTMLBrowser`, `STEAMHTMLSURFACE_INTERFACE_VERSION_001`, many callbacks (`HTML_BrowserReady_t` ... `HTML_HideToolTip_t`).
- **Dependencies:** `isteamclient.h` callback macros/types.
- **Integration role:** Create browser, load URLs, receive paint buffers (`pBGRA`), process UI events/dialog requests.
- **Risks:** Strict callback obligations (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or control flow breaks; paint buffer lifetime is short (until next callback pump); security exposure via URL/JS execution.
- **Study notes:** Designed as event-driven compositor API, not a DOM API; app must own rendering and input routing.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamhttp.h`

- **Purpose:** Async HTTP client API with request handles, headers/body APIs, and optional streaming.
- **Key symbols/config:** `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, `HTTPRequestHandle`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Build/send/defer/prioritize requests and fetch response headers/body or stream chunks.
- **Risks:** Manual resource lifecycle (`ReleaseHTTPRequest` required); mismatch between streaming vs non-streaming retrieval calls; offline-mode cache semantics can change expected behavior.
- **Study notes:** Context value field is key for multiplexing responses safely.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteammasterserverupdater.h`

- **Purpose:** Explicitly disabled/deprecated file.
- **Key symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None.
- **Integration role:** Guardrail to prevent including obsolete API.
- **Risks:** Any transitive include will hard-fail compile.
- **Study notes:** Keep excluded from build/include paths.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteammatchmaking.h`

- **Purpose:** Lobby APIs plus server browser query interfaces/callback contracts.
- **Key symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, multiple response interfaces, enums (`ELobbyType`, comparisons/distance, chat state), callbacks (`Lobby*`, favorites updates), interface versions `"SteamMatchMaking009"` and `"SteamMatchMakingServers002"`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core client-side multiplayer discovery: favorites/history, lobbies, metadata/chat, direct server lists and ping/rules/player queries.
- **Risks:** Callback-object lifetime is critical (must cancel/release queries before destruction); many async results and ownership rules (lobby owner-only operations).
- **Study notes:** Two paradigms coexist: Steam callback structs for lobby flows and virtual callback interfaces for large server-list queries.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteammusic.h`

- **Purpose:** Control/query Steam client music playback.
- **Key symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, `STEAMMUSIC_INTERFACE_VERSION001`, callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight media control bridge (play/pause/skip/volume).
- **Risks:** Depends on Steam client music feature availability (`BIsEnabled`); global client state, not game-owned playback.
- **Study notes:** Simple API suitable for overlay integration.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteammusicremote.h`

- **Purpose:** Register an external music source/controller with Steam’s music remote UI.
- **Key symbols/config:** `ISteamMusicRemote`, limits (`k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`), `STEAMMUSICREMOTE_INTERFACE_VERSION001`, many intent callbacks (`MusicPlayerWants*`, selection events).
- **Dependencies:** `isteamclient.h`, `isteammusic.h` (`AudioPlayback_Status`).
- **Integration role:** Bi-directional bridge: app publishes queue/playlist/state; Steam UI sends control intents.
- **Risks:** Callback IDs for several events use `k_iSteamMusicCallbacks` instead of remote base, which is easy to misinterpret in dispatching/shims; requires strict state transition sequencing (`WillChange/DidChange`).
- **Study notes:** Treat as protocol-like state machine rather than simple control calls.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamnetworking.h`

- **Purpose:** Legacy Steam P2P/session networking plus older socket-style APIs.
- **Key symbols/config:** `ISteamNetworking`, `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handles/types/states, `SteamNetworking005`, callbacks (`P2PSessionRequest_t`, fail, `SocketStatusCallback_t`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** NAT traversal/relay-enabled packet transport for client-client/server communication.
- **Risks:** Older socket-style path is explicitly legacy; packet size/reliability semantics can surprise callers; session acceptance and channel lifecycle must be managed to avoid dropped traffic/resource leaks.
- **Study notes:** Prefer packet session APIs for robustness; use state inspection mainly for diagnostics.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamps3overlayrenderer.h`

- **Purpose:** PS3-specific render/input bridge for Steam overlay.
- **Key symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum/macros for ARGB component extraction.
- **Dependencies:** PS3 `cell/pad.h`.
- **Integration role:** Game provides texture draw/update primitives; Steam overlay drives render timing and consumes pad input when active.
- **Risks:** Platform-specific, obsolete for non-PS3 builds; host must retain Steam-managed textures correctly.
- **Study notes:** Represents a host/plugin contract rather than a generic Steamworks feature.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamremotestorage.h`

- **Purpose:** Steam Cloud file APIs and older Workshop publishing/subscription APIs.
- **Key symbols/config:** `ISteamRemoteStorage`, `k_unMaxCloudFileChunkSize`, many handle typedefs (`UGCHandle_t`, `PublishedFileId_t`, stream handles), numerous enums (platforms/visibility/workshop types/actions/read actions), interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, broad callback set (`RemoteStorage*`).
- **Dependencies:** `isteamclient.h` and many shared Steam typedefs/macros.
- **Integration role:** Local<->cloud file sync, UGC download/read, workshop publish/update/enumerate/vote flows.
- **Risks:** Complex async surface with many result structs; strict file/chunk sizing rules; platform-conditional APIs (`_PS3`/`_SERVER`); legacy Workshop overlap with `ISteamUGC`.
- **Study notes:** Distinguish Cloud file primitives from Workshop content lifecycle to avoid mixing abstractions.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamscreenshots.h`

- **Purpose:** Add/tag screenshots in Steam screenshot library and optionally hook screenshot capture flow.
- **Key symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, max tagging constants, `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (and `PublishedFileId_t` transitively).
- **Integration role:** In-game screenshot pipeline integration with Steam overlay/user library.
- **Risks:** Hook mode shifts responsibility to game (`HookScreenshots(true)` requires app to write/add screenshots); expected image format/thumbnail constraints.
- **Study notes:** Handle-based tagging only valid for process lifetime.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamugc.h`

- **Purpose:** Newer Steam Workshop/UGC query and item update/subscribe API.
- **Key symbols/config:** `ISteamUGC`, handles (`UGCQueryHandle_t`, `UGCUpdateHandle_t`), query/list/sort enums, `SteamUGCDetails_t`, interface version `STEAMUGC_INTERFACE_VERSION003`, callbacks (`SteamUGCQueryCompleted_t`, item create/update/installed).
- **Dependencies:** `isteamclient.h` and remote-storage-derived UGC/workshop types/constants.
- **Integration role:** Structured query pipeline + creator update workflow + consumer subscription/install monitoring.
- **Risks:** Query handles must be released; multi-step update workflow requires correct sequencing; overlaps with legacy RemoteStorage workshop methods.
- **Study notes:** Prefer this interface for modern workshop flows, using RemoteStorage mostly for cloud file primitives.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamunifiedmessages.h`

- **Purpose:** Binary service-method RPC/notification transport through Steam client.
- **Key symbols/config:** `ISteamUnifiedMessages`, `ClientUnifiedMessageHandle`, `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies:** callback packing and `EResult`/types from `isteamclient.h`.
- **Integration role:** Send serialized requests, poll response metadata, fetch response body, release handle.
- **Risks:** Caller owns serialization schema compatibility and buffer sizing; response not ready path must be handled cleanly.
- **Study notes:** Positioned as low-level/non-C++ interoperability path per header comments.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_130x/isteamuser.h`

- **Purpose:** User identity/session/auth/voice/ticket APIs for the local Steam account context.
- **Key symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION "SteamUser017"`, `CallbackMsg_t`, callbacks for connectivity/auth/microtxn/tickets/web callbacks.
- **Dependencies:** `isteamclient.h` for types, callback infrastructure, auth enums.
- **Integration role:** Core login state and SteamID, game-server auth handshake, voice capture/codec path, app ticket flows, entitlement checks.
- **Risks:** Security-sensitive ticket/auth APIs require strict lifecycle (`Begin/EndAuthSession`, cancel tickets); voice APIs are polling-heavy and buffer-size sensitive; async callbacks required for robust state.
- **Study notes:** This is the client-side trust anchor counterpart to `ISteamGameServer` auth interfaces.

