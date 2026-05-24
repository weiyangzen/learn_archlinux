# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_135/steamps3params.h

Source group: `group-018073-453e4c9342b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `steamhttpenums.h`

**Purpose**
- Defines shared HTTP method and HTTP status code enums for Steam client/server/UI code.
- Acts as ABI-facing constants for Steam HTTP API calls.

**Important symbols / configuration**
- `EHTTPMethod`: `Invalid, GET, HEAD, POST, PUT, DELETE, OPTIONS`.
- Explicit warning: do not renumber existing enum values (implies wire/API compatibility).
- `EHTTPStatusCode`: maps many RFC2616-style codes plus Steam-specific sentinels:
- `k_EHTTPStatusCodeInvalid = 0`
- `k_EHTTPStatusCode4xxUnknown = 418` (repurposed reserved code)
- `k_EHTTPStatusCode5xxUnknown = 599`
- Includes `429 TooManyRequests`.

**Dependencies**
- No external includes; only preprocessor guards and `_WIN32` `#pragma once`.
- Depends conceptually on HTTP semantics (RFC2616-era naming/comments).

**Integration role**
- Canonical enum source consumed by code that builds requests and interprets responses.
- Prevents magic numbers in transport/UI layers.

**Risks**
- Enum value changes would break compatibility.
- Uses RFC2616 framing and repurposes `418`; behavior may diverge from stricter HTTP stacks.
- Missing newer methods/statuses can cause fallback paths (`Unknown`) instead of explicit handling.

**Study notes**
- Track where `4xxUnknown/5xxUnknown` are mapped to user-visible errors.
- Verify whether unsupported methods are blocked at compile time or runtime.

---

## `steamps3params.h`

**Purpose**
- Defines PS3-specific initialization and memory-allocation contract for loading `steam_api_ps3.prx`.

**Important symbols / configuration**
- Size/version macros:
- `STEAM_PS3_PATH_MAX 1055`, `..._SERVICE_ID_MAX 32`, `..._LANGUAGE_MAX 64`, `STEAM_PS3_CURRENT_PARAMS_VER 2`.
- `SteamPS3Params_t`:
- Must set `m_unVersion` and `m_nAppId`.
- Requires multiple path buffers (`InstallationPath`, `SystemCache`, `GameData`).
- NP identifiers/signature fields.
- Language/region strings (zero-terminated, constrained values noted in comments).
- Optional subsystem init toggles: `Ps3netInit_t`, `Ps3jpgInit_t`, `Ps3pngInit_t`, `Ps3sysutilUserInfo_t`.
- `m_cSteamInputTTY` controls Steam console-input thread creation.
- `m_bIncludeNewsPage` feature toggle.
- `SteamPS3Memory_t`:
- `m_bSingleAllocation` mode (single 6MB block vs per-allocation malloc).
- Required allocator function pointers: `malloc/realloc/free/usable_size`.
- Allocation state constants: `STEAMPS3_MALLOC_*`.

**Dependencies**
- Requires fixed-width integer types (`uint32`) and `size_t` availability from surrounding include order/toolchain.
- Tied to PS3 runtime/system libraries and PRX loading flow.

**Integration role**
- Core bootstrapping ABI between game runtime and Steam PS3 runtime.
- Also provides custom memory backend hook for platform-constrained environments.

**Risks**
- Struct layout/version mismatch can hard-fail initialization.
- Non-terminated strings or overlong values risk undefined behavior.
- Incorrect allocator hooks can corrupt Steam runtime memory handling.
- Platform is legacy; maintenance/testing coverage may be low.

**Study notes**
- Confirm packing/alignment assumptions across compilers.
- Identify call site that populates `SteamPS3Params_t` and validates `m_unVersion`.

---

## `steamtypes.h`

**Purpose**
- Central Steamworks primitive type definitions and shared ID typedef/constants for cross-platform ABI stability.

**Important symbols / configuration**
- Calling convention: `S_CALLTYPE __cdecl`.
- Platform/compiler normalization:
- Defines `POSIX` under GCC non-POSIX builds.
- `X64BITS` from architecture macros.
- `VALVE_BIG_ENDIAN` auto-set for `_PS3`.
- Core integer/pointer typedefs for Windows vs non-Windows:
- `int16/32/64`, `uint16/32/64`, `intp/uintp`, `lint64/ulint64`.
- Clang annotation macros for API metadata (`METHOD_DESC`, `OUT_ARRAY_COUNT`, etc.).
- Shared IDs/constants:
- `GID_t`, `JobID_t`, `TxnID_t`, `AppId_t`, `DepotId_t`, `PackageId_t`, `BundleId_t`, `ManifestId_t`, etc.
- Invalid/nil sentinels (`k_GIDNil`, `k_uAppIdInvalid`, `k_uAPICallInvalid`, ...).
- `RTime32` defined as Unix-time-like `uint32`.

**Dependencies**
- No headers included directly; assumes compiler built-ins and prior type environment are compatible.
- Many downstream headers rely on these typedefs.

**Integration role**
- Foundational compatibility layer across Steamworks SDK headers and message interfaces.
- Encodes “baked into client messages” constraints for wire/storage formats.

**Risks**
- Any type-width or signedness drift breaks ABI/protocol compatibility.
- Duplicate `uint8` typedef appears (guarded once, then unguarded later), potentially fragile in mixed include contexts.
- `RTime32` has 32-bit horizon limits; future overflow considerations.

**Study notes**
- Treat this file as ABI-critical: changes should be effectively frozen.
- Audit consumers that serialize these typedefs to ensure exact-width persistence.

---

## `steamuniverse.h`

**Purpose**
- Defines Steam deployment “universe” identifiers (public/beta/internal/dev).

**Important symbols / configuration**
- `EUniverse` values:
- `Invalid=0`, `Public=1`, `Beta=2`, `Internal=3`, `Dev=4`, `Max`.
- Comment notes removed `RC` universe.

**Dependencies**
- Standalone enum header with standard include guards.

**Integration role**
- Environment selector used by auth, routing, and service-targeting logic across Steam systems.

**Risks**
- Mis-targeted universe value can direct clients to wrong backend environment.
- Enum extension must preserve existing numeric assignments for compatibility.

**Study notes**
- Locate where `EUniverse` is sourced (config/launch/auth) and whether invalid/default handling is strict.

