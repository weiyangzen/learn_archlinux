# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteammasterserverupdater.h

Source group: `group-017992-39bf5e22017a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamapps.h`
- **Purpose:** Minimal app/account entitlement surface (`ISteamApps`) for subscription, region/violence mode, VAC-ban state, and language.
- **Important symbols/config:** `ISteamApps`; `BIsSubscribedApp(AppId_t)` for cross-app ownership checks; `STEAMAPPS_INTERFACE_VERSION` = `"STEAMAPPS_INTERFACE_VERSION002"`.
- **Dependencies:** Uses `AppId_t` from shared Steam type headers (indirectly via including codebase).
- **Integration role:** Queried by game code after Steam init to gate features/content by ownership and locale.
- **Risks:** Return values are stateful/account-dependent; language APIs return transient `const char*` (caller should not persist blindly).
- **Study notes:** This file is intentionally thin; real behavior contract is in runtime Steam client implementation.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamclient.h`
- **Purpose:** Central factory/transport interface for obtaining all Steam subsystem interfaces via user/pipe handles.
- **Important symbols/config:** `HSteamPipe`, `HSteamUser`; `ISteamClient` getters (`GetISteamUser`, `GetISteamFriends`, etc.); `RunFrame`; `GetIPCCallCount`; warning hook typedef; `STEAMCLIENT_INTERFACE_VERSION = "SteamClient007"`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`; forward-declares all subsystem interfaces.
- **Integration role:** Backbone for manual interface/version negotiation, especially multi-module/version-safe usage.
- **Risks:** Handle lifecycle misuse (`CreateSteamPipe`/`ReleaseUser`/`BReleaseSteamPipe`) can leak or invalidate interfaces; wrong `pchVersion` causes null interface pointers.
- **Study notes:** Callback ID base constants (`k_iSteam*Callbacks`) are global coordination points across many headers.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamfriends.h`
- **Purpose:** Friend graph, persona presence, clans/sources, avatar handles, and overlay activation APIs.
- **Important symbols/config:** `EFriendRelationship`, `EPersonaState`, `EFriendFlags`, `FriendGameInfo_t`, `k_cchPersonaNameMax`, `k_cubChatMetadataMax`; callbacks like `PersonaStateChange_t`, `GameOverlayActivated_t`; version `"SteamFriends005"`.
- **Dependencies:** Includes `isteamclient.h`, `steamclientpublic.h`; relies on `CSteamID`, `CGameID`.
- **Integration role:** Social/presence UI integration and lobby/game join flows via overlay and callbacks.
- **Risks:** Many fields update asynchronously; comment warns returned `char*` pointers are not stable; visibility of persona data depends on relationship/context.
- **Study notes:** Overlay routing strings (`"Friends"`, `"chat"`, etc.) are stringly-typed and error-prone if mistyped.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamgameserver.h`
- **Purpose:** Dedicated server auth, player validation, server status publishing, and gameplay/group queries.
- **Important symbols/config:** `ISteamGameServer`; `SendUserConnectAndAuthenticate`; `BSetServerType`; `UpdateServerStatus`; server flags (`k_unServerFlagSecure`, `k_unServerFlagPrivate`); callbacks `GSClientApprove_t`, `GSClientDeny_t`, etc.; version `"SteamGameServer008"`.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `EResult`, `EDenyReason`.
- **Integration role:** Server-side counterpart to client auth ticket flow (`ISteamUser::InitiateGameConnection`).
- **Risks:** Async auth path requires handling approve/deny callbacks correctly; private/LAN/server-flag misconfiguration affects listing and enforcement.
- **Study notes:** Header comment flags uncertainty around `BSetServerType` API shape (“bugbug”), indicating legacy design debt.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteammasterserverupdater.h`
- **Purpose:** Master server heartbeat/listing interface and optional GameSocketShare packet multiplexing.
- **Important symbols/config:** `ISteamMasterServerUpdater`; `SetActive`, `SetHeartbeatInterval`, `HandleIncomingPacket`, `GetNextOutgoingPacket`, `SetBasicServerData`; `MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE`; version `"SteamMasterServerUpdater001"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Exposes server metadata/rules to global browser ecosystem.
- **Risks:** GameSocketShare mode requires strict packet pump ordering (`HandleIncomingPacket` then repeated `GetNextOutgoingPacket`); bad key-value hygiene can produce stale/incorrect server browser info.
- **Study notes:** Manual master-server list editing functions exist (`AddMasterServer`/`RemoveMasterServer`) for advanced overrides/testing.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteammatchmaking.h`
- **Purpose:** Client matchmaking for favorites, lobby lifecycle/metadata/chat, plus server-list query interfaces and callbacks.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, callback response interfaces (`ISteamMatchmakingServerListResponse`, etc.); lobby enums `ELobbyType`, `ELobbyComparison`; many lobby callbacks (`LobbyEnter_t`, `LobbyCreated_t`, ...); interface versions `"SteamMatchMaking006"` and `"SteamMatchMakingServers001"`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Core multiplayer discovery stack: lobby-first orchestration plus direct server browser querying.
- **Risks:** Heavy async/callback model; failing to cancel outstanding server queries before destroying callback objects is explicitly documented crash risk.
- **Study notes:** Filters are reset per `RequestLobbyList()` call; must reapply every query.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamnetworking.h`
- **Purpose:** Legacy Steam socket abstraction for P2P/direct UDP messaging and NAT traversal.
- **Important symbols/config:** `SNetSocket_t`, `SNetListenSocket_t`; `CreateListenSocket`, `CreateP2PConnectionSocket`, `SendDataOnSocket`; `ESNetSocketState`, `ESNetSocketConnectionType`; callback `SocketStatusCallback_t`; version `"SteamNetworking002"`.
- **Dependencies:** Includes `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Transport layer used by client/server modules when not using higher-level protocols.
- **Risks:** UDP packet-size guidance (~1200 bytes) and reliability caveats are explicit; unread data discarded on destroy; state machine must be observed via callbacks.
- **Study notes:** APIs are packet/message oriented (not stream semantics), so caller framing logic differs from TCP-style code.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamremotestorage.h`
- **Purpose:** Cloud-like remote file storage plus local cache access (simple CRUD + quota).
- **Important symbols/config:** `ISteamRemoteStorage`; `FileWrite`, `FileRead`, `GetFileCount`, `GetQuota`; version `"STEAMREMOTESTORAGE_INTERFACE_VERSION002"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Save/config synchronization surface for client apps.
- **Risks:** Filenames are normalized to lowercase; case-sensitive assumptions will break; quota must be checked before writes.
- **Study notes:** Interface is intentionally minimal in this SDK version (no async ops exposed here).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamuser.h`
- **Purpose:** User identity/session state, game-server auth ticket initiation, local userdata path, and voice capture/compression.
- **Important symbols/config:** `ISteamUser`; `InitiateGameConnection`/`TerminateGameConnection`; `GetSteamID`; voice methods (`StartVoiceRecording`, `GetCompressedVoice`, `DecompressVoice`); callbacks for backend connectivity and failures; version `"SteamUser011"`.
- **Dependencies:** Includes `isteamclient.h`; uses `CSteamID`, `CGameID`, `EResult`, `EVoiceResult`.
- **Integration role:** Entry point for per-account operations and secure multiplayer handshake bootstrap.
- **Risks:** Auth blob buffer sizing is critical (comment suggests >=2048); voice APIs require polling discipline and state handling (`k_EVoiceResultNotRecording`).
- **Study notes:** `CallbackMsg_t` and `HSteamCall` indicate older callback-dispatch plumbing still present.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamuserstats.h`
- **Purpose:** Stats/achievements read-write, storage sync, progress indication, and friend stat lookup.
- **Important symbols/config:** `ISteamUserStats`; `RequestCurrentStats`, `StoreStats`, `SetAchievement`, `RequestUserStats`; callback structs `UserStatsReceived_t`, `UserStatsStored_t`, `UserAchievementStored_t`; `k_cchStatNameMax`; version `"STEAMUSERSTATS_INTERFACE_VERSION004"`.
- **Dependencies:** Includes `isteamclient.h`; uses `SteamAPICall_t`, `EResult`, `CSteamID`.
- **Integration role:** Persistence and social progression layer integrated with gameplay milestones.
- **Risks:** Async ordering matters (must fetch before get/set assumptions); progress indication does not unlock achievements automatically.
- **Study notes:** Supports both `int32` and `float` stats with overloaded getters/setters.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/isteamutils.h`
- **Purpose:** User-independent utility APIs (timing, country, image decode, battery, app ID, async call polling).
- **Important symbols/config:** `ISteamUtils`; `GetServerRealTime`, `GetImageRGBA`, `IsAPICallCompleted`, `GetAPICallResult`; `ESteamAPICallFailure`; callbacks `IPCountry_t`, `LowBatteryPower_t`, `SteamAPICallCompleted_t`; version `"SteamUtils002"`.
- **Dependencies:** Includes `isteamclient.h`.
- **Integration role:** Shared utility support for many subsystems and callback/result plumbing.
- **Risks:** Async result APIs require correct expected callback ID/size; mismatches mapped to explicit failure reason.
- **Study notes:** `GetServerRealTime` documented as PST unix-time source, which can affect assumptions about timezone semantics.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/matchmakingtypes.h`
- **Purpose:** Shared matchmaking data types for filters, server addressing, server items, and server-response enums.
- **Important symbols/config:** `MatchMakingKeyValuePair_t`, `EMatchMakingServerResponse`, `EMatchMakingType`, `servernetadr_t`, `gameserveritem_t`.
- **Dependencies:** Includes C std headers (`stdio.h`, `string.h`); optional `NETADR_H` integration path.
- **Integration role:** Data model layer consumed by `ISteamMatchmakingServers` APIs.
- **Risks:** `strncpy` usage may omit null terminator on exact-fit strings; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe, pointer lifetime short).
- **Study notes:** `gameserveritem_t::GetName()` falls back to connection address if server name is unset.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/steam_api.h`
- **Purpose:** Main client-side public façade: init/shutdown, interface getters, callback/callresult templates, and optional version-safe context.
- **Important symbols/config:** `SteamAPI_Init`, `SteamAPI_RunCallbacks`, `SteamUser()`/`SteamFriends()`...; `CCallbackBase`, `CCallResult`, `CCallback`, `STEAM_CALLBACK` macro; `VERSION_SAFE_STEAM_API_INTERFACES` path with `CSteamAPIContext`.
- **Dependencies:** Aggregates most subsystem headers; relies on interface version macros from each.
- **Integration role:** Primary integration header for games; encapsulates Steam client plumbing and callback registration.
- **Risks:** Template callback objects depend on object lifetime discipline; forgetting unregister/cancel can cause invalid callbacks; ABI-sensitive exported classes intentionally avoid virtual dtor changes.
- **Study notes:** Clear split between simple global getters and explicit per-module version negotiation using `CSteamAPIContext::Init()`.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/steam_gameserver.h`
- **Purpose:** Server-side façade analogous to `steam_api.h`, including server init modes and game-server callback macro.
- **Important symbols/config:** `SteamGameServer_Init`, `SteamGameServer()`, `SteamMasterServerUpdater()`, `SteamGameServer_RunCallbacks`; `EServerMode`; `STEAM_GAMESERVER_CALLBACK`; optional `CSteamGameServerAPIContext`.
- **Dependencies:** Includes `steam_api.h`, `isteamgameserver.h`, `isteammasterserverupdater.h`.
- **Integration role:** Entry point for dedicated server binaries to authenticate players, publish server info, and run callbacks.
- **Risks:** Wrong init mode (`NoAuthentication` vs secure modes) alters trust/security posture and listing behavior.
- **Study notes:** Supports GameSocketShare via query port sentinel from updater header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/steamclientpublic.h`
- **Purpose:** Core shared public model/enums for results, chat/account/game ID concepts, callback payload enums, and ID utility classes.
- **Important symbols/config:** `EResult`, `EVoiceResult`, `EDenyReason`, `EUniverse`, `EAccountType`, `EChatEntryType`, `EChatRoomEnterResponse`, `ENotificationPosition`; classes `CSteamID`, `CGameID`; constants like `k_unSteamAccountIDMask`.
- **Dependencies:** Includes `steamtypes.h`; optional behavior behind compile flags (`STEAM`, `CHECKSUM_CRC_H`, etc.).
- **Integration role:** Fundamental type contract shared by all interfaces.
- **Risks:** Bitfield-packed ID representation and platform packing assumptions are ABI-sensitive; many helper methods rely on correct universe/account-type semantics.
- **Study notes:** Contains several sentinel `CSteamID` constants for nonstandard server states (`k_steamIDOutofDateGS`, `k_steamIDLanModeGS`, etc.).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_103/steamtypes.h`
- **Purpose:** Platform-portable primitive typedefs and base Steam scalar types.
- **Important symbols/config:** `int8/16/32/64`, `uint*`, `intp/uintp`, `AppId_t`, `PackageId_t`, `SteamAPICall_t`, `RTime32`; `POSIX`/`X64BITS` conditional definitions.
- **Dependencies:** Standalone foundational header.
- **Integration role:** Lowest-level type layer required by nearly every other header.
- **Risks:** Cross-platform compile assumptions (e.g., GCC/POSIX detection) can impact ABI consistency if build flags diverge.
- **Study notes:** `AppId_t` invalid sentinel is `0x0`; `PackageId_t` invalid sentinel is `0xFFFFFFFF`, so invalid checks differ by domain.

