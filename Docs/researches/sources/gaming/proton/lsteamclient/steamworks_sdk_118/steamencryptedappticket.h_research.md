# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_118/steamencryptedappticket.h

Source group: `group-018014-06c85e23abc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_118/steamclientpublic.h`

**Purpose**
- Core public Steam client ABI/types header for SDK 1.18.
- Defines shared enums, ID/object wrappers (`CSteamID`, `CGameID`), constants, callback typedefs, and sentinel IDs used across client/server-facing Steamworks interfaces.

**Important symbols/configuration**
- Result/status enums: `EResult`, `EVoiceResult`, `EDenyReason`, auth enums (`EBeginAuthSessionResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`).
- Identity/account enums: `EUniverse`, `EAccountType`, chat/lobby flags (`EChatSteamIDInstanceFlags`), stat/chat/depot enums.
- ID masks/instances: `k_unSteamAccountIDMask`, `k_unSteamAccountInstanceMask`, `k_unSteamUserDesktopInstance` / `Console` / `Web`.
- `CSteamID`:
  - 64-bit packed union with bitfields.
  - Constructors/setters, conversions, type predicates, `IsValid()`.
  - Special sentinel macros: `k_steamIDNil`, `k_steamIDOutofDateGS`, `k_steamIDLanModeGS`, etc.
- `CGameID`:
  - Packed app/mod/shortcut/p2p identifier with type-discriminated validity rules.
- Misc integration constants: query-port sentinels, Breakpad callback types/handles.

**Dependencies**
- Direct: `steamtypes.h`.
- Conditional compile dependencies: `INCLUDED_STEAM_COMMON_STEAMCOMMON_H`, `CHECKSUM_CRC_H`, `VSTFILEID_H`, `STEAM`, `VALVE_BIG_ENDIAN`, optional `Assert`.

**Integration role**
- Canonical type contract between app code and `steamclient` binary layer.
- Encodes wire/persistence-sensitive numeric values and object representations shared by auth, game server, chat, overlay, and app identity flows.

**Risks**
- Bitfield packing/endianness portability risks (`#pragma pack(1)`, union + bitfields).
- Enum numeric stability is critical; renumbering breaks protocol/DB compatibility.
- `CSteamID`/`CGameID` validity relies on strict type-instance invariants; misuse can produce subtly valid-looking but rejected IDs.
- Macro sentinel IDs are semantically special but structurally ordinary `CSteamID` values; easy to mishandle if treated as generic IDs.

**Study notes**
- Trace all call sites that serialize/deserialize `CSteamID`/`CGameID` as `uint64`.
- Audit assumptions around `k_unSteamUserWebInstance` upper bound in legacy code.
- Map which enums are protocol-facing vs purely local-control to prioritize compatibility checks.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_118/steamencryptedappticket.h`

**Purpose**
- Public utility API for decrypting and inspecting encrypted app tickets from `ISteamUser::RequestEncryptedAppTicket` / `GetEncryptedAppTicket`.

**Important symbols/configuration**
- `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`.
- Functions:
  - `SteamEncryptedAppTicket_BDecryptTicket(...)`
  - `..._BIsTicketForApp(...)`
  - `..._GetTicketIssueTime(...)`
  - `..._GetTicketSteamID(...)`
  - `..._GetTicketAppID(...)`
  - `..._BUserOwnsAppInTicket(...)`
  - `..._BUserIsVacBanned(...)`
  - `..._GetUserVariableData(...)`

**Dependencies**
- Direct: `steam_api.h` (brings `S_API`, `AppId_t`, `CSteamID`, `RTime32`, core Steam types).

**Integration role**
- Server/client-side ticket verification helper layer after receiving encrypted blobs from Steam APIs.
- Separates cryptographic decode step from semantic checks (ownership, ban state, target app).

**Risks**
- Caller-managed buffers and lengths (`pcubTicketDecrypted`) are error-prone.
- Wrong key length/content fails decryption with limited diagnostics.
- Trust boundary: decrypted ticket data must be treated as valid only after successful decrypt + app ownership checks.

**Study notes**
- Verify all consumers check `BDecryptTicket` before any accessor.
- Confirm key provisioning path and rotation assumptions around fixed 32-byte symmetric key.

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_118/steamhttpenums.h`

