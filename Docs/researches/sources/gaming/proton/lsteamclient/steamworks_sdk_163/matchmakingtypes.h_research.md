# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_163/matchmakingtypes.h

Source group: `group-018191-5c27de6c8e13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamugc.h`

**Purpose**
- Defines the Steam Workshop/UGC client interface (`ISteamUGC`) for querying, publishing, updating, subscribing, downloading, dependency management, and policy/EULA-related flows.

**Important symbols/configuration**
- Handle types: `UGCQueryHandle_t`, `UGCUpdateHandle_t`, invalid constants.
- Core enums: `EUGCMatchingUGCType`, `EUserUGCList`, `EUGCQuery`, `EItemState`, `EItemUpdateStatus`, `EItemStatistic`, `EItemPreviewType`, `EUGCContentDescriptorID`.
- Data model: `SteamUGCDetails_t` (large metadata payload).
- Interface version pin: `STEAMUGC_INTERFACE_VERSION021`.
- Async callback/result structs: `SteamUGCQueryCompleted_t`, `CreateItemResult_t`, `SubmitItemUpdateResult_t`, `DownloadItemResult_t`, etc.
- Packing contract via `VALVE_CALLBACK_PACK_SMALL/LARGE` and `#pragma pack`.

**Dependencies**
- Includes `steam_api_common.h` and `isteamremotestorage.h`.
- Uses shared Steam types (`PublishedFileId_t`, `SteamAPICall_t`, `EResult`, `AppId_t`, `RTime32`, `SteamParamStringArray_t`).

**Integration role**
- Primary Workshop surface used by game runtime for both creator and consumer paths.
- Closely coupled with callback pump (`SteamAPI_RunCallbacks`) and storage/UGC handles from other interfaces.
- Provides user and gameserver accessors (`SteamUGC()`, `SteamGameServerUGC()`).

**Risks**
- Heavy async lifecycle: forgetting `ReleaseQueryUGCRequest` leaks query resources.
- State races around install/update/download callbacks (`DownloadItem`, `GetItemState`, `GetItemInstallInfo`).
- API deprecations still present (`RequestUGCDetails`).
- Buffer-size-sensitive string APIs and fixed-size metadata/tag fields.
- Mixed paging models (page vs cursor) can cause incomplete traversal if cursor handling is ignored.

**Study notes**
- Read as 4 domains: query, authoring/update, subscription/install, governance/dependencies.
- Track which methods are call-results vs immediate return.
- Map each method to its callback struct before implementing wrapper logic.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamuser.h`

**Purpose**
- Defines user/account/session APIs: identity, auth tickets, auth sessions, voice capture, ownership/license checks, store auth URL, market eligibility, and duration-control signals.

**Important symbols/configuration**
- Interface: `ISteamUser`, version `SteamUser023`.
- Critical auth functions: `GetAuthSessionTicket`, `BeginAuthSession`, `EndAuthSession`, `CancelAuthTicket`, `GetAuthTicketForWebApi`.
- Deprecated legacy auth path: `InitiateGameConnection_DEPRECATED`, `TerminateGameConnection_DEPRECATED`.
- Voice pipeline: `StartVoiceRecording` → `GetAvailableVoice`/`GetVoice` → `DecompressVoice`.
- Callback structs: connectivity (`SteamServersConnected_t`, disconnect/failure), auth validation (`ValidateAuthTicketResponse_t`), microtxn, market, duration control, ticket responses.

**Dependencies**
- Includes `steam_api_common.h`.
- Uses many cross-header enums/types (`EAuthSessionResponse`, `HAuthTicket`, `SteamNetworkingIdentity`, etc.).

**Integration role**
- Central trust boundary for multiplayer auth and license validation.
- Supplies identity and account-security feature gates used by commerce/social flows.
- Emits high-signal callbacks used to recover from backend/session failures.

**Risks**
- Incorrect ticket lifecycle handling can cause auth failures or stale sessions.
- Voice APIs are easy to misuse due to deprecated uncompressed path and buffer sizing behavior.
- Deprecated APIs still compile; accidental use can create forward-compat debt.
- Duration-control and market/phone state logic is policy-sensitive and region-dependent.

**Study notes**
- Treat this as “identity + trust + compliance” layer.
- Prefer modern auth session functions over deprecated game-connection handshake.
- Build callback handling for auth and connectivity first; most failures surface there.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamuserstats.h`

**Purpose**
- Defines stats/achievements/leaderboards/global stats APIs (`ISteamUserStats`).

