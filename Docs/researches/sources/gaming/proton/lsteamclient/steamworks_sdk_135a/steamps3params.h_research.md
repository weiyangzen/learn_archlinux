# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_135a/steamps3params.h

Source group: `group-018076-0df8f58e476d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `steamhttpenums.h`
- **Purpose:** Defines stable HTTP-related enums shared across Steam client/server/UI code: request methods and response status codes.
- **Important symbols/config:**
  - `enum EHTTPMethod`: `GET`, `HEAD`, `POST`, `PUT`, `DELETE`, `OPTIONS`; comment says values are API-facing and must not be renumbered.
  - `enum EHTTPStatusCode`: explicit numeric mappings for common HTTP codes plus Valve-specific sentinels:
    - `k_EHTTPStatusCodeInvalid = 0`
    - `k_EHTTPStatusCode4xxUnknown = 418` (repurposes RFC-reserved `418`)
    - `k_EHTTPStatusCode5xxUnknown = 599`
    - Includes `429 TooManyRequests`.
- **Dependencies:** No includes; relies only on C/C++ enum support and platform guard (`#ifdef _WIN32`).
- **Integration role:** Canonical protocol constants for API boundaries/serialization/logging where numeric compatibility matters.
- **Risks:**
  - Renumbering/reordering breaks wire/API compatibility.
  - Using `418` as “unknown 4xx” can clash with systems that treat `418` literally.
  - Header references RFC2616; modern HTTP specs evolved, so semantic drift is possible.
- **Study notes:** Treat enum values as ABI contracts; audit callsites for assumptions about unsupported methods and custom unknown-code handling.

## `steamps3params.h`
- **Purpose:** Declares PS3-specific initialization and memory-allocation parameter structs for loading `steam_api_ps3.prx`.
- **Important symbols/config:**
  - Size/version macros: `STEAM_PS3_*_MAX`, `STEAM_PS3_CURRENT_PARAMS_VER = 2`.
  - `SteamPS3Params_t`:
    - `m_unVersion` must be set.
    - Paths: installation/cache/game data buffers.
    - NP identifiers/signature fields.
    - `m_rgchSteamLanguage`, `m_rgchRegionCode` (documented allowed values).
    - `m_cSteamInputTTY` controls Steam console input thread behavior.
    - Nested init toggles: `Ps3netInit_t`, `Ps3jpgInit_t`, `Ps3pngInit_t`, `Ps3sysutilUserInfo_t`.
    - `m_bIncludeNewsPage`.
  - `SteamPS3Memory_t`:
    - `m_bSingleAllocation` (single 6MB block vs per-allocation malloc).
    - Required allocator function pointers: malloc/realloc/free/usable_size.
  - Memory-state constants: `STEAMPS3_MALLOC_INUSE`, `STEAMPS3_MALLOC_SYSTEM`, `STEAMPS3_MALLOC_OK`.
- **Dependencies:** Uses `uint32`, `size_t`, `bool`; expects foundational types from other SDK headers/standard headers.
- **Integration role:** Boot-time contract between game/runtime and Steam PS3 PRX; controls filesystem paths, locale/region identity, subsystem init ownership, and allocator hooks.
- **Risks:**
  - Incorrect `m_unVersion` or non-terminated strings can cause init failure/undefined behavior.
  - Buffer-size misuse on fixed char arrays.
  - Wrong allocator callbacks or memory flags can destabilize runtime allocation behavior.
  - Platform-obsolete surface (PS3), likely lightly tested in modern toolchains.
- **Study notes:** Verify caller-side zeroing/termination strategy and ownership of `m_bNeedInit` toggles; map exact required include chain for `uint32/size_t/bool`.

## `steamtypes.h`
- **Purpose:** Central Steam SDK primitive/type alias header for cross-platform integer/pointer widths, annotation macros, and core ID typedefs/constants.
- **Important symbols/config:**
  - Calling convention: `S_CALLTYPE __cdecl`.
  - Platform/compiler gates:
    - GCC version check for non-`POSIX`.
    - `X64BITS` detection via `__x86_64__`/`_WIN64`.
    - `VALVE_BIG_ENDIAN` auto-set on `_PS3`.
  - Fixed-width aliases (`uint8/int8/.../uint64`) plus pointer-sized `intp/uintp`.
  - Clang annotation macro family: `METHOD_DESC`, `OUT_ARRAY_COUNT`, `BUFFER_COUNT`, etc.
  - Core IDs and invalid sentinels:
    - `GID_t`, `JobID_t`, `TxnID_t`, `AppId_t`, `DepotId_t`, `ManifestId_t`, etc.
    - Notable constants: `k_GIDNil`, `k_uAppIdInvalid = 0`, `k_uAPICallInvalid = 0`.
- **Dependencies:** No direct includes; assumes compiler-provided integer base types and possible preexisting macro/type definitions (`WCHARTYPES_H`, `_WIN32`, `_PS3`, `__clang__`).
- **Integration role:** Foundational ABI layer used by most Steam headers; keeps message/interface field sizes stable across compilers/architectures.
- **Risks:**
  - Duplicate `typedef unsigned char uint8;` appears twice; usually harmless but signals legacy layering.
  - Width assumptions for `long`/`long long` across non-Windows targets can be fragile.
  - “Baked into client messages/interfaces” comments indicate high breakage risk if typedefs change.
- **Study notes:** Treat this as a compatibility-critical header; any modernization should preserve exact sizes/alignment and serialized numeric semantics.

## `steamuniverse.h`
- **Purpose:** Defines Steam deployment “universe” identifiers (public/beta/internal/dev).
- **Important symbols/config:**
  - `enum EUniverse`:
    - `Invalid=0`, `Public=1`, `Beta=2`, `Internal=3`, `Dev=4`, `Max`.
    - Comment notes legacy `RC` universe removed.
- **Dependencies:** None beyond basic enum support and optional `_WIN32` pragma.
- **Integration role:** Environment routing/partition key for selecting isolated Steam backend domains.
- **Risks:**
  - Treating `k_EUniverseMax` as a real value instead of bound/sentinel.
  - Hardcoded numeric assumptions in external tools if enum order changes.
- **Study notes:** Check downstream parsing/config layers for universe-to-endpoint mapping and sentinel handling (`Invalid`, `Max`).