**Purpose**
- Shared HTTP method and HTTP status code enums for Steam client/server/UI code.

**Important symbols/configuration**
- `EHTTPMethod`: supports `GET`, `HEAD`, `POST` (others intentionally not enabled).
- `EHTTPStatusCode`: explicit constants for standard HTTP 1.1 ranges plus `k_EHTTPStatusCodeInvalid = 0`.

**Dependencies**
- None beyond standard preprocessor guards/platform pragma.

**Integration role**
- Common typed vocabulary for request construction and response handling across Steam HTTP API surfaces.
- Prevents magic numbers in callback/result paths.

**Risks**
- Comment states client API enum values must not be renumbered.
- Limited method set may cause integration mismatches if callers assume PUT/DELETE support.

**Study notes**
- Check higher-level HTTP wrappers for graceful handling of unsupported methods.
- Ensure status-code handling includes non-listed modern codes where relevant (fallback behavior).

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_118/steamps3params.h`

**Purpose**
- Defines PS3-specific initialization and memory-allocation parameter structs for loading `steam_api_ps3.prx`.

**Important symbols/configuration**
- Size/version constants: `STEAM_PS3_*_MAX`, `STEAM_PS3_CURRENT_PARAMS_VER`.
- `SteamPS3Params_t`:
  - App ID, install/cache/data paths, NP service/communication identifiers/signature.
  - Language/region strings, optional Steam input TTY config.
  - Nested init flags for PS3 subsystems (`Ps3net`, `Ps3jpg`, `Ps3png`, `Ps3sysutilUserInfo`).
- `SteamPS3Memory_t`:
  - Single-block vs per-allocation strategy.
  - Required allocator function pointers: `malloc/realloc/free/usable_size`.
  - State magic constants (`STEAMPS3_MALLOC_*`).

**Dependencies**
- Relies on fixed-width integer types from broader Steam headers; otherwise self-contained.

**Integration role**
- Platform adapter contract for Sony environment bootstrap, filesystem paths, locale/region behavior, and memory management hooks.

**Risks**
- Large fixed char buffers require strict null-termination and bounds discipline.
- ABI/version mismatch (`m_unVersion`) can break PRX initialization.
- Incorrect allocator callbacks or ownership assumptions can corrupt runtime memory behavior.

**Study notes**
- Validate all path/ID fields passed from launcher glue are bounded and terminated.
- Confirm thread/TTY setting expectations in production builds (debug console behavior).

---

## FILE: `sources/gaming/proton/lsteamclient/steamworks_sdk_118/steamtypes.h`

**Purpose**
- Foundational portable type definitions and base Steam scalar IDs/constants used by other headers.

**Important symbols/configuration**
- Platform/compiler gates: GCC version check, `POSIX`, `X64BITS`, `VALVE_BIG_ENDIAN` on PS3.
- Primitive typedefs: `int8/16/32/64`, `uint8/16/32/64`, pointer-sized `intp/uintp`.
- Core IDs/constants:
  - `GID_t`, `JobID_t`, `TxnID_t`, `k_GIDNil`.
  - `PackageId_t`, `AppId_t`, `DepotId_t`, `PhysicalItemId_t` with invalid sentinels.
  - `RTime32`, `CellID_t`, `SteamAPICall_t`, `AccountID_t`.
  - Salt constants/types.

**Dependencies**
- Intentionally minimal; no heavy external includes.

**Integration role**
- Base ABI layer reused throughout Steamworks headers; establishes exact widths and sentinel semantics for protocol/messages.

**Risks**
- Any typedef-width drift across compilers/platform flags can cascade into ABI incompatibility.
- Duplicate `uint8` typedef appears (guarded then repeated), generally harmless but indicates legacy maintenance complexity.
- Sentinel values (`0`, `0xFFFFFFFF`, etc.) are semantically meaningful; confusion with real IDs can cause logic errors.

**Study notes**
- Treat this header as compatibility-critical; avoid local redefinitions in downstream code.
- Cross-check serialization code paths against these exact typedefs/sentinels before refactors.