**Important symbols/configuration**
- Limits: `k_cchStatNameMax`, `k_cchLeaderboardNameMax`, `k_cLeaderboardDetailsMax`.
- Handle types: `SteamLeaderboard_t`, `SteamLeaderboardEntries_t`.
- Leaderboard enums: request/sort/display/upload modes.
- Entry struct: `LeaderboardEntry_t` with optional attached `UGCHandle_t`.
- Interface version: `STEAMUSERSTATS_INTERFACE_VERSION013`.
- Async result structs: `LeaderboardFindResult_t`, `LeaderboardScoresDownloaded_t`, `LeaderboardScoreUploaded_t`, `GlobalStatsReceived_t`, etc.

**Dependencies**
- Includes `steam_api_common.h` and `isteamremotestorage.h`.
- Interacts with friends/user identity and UGC-sharing paths indirectly.

**Integration role**
- Runtime progression + social competition surface.
- Pulls both local user stats and remote/friend/global aggregates.
- Bridges gameplay telemetry to Steam-visible achievements and boards.

**Risks**
- `StoreStats()` rejection path (`k_EResultInvalidParam`) requires reconciliation logic.
- Leaderboard entry handles are transient; misuse after iteration can read invalid data.
- Async sequencing errors (find/create before download/upload) are common.
- Achievement metadata/localization assumptions can break UI if keys missing.

**Study notes**
- Split implementation mentally into local stats, remote user stats, leaderboard workflows, global aggregation.
- Build robust callback-state machine for leaderboard operations.
- Note footer typo in comment (`#endif // ISTEAMUSER_H`) is cosmetic but indicates header churn.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamutils.h`

**Purpose**
- Utility interface (`ISteamUtils`) for environment, overlay, async call inspection, text input, filtering, VR/Deck/big-picture/platform capability checks.

**Important symbols/configuration**
- API call failure enum: `ESteamAPICallFailure`.
- Input/filtering enums: `EGamepadTextInputMode`, `EGamepadTextInputLineMode`, `EFloatingGamepadTextInputMode`, `ETextFilteringContext`.
- Interface version: `SteamUtils010`.
- Manual helpers for async state inspection: `IsAPICallCompleted`, `GetAPICallResult`, `GetAPICallFailureReason`.
- Callbacks: `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, `FilterTextDictionaryChanged_t`, etc.

**Dependencies**
- Includes `steam_api_common.h`.
- Relies on many SDK-wide enums/types from shared headers.

**Integration role**
- Cross-cutting support layer used by gameplay UI, overlay compatibility, and callback plumbing diagnostics.
- Often paired with user/input/VR interfaces for platform-aware behavior.

**Risks**
- Overlay assumptions can break on event-driven render loops unless `BOverlayNeedsPresent` is handled.
- Text filtering requires explicit init (`InitFilterText`) and correct output buffer sizing.
- Some functions are deprecated/private and should not be used in new code.
- Capability queries (VR/Deck/China launcher) can lead to fragmented behavior if unchecked defaults are assumed.

**Study notes**
- Use as the “runtime environment probe” API.
- Distinguish informational polling APIs from async callback APIs.
- Pay attention to overlay/input lifecycle on nontraditional launchers and controller-first UIs.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/isteamvideo.h`

**Purpose**
- Steam Video interface (`ISteamVideo`) for retrieving video streaming URLs, broadcast state, and OPF settings for 360 playback.

**Important symbols/configuration**
- Methods: `GetVideoURL`, `IsBroadcasting`, `GetOPFSettings`, `GetOPFStringForApp`.
- Interface version: `STEAMVIDEO_INTERFACE_V007`.
- Callback payloads via macros: `GetVideoURLResult_t`, `GetOPFSettingsResult_t`, `BroadcastUploadStart_t`, `BroadcastUploadStop_t`.
- Packed callback struct contract via same callback packing macros.

**Dependencies**
- Includes `steam_api_common.h`.
- Uses shared `AppId_t`, `EResult`, `EBroadcastUploadResult`.

**Integration role**
- Narrow integration point for video/broadcast-related UX and streaming configuration retrieval.

**Risks**
- Mostly async fire-and-handle pattern; missing callback handlers yields silent failure perception.
- Buffer management in `GetOPFStringForApp` (`char*` + size pointer) needs careful caller ownership.
- API surface is small and specialized; easy to leave stale/untested in broad SDK wrappers.

**Study notes**
- Treat as optional subsystem; wire only if product actually uses Steam video/broadcast features.
- Confirm callback registration path supports macro-defined callback structs.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/matchmakingtypes.h`

