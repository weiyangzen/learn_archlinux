# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steamencryptedappticket.h

Source group: `group-018018-221c4b0714a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steamclientpublic.h`

- **Purpose**
  - Core public ABI surface for Steam client integration: shared result enums, identity/game ID value objects (`CSteamID`, `CGameID`), and low-level constants used across auth, chat, app ownership, overlay, and crash handling paths.
- **Important symbols / configuration**
  - `EResult`, `EVoiceResult`, `EDenyReason`, `EBeginAuthSessionResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`.
  - Identity/account model: `EUniverse`, `EAccountType`, `EChatSteamIDInstanceFlags`, instance masks (`k_unSteamAccountIDMask`, `k_unSteamAccountInstanceMask`).
  - App lifecycle/ownership/stat/chat enums: `EAppReleaseState`, `EAppOwernshipFlags` (typo preserved in API name), `ESteamUserStatType`, `EChatEntryType`, `EChatRoomEnterResponse`, `EStatusDepotVersion`.
  - `CSteamID`: 64-bit packed bitfield union, constructors/setters/parsers, validation logic, account-type predicates.
  - `CGameID`: 64-bit packed app/mod/shortcut/P2P identifier with type-tagged validity checks.
  - Packing and ABI controls: `#pragma pack(push,1)`, endian branches (`VALVE_BIG_ENDIAN`), optional compile gates (`STEAM`, `CHECKSUM_CRC_H`, `INCLUDED_STEAM_COMMON_STEAMCOMMON_H`).
- **Dependencies**
  - Direct: `steamtypes.h`.
  - Optional/conditional: Steam2 structs (`TSteamGlobalUserID`), CRC helpers (`CRC32_*`, `Q_FileBase`, `Q_strlen`), `Assert`.
- **Integration role**
  - Foundational contract header for consumers of `lsteamclient`/Steamworks 1.19x compatibility layer; many other interfaces will pass these enums/types by value, so layout and numeric stability are critical.
- **Risks / gotchas**
  - Bitfield layout + packing is compiler/ABI sensitive; cross-compiler mismatches can corrupt IDs.
  - Enum numeric values are protocol/database significant; renumbering breaks wire/storage compatibility.
  - `CSteamID::IsValid()` applies type-specific rules (e.g., individual instance bounds); misuse can reject/accept wrong identities.
  - Legacy sentinel macros (`k_steamIDNonSteamGS`, etc.) are semantically overloaded and easy to mishandle as “real” IDs.
- **Study notes**
  - Map `CSteamID` bit allocation (account ID 32b, instance 20b, type 4b, universe 8b).
  - Track which methods are declaration-only here (`Render`, string parsing) vs inline behavior.
  - Note this file is intentionally “single-header integration” oriented and avoids implementation details.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steamencryptedappticket.h`

- **Purpose**
  - Public utility API for decrypting and inspecting encrypted app tickets returned by `ISteamUser` ticket APIs.
- **Important symbols / configuration**
  - `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32` (required symmetric key length).
  - Functions: `SteamEncryptedAppTicket_BDecryptTicket`, `..._BIsTicketForApp`, `..._GetTicketIssueTime`, `..._GetTicketSteamID`, `..._GetTicketAppID`, `..._BUserOwnsAppInTicket`, `..._BUserIsVacBanned`, `..._GetUserVariableData`.
- **Dependencies**
  - Includes `steam_api.h`; uses `S_API`, `AppId_t`, `RTime32`, `CSteamID`, `uint8`, `uint32`.
- **Integration role**
  - Post-auth verification helper layer: game/app can validate ownership and identity claims from encrypted tickets locally after decryption.
- **Risks / gotchas**
  - Caller-managed buffers and lengths (`pcubTicketDecrypted`) require strict bounds handling.
  - API accepts mutable `uint8*` for decrypted ticket in many accessors; consumers should treat ticket bytes as immutable parse input.
  - Security-critical path depends on correct 32-byte key provisioning and key management outside this header.
- **Study notes**
  - Distinguish ticket decryption success (`BDecryptTicket`) from semantic checks (`BIsTicketForApp`, ownership/VAC queries).
  - Review call order expectations implied by comments: decrypt first, then accessors.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steamhttpenums.h`

