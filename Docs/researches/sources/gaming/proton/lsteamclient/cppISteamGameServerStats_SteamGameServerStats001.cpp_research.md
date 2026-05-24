# Research: sources/gaming/proton/lsteamclient/cppISteamGameServerStats_SteamGameServerStats001.cpp

Source group: `group-017950-36caecced996`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/cppISteamFriends_SteamFriends017.cpp`
- **Purpose**: Auto-generated thunk layer mapping Windows-side call packets to `u_ISteamFriends_SteamFriends017` C++ interface methods.
- **Important symbols/config**: `NTSTATUS ISteamFriends_SteamFriends017_*`, mirrored `wow64_*` variants behind `#if defined(__x86_64__) || defined(__aarch64__)`, `params` structs with `_ret`/out-pointers.
- **Dependencies**: `unix_private.h`, generated param structs, `u_ISteamFriends_SteamFriends017`, path helpers `steamclient_dos_to_unix_path` / `steamclient_free_path`.
- **Integration role**: ABI bridge for the Steam Friends v017 contract in Proton `lsteamclient`; forwards many persona/friends/clan/chat/overlay/rich-presence/profile APIs.
- **Risks**: No argument validation in thunks; heavy pointer/out-param usage; ABI mismatch risk if param struct layout drifts; manual edits are unsafe (auto-generated).
- **Study notes**: `ActivateGameOverlayToWebPage` is the notable special-case with DOS→Unix path conversion and explicit free; most others are pure pass-through wrappers.

## `sources/gaming/proton/lsteamclient/cppISteamFriends_SteamFriends018.cpp`
- **Purpose**: Same thunk pattern for `ISteamFriends` v018.
- **Important symbols/config**: `ISteamFriends_SteamFriends018_*` + `wow64_*` mirrors, identical `NTSTATUS`-returning wrapper shape.
- **Dependencies**: Same dependency set as v017 (`unix_private.h`, generated params, `u_ISteamFriends_SteamFriends018`, path conversion helpers).
- **Integration role**: Versioned bridge for games expecting SteamFriends018 ABI.
- **Risks**: Same pointer/ABI fragility as v017; duplicated 32/64-bit thunk logic increases drift surface if generator is wrong.
- **Study notes**: Compared to provided v017 chunk, v018 here omits wrappers like `SetPersonaName` and `GetUserRestrictions`; this indicates API-version surface changes that downstream dispatch must handle correctly.

## `sources/gaming/proton/lsteamclient/cppISteamGameCoordinator_SteamGameCoordinator001.cpp`
- **Purpose**: Thin wrappers for Game Coordinator messaging.
- **Important symbols/config**: `SendMessage`, `IsMessageAvailable`, `RetrieveMessage` (and `wow64_*` twins).
- **Dependencies**: `u_ISteamGameCoordinator_SteamGameCoordinator001`, param structs with message buffers/sizes.
- **Integration role**: Connects Windows callers to Steam GC transport primitives used by titles with custom backend protocols.
- **Risks**: Buffer-size correctness entirely delegated to caller/underlying interface; no guardrails in thunk.
- **Study notes**: Very small surface area; ideal file for tracing GC call flow end-to-end.

## `sources/gaming/proton/lsteamclient/cppISteamGameSearch_SteamMatchGameSearch001.cpp`
- **Purpose**: Wrapper layer for matchmaking/game-search lifecycle APIs.
- **Important symbols/config**: Search setup (`AddGameSearchParams`), matchmaking start/accept/decline, host detail exchange, player request/result submission, game end/cancel.
- **Dependencies**: `u_ISteamGameSearch_SteamMatchGameSearch001`, generated request/response structs, wow64 conditional wrappers.
- **Integration role**: Marshals lobby/solo search and host coordination calls across ABI boundary.
- **Risks**: Several methods move raw text/buffer blobs; truncation/size misuse risks are externalized; no thunk-level validation.
- **Study notes**: Methods imply a state machine (search → accept/decline → host/result/end), but state enforcement is in backend/interface, not here.

