# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_117/steamencryptedappticket.h

Source group: `group-018012-f5e6b0d41b75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/steamclientpublic.h`

- **Purpose:** Core public SDK header for Steam client-facing identity/result primitives: error enums, auth/session enums, `CSteamID`, `CGameID`, and a few callback/port constants.
- **Important symbols/config:**
  - `EResult`, `EVoiceResult`, `EDenyReason`, `EBeginAuthSessionResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`.
  - Identity enums: `EUniverse`, `EAccountType`, chat flags (`EChatSteamIDInstanceFlags`), notification and marketing flags.
  - `CSteamID`: packed 64-bit bitfield layout, conversion/setters, type checks (`BClanAccount`, `BAnonAccount`, etc.), `IsValid()`.
  - `CGameID`: packed union with `AppID`/type/mod ID encoding, type checks, `IsValid()`.
  - Sentinel IDs/macros: `k_steamIDNil`, `k_steamIDOutofDateGS`, `k_steamIDLanModeGS`, etc.
- **Dependencies:** Directly includes `steamtypes.h`; optional behavior gated by macros (`STEAM`, `CHECKSUM_CRC_H`, `VSTFILEID_H`, `INCLUDED_STEAM_COMMON_STEAMCOMMON_H`, `VALVE_BIG_ENDIAN`).
- **Integration role:** Foundational ABI/data-contract header used across Steam API calls and authentication flows; many other headers/classes rely on these enums and ID types.
- **Risks:** Bitfield packing/endian assumptions are fragile across compilers/platforms; “do not renumber” enums imply wire/storage compatibility constraints; macro-gated constructors can create build-time behavior differences.
- **Study notes:** Treat this as protocol boundary, not business logic; map which enums are persisted/wire-visible; verify any port keeps `#pragma pack(push,1)` and 64-bit ID semantics intact.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/steamencryptedappticket.h`

- **Purpose:** C-style utility API for decrypting/parsing encrypted app tickets from `ISteamUser` ticket APIs.
- **Important symbols/config:**
  - `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`.
  - Decrypt/inspect functions: `SteamEncryptedAppTicket_BDecryptTicket`, `_BIsTicketForApp`, `_GetTicketIssueTime`, `_GetTicketSteamID`, `_GetTicketAppID`, `_BUserOwnsAppInTicket`, `_BUserIsVacBanned`, `_GetUserVariableData`.
- **Dependencies:** Includes `steam_api.h`; relies on `S_API`, `uint8`, `uint32`, `AppId_t`, `RTime32`, `CSteamID`.
- **Integration role:** Post-processing layer after ticket retrieval; used by game/service code to validate ticket ownership and identity before granting access/features.
- **Risks:** Caller-managed buffers and lengths are error-prone; key length mismatch or misuse breaks decrypt; no C++ safety wrappers here.
- **Study notes:** Follow strict flow: decrypt → validate app/owner/VAC → read optional user payload; audit all call sites for buffer-size and key-handling hygiene.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/steamhttpenums.h`

- **Purpose:** Shared HTTP enum definitions for Steam client/server/UI code.
- **Important symbols/config:**
  - `EHTTPMethod` (currently only `GET`, `HEAD`, `POST` active).
  - `EHTTPStatusCode` covering common 1xx/2xx/3xx/4xx/5xx plus `k_EHTTPStatusCodeInvalid=0`.
- **Dependencies:** Standalone header (no includes besides guards/pragmas).
- **Integration role:** Normalizes method/status constants across API layers and callbacks.
- **Risks:** Comment explicitly warns not to renumber existing API enum values; limited method set may surprise consumers expecting full RFC verbs.
- **Study notes:** When tracing HTTP behavior, pair these constants with actual transport implementation to see unsupported method handling paths.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/steamps3params.h`

- **Purpose:** PS3-specific initialization and memory-allocation contract for loading `steam_api_ps3.prx`.
- **Important symbols/config:**
  - Size/version constants (`STEAM_PS3_*`, `STEAM_PS3_CURRENT_PARAMS_VER`).
  - `SteamPS3Params_t`: app ID, install/cache/game-data paths, NP service/communication IDs/signature, language/region, TTY input, subsystem init toggles (`Ps3netInit_t`, `Ps3jpgInit_t`, etc.).
  - `SteamPS3Memory_t`: allocator hooks (`malloc/realloc/free/usable_size`) and single-allocation mode.
- **Dependencies:** Uses base integer/size types (`uint32`, `size_t`, `bool`), expects PS3 runtime environment semantics.
- **Integration role:** Platform bootstrap configuration block passed at startup; controls filesystem locations, localization, optional subsystem init, and memory strategy.
- **Risks:** Fixed-size C strings can truncate/overflow if misused; incorrect version/init flags likely cause startup/runtime faults; allocator contract mismatch can corrupt memory.
- **Study notes:** Validate all string termination and max lengths; confirm `m_unVersion` and app ID are set; verify allocator behavior under both single-block and per-allocation modes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_117/steamtypes.h`

- **Purpose:** Portable base type definitions and core ID/time aliases used across Steamworks headers.
- **Important symbols/config:**
  - Primitive typedefs (`uint8..uint64`, `intp/uintp`) with Windows/non-Windows branches.
  - Platform macros: `POSIX` inference for GCC, `X64BITS`, PS3 endian define.
  - Global IDs and aliases: `GID_t`, `JobID_t`, `TxnID_t`; invalid sentinels.
  - Key API/domain IDs: `PackageId_t`, `AppId_t`, `DepotId_t`, `AccountID_t`, `RTime32`, `SteamAPICall_t`.
- **Dependencies:** Self-contained; consumed by most SDK headers (including `steamclientpublic.h`).
- **Integration role:** Canonical ABI type layer ensuring consistent integer widths and sentinel constants across platforms/toolchains.
- **Risks:** Any divergence in typedef widths/macros breaks ABI and serialization; duplicate `uint8` typedef blocks hint at legacy compatibility complexity.
- **Study notes:** Use this as the source of truth for numeric widths and invalid constants before reviewing higher-level structs/protocol fields.

