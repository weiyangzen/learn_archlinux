# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_162/steam_api_common.h

Source group: `group-018186-81eac1e87573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamugc.h`
- **Purpose:** Defines `ISteamUGC`, the Steam Workshop/UGC query + publish + subscribe + dependency API, plus all related enums, data structs, and callbacks.
- **Important symbols/configuration:**  
  `UGCQueryHandle_t` / `UGCUpdateHandle_t` with invalid sentinels; `SteamUGCDetails_t`; large enum surface (`EUGCQuery`, `EUserUGCList`, `EItemState`, `EItemUpdateStatus`, `EItemPreviewType`, `EUGCContentDescriptorID`); interface version `STEAMUGC_INTERFACE_VERSION021`; page size constant `kNumUGCResultsPerPage=50`; metadata limit `k_cchDeveloperMetadataMax=5000`.
- **Dependencies:** `steam_api_common.h` (callback/call-result macros, core types), `isteamremotestorage.h` (published file and storage types), ABI packing via `VALVE_CALLBACK_PACK_*`.
- **Integration role:** Core UGC layer bridging game code to Steam backend for browse/filter/fetch details, content upload/update workflow, local subscription/install state, and moderation/legal status callbacks.
- **Risks:**  
  Async handle lifecycle bugs (`SendQueryUGCRequest` + callback + `ReleaseQueryUGCRequest` ordering); wrong app IDs or page/cursor misuse; tag/metadata truncation and fixed-size buffers; mixed legacy/non-legacy item semantics; deprecated `RequestUGCDetails`; easy confusion between `UGCQueryHandle_t` and `UGCUpdateHandle_t` (note `SetAdminQuery` takes update-handle type).
- **Study notes:** Map this file into 3 flows: query flow, creator/update flow, consumer/subscription flow; track callback IDs `k_iSteamUGCCallbacks + N` for dispatch wiring.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamuser.h`
- **Purpose:** Defines `ISteamUser` for identity, auth tickets/session validation, voice capture/decoding, account trust/market checks, and duration control.
- **Important symbols/configuration:**  
  `STEAMUSER_INTERFACE_VERSION "SteamUser023"`; auth/ticket APIs (`GetAuthSessionTicket`, `GetAuthTicketForWebApi`, `BeginAuthSession`, `CancelAuthTicket`); voice APIs (`StartVoiceRecording`, `GetVoice`, `DecompressVoice`); many callback structs (`ValidateAuthTicketResponse_t`, `GetAuthSessionTicketResponse_t`, `DurationControl_t`, etc.).
- **Dependencies:** `steam_api_common.h` for base types/macros/callback infra.
- **Integration role:** Primary user-session boundary for multiplayer trust and identity; also used for game economy/browser-auth and region policy controls (market eligibility, anti-indulgence).
- **Risks:**  
  Deprecated connection APIs still present (`InitiateGameConnection_DEPRECATED`); auth ticket misuse across endpoints; voice buffer sizing/frequency pitfalls; async callback handling required for most ticket/eligibility calls.
- **Study notes:** Treat auth as stateful handshake lifecycle (`Get ticket -> BeginAuthSession -> End/Cancel`), not one-shot calls.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamuserstats.h`
- **Purpose:** Defines `ISteamUserStats` for local/friend stats, achievements, leaderboards, and global aggregated stat/achievement data.
- **Important symbols/configuration:**  
  Name/detail size caps (`k_cchStatNameMax`, `k_cchLeaderboardNameMax`, `k_cLeaderboardDetailsMax`); leaderboard handle types; interface version `STEAMUSERSTATS_INTERFACE_VERSION013`; async call-results for leaderboard and global data operations.
- **Dependencies:** `steam_api_common.h`, `isteamremotestorage.h` (UGC handle for leaderboard attachments), callback packing macros.
- **Integration role:** Persistence/telemetry surface used by gameplay systems and social ranking features; tightly coupled to callback loop and async result processing.
- **Risks:**  
  Stale assumptions if stats not refreshed (`RequestUserStats` needed for others); `StoreStats` rejection path (`k_EResultInvalidParam`) requires reconciliation; leaderboard entry handle validity is temporary after download iteration.
