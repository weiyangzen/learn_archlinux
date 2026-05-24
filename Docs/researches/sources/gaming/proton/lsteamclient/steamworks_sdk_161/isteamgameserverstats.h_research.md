# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamgameserverstats.h

Source group: `group-018179-d009eb135e56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamapps.h`

- **Purpose:** App-level Steam client interface for ownership/subscription, DLC lifecycle, install/build metadata, launch params, and beta branch selection.
- **Important symbols/configuration:** `ISteamApps`; `STEAMAPPS_INTERFACE_VERSION`=`...008`; key limits like `k_cubAppProofOfPurchaseKeyMax`; callbacks/results: `DlcInstalled_t`, `NewUrlLaunchParameters_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`, `TimedTrialStatus_t`.
- **Dependencies:** `steam_api_common.h` for core types/macros (`AppId_t`, `SteamAPICall_t`, callback packing, accessor macros).
- **Integration role:** Queried by game runtime to gate DLC/features, react to URL relaunches, check family sharing/timed trial state, and map build/depot/install details.
- **Risks:** Heavy async/callback usage; buffer-size contracts on string output; backend-dependent values (build ID/betas) can change at runtime; several policy-sensitive flows (free weekend, proof-of-purchase keys).
- **Study notes:** Track lifecycle around `Request*` methods + completion callbacks; verify branch-related methods (`GetNumBetas`, `GetBetaInfo`, `SetActiveBeta`) for tooling compatibility.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamappticket.h`

- **Purpose:** Minimal, versioned API to extract ownership ticket data from Steam app tickets.
- **Important symbols/configuration:** `ISteamAppTicket::GetAppOwnershipTicketData(...)`; `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h` for fixed-width types.
- **Integration role:** Used by DRM/ownership validation paths needing signed ticket blob plus offsets for appid/steamid/signature.
- **Risks:** Caller-managed buffers/offset math; format assumptions are version-coupled (“future proof” but still interface-version specific).
- **Study notes:** Confirm how returned indices are consumed downstream and whether signature verification is local or external.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamclient.h`

- **Purpose:** Root low-level factory/router for obtaining all other Steam interfaces from user/pipe handles.
- **Important symbols/configuration:** `ISteamClient`; pipe/user lifecycle (`CreateSteamPipe`, `ConnectToGlobalUser`, `CreateLocalUser`, `ReleaseUser`); interface getters; `STEAMCLIENT_INTERFACE_VERSION`=`SteamClient021`.
- **Dependencies:** `steam_api_common.h`; all interface forward declarations/types resolved through shared Steam headers.
- **Integration role:** Central bootstrap for advanced embedding scenarios (custom versioning, multiplexed game server contexts), beyond simple `SteamAPI_Init`.
- **Risks:** Multiple methods explicitly **not thread-safe**; handle misuse can leak/invalid state; version string mismatches can break interface acquisition.
- **Study notes:** Map user/pipe ownership rules first; document which getters are user-bound vs pipe-only to avoid invalid handle combinations.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamcontroller.h`

- **Purpose:** Deprecated Steam Controller-era input API (superseded by `ISteamInput`) kept for compatibility.
- **Important symbols/configuration:** `ISteamController`; `STEAMCONTROLLER_INTERFACE_VERSION`=`SteamController008`; extensive `EControllerActionOrigin`; max constants (`STEAM_CONTROLLER_MAX_*`); legacy action data structs.
- **Dependencies:** `steam_api_common.h`; includes `isteaminput.h` and conditionally aliases data types if present.
- **Integration role:** Legacy title compatibility path for action sets, action origins, glyphs, motion, haptics, and device-type translation.
- **Risks:** API deprecation/removal risk in future SDKs; very large origin enums must be bounds-checked; overlap/interop with `ISteamInput` can cause migration complexity.
- **Study notes:** Prefer mapping to `ISteamInput` equivalents when modernizing; keep origin-to-glyph logic resilient to enum expansion.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamdualsense.h`

