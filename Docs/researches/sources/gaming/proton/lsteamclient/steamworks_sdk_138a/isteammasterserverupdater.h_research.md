# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteammasterserverupdater.h

Source group: `group-018086-148019e1b7d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamapplist.h`
- **Purpose:** Restricted API for enumerating apps installed in the local Steam client.
- **Important symbols/config:** `ISteamAppList`, `STEAMAPPLIST_INTERFACE_VERSION001`, callbacks `SteamAppInstalled_t` and `SteamAppUninstalled_t`.
- **Dependencies:** `isteamclient.h` (callback IDs/macros/packing), `steamtypes.h` (`AppId_t`).
- **Integration role:** Useful for tooling/debug flows that need installed app IDs, names, install dirs, and build IDs.
- **Risks:** Explicitly access-restricted by Valve; string buffer sizing and `-1` return handling are critical.
- **Study notes:** Track callback-driven cache updates instead of polling for install/uninstall state.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamapps.h`
- **Purpose:** Runtime app/license metadata API (subscription, DLC, language, depots, install paths, launch params).
- **Important symbols/config:** `ISteamApps`, `STEAMAPPS_INTERFACE_VERSION008`, `k_cubAppProofOfPurchaseKeyMax`, multiple callback structs (`DlcInstalled_t`, `AppProofOfPurchaseKeyResponse_t`, `FileDetailsResult_t`).
- **Dependencies:** Steam scalar/types like `AppId_t`, `DepotId_t`, `CSteamID`, `EResult`, callback packing macros from `isteamclient.h`.
- **Integration role:** Gate features on ownership/DLC state, retrieve branch/build context, and query file SHA1 metadata via async call.
- **Risks:** Mixed sync/async semantics; callback ordering and terminal sentinel (`k_uAppIdInvalid`) must be handled correctly.
- **Study notes:** Build a small state machine for DLC/install/proof-of-purchase callbacks to avoid race-prone UI logic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamappticket.h`
- **Purpose:** Low-level access to app ownership ticket data for DRM/ownership verification.
- **Important symbols/config:** `ISteamAppTicket::GetAppOwnershipTicketData`, interface version `STEAMAPPTICKET_INTERFACE_VERSION001`.
- **Dependencies:** `steamtypes.h`; caller-managed buffer and output offsets.
- **Integration role:** Exposes raw signed ticket plus offsets to appid/steamid/signature regions.
- **Risks:** Easy to misuse due to raw offsets/lengths; implicit type sizes are version-coupled.
- **Study notes:** Treat this as ABI-sensitive binary parsing; validate all returned offsets before dereference.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamclient.h`
- **Purpose:** Root factory/entrypoint for all Steamworks interfaces and callback ID namespace.
- **Important symbols/config:** `ISteamClient`, `SteamClient017`, `HSteamPipe`, `HSteamUser`, callback base enums (`k_iSteam*Callbacks`), callback macro framework.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`; platform-dependent pack mode (`VALVE_CALLBACK_PACK_SMALL/LARGE`).
- **Integration role:** Central broker used by wrappers to acquire per-interface pointers with version strings.
- **Risks:** Non-thread-safe lifecycle methods (`CreateSteamPipe`, `ConnectToGlobalUser`, etc.); ABI/packing mismatch is catastrophic.
- **Study notes:** This header defines callback ABI conventions for most of the SDK; review first when debugging callback struct issues.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamcontroller.h`
- **Purpose:** Native Steam Controller input/action-set API.
- **Important symbols/config:** `ISteamController`, limits (`STEAM_CONTROLLER_MAX_*`), action/origin enums, `SteamController004`.
- **Dependencies:** `isteamclient.h` for shared types and macros.
- **Integration role:** Maps named action sets/actions to controller handles; drives haptics, motion, and on-screen prompt origins.
- **Risks:** Requires disciplined handle caching and per-frame update timing (`RunFrame`) for low latency.
- **Study notes:** Model integration around action names/handles, not raw device buttons, to stay config-agnostic.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamfriends.h`
- **Purpose:** Friends/social/overlay/presence/clan chat API surface.
- **Important symbols/config:** `ISteamFriends`, `SteamFriends015`, large enum/flag sets (`EFriendFlags`, `EPersonaState`, `EPersonaChange`), many callbacks.
- **Dependencies:** `isteamclient.h`, `steamclientpublic.h`; uses `CALL_RESULT` extensively.
- **Integration role:** Provides identity/presence, social graph traversal, rich presence, overlay actions, chat and follower APIs.
- **Risks:** Pointer lifetimes for returned `const char*`; many async callbacks and partial data availability conditions.
- **Study notes:** Separate “cached-known data” vs “requested/pending data” paths to avoid null/empty-state bugs.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamgamecoordinator.h`
- **Purpose:** App-specific message queue interface to Steam Game Coordinator backend.
- **Important symbols/config:** `ISteamGameCoordinator`, `EGCResults`, `SteamGameCoordinator001`, callbacks `GCMessageAvailable_t` / `GCMessageFailed_t`.
- **Dependencies:** `isteamclient.h`, `steamtypes.h`, `steamclientpublic.h`.
- **Integration role:** Thin send/poll/retrieve transport for GC protocols (custom message IDs/payloads).
- **Risks:** Buffer-size handling on `RetrieveMessage`; queue-driven logic can starve if callback/poll loop is incorrect.
- **Study notes:** Implement strict message framing + retry/backoff around `k_EGCResultNotLoggedOn`/`InvalidMessage`.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamgameserver.h`
- **Purpose:** Dedicated game-server auth, listing, heartbeat, and policy interface.
- **Important symbols/config:** `ISteamGameServer`, `SteamGameServer012`, server flags (`k_unServerFlag*`), auth/session APIs, many server callbacks.
- **Dependencies:** `isteamclient.h` and types from shared Steam headers.
- **Integration role:** Server bootstrap/login, player auth lifecycle, master-server advertisement, and compatibility/reputation checks.
- **Risks:** Deprecated+new auth APIs must not be mixed; login/state ordering is strict; many async approval/deny callbacks.
- **Study notes:** Map callback flow for player connect/auth/disconnect before implementing any anti-cheat/license gating.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamgameserverstats.h`
- **Purpose:** Server-side read/write access to player stats/achievements.
- **Important symbols/config:** `ISteamGameServerStats`, `SteamGameServerStats001`, callbacks `GSStatsReceived_t`, `GSStatsStored_t`, `GSStatsUnloaded_t`.
- **Dependencies:** `isteamclient.h`, shared Steam ID/result types.
- **Integration role:** Enables authoritative server stat updates for approved official server ranges.
- **Risks:** Permission/scoping constraints can reject writes; stale stats require re-request on unload/invalid-param.
- **Study notes:** Always branch on callback `EResult` and refresh local mirrors after store failures.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamhtmlsurface.h`
- **Purpose:** Embedded HTML browser rendered into textures with full input/callback plumbing.
- **Important symbols/config:** `ISteamHTMLSurface`, `STEAMHTMLSURFACE_INTERFACE_VERSION_003`, `HHTMLBrowser`, extensive `HTML_*` callbacks.
- **Dependencies:** `isteamclient.h` (callback macros/packing).
- **Integration role:** In-game browser/overlay web view with manual navigation permissions and JS dialog responses.
- **Risks:** Mandatory callback responses (`AllowStartRequest`, `JSDialogResponse`, `FileLoadDialogResponse`) or browser can appear hung.
- **Study notes:** Treat as event-driven state machine; render path must consume `HTML_NeedsPaint_t` efficiently.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamhttp.h`
- **Purpose:** Async HTTP client abstraction with optional streaming and cookie containers.
- **Important symbols/config:** `ISteamHTTP`, handle types, `STEAMHTTP_INTERFACE_VERSION002`, callbacks `HTTPRequestCompleted_t`, `HTTPRequestHeadersReceived_t`, `HTTPRequestDataReceived_t`.
- **Dependencies:** `isteamclient.h`, `steamhttpenums.h`.
- **Integration role:** Unified HTTP requests inside Steam runtime, including offline-cache behavior and SSL verification settings.
- **Risks:** Must release request handles; streaming vs non-streaming body retrieval APIs are mutually specific.
- **Study notes:** Wrap requests in RAII-like lifecycle helpers to guarantee `ReleaseHTTPRequest` on all paths.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteaminventory.h`
- **Purpose:** Steam Inventory async query/mutation/auth serialization API.
- **Important symbols/config:** `ISteamInventory`, `SteamItemInstanceID_t`, `SteamItemDef_t`, `SteamInventoryResult_t`, `STEAMINVENTORY_INTERFACE_V001`, result/update callbacks.
- **Dependencies:** `isteamclient.h`; callback/result patterns.
- **Integration role:** Supports inventory snapshots, secure serialized proofs, item grants/consumption/exchange/trade, and definition metadata reads.
- **Risks:** High abuse potential for insecure APIs (`GenerateItems`) if not restricted server-side; result handle lifecycle is mandatory.
- **Study notes:** Track `GetResultStatus` and destroy every result handle; separate trusted vs prototype-only operations.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteammasterserverupdater.h`
- **Purpose:** Explicitly deprecated/removed.
- **Important symbols/config:** Single `#error "This file isn't used any more"`.
- **Dependencies:** None by design.
- **Integration role:** Guardrail to prevent accidental legacy inclusion.
- **Risks:** Any include of this header hard-fails compilation.
- **Study notes:** Use `ISteamGameServer` heartbeat/updater paths instead.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteammatchmaking.h`
- **Purpose:** Lobby APIs plus server-list querying interfaces/callback contracts.
- **Important symbols/config:** `ISteamMatchmaking`, `ISteamMatchmakingServers`, `SteamMatchMaking009`, lobby/search enums and callback structs.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, `matchmakingtypes.h`, `isteamclient.h`, `isteamfriends.h`.
- **Integration role:** Client-side favorites/history and full lobby lifecycle (create/join/data/chat/ownership), plus direct server browser queries.
- **Risks:** Heavy async flow; callback object lifetime management is critical for server-list query interfaces.
- **Study notes:** For server queries, explicitly cancel/release handles before destroying callback handlers to avoid use-after-free.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteammusic.h`
- **Purpose:** Control/query Steam client music playback state.
- **Important symbols/config:** `ISteamMusic`, `AudioPlayback_Status`, interface `STEAMMUSIC_INTERFACE_VERSION001`, callbacks for playback/volume change.
- **Dependencies:** `isteamclient.h`.
- **Integration role:** Lightweight media control bridge from game to Steam music subsystem.
- **Risks:** Feature availability is runtime-dependent (`BIsEnabled`/`BIsPlaying` gating).
- **Study notes:** Poll status defensively and tolerate no-op behavior when music subsystem is unavailable.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteammusicremote.h`
- **Purpose:** Expose an external music player as a controllable Steam music remote.
- **Important symbols/config:** `ISteamMusicRemote`, name/icon limits, `STEAMMUSICREMOTE_INTERFACE_VERSION001`, activation/playback/queue/playlist callbacks.
- **Dependencies:** `isteamclient.h`, `isteammusic.h`.
- **Integration role:** Bi-directional integration where Steam UI controls third-party player state.
- **Risks:** Multiple callback IDs use `k_iSteamMusicCallbacks` instead of remote callback base, which is easy to mis-handle in dispatch logic.
- **Study notes:** Build strict callback-ID map tests; verify expected callback domain per event in runtime traces.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamnetworking.h`
- **Purpose:** Legacy Steam P2P and socket-style networking API.
- **Important symbols/config:** `ISteamNetworking`, `EP2PSend`, `P2PSessionState_t`, socket handles/types, `SteamNetworking005`, P2P/socket callbacks.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, callback packing macros from `isteamclient.h`.
- **Integration role:** NAT traversal/relay packet transport and older listen/connect abstractions.
- **Risks:** Legacy API with nuanced reliability/MTU constraints; channel/session management mistakes can leak resources or drop data.
- **Study notes:** Prefer higher-level modern networking where possible; if used, codify packet size/reliability policy per channel.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamps3overlayrenderer.h`
- **Purpose:** PS3-specific overlay rendering host contract between game and Steam overlay.
- **Important symbols/config:** `ISteamPS3OverlayRenderHost`, `ISteamPS3OverlayRender`, color component macros, gradient enum.
- **Dependencies:** `cell/pad.h` (PS3 input type), platform-specific build context.
- **Integration role:** Game supplies texture/render primitives and pad input feed so Steam overlay can render/consume input.
- **Risks:** Non-portable platform dependency; incorrect input-consumption handling can break game controls when overlay active.
- **Study notes:** Relevant only for PS3 builds; safe to isolate behind platform guards in cross-platform code.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamremotestorage.h`
- **Purpose:** Steam Cloud file APIs plus legacy Workshop/UGC publish/subscribe surface.
- **Important symbols/config:** `ISteamRemoteStorage`, file/UGC/published handle types, platform flags, many workshop enums, interface `STEAMREMOTESTORAGE_INTERFACE_VERSION014`, broad callback set.
- **Dependencies:** `isteamclient.h`; relies on compile-time assert macros from it.
- **Integration role:** Local-cloud sync, async read/write/share, UGC download/read, and extensive Workshop item management.
- **Risks:** Very large API with mixed sync/async calls; file size/chunk constraints and callback volume require careful lifecycle handling.
- **Study notes:** Start with core cloud file ops first; treat Workshop flows as separate subsystem due to complexity.

### `sources/gaming/proton/lsteamclient/steamworks_sdk_138a/isteamscreenshots.h`
- **Purpose:** Add/tag screenshots in user library and optionally hook screenshot capture flow.
- **Important symbols/config:** `ISteamScreenshots`, `ScreenshotHandle`, VR screenshot enum, interface `STEAMSCREENSHOTS_INTERFACE_VERSION003`, callbacks `ScreenshotReady_t`/`ScreenshotRequested_t`.
- **Dependencies:** `isteamclient.h` (includes `PublishedFileId_t` usage context).
- **Integration role:** Lets game submit raw or file-based screenshots, metadata tags, and VR variants.
- **Risks:** Hook mode transfers responsibility to game; missed handling of `ScreenshotRequested_t` means no screenshot captured.
- **Study notes:** Validate thumbnail constraints and ensure non-blocking capture path when hooks are enabled.

