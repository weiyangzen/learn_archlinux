# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_122/steamencryptedappticket.h

Source group: `group-018026-f7229f50bda5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_122/steamclientpublic.h`

**Purpose**
- Core public ABI surface for Steam client integration: result/error enums, identity/account models, app/game identifiers, and a few callback/function-pointer contracts.
- Designed as a mostly self-contained portability header (depends primarily on `steamtypes.h`).

**Important symbols / configuration**
- Large status enums: `EResult`, `EVoiceResult`, `EDenyReason`, `EBeginAuthSessionResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`.
- Identity domain enums/flags: `EUniverse`, `EAccountType`, `EChatSteamIDInstanceFlags`, app-related enums (`EAppType`, release/ownership flags).
- `CSteamID`:
  - 64-bit packed union with bitfields (`AccountID` 32b, instance 20b, type 4b, universe 8b).
  - Constructors/setters for canonical Steam3 ID forms, conversion helpers, validity checks, and account-type predicates.
  - Compile-time endian branch (`VALVE_BIG_ENDIAN`) affects bitfield layout.
- `CGameID`:
  - 64-bit packed game/app/mod/shortcut/P2P identifier with type-tagged bitfields.
  - Optional constructors gated by `CHECKSUM_CRC_H` (CRC-based synthetic IDs).
- Constants/macros:
  - Instance masks/flags, special sentinel SteamIDs (`k_steamIDNil`, `k_steamIDLanModeGS`, etc.), query-port sentinels, breakpad callback handle types.

**Dependencies**
- Direct: `steamtypes.h`.
- Conditional: `INCLUDED_STEAM_COMMON_STEAMCOMMON_H`, `CHECKSUM_CRC_H`, `VSTFILEID_H`, `STEAM`, `_SERVER`, `Assert`, `VALVE_BIG_ENDIAN`.
- ABI-affecting pragmas: `#pragma pack(push,1)` around `CSteamID`/`CGameID`.

**Integration role**
- Foundational type contract reused across Steamworks APIs and callback payload interpretation.
- Serves as compatibility boundary for client/server/account/auth logic in Proton’s `lsteamclient` shim context.

**Risks**
- Typoed legacy enum name `EAppOwernshipFlags` is part of API surface; “fixing” spelling would break compatibility.
- Bitfield + packing + endianness assumptions are fragile across compilers/ABIs.
- Sentinel IDs/macros can be misused as real identities if callers skip `IsValid()`.
- Conditional methods mean feature availability differs by compile environment.

**Study notes**
- Treat enum numeric values as stable protocol constants; do not renumber.
- Validate all inbound `CSteamID` values with `IsValid()` before trust.
- For portability work, verify struct/union layout with static assertions in target toolchains.


## `sources/gaming/proton/lsteamclient/steamworks_sdk_122/steamencryptedappticket.h`

**Purpose**
- Public utility API for decrypting and inspecting encrypted app tickets returned by `ISteamUser` ticket calls.

**Important symbols / configuration**
- `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`.
- Decrypt/inspect functions:
  - `SteamEncryptedAppTicket_BDecryptTicket`
  - App binding, issue time, SteamID, AppID accessors
  - Ownership/VAC checks
  - User variable-data accessor.

**Dependencies**
- Includes `steam_api.h`; types used include `uint8`, `uint32`, `AppId_t`, `RTime32`, `CSteamID`, `S_API`.

**Integration role**
- Post-authentication verification path for titles/services needing offline or server-side ticket introspection.

**Risks**
- Caller-managed buffers (`rgubTicketDecrypted`, `pcubTicketDecrypted`) are error-prone.
- Key length is fixed; wrong key size/material yields decrypt failure.
- Accessors are only valid after successful decrypt; misuse can cause invalid reads/logic bugs.

**Study notes**
- Enforce strict call order: decrypt success gate before any accessor.
- Centralize buffer sizing and zeroization policies around decrypted ticket material.


## `sources/gaming/proton/lsteamclient/steamworks_sdk_122/steamhttpenums.h`

