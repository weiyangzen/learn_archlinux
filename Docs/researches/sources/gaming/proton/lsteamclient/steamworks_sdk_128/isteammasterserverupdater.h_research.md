# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteammasterserverupdater.h

Source group: `group-018041-ec3db19c7120`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamapps.h`
- **Purpose:** App ownership/licensing/runtime metadata interface (`ISteamApps`) plus DLC/launch/query callbacks.
- **Important symbols/config:** `STEAMAPPS_INTERFACE_VERSION "STEAMAPPS_INTERFACE_VERSION006"`, `k_cubAppProofOfPurchaseKeyMax=64`, callbacks `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `NewLaunchQueryParameters_t`.
- **Dependencies/integration:** Relies on `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, and callback base `k_iSteamAppsCallbacks` from `isteamclient.h`; consumed via `ISteamClient::GetISteamApps`.
- **Risks/study notes:** Many async flows (proof-of-purchase key, launch params updates); must not cache returned `const char*`; DLC metadata index bounds tied to `GetDLCCount()`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamappticket.h`
- **Purpose:** Minimal interface to retrieve signed app ownership ticket buffer and offsets for DRM/ownership validation.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies/integration:** Includes `steamtypes.h`; expects caller to parse raw ticket using returned offsets.
- **Risks/study notes:** ABI/version-sensitive binary format; caller must provide adequate buffer and interpret offsets correctly.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamclient.h`
- **Purpose:** Root Steam client factory/router for all major interfaces and callback ID namespaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback ranges (`k_iSteam*Callbacks`), callback helper macros (`DEFINE_CALLBACK`, `END_DEFINE_CALLBACK_*`), packing sentinel asserts.
- **Dependencies/integration:** Central include for type/layout contract (`steamtypes.h`, `steamclientpublic.h`); all other interface headers depend on packing macros and callback bases from here.
- **Risks/study notes:** ABI packing is critical cross-platform; callback helper macros have suspicious count mismatches (`END_DEFINE_CALLBACK_5/8/9`) worth auditing before reuse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamcontroller.h`
- **Purpose:** Native Steam Controller input/haptics interface.
- **Important symbols/config:** `MAX_STEAM_CONTROLLERS=8`, `ESteamControllerPad`, `ISteamController::{Init,RunFrame,GetControllerState,TriggerHapticPulse}`.
- **Dependencies/integration:** Uses `steamcontrollerpublic.h` and callback packing from `isteamclient.h`; obtained via `ISteamClient::GetISteamController`.
- **Risks/study notes:** Interface version string is generic (`"STEAMCONTROLLER_INTERFACE_VERSION"`) rather than numbered like others; potential compatibility ambiguity in this SDK snapshot.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamfriends.h`
- **Purpose:** Friends/social presence/chat/overlay/clan/follower API surface.
- **Important symbols/config:** Enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, rich presence limits, `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends014"`, large callback set (`PersonaStateChange_t` through `SetPersonaNameResponse_t`).
- **Dependencies/integration:** Uses `isteamclient.h`, `steamclientpublic.h`; tightly coupled to chat/overlay/lobby/game-join flows and `ISteamUtils` avatar image retrieval.
- **Risks/study notes:** Heavy async/event-driven behavior; persona/avatar data can be delayed; must handle NULL/empty-return conventions and restrictions flags for UX correctness.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamgamecoordinator.h`
- **Purpose:** Message queue transport between game client and app-specific Game Coordinator backend.
- **Important symbols/config:** `EGCResults`, `ISteamGameCoordinator::{SendMessage,IsMessageAvailable,RetrieveMessage}`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies/integration:** Uses callback base `k_iSteamGameCoordinatorCallbacks` from `isteamclient.h`.
- **Risks/study notes:** Caller-managed buffering and queue polling; incorrect buffer sizing yields `k_EGCResultBufferTooSmall` and requires retry without popping.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamgameserver.h`
- **Purpose:** Dedicated/listen server registration, auth, heartbeat, and player license/group validation.
- **Important symbols/config:** `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, server flags (`k_unServerFlag*`), socket-share methods, auth/session APIs, callbacks (`GSClientApprove_t` etc.).
- **Dependencies/integration:** Central server-side counterpart to `ISteamUser`; matchmaking visibility ties to metadata setters and heartbeats.
- **Risks/study notes:** Strict lifecycle ordering (init/config before logon); mixing old/new auth APIs is discouraged; NAT/socket-share paths are easy to misconfigure.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamgameserverstats.h`
- **Purpose:** Server-authoritative reads/writes of player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies/integration:** Retrieved via `ISteamClient::GetISteamGameServerStats`; dependent on server being authorized as official stats writer.
- **Risks/study notes:** Write operations can be rejected (`k_EResultInvalidParam`) and require reconciliation; async result handling is mandatory.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming.
- **Important symbols/config:** `HTTPRequestHandle`, `INVALID_HTTPREQUEST_HANDLE`, `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies/integration:** Uses `steamhttpenums.h` and Steam callback system; obtained via `ISteamClient::GetISteamHTTP`.
- **Risks/study notes:** Must always `ReleaseHTTPRequest`; request mutators invalid after send; streaming/non-streaming body retrieval APIs are distinct and easy to misuse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed shim.
- **Important symbols/config:** Hard `#error "This file isn't used any more"`.
- **Dependencies/integration:** None intended.
- **Risks/study notes:** Any include will fail build immediately; confirms migration to APIs in `ISteamGameServer`/matchmaking layers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-list query interfaces and callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, lobby enums/filters (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), interface versions `SteamMatchMaking009` and `SteamMatchMakingServers002`, many lobby callbacks.
- **Dependencies/integration:** Includes `matchmakingtypes.h`, `isteamfriends.h`, callback bases from `isteamclient.h`; bridges friends overlay invites with lobby/game-server handoff.
- **Risks/study notes:** Callback object lifetime is critical for server query interfaces; must cancel/release requests to avoid callbacks into freed objects.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamnetworking.h`
- **Purpose:** Legacy P2P/sessionless packet APIs plus older socket-style API.
- **Important symbols/config:** `EP2PSessionError`, `EP2PSend`, `P2PSessionState_t`, `SNetSocket_t/SNetListenSocket_t`, `ESNetSocketState`, `ISteamNetworking`, `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies/integration:** Uses Steam IDs and callback packing conventions; cross-links with friends/game systems for peer sessions.
- **Risks/study notes:** Reliability semantics differ by send mode; channel/session cleanup required to prevent resource buildup; API marked as older with migration pressure.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only render/input host contract for Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, gradient enum, ARGB component macros.
- **Dependencies/integration:** Depends on PS3 `cell/pad.h`; integrated by game engine render loop (`Render`) and input loop (`BHandleCellPadData`).
- **Risks/study notes:** Host must preserve Steam-managed textures until explicit delete; incorrect input-reset handling can leave stuck overlay input state.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamremotestorage.h`
- **Purpose:** Steam Cloud file API plus legacy Workshop publishing/subscription and UGC download operations.
- **Important symbols/config:** `ISteamRemoteStorage`, `k_unMaxCloudFileChunkSize` (100MB chunk), many handle types (`UGCHandle_t`, `PublishedFileId_t`, stream handles), interface version `STEAMREMOTESTORAGE_INTERFACE_VERSION012`, extensive callback suite.
- **Dependencies/integration:** Depends on `isteamclient.h` for types/macros; overlaps conceptually with `ISteamUGC` and screenshot/workshop flows.
- **Risks/study notes:** Large API surface with mixed sync/async semantics; filename case-folding to lowercase can surprise callers; memory/size constraints (including callback struct sizes) are strict ABI points.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamscreenshots.h`
- **Purpose:** Screenshot capture/import/tagging into Steam library.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, `k_ScreenshotThumbWidth=200`, interface version `STEAMSCREENSHOTS_INTERFACE_VERSION002`, callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies/integration:** Works with overlay/hotkey behavior; published file tagging links to Workshop IDs.
- **Risks/study notes:** If hooking screenshots, game must fulfill capture/write flow; thumbnail dimension/aspect requirements matter for imported assets.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamugc.h`
- **Purpose:** Query-focused UGC discovery/details API (newer than parts of RemoteStorage publishing APIs).
- **Important symbols/config:** `UGCQueryHandle_t`, query/filter enums (`EUGCMatchingUGCType`, `EUserUGCList`, `EUGCQuery`), `SteamUGCDetails_t`, interface version `STEAMUGC_INTERFACE_VERSION001`, callbacks `SteamUGCQueryCompleted_t`, `SteamUGCRequestUGCDetailsResult_t`.
- **Dependencies/integration:** Reuses Workshop/publication types defined in remote storage headers.
- **Risks/study notes:** Requires explicit query handle release; app ID constraints on queries are strict and easy to violate.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamunifiedmessages.h`
- **Purpose:** Binary RPC-style unified message transport (service methods/notifications).
- **Important symbols/config:** `ClientUnifiedMessageHandle`, `ISteamUnifiedMessages`, interface version `STEAMUNIFIEDMESSAGES_INTERFACE_VERSION001`, callback `SteamUnifiedMessagesSendMethodResult_t`.
- **Dependencies/integration:** Callback-based async completion; intended for specialized/non-C++ integrations per header comments.
- **Risks/study notes:** Caller must manage message handle lifecycle (`ReleaseMethod`) and response buffer sizing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/tickets/microtxn and core connection state API.
- **Important symbols/config:** `ISteamUser`, `STEAMUSER_INTERFACE_VERSION "SteamUser017"`, `CallbackMsg_t`, auth ticket/session APIs, encrypted app tickets, voice pipeline APIs, key callbacks (`SteamServersConnected_t`, `ValidateAuthTicketResponse_t`, `MicroTxnAuthorizationResponse_t`, etc.).
- **Dependencies/integration:** Foundation for multiplayer auth with `ISteamGameServer`; callback coordination with many other subsystems.
- **Risks/study notes:** Auth flows require strict pairing (`GetAuthSessionTicket`/`CancelAuthTicket`, `BeginAuthSession`/`EndAuthSession`); voice APIs require frequent polling and careful buffer sizing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamuserstats.h`
- **Purpose:** Client stats/achievements/leaderboards/global stats APIs.
- **Important symbols/config:** `ISteamUserStats`, leaderboard handles/types, interface version `STEAMUSERSTATS_INTERFACE_VERSION011`, callbacks for stats/leaderboard/global operations.
- **Dependencies/integration:** Includes `isteamremotestorage.h` for `UGCHandle_t` (leaderboard attachments); social display often uses `ISteamFriends`.
- **Risks/study notes:** Async-heavy and stateful; leaderboard entry handles become invalid after consumption; callback ID collision risk visible here (`PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` both `+12` in this snapshot).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/isteamutils.h`
- **Purpose:** User-independent utilities: time/country/images/overlay/API-call polling/text input/signature checks.
- **Important symbols/config:** `ISteamUtils`, `STEAMUTILS_INTERFACE_VERSION "SteamUtils006"`, `ESteamAPICallFailure`, gamepad text input enums, callbacks (`IPCountry_t`, `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, etc.).
- **Dependencies/integration:** Shared helper across all systems; warning hook type duplicated with `isteamclient.h`.
- **Risks/study notes:** `GetAPICallResult` requires exact callback type IDs; overlay-present edge case (`BOverlayNeedsPresent`) important for event-driven render loops.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_128/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data structures and helper classes.
- **Important symbols/config:** Server string-size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies/integration:** Used by `ISteamMatchmakingServers`; contains safe C-string truncation patterns and IP:port formatting helpers.
- **Risks/study notes:** Static rotating buffer in `servernetadr_t::ToString` is non-thread-safe; constants are wire/ABI-sensitive per warning comments.

