# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamgameserverstats.h

Source group: `group-018146-e5bfe2608fb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamapplist.h`
- **Purpose**: Restricted app-discovery interface for enumerating locally installed Steam apps, their names, install dirs, and build IDs.
- **Key symbols/config**: `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` / `SteamAppUninstalled_t`, callback packing via `VALVE_CALLBACK_PACK_*`.
- **Dependencies**: `steam_api_common.h` for `AppId_t`, callback macros, interface accessor macros.
- **Integration role**: Optional tooling/debug surface (not general game runtime API); typically obtained through `ISteamClient::GetISteamAppList`.
- **Risks/notes**: Explicitly access-restricted by Valve; callback struct packing must match SDK compile settings; methods returning `-1` require defensive handling.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamapps.h`
- **Purpose**: App ownership, DLC, install state, launch params, timed trial, and proof-of-purchase APIs for the running app context.
- **Key symbols/config**: `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, call-result pattern (`GetFileDetails`), callbacks (`DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `TimedTrialStatus_t`, etc.).
- **Dependencies**: `steam_api_common.h` for `AppId_t`, `DepotId_t`, `CSteamID`, `SteamAPICall_t`, `EResult`, callback ID constants.
- **Integration role**: Central license/content gate for game startup and DLC UX; also used for secure launch parameter ingestion.
- **Risks/notes**: Many APIs are async/callback-driven; license/install state can change dynamically; comments indicate reserved URL param namespaces (`@`, `_`); build ID is backend-controlled and unstable.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamappticket.h`
- **Purpose**: Minimal/private interface to extract structured offsets from app ownership ticket blobs.
- **Key symbols/config**: `ISteamAppTicket::GetAppOwnershipTicketData`, `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies**: `steamtypes.h` for fixed-width integer types.
- **Integration role**: Likely used by DRM/ownership validation wrappers needing signed ticket payload + index metadata.
- **Risks/notes**: Low-level buffer API (size/offset correctness critical); interface comments imply versioned binary format assumptions (appid `uint32`, steamid `uint64`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamclient.h`
- **Purpose**: Root low-level factory/router for creating Steam pipes/users and fetching all major Steam interfaces.
- **Key symbols/config**: `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient020"`, global accessor macros, many `GetISteam*` methods, private/deprecated hooks.
- **Dependencies**: `steam_api_common.h` and all downstream interface version strings/types.
- **Integration role**: Core entry point beneath `SteamAPI_Init`; required for advanced multiplexing/server scenarios and manual interface version control.
- **Risks/notes**: Multiple methods marked **NOT THREADSAFE**; heavy reliance on exact interface version strings; contains deprecated/private methods that should not be depended on for forward compatibility; file begins with UTF-8 BOM (can matter for strict tooling).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamcontroller.h`
- **Purpose**: Legacy Steam Controller API retained for compatibility; superseded by `ISteamInput`.
- **Key symbols/config**: `ISteamController`, `STEAMCONTROLLER_INTERFACE_VERSION "SteamController008"`, large `EControllerActionOrigin` enum, max constants (`STEAM_CONTROLLER_MAX_*`), optional type aliasing to `isteaminput.h` structs.
- **Dependencies**: `steam_api_common.h`, `isteaminput.h` (conditional bridging behavior if included).
- **Integration role**: Back-compat layer for older integrations while sharing conceptual model (action sets/actions/origins) with Steam Input.
- **Risks/notes**: Enum growth across SDK versions can break fixed lookup tables; deprecation means migration pressure; mixed compile path (`#ifndef ISTEAMINPUT_H`) can subtly change type definitions.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamfriends.h`
- **Purpose**: Social graph/persona/overlay/rich-presence/chat/clan APIs plus extensive related callbacks.
- **Key symbols/config**: `ISteamFriends`, `STEAMFRIENDS_INTERFACE_VERSION "SteamFriends017"`, enums (`EFriendRelationship`, `EPersonaState`, flags), rich-presence limits (`k_cchMaxRichPresence*`), overlay modes.
- **Dependencies**: `steam_api_common.h` for `CSteamID`, `SteamAPICall_t`, chat/result enums, callback IDs.
- **Integration role**: Drives social UX, invites, overlay navigation, and presence-driven join flows.
- **Risks/notes**: Many functions depend on cached/async persona data availability; pointer-returned strings are non-owning and transient; callback volume is high and requires robust event handling.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamgamecoordinator.h`
- **Purpose**: Message queue API for app-specific Game Coordinator communication.
- **Key symbols/config**: `ISteamGameCoordinator`, `EGCResults`, `STEAMGAMECOORDINATOR_INTERFACE_VERSION "SteamGameCoordinator001"`, callbacks `GCMessageAvailable_t` / `GCMessageFailed_t`.
- **Dependencies**: `steam_api_common.h` for callback infrastructure/constants.
- **Integration role**: Thin transport abstraction for custom GC protocol used by specific games/services.
- **Risks/notes**: Caller must manage message framing/types and buffer sizing; `RetrieveMessage` leaves message queued on buffer-too-small; file has encoding artifact in copyright line.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamgameserver.h`
- **Purpose**: Full game-server side Steam integration: login, server metadata, auth sessions, browser query packets, clan compatibility, reputation.
- **Key symbols/config**: `ISteamGameServer`, `STEAMGAMESERVER_INTERFACE_VERSION "SteamGameServer014"`, auth APIs (`BeginAuthSession`, ticket ops), server-advertisement APIs, many GS callbacks (`GSClientApprove_t`, `GSReputation_t`, etc.).
- **Dependencies**: `steam_api_common.h`; extensive shared enums/types (`EDenyReason`, `EResult`, `SteamIPAddress_t`, `HAuthTicket`, etc.).
- **Integration role**: Primary dedicated-server control plane and trust boundary between clients and backend.
- **Risks/notes**: Strict call ordering before/after `LogOn`; deprecated methods still present (migration needed); security-sensitive auth flow requires correct session lifecycle and callback processing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamgameserverstats.h`
- **Purpose**: Server-authoritative access to user stats/achievements for connected players.
- **Key symbols/config**: `ISteamGameServerStats`, `STEAMGAMESERVERSTATS_INTERFACE_VERSION "SteamGameServerStats001"`, overloads via `STEAM_FLAT_NAME`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies**: `steam_api_common.h` for call-result macros/types.
- **Integration role**: Complements `ISteamGameServer` by enabling server-side stat mutation/storage.
- **Risks/notes**: Writes are restricted to approved/stat-authorized servers; async result handling required; encoding artifact in header comment.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamhtmlsurface.h`
- **Purpose**: Embedded HTML renderer API (texture-backed browser) with input injection and navigation/security mediation.
- **Key symbols/config**: `ISteamHTMLSurface`, `HHTMLBrowser`, `STEAMHTMLSURFACE_INTERFACE_VERSION_005`, mandatory callbacks workflow (`HTML_StartRequest_t` -> `AllowStartRequest`, JS/file dialog responses), large callback set for paint/navigation/UI events.
- **Dependencies**: `steam_api_common.h` callback macros/types.
- **Integration role**: In-game web UI/overlay-adjacent browser embedding with app-managed render/input loop.
- **Risks/notes**: Mandatory callback responses are required to avoid hangs; raw pixel pointer in `HTML_NeedsPaint_t` is frame-lifetime sensitive; navigation control is security-critical.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteamhttp.h`
- **Purpose**: Async HTTP client with request handles, streaming, cookies, timeout controls, and callbacks.
- **Key symbols/config**: `ISteamHTTP`, `STEAMHTTP_INTERFACE_VERSION003`, `HTTPRequestHandle`, `HTTPCookieContainerHandle`, callbacks (`HTTPRequestCompleted_t`, headers/data received).
- **Dependencies**: `steam_api_common.h`, `steamhttpenums.h`.
- **Integration role**: Network utility layer for client/server Steam contexts (`SteamHTTP` and `SteamGameServerHTTP` accessors).
- **Risks/notes**: Manual handle lifecycle (`ReleaseHTTPRequest`) required; offline mode changes behavior (`only-if-cached`); certificate verification can be disabled (security risk if misused).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteaminput.h`
- **Purpose**: Current Steam Input API for cross-device action-based input, haptics, glyphs, callbacks, and device/session metadata.
- **Key symbols/config**: `ISteamInput`, `STEAMINPUT_INTERFACE_VERSION "SteamInput006"`, extensive enums (`EInputActionOrigin`, `ESteamInputType`, glyph flags/styles), action event callback (`SteamInputActionEvent_t`).
- **Dependencies**: `steam_api_common.h`; callback packing conventions.
- **Integration role**: Preferred modern controller abstraction; maps game actions to dynamic device origins/configs.
- **Risks/notes**: Requires manifest path + initialization strategy choices (`RunFrame` explicit vs callback-driven); large evolving origin enum demands bounds-safe handling; callback IDs still under `k_iSteamControllerCallbacks` namespace.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_153a/isteaminventory.h`
- **Purpose**: Steam Inventory service API for querying items, secure serialization, grants/consumption/exchange, definitions, promo eligibility, prices, and property updates.
- **Key symbols/config**: `ISteamInventory`, `STEAMINVENTORY_INTERFACE_V003`, item/result/update handle types, result callbacks (`SteamInventoryResultReady_t`, definition/pricing/purchase callbacks), flags (`ESteamItemFlags`).
- **Dependencies**: `steam_api_common.h`; heavy use of `EResult`, `CSteamID`, call-result macros.
- **Integration role**: Economy backbone for entitlement-backed items and transaction-like item operations.
- **Risks/notes**: Asynchronous handle/result management is complex; many operations are rate-limited or privilege-restricted; serialized results can expire (`k_EResultExpired`) and must be validated; trailing include guard comment appears mismatched (`ISTEAMCONTROLLER_H` typo), worth flagging for hygiene.

