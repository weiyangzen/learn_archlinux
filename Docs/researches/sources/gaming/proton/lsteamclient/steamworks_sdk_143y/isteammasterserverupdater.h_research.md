# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteammasterserverupdater.h

Source group: `group-018107-12b7e380f5ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps and basic install metadata.
- **Key symbols/config:** `ISteamAppList`, `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`, interface version `STEAMAPPLIST_INTERFACE_VERSION001`.
- **Dependencies/integration:** Includes `steam_api_common.h` and `steamtypes.h`; exposed through `SteamAppList()` accessor; emits `SteamAppInstalled_t` / `SteamAppUninstalled_t` callbacks.
- **Risks:** Access is approval-gated; name/dir calls can return `-1`; build ID is explicitly mutable over time.
- **Study notes:** Treat as debugging/tooling interface rather than gameplay-critical logic.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamapps.h`
- **Purpose:** App ownership/licensing, DLC, install state, launch params, and proof-of-purchase/key utilities.
- **Key symbols/config:** `ISteamApps`; interface version `STEAMAPPS_INTERFACE_VERSION008`; constants like `k_cubAppProofOfPurchaseKeyMax`; call-result `GetFileDetails`; callbacks including `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `NewUrlLaunchParameters_t`.
- **Dependencies/integration:** Uses Steam callback/call-result macros; both client (`SteamApps`) and gameserver (`SteamGameServerApps`) accessors.
- **Risks:** Many asynchronous paths (keys/file details/URL params) require callback handling; launch query params reserve `@` and `_` prefixes; ownership/borrowed-license semantics can affect entitlement logic.
- **Study notes:** Central entitlement surface; map each method to ownership, install, or launch-context concerns before using.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamappticket.h`
- **Purpose:** Private/versioned accessor for app ownership ticket bytes and offsets.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, interface version `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies/integration:** Depends on `steamtypes.h`; no global accessor declared here.
- **Risks:** Offset-based parsing (`piAppId`, `piSteamId`, signature offsets/length) is easy to misuse if buffer sizing is wrong.
- **Study notes:** Designed for DRM/ownership verification pipelines needing raw signed ticket view.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamclient.h`
- **Purpose:** Root low-level factory/registry for all Steamworks interfaces and pipe/user lifecycle.
- **Key symbols/config:** `ISteamClient`; `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, many `GetISteam*` methods; version `SteamClient018`.
- **Dependencies/integration:** Includes `steam_api_common.h`; primary entrypoint for obtaining subsystem interfaces (friends, apps, HTTP, inventory, input, etc.).
- **Risks:** Several lifecycle methods are explicitly **not thread-safe**; version-string mismatch in `GetISteam*` calls can break interface retrieval.
- **Study notes:** This is the integration spine; understand pipe/user ownership and callback pump expectations first.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamcontroller.h`
- **Purpose:** Deprecated controller API layer (kept for compatibility) superseded by `ISteamInput`.
- **Key symbols/config:** `ISteamController`; interface version `SteamController007`; large enums for `EControllerActionOrigin`, source/mode types; data structs for analog/digital/motion.
- **Dependencies/integration:** Includes `isteaminput.h` and aliases types when available; accessor `SteamController()`.
- **Risks:** Enum can extend over time; using origin enum as device-type detector is discouraged; mixed deprecated/new API usage may create migration complexity.
- **Study notes:** Prefer `ISteamInput` for new work; use this header mainly to maintain legacy bindings.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamfriends.h`
- **Purpose:** Friend graph, persona/profile state, overlay controls, rich presence, clan chat, social callbacks.
- **Key symbols/config:** `ISteamFriends`; interface version `SteamFriends017`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; many callbacks (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameRichPresenceJoinRequested_t`, etc.).
- **Dependencies/integration:** Includes `steam_api_common.h`; tightly coupled with callback delivery for async persona/avatar/presence changes.
- **Risks:** Many APIs return transient `const char*`; data availability is relationship/context dependent; rich-presence/connect strings are security-sensitive and should be validated.
- **Study notes:** Treat as event-driven social state cache, not a static data API.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamgamecoordinator.h`
- **Purpose:** Message queue interface to game-specific coordinator backend.
- **Key symbols/config:** `ISteamGameCoordinator` with `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; `EGCResults`; version `SteamGameCoordinator001`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies/integration:** Includes `steam_api_common.h`; callback-driven notification for queue readiness/failure.
- **Risks:** Buffer sizing is critical (`k_EGCResultBufferTooSmall` leaves message queued); caller must define/maintain message type protocol.
- **Study notes:** Build a robust dispatch loop with retry/backpressure and strict message framing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamgameserver.h`
- **Purpose:** Dedicated game-server identity, login, server browser metadata, player auth/licensing, and heartbeat control.
- **Key symbols/config:** `ISteamGameServer`; version `SteamGameServer012`; auth/session methods (`SendUserConnectAndAuthenticate`, `BeginAuthSession`, `UserHasLicenseForApp`), networking share methods, heartbeat controls, server flags (`k_unServerFlag*`), many callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies/integration:** Includes `steam_api_common.h`; accessor `SteamGameServer()`; interacts with master server, VAC, and client auth tickets.
- **Risks:** Old vs new auth systems must not be mixed; startup ordering matters (set identity fields before `LogOn`); incorrect heartbeat/advertising config can hide or misreport servers.
- **Study notes:** Model lifecycle in phases: init metadata -> logon -> auth/update players -> heartbeat/queries -> clean logoff.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamgameserverstats.h`
- **Purpose:** Server-side read/write of player stats/achievements for authorized official servers.
- **Key symbols/config:** `ISteamGameServerStats`; version `SteamGameServerStats001`; `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies/integration:** Includes `steam_api_common.h`; accessor `SteamGameServerStats()`.
- **Risks:** Async fetch/store flow requires callback gating; server permission constraints can reject writes; stale data possible unless explicitly refreshed.
- **Study notes:** Keep per-user stat cache validity tied to `RequestUserStats`/unload events.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser rendered to texture with input/event hooks.
- **Key symbols/config:** `ISteamHTMLSurface`; version `STEAMHTMLSURFACE_INTERFACE_VERSION_005`; browser handle `HHTMLBrowser`; mandatory response APIs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); large callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.).
- **Dependencies/integration:** Includes `steam_api_common.h`; requires callback pump and app-side rendering/input plumbing.
- **Risks:** Failing required callback responses can make browser appear hung; paint buffer lifetime is short (valid until next callback pump); popup/new-window support is limited.
- **Study notes:** Implement strict callback state machine first, then add rendering and UX features.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteamhttp.h`
- **Purpose:** Async HTTP client with request handles, streaming support, cookies, and timeouts.
- **Key symbols/config:** `ISteamHTTP`; version `STEAMHTTP_INTERFACE_VERSION003`; handle types `HTTPRequestHandle`, `HTTPCookieContainerHandle`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies/integration:** Includes `steam_api_common.h` and `steamhttpenums.h`; client and gameserver accessors.
- **Risks:** Must release request handles; body/header buffer sizing is manual; disabling certificate verification (`SetHTTPRequestRequiresVerifiedCertificate`) is high-risk.
- **Study notes:** Standardize request lifecycle wrapper: create -> configure -> send -> consume callbacks -> release.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteaminput.h`
- **Purpose:** Primary modern Steam Input API for multi-device action-set-based input.
- **Key symbols/config:** `ISteamInput`; version `SteamInput001`; max constants (`STEAM_INPUT_MAX_*`), handle typedefs, large origin/type enums, analog/digital/motion structs.
- **Dependencies/integration:** Includes `steam_api_common.h`; accessor `SteamInput()`; structurally parallels deprecated `ISteamController`.
- **Risks:** Origin enums are extensible; lookup-table bounds checks are mandatory; action-handle discovery should be cached to avoid repeated lookup cost.
- **Study notes:** For robust prompt glyph UX, rely on origin translation APIs rather than hardcoded device button maps.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteaminventory.h`
- **Purpose:** Async inventory query, secure serialization, item mutation, promo grants, pricing, and property updates.
- **Key symbols/config:** `ISteamInventory`; version `STEAMINVENTORY_INTERFACE_V003`; core types (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`); callbacks `SteamInventoryResultReady_t`, `SteamInventoryFullUpdate_t`, price/purchase/promo result structs.
- **Dependencies/integration:** Includes `steam_api_common.h`; client and gameserver accessors; heavy use of callback/call-result patterns.
- **Risks:** Result-handle lifecycle is explicit (`DestroyResult` required); expired deserialized proofs need policy decisions; destructive operations (`ConsumeItem`, exchanges) are irreversible; rate limits/cached responses apply.
- **Study notes:** Build helper abstractions for result status checks, automatic destruction, and serialization trust validation (`CheckResultSteamID`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/unused.
- **Key symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies/integration:** Inclusion will hard-fail compilation.
- **Risks:** Any stale include chain referencing this header breaks build immediately.
- **Study notes:** Remove/avoid includes; migrate to current server APIs (`ISteamGameServer`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteammatchmaking.h`
- **Purpose:** Client matchmaking/lobbies, server list querying, game search, and party beacons.
- **Key symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), `ISteamGameSearch` (`SteamMatchGameSearch001`), `ISteamParties` (`SteamParties002`); extensive callback structs (`LobbyEnter_t`, `LobbyDataUpdate_t`, `LobbyMatchList_t`, party/game-search callbacks).
- **Dependencies/integration:** Includes `matchmakingtypes.h` and `isteamfriends.h`; combines call-result APIs with callback interfaces for server queries.
- **Risks:** Many async flows with ownership/lifecycle requirements for callback objects; forgetting to cancel/release query handles can cause callback-after-destroy crashes.
- **Study notes:** Separate concerns in code: lobby metadata/chat, server browser queries, and party beacon flows should each have isolated state machines.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteammusic.h`
- **Purpose:** Control Steam client music playback state and volume.
- **Key symbols/config:** `ISteamMusic`; version `STEAMMUSIC_INTERFACE_VERSION001`; `AudioPlayback_Status`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies/integration:** Includes `steam_api_common.h`; accessor `SteamMusic()`.
- **Risks:** Control availability depends on client capability/state (`BIsEnabled`, `BIsPlaying`).
- **Study notes:** Minimal, callback-friendly wrapper is sufficient.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_143y/isteammusicremote.h`
- **Purpose:** Expose an app-defined music remote to Steam UI with playback/queue/playlist metadata and control callbacks.
- **Key symbols/config:** `ISteamMusicRemote`; version `STEAMMUSICREMOTE_INTERFACE_VERSION001`; constants `k_SteamMusicNameMaxLength`, `k_SteamMusicPNGMaxLength`; callbacks for activation/play/pause/selection.
- **Dependencies/integration:** Includes `steam_api_common.h` and `isteammusic.h`; accessor `SteamMusicRemote()`.
- **Risks:** Protocol expects ordered update transactions (`WillChange`/`DidChange`); callback ID definitions show mixed callback namespace usage (`k_iSteamMusicCallbacks` vs `k_iSteamMusicRemoteCallbacks`) that merits careful verification.
- **Study notes:** Implement remote-state synchronization defensively and test callback routing thoroughly.

