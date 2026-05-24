# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_119/steamencryptedappticket.h

Source group: `group-018016-c82a01832b91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/steamclientpublic.h`

**Purpose**
- Core public Steam client ABI header for SDK 1.19: shared result enums, identity types (`CSteamID`, `CGameID`), auth/session result codes, and platform-neutral constants used across client/server/game integrations.

**Important symbols/configuration**
- `EResult`: large canonical operation/status code space used broadly across Steam APIs.
- Auth/session enums: `EBeginAuthSessionResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`, `EDenyReason`.
- Identity model:
- `CSteamID`: 64-bit packed ID with fields `{AccountID(32), Instance(20), AccountType(4), Universe(8)}`.
- `CGameID`: 64-bit packed game identifier with `AppID(24)`, `Type(8)`, `ModID(32)`.
- Bitmask constants: `k_unSteamAccountIDMask`, `k_unSteamAccountInstanceMask`, chat/lobby instance flags.
- `#pragma pack(push, 1)`: ABI-sensitive struct/class layout.
- Sentinel IDs/macros: `k_steamIDNil`, `k_steamIDOutofDateGS`, etc.

**Dependencies**
- Direct include: `steamtypes.h`.
- Optional compile-time integration branches via macros: `INCLUDED_STEAM_COMMON_STEAMCOMMON_H`, `CHECKSUM_CRC_H`, `VSTFILEID_H`, `STEAM`, `VALVE_BIG_ENDIAN`, `_SERVER`.
- Uses external utility functions/types in conditional code (`CRC32_*`, `Q_FileBase`, `Q_strlen`, `Assert`).

**Integration role**
- Defines wire/ABI-compatible primitives consumed by many SDK surfaces; especially auth ticket handling, account identity serialization, and app/game identity comparisons.
- Acts as portability boundary for embedding Steam client logic in non-Valve trees.

**Risks**
- Enum renumbering would break protocol/DB compatibility (explicit warnings present).
- Packed bitfields + endianness branches are compiler/ABI fragile.
- Misuse of `CSteamID` constructors (wrong universe/type/instance) can create logically valid but semantically incorrect IDs.
- Conditional compilation may silently change behavior/features across builds.

**Study notes**
- Trace all callsites that compare/store `CSteamID::ConvertToUint64()` and `CGameID::ToUint64()`; these are persistence/interchange anchors.
- Treat `IsValid()` rules as canonical validation baseline when auditing ID handling.
- For Proton/lsteamclient work, map which exported interfaces return `EResult` vs auth-specific enums to avoid error-domain confusion.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/steamencryptedappticket.h`

**Purpose**
- Public helper API declarations for decrypting and parsing encrypted app tickets returned by `ISteamUser` ticket APIs.

**Important symbols/configuration**
- `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`: required symmetric key length.
- Key functions:
- `SteamEncryptedAppTicket_BDecryptTicket(...)`
- `SteamEncryptedAppTicket_BIsTicketForApp(...)`
- `SteamEncryptedAppTicket_GetTicketIssueTime(...)`
- `SteamEncryptedAppTicket_GetTicketSteamID(...)`
- `SteamEncryptedAppTicket_BUserOwnsAppInTicket(...)`
- `SteamEncryptedAppTicket_BUserIsVacBanned(...)`
- `SteamEncryptedAppTicket_GetUserVariableData(...)`

**Dependencies**
- Includes `steam_api.h`; relies on SDK types (`uint8`, `uint32`, `AppId_t`, `RTime32`, `CSteamID`, `S_API`).

**Integration role**
- Narrow utility layer between raw encrypted ticket bytes and higher-level auth/license checks in game/backend logic.

**Risks**
- Caller-managed buffers (`rgubTicketDecrypted`, `pcubTicketDecrypted`) are size/error-prone.
- Wrong key length/content causes decryption failure; no type-level guard beyond `int cubKey`.
- Accessors assume successful decryption and valid blob format.

**Study notes**
- Verify all consumers gate accessors behind `BDecryptTicket == true`.
- Audit for consistent key management and secure memory handling of decrypted ticket material.
- Confirm ownership/VAC checks are interpreted as authorization signals only within intended trust boundary.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/steamhttpenums.h`

