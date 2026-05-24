# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamgamecoordinator.h

Source group: `group-018142-88f1a84f7d24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamapplist.h`
- **Purpose:** Restricted API to enumerate locally installed Steam apps and basic metadata (name, install dir, build ID).
- **Key symbols/config:** `ISteamAppList`; `GetNumInstalledApps`, `GetInstalledApps`, `GetAppName`, `GetAppInstallDir`, `GetAppBuildId`; `STEAMAPPLIST_INTERFACE_VERSION001`; callbacks `SteamAppInstalled_t`, `SteamAppUninstalled_t`.
- **Dependencies:** `steam_api_common.h` for `AppId_t`, callback macros, packing macros.
- **Integration role:** Accessed via `SteamAppList()` / `ISteamClient::GetISteamAppList`; useful for tooling/debug UX around installed titles.
- **Risks:** Access is allowlisted; string-buffer sizing is caller-managed; `GetAppName`/`GetAppInstallDir` return `-1` on miss; build IDs are mutable.
- **Study notes:** Compare with `ISteamApps::BIsAppInstalled` and `GetInstalledDepots` for ownership/install-state differences.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamapps.h`
- **Purpose:** App entitlement/runtime metadata API (subscription, DLC, install state, launch params, ownership, trial/family-sharing state).
- **Key symbols/config:** `ISteamApps`; interface version `STEAMAPPS_INTERFACE_VERSION008`; callbacks/results including `DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h` types (`AppId_t`, `CSteamID`, `EResult`, `SteamAPICall_t`).
- **Integration role:** Primary app-level Steam state surface for game client logic and entitlement gating.
- **Risks:** Mix of sync and async semantics; launch query keys with `@`/`_` are reserved; proof-of-purchase/key flows are legacy-sensitive; build ID may change without app update.
- **Study notes:** Separate methods into entitlement, DLC lifecycle, launch-parameter ingestion, and integrity/install diagnostics.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamappticket.h`
- **Purpose:** Private/versioned access to app ownership ticket internals for stronger ownership checks.
- **Key symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for base types.
- **Integration role:** Low-level ticket extraction likely consumed by DRM/ownership verification layers.
- **Risks:** Caller must manage raw buffer sizing and parse returned offsets correctly; field-size assumptions are interface-version dependent.
- **Study notes:** Treat returned indices/signature span as untrusted offsets; validate bounds before parsing.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamclient.h`
- **Purpose:** Root low-level factory/lifecycle interface for Steam pipes, users, and all other interfaces.
- **Key symbols/config:** `ISteamClient`; `CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, many `GetISteam*` accessors; `STEAMCLIENT_INTERFACE_VERSION "SteamClient020"`.
- **Dependencies:** `steam_api_common.h`; all interface version strings supplied by caller.
- **Integration role:** Core integration point for advanced/multiplexed setups beyond `SteamAPI_Init()`.
- **Risks:** Multiple lifecycle methods explicitly **not thread-safe**; wrong `pchVersion` strings cause interface mismatch; deprecated private APIs still present.
- **Study notes:** Model flow as `pipe -> user -> interface retrieval`; track which methods are client-only vs gameserver-capable.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamcontroller.h`
- **Purpose:** Legacy Steam Controller API (deprecated in favor of `ISteamInput`) kept for compatibility.
- **Key symbols/config:** `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION "SteamController008"`; large `EControllerActionOrigin`; legacy handles/data structs and haptics/output methods.
- **Dependencies:** `steam_api_common.h`; optionally aliases to `isteaminput.h` types if included.
- **Integration role:** Backward-compat input layer for older integrations and prompts/glyph translation.
- **Risks:** Enum can expand in newer Steam clients; requires `RunFrame()` before reliable device enumeration; deprecated surface may be removed from future SDKs.
- **Study notes:** Build migration map from `ISteamController` calls to equivalent `ISteamInput` calls.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamfriends.h`
- **Purpose:** Social graph, persona state, overlay, clans, chat, invites, rich presence, and follower APIs.
- **Key symbols/config:** `ISteamFriends`; enums `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`; rich-presence limits/constants; interface `SteamFriends017`; large callback set (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `steam_api_common.h` and callback packing macros.
- **Integration role:** Main multiplayer/social UX integration surface (presence, invites, overlay navigation, chat interoperability).
- **Risks:** Returned `const char*` lifetimes are transient; many operations are async and cache-sensitive; strict size limits on rich-presence keys/values; user restrictions/privacy states affect behavior.
- **Study notes:** Group methods by domain: persona/friends, clans/chat, overlay/actions, rich presence, follower APIs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamgamecoordinator.h`
- **Purpose:** Thin message-queue API for app-specific Game Coordinator communication.
- **Key symbols/config:** `ISteamGameCoordinator`; `SendMessage`, `IsMessageAvailable`, `RetrieveMessage`; `EGCResults`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`; version `SteamGameCoordinator001`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Transport bridge for custom backend protocols (GC message type + payload).
- **Risks:** Buffer-too-small leaves message queued at head; polling/callback coordination required; no schema enforcement at interface level.
- **Study notes:** Treat `unMsgType` and payload encoding as external protocol contract.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamgameserver.h`
- **Purpose:** Steam server identity, login, browser advertisement, player auth, and server reputation/group features.
- **Key symbols/config:** `ISteamGameServer`; `LogOn`/`LogOnAnonymous`, `BeginAuthSession`, ticket APIs, server metadata setters, query packet multiplexing methods; interface `SteamGameServer014`; callbacks `GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.
- **Dependencies:** `steam_api_common.h` and many Steam auth/result enums/types.
- **Integration role:** Authoritative server-side Steam integration for dedicated/hosted servers.
- **Risks:** Some metadata must be set before login; heavy async callback dependence for auth decisions; deprecated auth/connect methods still exposed; master-server bans can be IP-level and non-obvious.
- **Study notes:** Split study into bootstrap/login, runtime metadata updates, auth lifecycle, and shared-socket query handling.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamgameserverstats.h`
- **Purpose:** Server-managed per-user stats/achievements reads and writes.
- **Key symbols/config:** `ISteamGameServerStats`; `RequestUserStats`, `GetUserStat` overloads, `SetUserStat` overloads, `StoreUserStats`; interface `SteamGameServerStats001`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Companion to game-server auth/session flow for authoritative stat updates.
- **Risks:** Only permitted stats can be mutated; `StoreUserStats` may reject invalid/out-of-date data requiring re-sync; unloaded callback invalidates local cached assumptions.
- **Study notes:** Build retry/reload path around `k_EResultInvalidParam` and unload events.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamhtmlsurface.h`
- **Purpose:** Offscreen HTML rendering and input plumbing for in-game browser surfaces.
- **Key symbols/config:** `ISteamHTMLSurface`; browser handle `HHTMLBrowser`; `CreateBrowser`, `LoadURL`, input APIs, scroll/zoom/DPI/background mode; mandatory response callbacks (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); interface `_005`.
- **Dependencies:** `steam_api_common.h` callback macro system.
- **Integration role:** Enables embedded web UI rendered to texture with event-driven updates.
- **Risks:** Missing required callback responses can stall navigation/dialog flows; paint buffer pointer lifetime is short (until next callback pump); navigation/popup handling needs explicit policy for security/UX.
- **Study notes:** Follow lifecycle: init -> create -> ready -> navigate -> paint/input -> teardown; document mandatory callback obligations first.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteamhttp.h`
- **Purpose:** Async HTTP client (request construction, send/stream, response retrieval, cookies, timeout/cert controls).
- **Key symbols/config:** `ISteamHTTP`; handles `HTTPRequestHandle`, `HTTPCookieContainerHandle`; `SendHTTPRequest`/`SendHTTPRequestAndStreamResponse`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`; interface `...VERSION003`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Generic networking utility for client and gameserver contexts (`SteamHTTP` and `SteamGameServerHTTP` accessors).
- **Risks:** Must `ReleaseHTTPRequest`; streaming and non-streaming response APIs are distinct; offline mode can force cache-only behavior; disabling certificate verification is a major security downgrade.
- **Study notes:** Use context values for callback correlation and enforce two-step buffer-size queries for headers/body.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteaminput.h`
- **Purpose:** Modern Steam Input API for action sets, device-agnostic bindings, glyphs, motion, haptics, and callbacks.
- **Key symbols/config:** `ISteamInput`; interface `SteamInput005`; handles (`InputHandle_t`, action handles), enums (`EInputActionOrigin`, `ESteamInputType`, etc.), `SteamInputActionEvent_t` low-latency callback type.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Preferred replacement for `ISteamController`, integrating action manifests and per-device mapping.
- **Risks:** Requires correct init/runframe model; origin enums may outgrow SDK assumptions; single action-event callback pointer model can conflict with multi-subscriber designs.
- **Study notes:** Cache action handles at startup, prefer bounds-safe origin-to-glyph translation, and choose polling vs callback mode intentionally.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_152/isteaminventory.h`
- **Purpose:** Full Steam Inventory API: async queries, authenticated serialization, item mutation/exchange, promo eligibility, pricing, property updates.
- **Key symbols/config:** `ISteamInventory`; `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `SteamInventoryUpdateHandle_t`; result lifecycle (`GetResultStatus`, `DestroyResult`); interface `STEAMINVENTORY_INTERFACE_V003`; callbacks like `SteamInventoryResultReady_t`.
- **Dependencies:** `steam_api_common.h`; heavy callback/result-handle pattern.
- **Integration role:** Central economy/inventory state layer for both client and gameserver accessors.
- **Risks:** Result handles must be destroyed; `GetAllItems` is rate-limited/cached; serialized results can be `Expired` (usable but stale-risk); destructive ops (`ConsumeItem`, exchange) are irreversible at API level.
- **Study notes:** Treat this API as handle-driven state machine; always verify ownership with `CheckResultSteamID` when consuming deserialized remote proofs.

