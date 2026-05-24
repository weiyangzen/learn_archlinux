# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteammasterserverupdater.h

Source group: `group-017986-700d4b9d2459`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamapps.h`
- **Purpose:** Minimal app-metadata interface (`ISteamApps`) for reading key/value app data.
- **Key symbols/config:** `ISteamApps::GetAppData`, `STEAMAPPS_INTERFACE_VERSION001`, callback `AppDataChanged_t` (`k_iSteamAppsCallbacks + 1`).
- **Dependencies:** Uses `AppId_t`, callback base IDs from `isteamclient.h`.
- **Integration role:** Lets game/client code query cached app properties and react asynchronously when Steam updates metadata.
- **Risks:** `GetAppData` may return 0 before cache is ready; callers must handle retry on `AppDataChanged_t`.
- **Study notes:** Treat it as eventually-consistent data, not immediate source of truth.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteambilling.h`
- **Purpose:** Billing/purchase interface for payment flows, receipts, licenses, addresses, and card data.
- **Key symbols/config:** `ISteamBilling`, interface version `SteamBilling002`, typedef enums (`EPaymentMethod`, `EPurchaseStatus`, `EPurchaseResultDetail`).
- **Dependencies:** Includes `isteamclient.h` for base Steam types.
- **Integration role:** Legacy commerce surface likely consumed through `ISteamClient::GetISteamBilling`.
- **Risks:** Contains sensitive PII/card APIs in plaintext C strings; no explicit buffer sizes in many getters; methods are declared `virtual` but not pure (`=0`) in this header, so ABI/implementation expectations are fragile.
- **Study notes:** High-security area; validate how shim/stub handles these methods before relying on them.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamclient.h`
- **Purpose:** Root factory/transport interface for Steam pipes/users and per-subsystem interface retrieval.
- **Key symbols/config:** `HSteamPipe`, `HSteamUser`, `ISteamClient`, `STEAMCLIENT_INTERFACE_VERSION "SteamClient006"`, callback base ranges (`k_iSteam*Callbacks`).
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; forward declarations of subsystem interfaces.
- **Integration role:** Central entry for obtaining subsystem pointers tied to a user/pipe and for frame/callback IPC accounting.
- **Risks:** Strict version-string ABI contract; wrong version returns null. Interface set appears older/incomplete vs other headers (notably missing typed `GetISteamUserStats`/`GetISteamNetworking` declarations used elsewhere).
- **Study notes:** This header defines the callback ID namespace layout used across the SDK.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamfriends.h`
- **Purpose:** Friend/social graph, persona presence, direct messaging, clans, and source-based member enumeration.
- **Key symbols/config:** `EFriendRelationship`, `EPersonaState`, `k_EFriendFlags`, `ISteamFriends`, callback structs (`PersonaStateChange_t`, `GameOverlayActivated_t`, `GameServerChangeRequested_t`).
- **Dependencies:** `isteamclient.h`; uses `CSteamID`, `EChatEntryType`.
- **Integration role:** Core social layer for UI and gameplay invites/lobby-adjacent user context.
- **Risks:** Many returned `const char*` pointers are transient; async population means name/state may be unavailable initially.
- **Study notes:** Callback flag enum `EPersonaChange` is essential for incremental UI updates.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamgameserver.h`
- **Purpose:** Server-side Steam auth/session/status interface.
- **Key symbols/config:** `ISteamGameServer`, `SteamGameServer003`, server flags (`k_unServerFlag*`), callbacks (`GSClientApprove_t`, `GSClientDeny_t`, `GSClientKick_t`, `GSClientAchievementStatus_t`, `GSPolicyResponse_t`).
- **Dependencies:** `isteamclient.h` and public enums like `EDenyReason`.
- **Integration role:** Bridges dedicated/listen server lifecycle to Steam backend auth + VAC/security signaling.
- **Risks:** Old Steam2-era method names and handshake calls; callback ID for `GSPolicyResponse_t` uses `k_iSteamUserCallbacks` base, easy to misroute if assumptions are “all game-server callbacks use game-server base”.
- **Study notes:** `GSSetServerType`/`GSUpdateStatus` are the key listing/metadata touchpoints.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteammasterserverupdater.h`
- **Purpose:** Server registration/heartbeat/query-response interface for master server browser visibility.
- **Key symbols/config:** `ISteamMasterServerUpdater`, `SteamMasterServerUpdater001`, `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lets servers publish metadata/rules and optionally multiplex updater traffic over game UDP socket.
- **Risks:** GameSocketShare mode requires strict packet routing (`0xFFFFFFFF` prefix handling); wrong host-order IP/port handling can break discovery.
- **Study notes:** `SetBasicServerData` + `SetKeyValue` define what clients see in server browsers.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteammatchmaking.h`
- **Purpose:** Favorites/history storage, lobby lifecycle/chat/metadata, and server-list query interfaces with async callbacks.
- **Key symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, response callback interfaces, `HServerQuery`, interface versions `SteamMatchMaking001` and `SteamMatchMakingServers001`, lobby callback structs.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Main multiplayer discovery/orchestration API between client UX and backend server/lobby systems.
- **Risks:** Heavy async model; docs repeatedly warn to cancel outstanding queries before destroying callback handlers or risk crashes.
- **Study notes:** Distinguish “regular Steam callback bus” (lobby events) from custom server-query callback interfaces.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamnetworking.h`
- **Purpose:** Legacy socket-like P2P/direct connection API with listen sockets and packetized send/receive.
- **Key symbols/config:** `SNetSocket_t`, `SNetListenSocket_t`, `ESNetSocketState`, `ISteamNetworking`, `SteamNetworking001`, `SocketStatusCallback_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Low-level transport used by games for Steam-mediated NAT traversal and direct UDP-like messaging.
- **Risks:** Message size guidance (8k max, ~1300 recommended UDP) and “reliable” mode caveat (stall risk); lifetime/ordering bugs around socket destruction are likely.
- **Study notes:** API is packet-based, not stream-based; design callers accordingly.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamuser.h`
- **Purpose:** Per-user identity/login state and game-server auth ticket handshake.
- **Key symbols/config:** `ISteamUser`, `HSteamCall`, `CallbackMsg_t`, `SteamUser008`, connection callbacks (`SteamServersConnected_t`, disconnect/failure structs, deny events).
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Authoritative local-user anchor used by most other subsystems for identity and auth context.
- **Risks:** Auth blob sizing requirement is explicit (>=2048 suggested); mis-sizing or mismatched terminate flow can break multiplayer auth.
- **Study notes:** Track disconnect/failure callbacks carefully for robust reconnect and state reset behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamuserstats.h`
- **Purpose:** Stats/achievements read-write and persistence API scoped by `CGameID`.
- **Key symbols/config:** `ISteamUserStats`, `k_cchStatNameMax`, `STEAMUSERSTATS_INTERFACE_VERSION002`, callbacks `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`.
- **Dependencies:** `isteamclient.h`, public `ESteamUserStatType`/`EResult`.
- **Integration role:** Game telemetry/progression sync layer with async fetch/store completion.
- **Risks:** Requires `RequestCurrentStats` readiness before reads/writes; overloaded `GetStat`/`SetStat` type mismatch can cause silent failures.
- **Study notes:** Achievement progress callback can represent both incremental progress and full unlock (0/0 special case noted).

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/isteamutils.h`
- **Purpose:** Misc utility API (time, region, images, battery, app ID).
- **Key symbols/config:** `ISteamUtils`, `SteamUtils002`, callbacks `IPCountry_t`, `LowBatteryPower_t`.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** User-independent support functions used broadly by client/game code.
- **Risks:** `GetServerRealTime` documents PST-based epoch semantics (legacy wording can confuse timezone assumptions).
- **Study notes:** Image APIs require caller-sized RGBA buffer; useful for avatar/achievement icon handling paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/matchmakingtypes.h`
- **Purpose:** Shared matchmaking/server-browser data structures and enums.
- **Key symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `EMatchMakingType`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** C stdlib headers (`stdio.h`, `string.h`), optional `NETADR_H`.
- **Integration role:** Type backbone for `ISteamMatchmakingServers` queries and server metadata representation.
- **Risks:** `strncpy` usage can omit null-termination; `servernetadr_t::ToString` uses static rotating buffers (not thread-safe/reentrant).
- **Study notes:** `gameserveritem_t::GetName` falls back to connection address when server name is empty.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/steam_api.h`
- **Purpose:** Main client-side API entrypoint: init/shutdown, interface getters, callback registration helpers/macros.
- **Key symbols/config:** `S_API` export macro, `SteamAPI_Init`, `SteamAPI_RunCallbacks`, `CCallbackBase`, templated `CCallback`, `STEAM_CALLBACK`, optional `VERSION_SAFE_STEAM_API_INTERFACES` + `CSteamAPIContext`.
- **Dependencies:** Aggregates most interface headers (`isteam*.h`).
- **Integration role:** Consumer-facing façade that hides direct `ISteamClient` plumbing for typical game modules.
- **Risks:** Strong binary compatibility dependence on interface version strings; `CSteamAPIContext::Init` calls methods (`GetISteamUserStats`, `GetISteamNetworking`) not present in provided `ISteamClient` declaration, indicating header-version mismatch risk.
- **Study notes:** Callback helper pattern is central for object-bound event dispatch across Steam callback IDs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/steam_gameserver.h`
- **Purpose:** Game-server bootstrap façade analogous to `steam_api.h`, plus server-mode selection.
- **Key symbols/config:** `EServerMode`, `SteamGameServer_Init/Shutdown/RunCallbacks`, getters for server interfaces, `STEAM_GAMESERVER_CALLBACK`.
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Simplifies dedicated/listen server integration and callback wiring.
- **Risks:** Init requires multiple ports/IP/mode parameters; wrong `usQueryPort`/GameSocketShare handling can break master-server visibility.
- **Study notes:** `EServerMode` directly controls auth + VAC posture and discovery behavior.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/steamclientpublic.h`
- **Purpose:** Core public protocol/type definitions shared by client and all interfaces.
- **Key symbols/config:** `EResult`, `EDenyReason`, `EUniverse`, `EAccountType`, `ESteamUserStatType`, `EChatEntryType`, `EChatRoomEnterResponse`, `CSteamID`, `CGameID`, constants for ports/IDs.
- **Dependencies:** `steamtypes.h`.
- **Integration role:** Canonical ABI types and enums referenced across nearly every other header.
- **Risks:** Heavy bitfield/packing logic in `CSteamID`/`CGameID` is ABI-sensitive; platform/compiler packing differences are critical.
- **Study notes:** Understand `CSteamID` 64-bit layout (account ID, instance, type, universe) before debugging identity issues.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_099y/steamtypes.h`
- **Purpose:** Fundamental fixed-width and Steam-specific primitive typedefs/constants.
- **Key symbols/config:** `int16/32/64`, `uint16/32/64`, `intp/uintp`, `AppId_t`, `PackageId_t`, `RTime32`, hash/salt sizes.
- **Dependencies:** Compiler/platform macros (`_WIN32`, `__GNUC__`, `POSIX`).
- **Integration role:** Lowest-level portability layer used by all higher headers.
- **Risks:** Type-size assumptions are baked into wire/API contracts; any local redefinition drift breaks compatibility.
- **Study notes:** This file is the baseline for cross-platform ABI consistency in the SDK snapshot.