**Purpose**
- Shared HTTP method/status enums for Steam client/server/UI codepaths.

**Important symbols/configuration**
- `EHTTPMethod`: currently `GET`, `HEAD`, `POST` (+ `Invalid`).
- `EHTTPStatusCode`: explicit mapping of common RFC2616 codes, grouped by informational/success/redirect/error/server error.
- Commented note: existing enum values must not be renumbered.

**Dependencies**
- No functional includes beyond include guard and optional `_WIN32` `#pragma once`.

**Integration role**
- Provides stable numeric constants for API boundaries and callback/result interpretation in HTTP subsystems.

**Risks**
- Limited method support in this SDK vintage; assumptions about PUT/DELETE/etc. may fail.
- Mixing generic HTTP libraries with this enum set can create translation gaps if unmapped codes/methods appear.

**Study notes**
- Map these enums to any wrapper translation layer in lsteamclient/proton shims.
- Check whether unknown status codes are preserved or collapsed to `Invalid` in higher layers.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/steamps3params.h`

**Purpose**
- PS3-specific initialization and memory-allocation contract for loading `steam_api_ps3.prx`.

**Important symbols/configuration**
- Version/config constants: `STEAM_PS3_CURRENT_PARAMS_VER`, max string lengths (`*_MAX`).
- `SteamPS3Params_t`:
- app ID, installation/cache/game-data paths,
- NP service/communication IDs/signature,
- language and region strings,
- optional TTY input thread setting,
- subsystem init blocks (`Ps3netInit_t`, `Ps3jpgInit_t`, `Ps3pngInit_t`, `Ps3sysutilUserInfo_t`),
- `m_bIncludeNewsPage`.
- `SteamPS3Memory_t`: allocator hooks (`malloc/realloc/free/usable_size`) and single-allocation mode.

**Dependencies**
- Assumes fixed-width types (`uint32`) and C runtime memory function signatures; no extra includes here.
- Platform relevance is PS3-only despite SDK-wide placement.

**Integration role**
- Runtime bootstrap contract between game and Steam PS3 runtime module; controls filesystem paths, network/image init participation, and memory strategy.

**Risks**
- Incorrect version or malformed strings/paths can break startup.
- Allocator callbacks are critical ABI boundary; mismatch can corrupt memory.
- Single-allocation mode implies tight memory budgeting and fragmentation assumptions.

**Study notes**
- If studying Proton relevance, treat this as legacy platform artifact unless explicitly referenced by compatibility code.
- Validate all fields zero-init + explicit versioning in any loader code.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_119/steamtypes.h`

**Purpose**
- Base cross-platform type system and ID typedefs/constants used by the Steamworks SDK.

**Important symbols/configuration**
- Primitive aliases: `uint8/int8/int16/.../uint64`, pointer-sized `intp/uintp`.
- Platform macros: `POSIX`, `X64BITS`, `VALVE_BIG_ENDIAN`.
- Core ID types/constants:
- `GID_t`, `JobID_t`, `TxnID_t`, `k_GIDNil`, `k_TxnIDNil`
- `PackageId_t`, `AppId_t`, `DepotId_t`, `AccountID_t`
- `SteamAPICall_t`, `RTime32`, `CellID_t`, plus invalid sentinels.
- ABI note: several IDs are “baked into client messages/interfaces as int”.

**Dependencies**
- Self-contained header, minimal external assumptions.
- Behavior varies by compiler/platform macros (`__GNUC__`, `_WIN32`, `__x86_64__`, `_WIN64`, `_PS3`).

**Integration role**
- Foundational type contract for all higher SDK headers (including `steamclientpublic.h` and ticket utilities).

**Risks**
- Type-size mismatches across compilers/architectures can break binary compatibility.
- Duplicate `uint8` typedef appears both guarded and unguarded; relies on include-order/macros to avoid conflicts.
- “Baked-in int” IDs make silent widening/narrowing changes dangerous.

**Study notes**
- Confirm compile targets define expected platform macros, especially in cross-compile/proton toolchains.
- Prioritize this file when auditing ABI drift between SDK versions.