- **Purpose:** Defines DualSense adaptive trigger effect parameter structures/modes (Sony format) used by Steam Input integration.
- **Important symbols/configuration:** `ScePadTriggerEffectParam` (size asserted `120`), trigger masks (`L2/R2`), modes (`OFF`, `FEEDBACK`, `WEAPON`, etc.), per-mode param structs/unions.
- **Dependencies:** Standard fixed-width integer types; consumed via forward-declared use in `ISteamInput::SetDualSenseTriggerEffect`.
- **Integration role:** Data contract for advanced trigger feedback on supported controllers through Steam Input.
- **Risks:** Strict field ranges in comments; binary layout sensitive (padding + `static_assert`); incorrect packing/initialization can produce undefined effect behavior.
- **Study notes:** Treat as wire-format-like struct; zero-init and set only mode-relevant fields; respect per-mode valid ranges.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamfriends.h`

- **Purpose:** Social graph + persona + overlay + rich presence + clan chat/profile-item API.
- **Important symbols/configuration:** `ISteamFriends`; `STEAMFRIENDS_INTERFACE_VERSION`=`SteamFriends017`; enums (`EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `EPersonaChange`, profile item enums); many callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, etc.).
- **Dependencies:** `steam_api_common.h`; callback packing macros/types (`CSteamID`, `AppId_t`, `EChatEntryType`, `EResult`).
- **Integration role:** Core for in-game social UX: friend queries, invites/joins, overlay routing, rich presence synchronization, chat interception.
- **Risks:** Large async/event surface; privacy/visibility constraints affect data availability; pointer-returned strings are transient; many APIs depend on membership/source context.
- **Study notes:** Separate “cached sync reads” from “async fetch/update” paths; verify rich presence limits and special keys handling.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamgamecoordinator.h`

- **Purpose:** Thin message-queue interface between game client and per-app Game Coordinator service.
- **Important symbols/configuration:** `ISteamGameCoordinator`; result enum `EGCResults`; interface version `SteamGameCoordinator001`; callbacks `GCMessageAvailable_t`, `GCMessageFailed_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** App-specific protocol transport for GC messages (send/poll/retrieve).
- **Risks:** Manual buffer sizing for `RetrieveMessage`; no schema in header (message IDs/payload contracts external); queue head blocking on too-small destination buffer.
- **Study notes:** Implement robust framing/retry/backpressure and centralize message type registry outside this header.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamgameserver.h`

- **Purpose:** Dedicated game-server Steam interface: login/advertisement/auth/session/player tracking/server reputation and server browser integration.
- **Important symbols/configuration:** `ISteamGameServer`; `STEAMGAMESERVER_INTERFACE_VERSION`=`SteamGameServer015`; auth/session APIs (`GetAuthSessionTicket`, `BeginAuthSession`...), advertise/state setters, query packet APIs (`HandleIncomingPacket`, `GetNextOutgoingPacket`); many callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSReputation_t`, etc.).
- **Dependencies:** `steam_api_common.h` and shared Steam types/enums.
- **Integration role:** Backbone for authenticated multiplayer server presence and anti-abuse policy integration (VAC/security, ownership checks, master listing).
- **Risks:** Ordering constraints (many fields must be set before `LogOn`); deprecated auth methods still present; network/NAT/shared-query-port complexity; async callbacks required for authoritative auth outcomes.
- **Study notes:** Prioritize modern auth flow (`BeginAuthSession` family) and explicitly track deprecations flagged in comments.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamgameserverstats.h`

- **Purpose:** Server-authoritative read/write of player stats/achievements via Steam.
- **Important symbols/configuration:** `ISteamGameServerStats`; version `SteamGameServerStats001`; calls `RequestUserStats`, `GetUserStat`, `SetUserStat`, `StoreUserStats`; callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Enables official servers to update validated progression/achievement state.
- **Risks:** Permission constraints (only approved official servers/stat definitions); async staleness and invalid-param reconciliation on store.
- **Study notes:** Handle `k_EResultInvalidParam` by re-reading authoritative stats before retrying writes.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamhtmlsurface.h`