## `sources/gaming/proton/lsteamclient/cppISteamGameServerStats_SteamGameServerStats001.cpp`
- **Purpose**: Thunks for server-side user stats/achievement operations.
- **Important symbols/config**: Dual overload wrappers split as `GetUserStat`/`GetUserStat_2` and `SetUserStat`/`SetUserStat_2` (int vs float forms), plus request/store and achievement set/clear.
- **Dependencies**: `u_ISteamGameServerStats_SteamGameServerStats001`, stat-name strings, out pointers for values/flags.
- **Integration role**: Enables dedicated servers to read/write player stats through Steam backend via versioned ABI.
- **Risks**: Overload-by-suffix relies on correct generated struct typing; wrong binding would silently corrupt data types.
- **Study notes**: `_2` suffixes are generated-name disambiguators, not semantic API names.

## `sources/gaming/proton/lsteamclient/cppISteamGameServer_SteamGameServer002.cpp`
- **Purpose**: Early SteamGameServer v002 ABI bridge.
- **Important symbols/config**: Legacy auth/connect methods (`GSSendSteam2UserConnect`, `GSSendSteam3UserConnect`), obsolete status call (`Obsolete_GSSetStatus`), server type/status update variants (`GSSetServerType`, `GSSetServerType2`, `GSUpdateStatus2`).
- **Dependencies**: `u_ISteamGameServer_SteamGameServer002`, many scalar/network params, auth blobs/cookies.
- **Integration role**: Supports old game server API contracts with compatibility shims.
- **Risks**: Legacy/obsolete surface increases behavior ambiguity; many similarly named methods with different signatures are easy to mis-dispatch.
- **Study notes**: This version shows transitional APIs (Steam2/Steam3 + “Obsolete” entry points), useful when debugging old dedicated-server titles.

## `sources/gaming/proton/lsteamclient/cppISteamGameServer_SteamGameServer003.cpp`
- **Purpose**: SteamGameServer v003 wrapper set with partially modernized API.
- **Important symbols/config**: `GSSendUserConnect` replaces v002’s separate Steam2/Steam3 connect wrappers; includes `GSGetUserAchievementStatus`.
- **Dependencies**: `u_ISteamGameServer_SteamGameServer003`, same generated thunk machinery/wow64 mirrors.
- **Integration role**: Intermediate ABI step between older and newer authentication/status models.
- **Risks**: Signature drift versus v002/v004 means version routing must be exact; wrong vtable binding would be catastrophic.
- **Study notes**: Good comparison point for API evolution: fewer legacy-named auth calls, more consolidated server-type/status methods.

## `sources/gaming/proton/lsteamclient/cppISteamGameServer_SteamGameServer004.cpp`
- **Purpose**: SteamGameServer v004 wrappers with renamed/boolean-prefixed methods.
- **Important symbols/config**: `SendUserConnectAndAuthenticate`, `CreateUnauthenticatedUserConnection`, `BSetServerType`, `BUpdateUserData`, `UpdateServerStatus`, `BGetUserAchievementStatus`.
- **Dependencies**: `u_ISteamGameServer_SteamGameServer004`, auth blob inputs, SteamID outputs/inputs.
- **Integration role**: Bridges newer auth flow and status update naming conventions.
- **Risks**: Mixed return semantics (some void, some bool) require exact struct/dispatch matching; no local sanity checks.
- **Study notes**: Compared to v003, method naming is more “modern Steamworks style” (`B*` bool-return conventions).

## `sources/gaming/proton/lsteamclient/cppISteamGameServer_SteamGameServer005.cpp`
- **Purpose**: SteamGameServer v005 thunk layer, very close to v004 with signature tweaks.
- **Important symbols/config**: `SendUserConnectAndAuthenticate` here returns status and outputs user SteamID via pointer (`pSteamIDUser`), and `BSetServerType` signature drops explicit app-id parameter vs v004 in provided chunk.
- **Dependencies**: `u_ISteamGameServer_SteamGameServer005`, generated param structs, wow64 wrappers.
- **Integration role**: Another ABI revision for dedicated-server auth/registration path.
- **Risks**: Subtle signature differences from v004 are high-risk for accidental cross-version reuse; pointer out-param correctness is critical.
- **Study notes**: Treat v004/v005 as near-clones with incompatible call ABI details; version-specific dispatch tables must stay strict.

