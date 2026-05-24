# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_149/steamnetworkingtypes.h

Source group: `group-018133-c4a72ffa821b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_149/steamnetworkingtypes.h`

- **Purpose:** Core SteamNetworkingSockets type/contracts header: connection handles, endpoint identity/address types, connection state machine, close reason taxonomy, message container, send flags, ping/location types, config enums, debug callback types, and POP (relay location) helpers.
- **Important symbols/configuration:**  
  `HSteamNetConnection`, `HSteamListenSocket`, `HSteamNetPollGroup`; `SteamNetworkingIPAddr`; `SteamNetworkingIdentity`; `SteamNetConnectionInfo_t`; `SteamNetworkingQuickConnectionStatus`; `SteamNetworkingMessage_t`; send flags (`k_nSteamNetworkingSend_*`); config enums (`ESteamNetworkingConfigScope`, `ESteamNetworkingConfigDataType`, `ESteamNetworkingConfigValue`); connection lifecycle (`ESteamNetworkingConnectionState`); termination codes (`ESteamNetConnectionEnd`); debug levels (`ESteamNetworkingSocketsDebugOutputType`).
- **Build/ABI constraints:** Requires one of `VALVE_CALLBACK_PACK_SMALL` or `VALVE_CALLBACK_PACK_LARGE`; uses explicit `#pragma pack` regions and packed structs. Compile-time feature defines set Steam/SDR behavior (`STEAMNETWORKINGSOCKETS_STEAM`, `_STEAMCLIENT`, `_ENABLE_SDR`).
- **Dependencies:** `steam_api_common.h`, `<stdint.h>`, `<string.h>`; relies on Steam SDK primitive types and `CSteamID`. Some inline adapters are gated by `API_GEN` and static-link conditions.
- **Integration role:** Foundational ABI surface shared by client/networking interfaces; other headers/APIs consume these structs/enums for callbacks, connection management, diagnostics, and runtime tuning.
- **Risks/footguns:** ABI break risk if packing/macros mismatch across translation units; many config values are “dev/debug” and unsafe for user exposure in production; send-flag misuse (e.g., unreliable + delay semantics) can cause silent drops; identity/address parsing and unknown identity-type forwarding require careful validation paths.
- **Study notes:** Read this alongside `ISteamNetworkingSockets`/`ISteamNetworkingUtils` declarations to map each type to call sites; keep a quick reference of state transitions and `3xxx/4xxx/5xxx` end-code ranges for debugging.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_149/steamps3params.h`

- **Purpose:** Defines PS3-specific initialization/config payloads for loading `steam_api_ps3.prx`, plus optional memory-allocation hook contract.
- **Important symbols/configuration:**  
  `SteamPS3Params_t` with versioned layout (`STEAM_PS3_CURRENT_PARAMS_VER`), app ID, install/cache/data paths, NP IDs/signature, Steam language, region code (`SCEA/SCEE/SCEJ`), optional subsystem init toggles (`Ps3netInit_t`, `Ps3jpgInit_t`, `Ps3pngInit_t`, `Ps3sysutilUserInfo_t`), TTY console input control, news-page toggle.  
  `SteamPS3Memory_t` exposes allocator function pointers and single-allocation mode.
- **Dependencies:** Uses `uint32`, `size_t`, function pointers from SDK/C runtime context; standalone otherwise.
- **Integration role:** Platform bootstrap boundary between game runtime and Steam PS3 runtime module; centralizes all platform service initialization choices and memory ownership behavior.
- **Risks/footguns:** Fixed-size char buffers demand strict null-termination and bounds handling; incorrect `m_unVersion` or path/service IDs can hard-fail init; allocator hooks must be fully compatible and thread-safe if Steam uses them globally.
- **Study notes:** Treat this as legacy/platform-specific ABI: verify exact struct size/alignment expectations when interfacing with binary PRX loader.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_149/steamtypes.h`

- **Purpose:** Canonical Steam SDK primitive/type alias header for cross-platform integer widths, pointer-sized ints, API annotation macros, and many globally used Steam ID typedefs/constants.
- **Important symbols/configuration:**  
  Base numeric typedefs (`int8..uint64`, `intp/uintp`), architecture/endian detection (`X64BITS`, `VALVE_BIG_ENDIAN`), annotation macros (`STEAM_CLANG_ATTR`, `STEAM_OUT_*`, `STEAM_CALL_RESULT`, etc.), domain IDs (`AppId_t`, `DepotId_t`, `PackageId_t`, `SteamAPICall_t`, etc.), `SteamIPAddress_t` + `ESteamIPType`.
- **Dependencies:** Compiler/OS preprocessor environment (`_WIN32`, `__GNUC__`, `__aarch64__`, `_PS3`); designed to be included broadly.
- **Integration role:** Shared base layer for almost every other Steam SDK header; enforces consistent ABI-visible primitive sizes and semantic ID aliases across modules.
- **Risks/footguns:** Any divergence from these typedef sizes breaks binary compatibility; `SteamIPAddress_t` helper methods in this snapshot are stub-like (`return {}` / `IsSet() -> true`) and should not be assumed functional unless implemented elsewhere or replaced at link/runtime boundary.
- **Study notes:** When reviewing higher-level headers, resolve all ID types back here to understand wire/storage width and sentinel values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_149/steamuniverse.h`

- **Purpose:** Defines Steam environment partition enum (`EUniverse`) for selecting logical backend universe (public/beta/internal/dev).
- **Important symbols/configuration:** `k_EUniversePublic`, `k_EUniverseBeta`, `k_EUniverseInternal`, `k_EUniverseDev`, plus invalid/max sentinels.
- **Dependencies:** None beyond standard preprocessor guards.
- **Integration role:** Lightweight shared enum used by account/session/environment-sensitive logic across Steam APIs.
- **Risks/footguns:** Treat as protocol/config enum; hardcoding assumptions about universe values outside this set can cause environment-routing mistakes.
- **Study notes:** Useful as a quick discriminator when tracing code paths that behave differently between production and test infrastructures.