- **Purpose:** Embedded HTML browser surface API for rendering and interaction in-game.
- **Important symbols/configuration:** `ISteamHTMLSurface`; browser handle type `HHTMLBrowser`; interface version `_005`; mandatory response APIs (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`); large callback set (`HTML_NeedsPaint_t`, `HTML_StartRequest_t`, etc.).
- **Dependencies:** `steam_api_common.h` callback macros/packing and Steam call-result macros.
- **Integration role:** Powers custom overlay/web UI with texture updates, input injection, navigation control, JS execution.
- **Risks:** Explicitly documented required callbacks; missing handlers can hang navigation/dialog flows; high event volume (`NeedsPaint`) needs careful threading/perf handling.
- **Study notes:** Treat as event-driven browser runtime; build strict allowlist/navigation policy around `HTML_StartRequest_t`.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteamhttp.h`

- **Purpose:** Asynchronous HTTP client abstraction (request creation, headers/body, streaming, cookies, TLS controls).
- **Important symbols/configuration:** `ISteamHTTP`; handle types `HTTPRequestHandle`, `HTTPCookieContainerHandle`; interface version `STEAMHTTP_INTERFACE_VERSION003`; callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role:** Generic network I/O path for game/client features that need HTTP without external HTTP stack coupling.
- **Risks:** Manual lifecycle (`ReleaseHTTPRequest`, cookie container release); streaming vs non-streaming APIs are distinct; cert-verification override can weaken security.
- **Study notes:** Standardize wrapper utilities for timeout/callback/error handling and enforce verified certificates by default.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteaminput.h`

- **Purpose:** Current Steam Input API for action-based multi-device controller support, callbacks, glyphs, motion, haptics, DualSense triggers.
- **Important symbols/configuration:** `ISteamInput`; `STEAMINPUT_INTERFACE_VERSION`=`SteamInput006`; key enums (`EInputActionOrigin`, `ESteamInputType`, glyph size/style, config enable types), action/motion structs, callback structs (`SteamInputDeviceConnected_t`, etc.), `SetDualSenseTriggerEffect`.
- **Dependencies:** `steam_api_common.h`; forward declaration of `ScePadTriggerEffectParam` (actual layout in `isteamdualsense.h`).
- **Integration role:** Modern input abstraction for cross-controller bindings and user-remappable action sets with overlay tooling.
- **Risks:** Very large extensible origin enum requires bounds-safe lookup; callback timing depends on `RunFrame`/`SteamAPI_RunCallbacks`; manifest path/config setup errors can silently degrade mappings.
- **Study notes:** Cache action handles at init; keep glyph/origin conversion tables future-proof; validate manifest loading early.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_161/isteaminventory.h`

- **Purpose:** Steam Inventory query, mutation, serialization, item definitions/pricing, and purchase flow APIs.
- **Important symbols/configuration:** `ISteamInventory`; version `STEAMINVENTORY_INTERFACE_V003`; core types (`SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`); result lifecycle (`GetResultStatus`, `DestroyResult`); serialization (`SerializeResult`/`DeserializeResult`); callbacks (`SteamInventoryResultReady_t`, definition/price/purchase results).
- **Dependencies:** `steam_api_common.h`.
- **Integration role:** Enables secure ownership/state exchange, promo grants, crafting/consumption workflows, and store-linked item purchase data.
- **Risks:** Handle lifecycle leaks if `DestroyResult` omitted; rate limits/caching semantics on queries; mutable operations are high-impact (consume/exchange); deserialize can return `k_EResultExpired` (not hard fail).
- **Study notes:** Build strict result-handle management and status-check gates; distinguish prototype-only APIs (`GenerateItems`) from production-safe flows.