- **Study notes:** Separate concerns into: local stat mutation/storage, friend stat fetch, leaderboard CRUD/read/write, global metrics retrieval.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamutils.h`
- **Purpose:** Utility interface (`ISteamUtils`) for timing, environment, images, overlay state, async call polling, text input/filtering, VR/Deck/platform probes.
- **Important symbols/configuration:**  
  `ESteamAPICallFailure`, gamepad text enums, `ETextFilteringContext`; interface version `SteamUtils010`; callback structs like `SteamAPICallCompleted_t`, `GamepadTextInputDismissed_t`, `FilterTextDictionaryChanged_t`.
- **Dependencies:** `steam_api_common.h`; callback pack config.
- **Integration role:** Cross-cutting support layer used by many systems (UI overlays, diagnostics, locale/country, async introspection, input UX).
- **Risks:**  
  Mixing manual dispatch and regular callback helpers incorrectly; overlay-present requirements for event-driven renderers; text filtering availability depends on language/init; some methods deprecated/private.
- **Study notes:** Understand two async models here: callback-driven (`SteamAPI_RunCallbacks`) and manual dispatch; don’t mix paradigms in one runtime path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/isteamvideo.h`
- **Purpose:** Minimal Steam Video interface for video URL retrieval, broadcast status, and OPF settings for 360 playback.
- **Important symbols/configuration:**  
  `ISteamVideo`; interface version `STEAMVIDEO_INTERFACE_V007`; callbacks `GetVideoURLResult_t`, `GetOPFSettingsResult_t`, `BroadcastUploadStart_t`, `BroadcastUploadStop_t`.
- **Dependencies:** `steam_api_common.h`, callback packing macros.
- **Integration role:** Optional media/broadcast integration surface, likely peripheral unless game uses Steam video features directly.
- **Risks:**  
  Small API with callback dependency; buffer sizing for `GetOPFStringForApp`; broadcast state assumptions can desync without handling start/stop callbacks.
- **Study notes:** This header is callback-macro heavy (`STEAM_CALLBACK_BEGIN`) compared to plain struct style in other interfaces.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/matchmakingtypes.h`
- **Purpose:** Shared data types/constants for matchmaking/server browser data exchange.
- **Important symbols/configuration:**  
  Fixed UTF-8 byte limits for server fields (`k_cbMaxGameServer*`); `MatchMakingKeyValuePair_t`; `servernetadr_t`; `gameserveritem_t`; `EMatchMakingServerResponse`.
- **Dependencies:** C std headers `<stdio.h>`, `<string.h>` and Steam core types (via transitive include context).
- **Integration role:** Struct-level contract between matchmaking queries and server metadata presentation.
- **Risks:**  
  Hard size caps/truncation; `servernetadr_t::ToString` uses rotating static buffers (not thread-safe/reentrant); endian-specific IP formatting logic must match platform defines.
- **Study notes:** “Key/value” filter keys are actually operation codes; important for interpreting matchmaking filter semantics.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steam_api.h`
- **Purpose:** Aggregator header for all Steam interfaces plus top-level SDK lifecycle/init/shutdown and callback-dispatch APIs.
- **Important symbols/configuration:**  
  `ESteamAPIInitResult`; `SteamAPI_InitEx`, `SteamAPI_Init`, `SteamAPI_InitFlat`, `SteamAPI_Shutdown`; manual dispatch APIs; inline `SteamAPI_InitEx` builds a concatenated interface-version list for compatibility checks.
- **Dependencies:** Includes nearly every `isteam*.h` plus `steam_api_common.h`.
- **Integration role:** Central integration entrypoint; one-stop include and runtime bootstrap for client/game-server Steamworks usage.
- **Risks:**  
  Heavy include fanout/compile cost; wrong init path in dynamic-loading environments; mixing manual dispatch with `STEAM_CALLBACK`/`CCallResult` explicitly disallowed; interface-version mismatch handling required in production UX.
- **Study notes:** `SteamAPI_InitEx`’s version-string block is key ABI guardrail; this is where interface compatibility is enforced at startup.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_162/steam_api_common.h`
- **Purpose:** Core shared definitions/macros for all Steam interfaces: linkage, callback framework, call-result templates, and run-callback entry points.
- **Important symbols/configuration:**  
  `S_API`, `STEAM_PRIVATE_API`, `HSteamPipe`, `HSteamUser`, `SteamErrMsg`; callback macros (`STEAM_CALLBACK`, `STEAM_GAMESERVER_CALLBACK`, manual variants); base classes `CCallbackBase`, `CCallbackImpl`, `CCallResult`, `CCallback`, `CCallbackManual`; `SteamAPI_RunCallbacks`, `SteamGameServer_RunCallbacks`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, and internal implementation include `steam_api_internal.h`.
- **Integration role:** ABI and callback plumbing foundation for the full SDK; all interface headers rely on this for consistent calling convention and dispatch behavior.
- **Risks:**  
  ABI sensitivity (packing/calling conventions/export attributes); misuse of callback registration lifecycles can cause dangling callbacks; cross-thread callback execution hazards if `SteamAPI_RunCallbacks` is called on multiple threads.
- **Study notes:** This is the conceptual “runtime kernel” of Steamworks C++ bindings; mastering callback/call-result ownership here clarifies behavior in all higher-level interfaces.

