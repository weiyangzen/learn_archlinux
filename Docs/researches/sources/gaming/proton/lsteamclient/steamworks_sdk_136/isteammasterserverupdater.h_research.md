# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteammasterserverupdater.h

Source group: `group-018077-8575ebf9543e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamapplist.h`
- **Purpose:** Restricted API for enumerating locally installed Steam apps, names, install dirs, and build IDs.
- **Important symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` at `k_iSteamAppListCallbacks + 1/+2`.
- **Dependencies:** `isteamclient.h` (callback macros, callback base IDs, packing macros), `steamtypes.h` (`AppId_t`).
- **Integration role:** Optional client-side discovery surface (tooling/debug workflows) obtained via `ISteamClient::GetISteamAppList`.
- **Risks:** Access-gated by Valve approval; callback packing must match platform macros; string buffer sizing and `-1` sentinel handling are caller responsibilities.
- **Study notes:** Track where this interface is requested in wrapper code and confirm fallback behavior when unavailable.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamapps.h`
- **Purpose:** Core app entitlement/runtime metadata API (subscription, DLC, language, install state, launch params, build ID).
- **Important symbols/config:** `ISteamApps`; `k_cubAppProofOfPurchaseKeyMax`; `STEAMAPPS_INTERFACE_VERSION007`; callback structs like `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, callback base `k_iSteamAppsCallbacks`.
- **Integration role:** Game runtime gate checks (ownership, DLC availability), install/depot introspection, and launch parameter ingestion.
- **Risks:** Entitlement and DLC state are asynchronous/event-driven; launch query key rules (`@`, `_`) must be respected; build IDs can change without binary changes.
- **Study notes:** Correlate with app startup flow and DLC UI/state machine; verify call-result/callback handling around proof-of-purchase keys.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamappticket.h`
- **Purpose:** Private/versioned access to ownership ticket blobs for stronger ownership checks (DRM-related).
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`; uses raw buffers plus output offsets (`piAppId`, `piSteamId`, `piSignature`).
- **Integration role:** Low-level ticket extraction for services validating app ownership out-of-band.
- **Risks:** Raw buffer/offset API is easy to misuse (bounds, type-size assumptions, signature parsing); interface is minimal and private.
- **Study notes:** Document exact expected ticket layout per SDK version before implementing validators.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamclient.h`
- **Purpose:** Root factory/transport interface for obtaining all Steam subsystem interfaces and managing pipes/users.
- **Important symbols/config:** `ISteamClient`; `HSteamPipe`, `HSteamUser`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`; callback base ID registry (`k_iSteam*Callbacks`); callback reflection macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, `END_DEFINE_CALLBACK_*`); packing sentinel asserts.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations for all subsystem interfaces.
- **Integration role:** ABI anchor for Proton `lsteamclient` compatibility layer; every other interface hangs off versioned getter methods.
- **Risks:** Several methods explicitly not thread-safe; ABI/packing mismatch breaks callbacks; private API sections depend on `STEAM_API_EXPORTS`; legacy macro bug risk (`END_DEFINE_CALLBACK_5` uses `BEGIN(4)`).
- **Study notes:** Treat this file as canonical for callback ID namespaces and packing policy across the SDK.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamcontroller.h`
- **Purpose:** Steam Controller action-set/action-origin input API with haptics.
- **Important symbols/config:** limits (`STEAM_CONTROLLER_MAX_*`), handle typedefs, enums (`EControllerSource`, `EControllerSourceMode`, `EControllerActionOrigin`), `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController003"`.
- **Dependencies:** `isteamclient.h` for shared types/macros.
- **Integration role:** Action-based input abstraction and prompt-origin mapping for controller-aware UI/gameplay.
- **Risks:** Requires `Init/Shutdown`; stale assumptions about controller ecosystem; packed action data structs require ABI stability.
- **Study notes:** Compare with newer Steam Input APIs when auditing modernization debt.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamfriends.h`
- **Purpose:** Large social graph/persona/overlay/chat/clan/following interface.
- **Important symbols/config:** `ISteamFriends`; enums for relationships/persona/flags/restrictions; rich presence limits; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`; extensive callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, `Lobby/Game join`, chat and follower callbacks).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `SteamAPICall_t`, many chat and result enums.
- **Integration role:** Social presence backbone, overlay entry points, and clan/lobby-chat signal source.
- **Risks:** Many async surfaces and transient `const char*` lifetime rules; privacy/restriction-state edge cases; high callback volume at startup.
- **Study notes:** Map which callbacks are actively consumed versus ignored to reduce event-handling ambiguity.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamgamecoordinator.h`
- **Purpose:** Thin message queue interface to app-specific Game Coordinator backend.
- **Important symbols/config:** `EGCResults`; `ISteamGameCoordinator`; `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Binary protocol transport for titles with GC services (e.g., inventory/match/anticheat workflows).
- **Risks:** Caller owns message framing/versioning; queue head remains on undersized buffer (`BufferTooSmall`), so poor handling can stall reads.
- **Study notes:** Inspect higher-layer protocol parser for bounds checks and retry logic.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamgameserver.h`
- **Purpose:** Dedicated/listen server login, advertisement, player auth, and master-server interaction API.
- **Important symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags (`k_unServerFlag*`); many auth and reputation callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h`; uses many shared enums/types from public Steam headers.
- **Integration role:** Server-side Steam identity and listing lifecycle; bridges client auth tickets to server approval.
- **Risks:** Mixing old/new auth APIs is explicitly discouraged; order constraints before `LogOn`; heartbeat/socket-share modes add operational complexity.
- **Study notes:** Build a call-order checklist (init -> metadata -> logon -> heartbeats/auth) for reliability audits.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamgameserverstats.h`
- **Purpose:** Server-authoritative stats/achievements read-write API for connected users.
- **Important symbols/config:** `ISteamGameServerStats`; `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`; `CSteamID`, `EResult`, `SteamAPICall_t`.
- **Integration role:** Backend-mediated persistence for competitive/server-controlled progression.
- **Risks:** Writes limited to approved stats and official server IP ranges; async result handling required; stale data if not refreshed.
- **Study notes:** Verify server code retries invalid-param store results by re-reading corrected stats.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML renderer API with texture painting, input injection, and browser callbacks.
- **Important symbols/config:** `ISteamHTMLSurface`; `HHTMLBrowser`; `STEAMHTMLSURFACE_INTERFACE_VERSION_003`; large callback family (`HTML_*`) with required responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`).
- **Dependencies:** `isteamclient.h` callback macros and IDs.
- **Integration role:** In-game web UI/overlay components where game drives rendering/input loop.
- **Risks:** Contract-critical callbacks must be answered; `HTML_NeedsPaint_t::pBGRA` lifetime is until next callback pump; URL/script surfaces introduce security policy burden.
- **Study notes:** Trace how host enforces navigation allowlist and JS dialog behavior.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming, cookies, and timeout controls.
- **Important symbols/config:** `ISteamHTTP`; handles `HTTPRequestHandle`, `HTTPCookieContainerHandle`; `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Steam-managed network I/O channel for web requests tied into Steam callback pump.
- **Risks:** Must release request handles; streaming/non-streaming body APIs are mutually constrained; offline mode alters behavior (`only-if-cached` semantics).
- **Study notes:** Verify each request path sets explicit timeouts and cleanup on all failure branches.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteaminventory.h`
- **Purpose:** Steam Inventory async query, mutation, serialization, and definition APIs.
- **Important symbols/config:** item/definition/result typedefs; `ESteamItemFlags`; `ISteamInventory`; `STEAMINVENTORY_INTERFACE_V001`; callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, `SteamInventoryDefinitionUpdate_t`.
- **Dependencies:** `isteamclient.h`; heavy use of `EResult`, `CSteamID`.
- **Integration role:** Durable item economy interface (ownership proofs, drops, crafting/trading, promo grants).
- **Risks:** Many operations are security-sensitive (`GenerateItems`, `ExchangeItems`, `ConsumeItem`); strict async handle lifecycle (`DestroyResult`); expiration semantics in `DeserializeResult`.
- **Study notes:** Separate “trusted production paths” from dev/prototyping APIs to prevent abuse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteammasterserverupdater.h`
- **Purpose:** Explicitly obsolete placeholder.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guardrail preventing accidental compile-time use of removed interface.
- **Risks:** Any include path that reaches this file will hard-fail build.
- **Study notes:** Confirm no transitive includes reference it in this codebase.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteammatchmaking.h`
- **Purpose:** Lobby and server-browser matchmaking APIs plus callback interfaces for large server-list operations.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, response interfaces (`ISteamMatchmakingServerListResponse`, etc.), enums for lobby type/comparison/distance, `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking009"`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION "SteamMatchMakingServers002"`, many lobby callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Multiplayer discovery, lobby metadata/chat orchestration, and legacy server query stack.
- **Risks:** Asynchronous callback objects can dangle if queries not canceled/released; lobby filters reset per request; typo-level comments suggest legacy churn.
- **Study notes:** Audit query cancellation and object lifetime discipline in any wrapper classes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteammusic.h`
- **Purpose:** Control Steam client music playback (play/pause/next/volume).
- **Important symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional in-game integration with Steam music subsystem.
- **Risks:** Feature availability varies (`BIsEnabled`); very small API surface means limited state introspection.
- **Study notes:** Check whether this interface is still used anywhere versus deprecated Steam Music ecosystem.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteammusicremote.h`
- **Purpose:** Register an external music remote and synchronize queue/playlist/playback state with Steam UI controls.
- **Important symbols/config:** `ISteamMusicRemote`; name/icon size constants; `STEAMMUSICREMOTE_INTERFACE_VERSION001`; callbacks `MusicPlayerRemote*` and control-intent callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bidirectional control bridge between game/app media player and Steam music UX.
- **Risks:** Callback ID inconsistencies appear present (`MusicPlayerWantsVolume_t`/queue/playlist use `k_iSteamMusicCallbacks` instead of remote namespace), potential compatibility hazard.
- **Study notes:** Validate callback IDs against newer SDK docs before relying on these structs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P networking and older socket-style API.
- **Important symbols/config:** `ISteamNetworking`; `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, socket handle typedefs, `ESNetSocketState`, `ESNetSocketConnectionType`; `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Peer/session transport for older titles and compatibility layers.
- **Risks:** Legacy API marked as older/less robust; packet size and reliability semantics are easy to misuse; NAT traversal/relay/firewall behavior can fail unpredictably.
- **Study notes:** Identify whether project uses this or newer networking APIs, and isolate compatibility shims.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input contract between game engine and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; color extraction macros; gradient enum.
- **Dependencies:** `cell/pad.h` (PS3 input), PS3-specific types like `DWORD`/`CellPadData`.
- **Integration role:** Platform adapter layer only relevant to PS3 builds.
- **Risks:** Non-portable types/platform headers; likely dead code for non-PS3 targets.
- **Study notes:** Confirm build-system exclusion on Linux/Proton paths to avoid accidental include breakage.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamremotestorage.h`
- **Purpose:** Steam Cloud file I/O, UGC/workshop publish-subscribe, async transfers, and metadata APIs.
- **Important symbols/config:** size/filename/tag limits, handle typedefs (`UGCHandle_t`, `PublishedFileId_t`, etc.), many enums (platform visibility/workshop/read actions), `ISteamRemoteStorage`, `STEAMREMOTESTORAGE_INTERFACE_VERSION013`, very large callback set for sync/workshop/file IO.
- **Dependencies:** `isteamclient.h`; callback/packing macros and shared Steam public types.
- **Integration role:** Persistence and UGC backbone spanning local cloud sync + workshop content lifecycle.
- **Risks:** Huge surface with many async call-results; cloud size/chunk constraints; case-insensitive filename behavior; platform-conditional PS3 sync methods.
- **Study notes:** Segment usage into cloud-save, UGC download, and workshop publishing pipelines to reduce integration complexity.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging integration with Steam screenshot library and overlay hook.
- **Important symbols/config:** `ISteamScreenshots`; limits (`k_nScreenshotMaxTaggedUsers`, thumb width 200); `ScreenshotHandle`; `STEAMSCREENSHOTS_INTERFACE_VERSION002`; callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h`; uses `CSteamID`, `PublishedFileId_t`.
- **Integration role:** Enables game-managed screenshot pipeline and metadata tagging for Steam sharing.
- **Risks:** Hook mode transfers capture responsibility to game; format/thumbnail constraints must be followed; handle validity is process-lifetime only.
- **Study notes:** Verify game behavior on `ScreenshotRequested_t` to avoid user hotkey no-op scenarios.