**Purpose**
- Shared HTTP method/status enums for Steam client/server/UI layers.

**Important symbols / configuration**
- `EHTTPMethod`: `GET`, `HEAD`, `POST`, plus declared `PUT`/`DELETE` (with comments noting limited support expectations).
- `EHTTPStatusCode`: broad RFC2616-style code mapping from 1xx to 5xx, plus internal `Invalid = 0`.

**Dependencies**
- No nonstandard includes; standalone enum header.

**Integration role**
- Common semantic vocabulary for Steam HTTP wrappers/callbacks and response handling branches.

**Risks**
- Comments indicate partial method support; consumers may assume full HTTP verb parity incorrectly.
- Enum-to-protocol mapping must remain stable for serialized/logged values.

**Study notes**
- Audit call sites for assumptions about allowed methods beyond GET/HEAD/POST.
- Prefer explicit handling of `k_EHTTPStatusCodeInvalid` as “unset/internal,” not network response.


## `sources/gaming/proton/lsteamclient/steamworks_sdk_122/steamps3params.h`

**Purpose**
- Defines PS3-specific initialization and memory-allocation parameter structs for loading `steam_api_ps3.prx`.

**Important symbols / configuration**
- Size/version constants:
  - `STEAM_PS3_*_MAX` path/service/lang limits
  - `STEAM_PS3_CURRENT_PARAMS_VER = 2`
- `SteamPS3Params_t`:
  - Version/appid fields, installation/cache/data paths, NP identifiers/signature, language/region, TTY config.
  - Nested subsystem init toggles for net/jpg/png/sysutil user info.
  - `m_bIncludeNewsPage`.
- `SteamPS3Memory_t`:
  - Single-block vs per-allocation mode.
  - Required allocator function pointers (`malloc/realloc/free/usable_size`).

**Dependencies**
- Uses base integer/C types (`uint32`, `size_t`, `bool`) from broader SDK/compiler environment.

**Integration role**
- Platform bootstrap contract enabling Steam runtime embedding on PS3-era targets.

**Risks**
- Fixed-size C-string fields require strict null-termination and bounds discipline.
- Version mismatch (`m_unVersion`) can cause runtime incompatibility.
- Incorrect allocator hooks can destabilize all Steam memory operations.

**Study notes**
- Populate struct with zero-init, then set version/appid/paths explicitly.
- Validate all external strings against max constants before assignment.


## `sources/gaming/proton/lsteamclient/steamworks_sdk_122/steamtypes.h`

**Purpose**
- Low-level cross-platform type and ID foundation used throughout Steamworks headers.

**Important symbols / configuration**
- Fixed-width aliases: `int8/16/32/64`, `uint8/16/32/64`, pointer-sized `intp/uintp`.
- Platform/compiler gates:
  - `_WIN32` vs non-Windows typedef branches.
  - GCC minimum check for non-POSIX paths.
  - `X64BITS`, `_PS3` -> `VALVE_BIG_ENDIAN`.
- Core Steam ID-like typedefs/constants:
  - `GID_t`, `JobID_t`, `TxnID_t`, `AppId_t`, `DepotId_t`, `PackageId_t`, `SteamAPICall_t`, `RTime32`, etc.
  - Invalid/nil sentinels (`k_GIDNil`, `k_uAppIdInvalid`, `k_uAPICallInvalid`, etc.).

**Dependencies**
- Self-contained; relies on compiler predefined macros and basic C/C++ types.

**Integration role**
- Canonical ABI vocabulary for nearly every higher-level Steam header (`steamclientpublic.h` directly includes it).

**Risks**
- Duplicate `uint8` typedef appears (guarded once then redefined later); usually benign but noisy in strict builds.
- ABI drift risk if consumers replace these typedefs with local assumptions.
- Sentinel values (`0`, `0xFFFFFFFF`, all-ones) must be treated consistently across storage/serialization.

**Study notes**
- Keep this header authoritative for ID primitive widths; avoid local re-typedefs.
- When porting, verify macro paths that affect endianness and pointer-size typedefs.

