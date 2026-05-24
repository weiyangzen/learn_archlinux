# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_116/steamhttpenums.h

Source group: `group-018008-2a55298e4433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/steamhttpenums.h`

- **Purpose**: Declares shared HTTP enums for Steam client/server/UI code: request method type and response status codes.
- **Important symbols/config**:
  - `EHTTPMethod`: only `Invalid`, `GET`, `HEAD`, `POST` are enabled.
  - `EHTTPStatusCode`: explicit numeric mapping for common 1xx/2xx/3xx/4xx/5xx HTTP codes.
  - ABI warning in comments: method enum values must not be renumbered.
- **Dependencies**:
  - No external includes; depends on C/C++ enum semantics and platform macro `_WIN32` for `#pragma once`.
  - References RFC2616 terminology in comments.
- **Integration role**:
  - Contract layer for Steam HTTP APIs, ensuring numeric consistency between caller/callee and likely across IPC/network boundaries.
- **Risks**:
  - Method support is intentionally narrow (no PUT/DELETE/etc.), so callers may assume unsupported verbs exist.
  - Spec references are legacy (RFC2616 era); newer status/method conventions are not represented.
  - Any enum value change is a compatibility break.
- **Study notes**:
  - Trace usages in Steam HTTP API wrappers/callbacks to confirm which statuses are handled vs. passed through.
  - Check whether unsupported methods are rejected at compile-time or runtime.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/steamps3params.h`

- **Purpose**: Defines PS3-specific initialization and memory-allocation parameter structs for loading `steam_api_ps3.prx`.
- **Important symbols/config**:
  - Size constants: `STEAM_PS3_PATH_MAX`, `...SERVICE_ID_MAX`, `...LANGUAGE_MAX`, etc.
  - `SteamPS3Params_t`: app ID, install/cache/data paths, NP identifiers, Steam language, region code, TTY config, subsystem init flags.
  - Nested init blocks: `Ps3netInit_t`, `Ps3jpgInit_t`, `Ps3pngInit_t`, `Ps3sysutilUserInfo_t`.
  - `SteamPS3Memory_t`: allocator hooks (`malloc/realloc/free/usable_size`) and `m_bSingleAllocation` (one 6MB block strategy).
- **Dependencies**:
  - Requires basic types (`uint32`, `size_t`, `bool`) from other headers/toolchain.
  - Semantics depend on PS3 SDK/runtime concepts (NP IDs, `SYS_TTYP*`, PRX loading).
- **Integration role**:
  - Host game populates this struct as a bootstrap contract so Steam runtime can locate storage, identify PSN context, and optionally delegate memory/system init behavior.
- **Risks**:
  - Fixed-size C strings: truncation/termination mistakes can corrupt config interpretation.
  - ABI fragility: no explicit struct version field; layout changes would break loader/runtime expectations.
  - Function pointer mismatch/calling convention issues can cause allocator crashes.
  - Platform-legacy path (PS3) likely under-tested in modern Proton-focused workflows.
- **Study notes**:
  - Verify actual loader callsite for required/optional fields and zero-init expectations.
  - Confirm whether subsystem `m_bNeedInit` flags are honored independently or have ordering constraints.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116/steamtypes.h`

- **Purpose**: Central Steamworks primitive/type-definition header for cross-platform integer sizes and shared ID typedefs/constants.
- **Important symbols/config**:
  - Primitive aliases: `int8/uint8/.../uint64`, pointer-sized `intp/uintp`.
  - Platform/compiler gates: `_WIN32`, `__GNUC__`, `X64BITS`, `_PS3` -> `VALVE_BIG_ENDIAN`, optional `POSIX` define.
  - Core IDs/constants: `GID_t`, `JobID_t`, `TxnID_t`, `AppId_t`, `DepotId_t`, `PackageId_t`, `SteamAPICall_t`, invalid/nil sentinel constants.
  - `RTime32` as 32-bit Unix time.
- **Dependencies**:
  - Relies on compiler/platform predefined macros; avoids `<stdint.h>` in favor of SDK-local typedefs.
  - Interacts with external headers via `WCHARTYPES_H` guard behavior.
- **Integration role**:
  - Foundational ABI header used across Steamworks interfaces/messages; keeps serialized/int-based protocol fields stable.
- **Risks**:
  - “Baked into client messages/interfaces” types mean any width/value change is wire/ABI breaking.
  - Legacy macro/type strategy can conflict with modern system headers or alternate typedef providers.
  - `RTime32` has 32-bit horizon limits (2038-class concerns depending on signed/usage assumptions).
- **Study notes**:
  - Prioritize tracing where each sentinel (`k_uAppIdInvalid`, `k_GIDNil`, etc.) is semantically distinct vs. interchangeable.
  - Confirm compilation behavior on modern toolchains where `POSIX`/endianness macros may already be set externally.