- **Purpose**
  - Shared HTTP enum definitions for Steam client/server/UI components.
- **Important symbols / configuration**
  - `EHTTPMethod`: currently `GET`, `HEAD`, `POST` (others explicitly unsupported/commented).
  - `EHTTPStatusCode`: broad RFC2616-era status coverage (1xx–5xx) plus internal invalid sentinel `0`.
- **Dependencies**
  - None beyond basic preprocessor guards.
- **Integration role**
  - Normalizes HTTP method/status constants across modules and API boundaries.
- **Risks / gotchas**
  - Comment explicitly warns not to renumber method enum values (client API compatibility).
  - Naming is tied to RFC2616 terminology; later HTTP spec evolution may diverge but compatibility likely prioritizes legacy values.
- **Study notes**
  - Treat as stable shared constants, not a full HTTP capability declaration (method support is intentionally limited here).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steamps3params.h`

- **Purpose**
  - Defines PS3-specific initialization and memory allocator parameter structs for loading `steam_api_ps3.prx`.
- **Important symbols / configuration**
  - Size/version constants: `STEAM_PS3_*_MAX`, `STEAM_PS3_CURRENT_PARAMS_VER = 2`.
  - `SteamPS3Params_t`: app ID, install/cache/data paths, NP identifiers/signature, language/region, TTY input config, subsystem init flags (`Ps3netInit_t`, `Ps3jpgInit_t`, `Ps3pngInit_t`, `Ps3sysutilUserInfo_t`), `m_bIncludeNewsPage`.
  - `SteamPS3Memory_t`: allocator strategy (`m_bSingleAllocation`) and malloc/realloc/free/usable-size function pointers.
  - Memory status constants: `STEAMPS3_MALLOC_INUSE`, `STEAMPS3_MALLOC_SYSTEM`, `STEAMPS3_MALLOC_OK`.
- **Dependencies**
  - Relies on standard C/C++ primitive types and `size_t`; no explicit include in snippet for `size_t` provider.
- **Integration role**
  - Platform shim contract for legacy PS3 runtime embedding of Steam components.
- **Risks / gotchas**
  - Fixed-size char buffers demand strict zero-termination and bounds-safe writes.
  - Version field must match expected struct layout (`m_unVersion`), otherwise runtime incompatibility risk.
  - Allocator callbacks are mandatory for custom memory mode; incorrect implementations can destabilize the runtime.
- **Study notes**
  - This is platform-legacy but still important for historical compatibility code paths in Proton/Steamworks mirror trees.
  - Pay attention to which PS3 subsystems Steam expects caller to pre-init vs self-init.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119x/steamtypes.h`

- **Purpose**
  - Base portable type and ID definitions used across Steamworks public headers.
- **Important symbols / configuration**
  - Primitive aliases: `int8/16/32/64`, `uint8/16/32/64`, pointer-width `intp/uintp`.
  - Platform macros: GCC/POSIX handling, `X64BITS`, PS3 endianness (`VALVE_BIG_ENDIAN`).
  - Core ID typedefs and sentinels: `GID_t`, `JobID_t`, `TxnID_t`, `PackageId_t`, `AppId_t`, `DepotId_t`, `AssetClassId_t`, `PhysicalItemId_t`, `CellID_t`, `SteamAPICall_t`, `AccountID_t`.
  - Time type: `RTime32` (Unix epoch seconds).
- **Dependencies**
  - Self-contained by design; only conditional reliance on compiler/platform predefined macros.
- **Integration role**
  - Lowest-level ABI contract for numeric widths and identifier semantics consumed by all higher Steam headers.
- **Risks / gotchas**
  - ABI depends on exact typedef widths; changing compiler/platform assumptions can break binary compatibility.
  - Duplicate `uint8` typedef appears (guarded then repeated), harmless in practice here but indicates legacy layering quirks.
  - Sentinel values differ by type (`0`, `0xFFFFFFFF`, all-ones 64-bit); misuse can cause subtle validity bugs.
- **Study notes**
  - Treat this file as the canonical source of Steamworks integral type assumptions in this SDK snapshot.
  - When auditing callers, verify they use these typedefs/sentinels rather than native `int`/`long` directly.

