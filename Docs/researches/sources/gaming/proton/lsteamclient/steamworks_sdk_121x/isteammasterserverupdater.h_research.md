# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteammasterserverupdater.h

Source group: `group-018023-7975b02a655e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamapps.h`
- **Purpose:** Declares `ISteamApps` for app ownership/licensing/DLC state, language, beta branch, and legacy proof-of-purchase keys.
- **Important symbols/config:** `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION005"`, `k_cubAppProofOfPurchaseKeyMax = 64`, callbacks `DlcInstalled_t`, `RegisterActivationCodeResponse_t`, `AppProofOfPurchaseKeyResponse_t`.
- **Dependencies:** Relies on Steam core types (`AppId_t`, `SteamAPICall_t`, `EResult`) and callback ID base `k_iSteamAppsCallbacks` from `isteamclient.h`.
- **Integration role:** Used by client code to gate content/features by entitlement (`BIsSubscribedApp`, `BIsDlcInstalled`) and to react to DLC/activation async callbacks.
- **Risks/study notes:** Legacy/PS3-only activation path exists; callback enum name is misspelled (`ERegisterActivactionCodeResult`) and must be matched exactly in old bindings.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamappticket.h`
- **Purpose:** Private, versioned interface to read ownership ticket data from Steam.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData(...)`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** Includes `steamtypes.h`; uses raw buffer offsets for appid/steamid/signature fields.
- **Integration role:** DRM/auth layers can verify ownership with a stable interface instead of parsing arbitrary ticket layouts directly.
- **Risks/study notes:** Buffer-and-offset API is low-level; caller must validate lengths/offsets carefully to avoid misread/overflow.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamclient.h`
- **Purpose:** Root interface (`ISteamClient`) for creating pipes/users and fetching all other Steam subsystem interfaces.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient012"`, callback base ranges (`k_iSteamUserCallbacks`, `k_iSteamFriendsCallbacks`, etc.), callback reflection macros (`DEFINE_CALLBACK`, `CALLBACK_MEMBER`, etc.).
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares most Steam interfaces.
- **Integration role:** Core bootstrap for multi-interface/multi-version loading; central to both normal API wrappers and custom loader setups.
- **Risks/study notes:** Strong version-string coupling (`pchVersion` args); wrong interface constant yields null pointers. Callback ID ranges are global contract and must stay stable.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamfriends.h`
- **Purpose:** Full social/friends/clan/lobby-adjacent interface (`ISteamFriends`) including persona, overlay actions, chat, rich presence, followers.
- **Important symbols/config:** `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends013"`, enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`), limits (`k_cchPersonaNameMax`, rich presence key/value limits), many callback structs.
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; uses `CSteamID`, `AppId_t`, `SteamAPICall_t`.
- **Integration role:** Supplies user-facing social data/events and overlay entry points; often paired with matchmaking/userstats for multiplayer UX.
- **Risks/study notes:** Heavy async/event-driven behavior; persona/avatar data can be delayed and must be refreshed via callbacks (`PersonaStateChange_t`, `AvatarImageLoaded_t`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamgamecoordinator.h`
- **Purpose:** Minimal interface to app-specific Game Coordinator messaging queue.
- **Important symbols/config:** `ISteamGameCoordinator` (`SendMessage`, `IsMessageAvailable`, `RetrieveMessage`), `EGCResults`, interface version `"SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** Includes `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport bridge for title-specific backend protocols (e.g., inventory/match state systems).
- **Risks/study notes:** Caller-managed framing and buffer sizing; `k_EGCResultBufferTooSmall` keeps message queued, so consumers must retry correctly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamgameserver.h`
- **Purpose:** Server-side Steam interface for server login, browser metadata, player auth, VAC/security, and heartbeat/master-server interaction.
- **Important symbols/config:** `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer011"`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`, server flags (`k_unServerFlag*`), callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`; uses many shared auth/networking enums and types.
- **Integration role:** Main contract for dedicated/listed servers; integrates auth handshake with client tickets and Steam server listing.
- **Risks/study notes:** Old and new auth APIs both exposed (“do not mix” warning in comments). GameSocketShare mode requires precise UDP pump order (`HandleIncomingPacket` then `GetNextOutgoingPacket`).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamgameserverstats.h`
- **Purpose:** Server-authoritative per-user stats/achievement read/write path for official servers.
- **Important symbols/config:** `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, methods `RequestUserStats`, `SetUserStat`, `StoreUserStats`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`.
- **Dependencies:** Includes `isteamclient.h`; depends on `CSteamID`, `EResult`.
- **Integration role:** Lets trusted servers update user progression where configured in Steamworks backend.
- **Risks/study notes:** Writes are constrained by backend permissions/IP ranges; rejected writes return error and require local resync logic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamhttp.h`
- **Purpose:** Steam-managed HTTP client interface with async and optional streaming response modes.
- **Important symbols/config:** `STEAMHTTP_INTERFACE_VERSION002`, `HTTPRequestHandle`, `CreateHTTPRequest`, `SendHTTPRequest`, `SendHTTPRequestAndStreamResponse`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** Includes `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** In-process HTTP wrapper tied into Steam callback model/context values.
- **Risks/study notes:** Handle lifecycle is explicit (`ReleaseHTTPRequest`). Streaming and non-streaming retrieval functions are not interchangeable.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated stub.
- **Important symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None usable.
- **Integration role:** Guardrail to prevent legacy include usage.
- **Risks/study notes:** Any transitive include will hard-fail compilation; migration should target `ISteamGameServer` heartbeat/query APIs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteammatchmaking.h`
- **Purpose:** Client matchmaking/lobby API plus separate server-browser query interfaces/callback contracts.
- **Important symbols/config:** `STEAMMATCHMAKING_INTERFACE_VERSION "SteamMatchMaking009"`, `STEAMMATCHMAKINGSERVERS_INTERFACE_VERSION "SteamMatchMakingServers002"`, enums (`ELobbyType`, `ELobbyComparison`, `ELobbyDistanceFilter`), lobby/server list callbacks.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core for lobby creation/search/join metadata/chat and for server list querying/ping/rules/player info.
- **Risks/study notes:** Many async operations require callback object lifetime management; comments explicitly warn about crashes if callback handlers are destroyed without canceling queries.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamnetworking.h`
- **Purpose:** Legacy Steam networking: sessionless P2P packet API and older socket-style API.
- **Important symbols/config:** `STEAMNETWORKING_INTERFACE_VERSION "SteamNetworking005"`, `EP2PSend`, `EP2PSessionError`, `P2PSessionState_t`, socket handles/types and callback structs.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Multiplayer transport path with Steam relay/NAT traversal fallback and connection status callbacks.
- **Risks/study notes:** Packet size constraints (typical 1200-byte guidance), channel/session acceptance semantics, and explicit note that listen/connect socket model is older and less preferred.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamps3overlayrenderer.h`
- **Purpose:** PS3-only overlay rendering/input contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, `EOverlayGradientDirection`, ARGB component macros.
- **Dependencies:** Includes `cell/pad.h` and PS3-specific types (`CellPadData`).
- **Integration role:** Game must provide texture upload/draw primitives; Steam calls into host to render overlay each frame.
- **Risks/study notes:** Platform-specific and obsolete in modern PC contexts; host must keep Steam-managed texture IDs coherent (no silent eviction).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs plus Workshop/UGC publish/subscribe/query interfaces.
- **Important symbols/config:** `STEAMREMOTESTORAGE_INTERFACE_VERSION009`, cloud file limit `k_unMaxCloudFileSize` (100MB), many UGC/published file handle types and callback payloads.
- **Dependencies:** Includes `isteamclient.h`; uses shared types (`CSteamID`, `SteamAPICall_t`, `EResult`).
- **Integration role:** Persistent cross-device save sync and broad UGC workflow (share, publish, subscribe, vote, enumerate).
- **Risks/study notes:** API surface mixes local-cache ops and network ops; caller must separate sync-sensitive paths. Filename normalization to lowercase can surprise case-sensitive logic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamscreenshots.h`
- **Purpose:** Screenshot capture/library tagging interface.
- **Important symbols/config:** `STEAMSCREENSHOTS_INTERFACE_VERSION001`, `ScreenshotHandle`, limits (`k_nScreenshotMaxTaggedUsers`, thumbnail width `k_ScreenshotThumbWidth`), callbacks `ScreenshotReady_t`, `ScreenshotRequested_t`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Lets games either trigger Steam capture or hook capture and submit custom image data/files with metadata/tags.
- **Risks/study notes:** Hook mode requires app-side callback handling; metadata/tagging valid only after screenshot creation succeeds.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamuser.h`
- **Purpose:** Per-user identity/session/auth/voice/ticket APIs and related client connection callbacks.
- **Important symbols/config:** `STEAMUSER_INTERFACE_VERSION "SteamUser016"`, auth methods (`GetAuthSessionTicket`, `BeginAuthSession`), voice pipeline (`StartVoiceRecording`, `GetVoice`, `DecompressVoice`), encrypted app ticket APIs.
- **Dependencies:** Includes `isteamclient.h`; depends on many auth/voice/result enums from shared headers.
- **Integration role:** Central user endpoint used by gameplay auth, voice comms, account identity, and Steam backend connectivity state.
- **Risks/study notes:** Multiple auth pathways (legacy + newer ticket APIs) and explicit sequencing requirements; misuse can cause failed validation or stale sessions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamuserstats.h`
- **Purpose:** Client stats/achievements/leaderboards/global stats interface.
- **Important symbols/config:** `STEAMUSERSTATS_INTERFACE_VERSION011`, limits (`k_cchStatNameMax`, leaderboard detail cap), leaderboard handles/entry structs, rich callback set for async results.
- **Dependencies:** Includes `isteamclient.h`, `isteamremotestorage.h` (for `UGCHandle_t` in leaderboard attachments).
- **Integration role:** Progression and ranking subsystem; couples gameplay stats with Steam backend and social presentation.
- **Risks/study notes:** Async-heavy; requires `RequestCurrentStats()` before most accessors. Notable callback ID overlap in this header: both `PS3TrophiesInstalled_t` and `GlobalStatsReceived_t` use `k_iSteamUserStatsCallbacks + 12`, which can complicate strict dispatch assumptions.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/isteamutils.h`
- **Purpose:** Utility APIs for environment/time/country/images/overlay/callback polling and API call result handling.
- **Important symbols/config:** `STEAMUTILS_INTERFACE_VERSION "SteamUtils005"`, `ESteamAPICallFailure`, Big Picture text-input enums, callbacks (`SteamAPICallCompleted_t`, `SteamShutdown_t`, etc.).
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Cross-cutting support layer used by many other interfaces for callback pumping, image handles, and runtime telemetry.
- **Risks/study notes:** `RunFrame`/callback polling responsibilities can be duplicated if not centralized. Overlay-present helper (`BOverlayNeedsPresent`) matters for event-driven render loops.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/matchmakingtypes.h`
- **Purpose:** Shared data types/constants for server browser and matchmaking filter representation.
- **Important symbols/config:** Field size constants (`k_cbMaxGameServer*`), `MatchMakingKeyValuePair_t`, `servernetadr_t`, `gameserveritem_t`, `EMatchMakingServerResponse`.
- **Dependencies:** Standard C headers (`stdio.h`, `string.h`), optional `NETADR_H`.
- **Integration role:** Used by `ISteamMatchmakingServers` and related query callbacks to represent server metadata and filter grammar.
- **Risks/study notes:** Uses static rotating buffers in `servernetadr_t::ToString` (not thread-safe); fixed-size char arrays imply truncation risk if caller assumes longer strings.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/steam_api.h`
- **Purpose:** Public client-side Steam API entrypoint: init/shutdown, interface getters, callback registration framework, call-result helpers.
- **Important symbols/config:** `SteamAPI_Init`, `SteamAPI_RunCallbacks`, global getters (`SteamUser()`, `SteamFriends()`, etc.), template helpers `CCallback`/`CCallResult`, optional `VERSION_SAFE_STEAM_API_INTERFACES` context.
- **Dependencies:** Includes most major interface headers; platform export macro logic (`S_API`) and optional PS3 params.
- **Integration role:** Primary integration layer used by games to bootstrap and consume all Steam client interfaces.
- **Risks/study notes:** Binary/version compatibility depends on interface version strings and compile-time macros; callback registration lifetime must be managed carefully to avoid dangling handlers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_121x/steam_gameserver.h`
- **Purpose:** Public game-server bootstrap wrapper around `ISteamGameServer` and related server interfaces.
- **Important symbols/config:** `SteamGameServer_Init`, `SteamGameServer_RunCallbacks`, `EServerMode`, helper getters (`SteamGameServer()`, `SteamGameServerStats()`, etc.), optional version-safe `CSteamGameServerAPIContext`.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`.
- **Integration role:** Server-side counterpart to `steam_api.h`, packaging startup and access for dedicated/listed server processes.
- **Risks/study notes:** Requires correct port/mode initialization before logon. In version-safe context init, HTTP assignment check appears inconsistent (`if ( !m_pSteamGameServerStats )` after setting `m_pSteamHTTP`), worth auditing in implementation/bindings.

