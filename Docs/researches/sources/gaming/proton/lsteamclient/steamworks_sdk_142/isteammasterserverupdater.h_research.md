# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteammasterserverupdater.h

Source group: `group-018098-a1eeede0c016`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamapplist.h`
- **Purpose:** Restricted API to enumerate installed Steam apps, names, install dirs, and per-app build IDs on the local client.
- **Key symbols/config:** `ISteamAppList`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t` at `k_iSteamAppListCallbacks + {1,2}`.
- **Dependencies:** `isteamclient.h` (callback macros/base IDs), `steamtypes.h` (`AppId_t`).
- **Integration role:** Optional interface exposed through `ISteamClient::GetISteamAppList`; likely used by tooling/debug helpers rather than game runtime.
- **Risks:** Access is explicitly restricted; call sites must handle `-1` returns for missing name/dir; callback struct packing must match Valve macros.
- **Study notes:** Track where `GetISteamAppList` is requested and whether fallback behavior exists when unavailable.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamapps.h`
- **Purpose:** Client-side app/license/DLC metadata and app-state API for the running game.
- **Key symbols/config:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION008`; CD-key limit `k_cubAppProofOfPurchaseKeyMax`; async/callback types like `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`.
- **Dependencies:** Uses `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`, callback macros from shared Steam headers.
- **Integration role:** Central entitlement and install-state checks (`BIsSubscribed`, `BIsDlcInstalled`, depots/install dir, build ID), plus launch-query params and proof-of-purchase flow.
- **Risks:** Async flows require robust callback handling; key/branch/build data can change server-side; parameter naming rules for launch query are easy to violate.
- **Study notes:** Map call-result handlers in codebase (especially `GetFileDetails` and proof-of-purchase APIs) and confirm timeout/error handling.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamappticket.h`
- **Purpose:** Minimal/private interface to retrieve app ownership ticket payload and offsets.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width types.
- **Integration role:** Feeds DRM/ownership verification paths with signed ticket buffer and index offsets.
- **Risks:** Buffer sizing and offset interpretation are caller-sensitive; versioned implicit field sizes (`uint32 appid`, `uint64 steamid`) can break assumptions if mixed across SDK versions.
- **Study notes:** Verify callers validate returned length and never hardcode struct layouts beyond documented offsets.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamclient.h`
- **Purpose:** Root Steamworks client interface: creates pipes/users and vends all sub-interfaces.
- **Key symbols/config:** `ISteamClient`; `STEAMCLIENT_INTERFACE_VERSION "SteamClient017"`; callback base ID enums (`k_iSteam*Callbacks`); callback macro system (`DEFINE_CALLBACK`, `END_DEFINE_CALLBACK_n`); packing mode (`VALVE_CALLBACK_PACK_SMALL/LARGE`) and compile-time size sentinel checks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations for nearly all Steam interfaces.
- **Integration role:** ABI cornerstone for `SteamAPI_Init`-style flows and interface version negotiation (`GetISteam*` by version string).
- **Risks:** ABI/packing mismatch is high impact; many APIs marked not thread-safe; deprecated/private APIs gated by `STEAM_PRIVATE_API` macros; corrupted file BOM/encoding hints may affect tooling.
- **Study notes:** Treat this as authority for callback ID ranges and platform packing; audit all interface-version constants used by loaders.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller / Steam Input-style action-set API for controller enumeration, actions, haptics, glyphs, and motion.
- **Key symbols/config:** Limits (`STEAM_CONTROLLER_MAX_*`), handle typedefs, large enums (`EControllerActionOrigin`, `EControllerSourceMode`, `ESteamInputType`), `ISteamController`, interface version `SteamController006`.
- **Dependencies:** `isteamclient.h` for common types/macros.
- **Integration role:** Input abstraction layer mapping game actions to device-specific controls and on-screen prompts.
- **Risks:** Huge origin enum increases maintenance burden; per-frame `RunFrame` timing affects latency; origin/glyph handling must tolerate unknown/new device types.
- **Study notes:** Compare with newer Steam Input APIs in other SDK versions to assess compatibility/deprecation strategy.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamfriends.h`
- **Purpose:** Friends/social graph, persona, rich presence, clans/chat, overlay activation, and follower APIs.
- **Key symbols/config:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends015"`; enums for relationship/state/flags/restrictions; many callbacks (`PersonaStateChange_t`, overlay/lobby/chat/rich presence updates, follower results).
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; extensive use of `CSteamID`, `SteamAPICall_t`, `EChatEntryType`, `EResult`.
- **Integration role:** Primary social integration surface for game UI, invitations, and Steam overlay interoperability.
- **Risks:** Heavy async/event model; many methods return transient `const char*`; access scope depends on user context (friend/lobby/server); privacy/restriction flags must be honored.
- **Study notes:** Audit callback registration coverage and lifecycle of cached persona/avatar data.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamgamecoordinator.h`
- **Purpose:** Message queue API for game-specific coordinator backend communication.
- **Key symbols/config:** `ISteamGameCoordinator`; `EGCResults`; interface `SteamGameCoordinator001`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin transport to app-specific GC protocol layer (message type + payload).
- **Risks:** Caller must manage framing/buffer sizes; failure states are coarse; protocol correctness is entirely app-defined.
- **Study notes:** Find message type enums/protobuf definitions elsewhere to understand real contract.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamgameserver.h`
- **Purpose:** Dedicated/listen server identity, login, server browser metadata, auth, heartbeat, and reputation/clan compatibility APIs.
- **Key symbols/config:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer012"`; server flags `k_unServerFlag*`; many callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `isteamclient.h` and shared Steam types/callback IDs.
- **Integration role:** Core server-side Steam integration path, including legacy and newer auth session APIs plus master-server communication.
- **Risks:** Strict ordering before `LogOn` for identity fields; mixing old/new auth systems is explicitly disallowed; socket-share mode adds packet-forwarding complexity; async approval/deny requires robust session state machine.
- **Study notes:** Trace whether code uses `SendUserConnectAndAuthenticate` vs `BeginAuthSession` and ensure no hybrid misuse.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamgameserverstats.h`
- **Purpose:** Game server reads/writes player stats/achievements through Steam.
- **Key symbols/config:** `ISteamGameServerStats`; interface `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Server-authoritative stat update path for officially authorized server IP ranges.
- **Risks:** Async calls can return stale/invalid-param reconciliation requirements; permission limitations on editable stats; callback IDs span two callback groups (server stats and user stats).
- **Study notes:** Confirm code retries/re-syncs when store returns `k_EResultInvalidParam`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser surface rendered into game texture with full input plumbing.
- **Key symbols/config:** `ISteamHTMLSurface`; `HHTMLBrowser`; interface `STEAMHTMLSURFACE_INTERFACE_VERSION_004`; mandatory response APIs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); extensive callback set (`HTML_*`).
- **Dependencies:** `isteamclient.h`, callback macros and pack settings.
- **Integration role:** In-game web UI/overlay-like browser component with paint callbacks carrying BGRA buffers.
- **Risks:** Critical requirement to answer specific callbacks or browser can stall; high event volume and buffer lifetime constraints (`pBGRA` valid until next callbacks run); security around URL allow-listing and JS dialogs.
- **Study notes:** Verify caller thread/render synchronization and explicit navigation policy in `HTML_StartRequest_t` handler.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamhttp.h`
- **Purpose:** Async HTTP client API with request handles, streaming responses, cookie containers, and timeout/SSL controls.
- **Key symbols/config:** `ISteamHTTP`; handle types `HTTPRequestHandle`, `HTTPCookieContainerHandle`; interface `STEAMHTTP_INTERFACE_VERSION002`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Steam-mediated network requests for game/client services without external HTTP stack.
- **Risks:** Explicit resource lifecycle (`ReleaseHTTPRequest`, cookie container release); offline mode alters behavior (`only-if-cached`); split between full-body and streaming APIs can be misused.
- **Study notes:** Check that all request paths set timeouts and always release handles on success/failure.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteaminventory.h`
- **Purpose:** Full Steam Inventory query, serialization, mutation, item definition, promo, pricing, and property-update API.
- **Key symbols/config:** `ISteamInventory`; IDs/handles (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`); flags `ESteamItemFlags`; interface `STEAMINVENTORY_INTERFACE_V002`; callbacks/result structs `SteamInventoryResultReady_t`, `SteamInventoryDefinitionUpdate_t`, purchase/price results.
- **Dependencies:** `isteamclient.h`; shared `EResult`, `CSteamID`, `SteamAPICall_t`.
- **Integration role:** Economy backbone including secure ownership proof via `SerializeResult`/`DeserializeResult`.
- **Risks:** Result-handle lifecycle is manual (`DestroyResult` required); expired deserialized results are soft-fail and easy to mishandle; destructive operations (`ConsumeItem`, `ExchangeItems`) need strict UX/server validation; rate limits/caching behavior.
- **Study notes:** Audit code for consistent result-status checks before reading items/properties and for anti-fraud checks (`CheckResultSteamID`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed placeholder.
- **Key symbols/config:** Single preprocessor error: `#error "This file isn't used any more"`.
- **Dependencies:** None.
- **Integration role:** Compile-time guard preventing legacy include usage.
- **Risks:** Any residual include will hard-fail builds.
- **Study notes:** Grep for this header include in repository to ensure dead code was fully removed.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteammatchmaking.h`
- **Purpose:** Lobby/favorites matchmaking APIs plus server-browser query interfaces and callbacks.
- **Key symbols/config:** `ISteamMatchmaking` (`SteamMatchMaking009`), `ISteamMatchmakingServers` (`SteamMatchMakingServers002`), enums for lobby type/comparison/distance/chat member changes, callbacks (`Lobby*`, favorites updates), server query callback interfaces.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Client matchmaking hub for lobby creation/join/data/chat and server discovery/ping/player/rules queries.
- **Risks:** Complex async object-lifetime requirements for callback interfaces (must cancel queries before destructor); lobby metadata consistency is eventual; filter composition is error-prone.
- **Study notes:** Inspect whether implementation correctly pairs `Request*` with `ReleaseRequest/CancelQuery` and validates lobby-enter response codes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteammusic.h`
- **Purpose:** Control Steam client music playback state and volume.
- **Key symbols/config:** `ISteamMusic`; `AudioPlayback_Status`; interface `STEAMMUSIC_INTERFACE_VERSION001`; callbacks `PlaybackStatusHasChanged_t`, `VolumeHasChanged_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Optional media control integration for in-game/overlay-adjacent UX.
- **Risks:** Feature availability is runtime-dependent (`BIsEnabled`); minimal API surface may lead to polling-heavy patterns.
- **Study notes:** Verify callers gate UI actions on enabled/playing status and callback availability.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteammusicremote.h`
- **Purpose:** Lets an app register as a remote music provider/controller in Steam UI.
- **Key symbols/config:** `ISteamMusicRemote`; name/icon limits; interface `STEAMMUSICREMOTE_INTERFACE_VERSION001`; activation/control callbacks (`MusicPlayerWants*`, queue/playlist selects).
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Rich remote integration path exposing transport controls, metadata, queue/playlist state to Steam.
- **Risks:** Contract is stateful and order-sensitive (`WillChange`/`DidChange` flows); callback ID inconsistency appears in file (`MusicPlayerWantsVolume_t` and select callbacks use `k_iSteamMusicCallbacks` instead of remote base), potential bug/legacy quirk.
- **Study notes:** Confirm actual runtime callback routing in this SDK branch before relying on those IDs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P/session networking plus older socket/listen API.
- **Key symbols/config:** `ISteamNetworking`; send semantics `EP2PSend`; session errors `EP2PSessionError`; socket state enums; interface `SteamNetworking005`; callbacks `P2PSessionRequest_t`, `P2PSessionConnectFail_t`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback pack macros from `isteamclient.h`.
- **Integration role:** Transport layer for peer/client-server messaging, including NAT traversal and relay fallback.
- **Risks:** MTU and reliability semantics require careful packet design; API includes deprecated “listen/connect” model; explicit accept/close lifecycle needed to avoid leaks/dropped traffic.
- **Study notes:** Identify whether project still uses this interface or has migrated to newer SteamNetworkingSockets APIs in other modules.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamparentalsettings.h`
- **Purpose:** Query Steam Family View parental lock and per-feature/app block status.
- **Key symbols/config:** `ISteamParentalSettings`; `EParentalFeature`; interface `STEAMPARENTALSETTINGS_INTERFACE_VERSION001`; callback `SteamParentalSettingsChanged_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`.
- **Integration role:** Runtime gating for restricted UI/features/content.
- **Risks:** App-level and feature-level checks are separate and easy to conflate; must react to change callback to keep UI consistent.
- **Study notes:** Ensure any restricted actions check both lock state and relevant block-list APIs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_142/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering/input host contract between game and Steam overlay.
- **Key symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`; gradient/color helpers/macros; depends on `CellPadData`.
- **Dependencies:** `cell/pad.h` (PS3 SDK type), platform-specific rendering/input path.
- **Integration role:** Platform bridge for texture upload/draw and pad input interception when Steam overlay is active on PS3.
- **Risks:** Highly platform-legacy; requires strict ownership of overlay textures and input suppression when overlay consumes controls.
- **Study notes:** Likely inert on non-PS3 builds; useful mostly for historical completeness and ABI mapping.