**Purpose**
- Shared matchmaking/server-browser data types and constants for server metadata, query filters, and network address representation.

**Important symbols/configuration**
- Size constants for server fields (`k_cbMaxGameServer*`), explicitly compatibility-sensitive.
- `MatchMakingKeyValuePair_t` for query filter operands.
- `EMatchMakingServerResponse` status enum.
- `servernetadr_t` with IP/query/connection ports and address formatting helpers.
- `gameserveritem_t` aggregate server descriptor.

**Dependencies**
- Standard C headers only (`stdio.h`, `string.h`), plus Steam basic types from transitive includes.
- No callback system here; pure data/type utility header.

**Integration role**
- Foundation types consumed by matchmaking/server list APIs elsewhere.
- Encodes protocol-visible limits and string truncation behavior.

**Risks**
- `servernetadr_t::ToString` uses rotating static buffers (not thread-safe, pointer lifetime short).
- UTF-8 byte limits can truncate multibyte strings.
- Legacy C-string handling (`strncpy`) requires caller awareness of truncation semantics.
- Byte-order handling in string conversion depends on compile-time endianness macro correctness.

**Study notes**
- Important for correctness in server browser UI/network code.
- Keep field-size constants unchanged for backward compatibility.
- Avoid persisting pointers returned by address string helpers.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/steam_api.h`

**Purpose**
- Umbrella SDK include and high-level lifecycle/control API (init/shutdown/restart, callback dispatch mode, crash dump hooks).

**Important symbols/configuration**
- Includes all major `ISteam*` interface headers.
- Init result enum: `ESteamAPIInitResult`.
- Init paths: `SteamAPI_InitEx`, `SteamAPI_Init`, `SteamAPI_InitFlat`.
- Callback pumping and manual dispatch functions (`SteamAPI_ManualDispatch_*`).
- `SteamAPI_InitEx` embeds interface-version verification list (critical compatibility gate).

**Dependencies**
- Depends on every included Steam interface header and shared common definitions.
- Provides glue between app code and `steamclient` runtime.

**Integration role**
- Entry point for app-level Steamworks bootstrap.
- Enforces interface-version compatibility at startup in C++ integration path.
- Defines alternate manual callback-dispatch architecture.

**Risks**
- Mixing manual dispatch with `SteamAPI_RunCallbacks`/`CCallback` model is explicitly unsupported.
- Using `InitFlat` bypasses interface support verification, increasing mismatch risk.
- Missing shutdown/memory release calls can leak thread-local resources in complex threading models.

**Study notes**
- Decide callback model early (automatic vs manual) and keep consistent.
- `SteamAPI_InitEx` is preferred for diagnosable startup failures.
- The inline version string bundle is a key place to inspect when chasing client/SDK mismatch issues.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_163/steam_api_common.h`

**Purpose**
- Minimal common substrate for all Steam interfaces: base types, export macros, callback/call-result helper infrastructure.

**Important symbols/configuration**
- Linkage/export macros: `S_API`, `STEAM_PRIVATE_API`, `S_OVERRIDE`.
- Core handles and error buffer: `HSteamPipe`, `HSteamUser`, `SteamErrMsg`.
- Callback dispatch entrypoints: `SteamAPI_RunCallbacks`, `SteamGameServer_RunCallbacks`.
- Registration macros: `STEAM_CALLBACK`, `STEAM_CALLBACK_MANUAL`, gameserver variants.
- Core classes/templates: `CCallbackBase`, `CCallbackImpl`, `CCallResult`, `CCallback`, `CCallbackManual`.
- Includes `steam_api_internal.h` for implementation internals.

**Dependencies**
- Includes `steamtypes.h`, `steamclientpublic.h`, then internal callback machinery.
- Forms the dependency root for most other SDK headers.

**Integration role**
- Defines the callback programming model used across the SDK.
- Abstracts platform/compiler differences in exports/visibility/calling conventions.

**Risks**
- Incorrect callback registration/unregistration or object lifetime can cause dangling callback invocations.
- No virtual destructor on `CCallbackBase` is intentional ABI choice; misuse in external inheritance patterns is hazardous.
- Threading: callbacks may run on any thread if app calls run-callbacks from multiple threads.

**Study notes**
- This header is the conceptual backbone for understanding all async behavior in Steamworks.
- Learn `CCallResult` vs `STEAM_CALLBACK` usage patterns first; most higher-level APIs depend on them.
- Treat macro/config branches (`STEAM_API_EXPORTS`, `STEAM_API_NODLL`) as ABI-contract critical.

