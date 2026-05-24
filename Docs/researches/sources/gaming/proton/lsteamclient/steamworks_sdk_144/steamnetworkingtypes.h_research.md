# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_144/steamnetworkingtypes.h

Source group: `group-018113-3ceaa73116bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `steamnetworkingtypes.h`
**Purpose**
- Core SteamNetworkingSockets type/constant header for identities, addresses, connection states, message structs, send flags, ping location, config enums, and debug output contracts.

**Important symbols/configuration**
- Build/config macros: `STEAMNETWORKINGSOCKETS_STEAM`, optional `STEAMNETWORKINGSOCKETS_STATIC_LINK`, `STEAMNETWORKINGSOCKETS_ENABLE_SDR`, required callback packing (`VALVE_CALLBACK_PACK_SMALL|LARGE`).
- Handles/types: `HSteamNetConnection`, `HSteamListenSocket`, `SteamNetworkingMicroseconds`, `SteamNetworkingPOPID`.
- Identity/address: `ESteamNetworkingIdentityType`, `SteamNetworkingIPAddr`, `SteamNetworkingIdentity`.
- Connection lifecycle: `ESteamNetworkingConnectionState`, `ESteamNetConnectionEnd`.
- Runtime status/message surfaces: `SteamNetConnectionInfo_t`, `SteamNetworkingQuickConnectionStatus`, `SteamNetworkingMessage_t`.
- Send semantics flags: `k_nSteamNetworkingSend_*` (reliable/unreliable, Nagle, delay/drop behavior).
- Config model: `ESteamNetworkingConfigScope`, `ESteamNetworkingConfigDataType`, `ESteamNetworkingConfigValue`, `ESteamNetworkingGetConfigValueResult`.
- POP helpers: `CalculateSteamNetworkingPOPIDFromString`, `GetSteamNetworkingLocationPOPStringFromID`.

**Dependencies**
- Includes `string.h` and `steam_api_common.h`; relies on Steam basic types (`uint32`, `CSteamID`, etc.) and packing macros defined elsewhere.
- ABI-sensitive structs/functions (packed structs, function pointers in message type).

**Integration role**
- Shared ABI/API contract between client code and Steam networking implementation.
- Defines how higher-level code interprets connection state, close reasons, telemetry, and message ownership/release.

**Risks**
- Packing/endian/host-byte-order assumptions are easy integration footguns (`m_port` host order, IPv4-mapped IPv6 representation).
- Many methods are declared but inline bodies are commented out; behavior depends on external implementation path.
- Flag misuse (`NoDelay` on reliable, aggressive `NoNagle`) can cause drops/perf regressions.
- Debug/testing config values (fake loss/lag/reorder) can leak into production if not isolated.

**Study notes**
- Track full state machine transitions (`Connecting`/`FindingRoute`/`Connected` vs internal negative states).
- Memorize close-code ranges (1xxx app normal, 2xxx app exceptional, 3xxx local, 4xxx remote, 5xxx misc).
- Confirm which branch/library provides actual `ToString/ParseString` implementations for identity/IP.

---

## `steamps3params.h`
**Purpose**
- Defines PS3-specific initialization and memory allocation parameter structs for loading Steam PS3 runtime (`steam_api_ps3.prx`).

**Important symbols/configuration**
- Size/version constants: `STEAM_PS3_*_MAX`, `STEAM_PS3_CURRENT_PARAMS_VER`.
- Main init struct: `SteamPS3Params_t` with app ID, install/cache/game-data paths, NP service/communication IDs/signature, language, region code, TTY input thread config, subsystem init toggles, `m_bIncludeNewsPage`.
- Memory hooks: `SteamPS3Memory_t` with `malloc/realloc/free/usable_size` callbacks and single-allocation mode.
- Magic constants: `STEAMPS3_MALLOC_INUSE`, `STEAMPS3_MALLOC_SYSTEM`, `STEAMPS3_MALLOC_OK`.

**Dependencies**
- Uses `uint32`, `size_t` from shared Steam/base type headers.
- Assumes PS3 platform APIs/types for net/jpg/png/sysutil initialization semantics.

**Integration role**
- Platform bootstrap contract: caller populates this struct before PRX load, controlling filesystem paths, locale/region identity, and subsystem setup strategy.
- Custom allocator bridge lets Steam runtime integrate with title memory policy.

**Risks**
- Incorrect `m_unVersion` or non-null-terminated language/region/service strings can break startup.
- Path limits are fixed; truncation/overflow handling must be explicit in caller code.
- Wrong allocator function pointers or inconsistent `usable_size` semantics risk heap corruption.
- `m_cSteamInputTTY` misconfiguration may disable diagnostic console features.

**Study notes**
- Validate all string fields against exact max sizes and required terminators.
- Confirm expected ownership/lifetime for `m_sysNetInitInfo.m_pMemory`.
- Treat as legacy/platform-specific API surface (PS3-only, likely frozen).

---

## `steamtypes.h`
**Purpose**
- Foundational Steam scalar typedef and ID-type header used across the SDK for ABI-stable integer sizes and canonical ID aliases/constants.

**Important symbols/configuration**
- Calling convention: `S_CALLTYPE`.
- Platform/type setup: `POSIX` inference on GCC, `X64BITS`, optional `VALVE_BIG_ENDIAN` on `_PS3`.
- Core fixed-width aliases: `int8/16/32/64`, `uint8/16/32/64`, pointer-sized `intp/uintp`, `lint64/ulint64`.
- Clang annotation macros for API generation (`STEAM_METHOD_DESC`, `STEAM_OUT_*`, `STEAM_CALL_RESULT`, etc.).
- Key IDs/constants: `GID_t`, `JobID_t`, `TxnID_t`, `AppId_t`, `DepotId_t`, `PackageId_t`, `BundleId_t`, `ManifestId_t`, `SteamAPICall_t`, plus invalid sentinel constants.

**Dependencies**
- No includes here; expects compiler/platform predefined macros and consumers that include this early.
- Widely depended-on by nearly all Steam headers.

**Integration role**
- Guarantees cross-module type compatibility and stable wire/interface-sized identifiers.
- Provides semantic typedefs so APIs communicate intent while preserving binary layout.

**Risks**
- Duplicate `uint8` typedef appears (guarded and unguarded); benign in typical builds but indicates legacy layering.
- Compiler/platform macro mismatches can produce ABI drift (notably pointer-size types).
- Sentinel misuse (`0`, `0xFFFFFFFF`, `k_GIDNil`) can cause logic bugs if mixed across ID domains.

**Study notes**
- Keep a map of each ID domain and its invalid value; they are not uniform.
- For bindings/FFI, prioritize this file first to align exact integer widths and calling convention.

---

## `steamuniverse.h`
**Purpose**
- Defines `EUniverse`, the enum for selecting Steam backend universe (public/beta/internal/dev).

**Important symbols/configuration**
- `EUniverse` values: `k_EUniverseInvalid`, `k_EUniversePublic`, `k_EUniverseBeta`, `k_EUniverseInternal`, `k_EUniverseDev`, `k_EUniverseMax`.

**Dependencies**
- Standalone enum header; minimal compile dependency.

**Integration role**
- Used wherever environment routing/identity needs to distinguish production vs non-production Steam instances.

**Risks**
- Hardcoded integer assumptions in external code can break if enum evolves.
- Using non-public universes in production paths can misroute auth/services.

**Study notes**
- Treat as environment selector metadata; ensure config paths expose this safely (especially test/dev builds).

