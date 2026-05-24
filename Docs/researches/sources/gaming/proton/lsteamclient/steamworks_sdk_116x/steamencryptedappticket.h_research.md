# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steamencryptedappticket.h

Source group: `group-018010-170ce178ecbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steamclientpublic.h`

**Purpose**
Defines core Steamworks public ABI surface for client/server integration: result/error enums, account/game identity types (`CSteamID`, `CGameID`), auth/session result types, and a few platform/runtime callback typedefs.

**Important symbols / configuration**
- `EResult`, `EVoiceResult`, `EDenyReason`, `EBeginAuthSessionResult`, `EAuthSessionResponse`, `EUserHasLicenseForAppResult`: canonical status vocab used across APIs and callbacks.
- `EUniverse`, `EAccountType`, chat/notification/stat enums: shared protocol semantics.
- `CSteamID`:
  - 64-bit packed union with bitfields (`accountID`, `instance`, `type`, `universe`), endian-conditional layout.
  - Constructors deliberately block implicit `uint32/int32` conversion (private overloads) to avoid accidental misuse.
  - Validity rules in `IsValid()` enforce account-type-specific constraints.
  - Special sentinel IDs (`k_steamIDNil`, `k_steamIDNonSteamGS`, etc.) encode nonstandard server states.
- `CGameID`:
  - 64-bit packed representation with type (`App`, `GameMod`, `Shortcut`, `P2P`) and validation logic.
  - Optional CRC-based constructors gated by `CHECKSUM_CRC_H` (and `VSTFILEID_H` for P2P case).
- Packing: `#pragma pack(push, 1)` around ID classes, then `pop`.
- Constants: account masks/instances, query-port sentinels, breakpad callback handle/types.

**Dependencies**
- Direct: `steamtypes.h`.
- Conditional compile dependencies:
  - `INCLUDED_STEAM_COMMON_STEAMCOMMON_H` for Steam2 conversion helpers.
  - `CHECKSUM_CRC_H`, `VSTFILEID_H` for extra `CGameID` constructors.
  - `STEAM` macro for chat/clan conversion declarations.
  - `Assert` and `_SERVER` optionally affect runtime checks.

**Integration role**
This is the foundational compatibility header for `lsteamclient`-facing consumers: code in Proton/wrappers likely relies on these exact enum values and ID bit encodings for interop with Steam client protocols and callback ABI.

**Risks**
- ABI fragility: enum renumbering or bitfield layout changes would break protocol/storage compatibility.
- Bitfields + endianness + packing are compiler-sensitive; portability issues are possible outside expected toolchains.
- Validation allows some nonstandard sentinel IDs elsewhere; callers must distinguish “valid user/server identity” vs transport sentinels.

**Study notes**
- Track which enums are marked “stored in DB / do not renumber”.
- Map every call site using `CSteamID::IsValid()` vs sentinel ID comparisons.
- Verify wrappers preserve 64-bit raw identity (`ConvertToUint64`) without reinterpretation.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steamencryptedappticket.h`

**Purpose**
Declares utility APIs to decrypt and inspect encrypted app tickets returned by `ISteamUser::RequestEncryptedAppTicket` / `GetEncryptedAppTicket`.

**Important symbols / configuration**
- `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`: fixed symmetric key length.
- Core functions:
  - `SteamEncryptedAppTicket_BDecryptTicket(...)` (decrypt + output buffer sizing contract).
  - App/user checks: `BIsTicketForApp`, `BUserOwnsAppInTicket`, `BUserIsVacBanned`.
  - Extractors: issue time, steam ID, app ID, variable user data pointer+size.

**Dependencies**
- Includes `steam_api.h` (thus transitively Steam core typedefs like `CSteamID`, `AppId_t`, `RTime32`, `uint8`).
- Uses `S_API` export macro from Steam API headers.

**Integration role**
Acts as consumer-side ticket parsing boundary; game/server code can validate ownership and identity offline after decrypting ticket bytes.

**Risks**
- Caller-managed buffers (`rgubTicketDecrypted`, `pcubTicketDecrypted`) are easy to misuse.
- All accessor validity depends on successful decrypt; API comments imply strict call ordering.
- User variable data is returned as pointer into provided decrypted buffer; lifetime/copying must be handled carefully.

**Study notes**
- Audit all call sites for key length correctness (`32`) and decrypt-success gating before accessors.
- Confirm whether decrypted ticket buffer is zeroed/freed appropriately in security-sensitive paths.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steamhttpenums.h`

**Purpose**
Defines shared HTTP method and status-code enums used by Steam client/server/UI layers.

**Important symbols / configuration**
- `EHTTPMethod`: only `GET`, `HEAD`, `POST` enabled; others intentionally commented as unsupported in this SDK snapshot.
- `EHTTPStatusCode`: broad RFC2616-style numeric mapping from 1xx to 5xx plus internal `Invalid=0`.

**Dependencies**
- Standalone header, no internal includes.
- Guarded by `STEAMHTTPENUMS_H`; optional `#pragma once` on Windows.

**Integration role**
Provides stable typed constants for Steam HTTP API wrappers and callback/status handling.

**Risks**
- Downstream assumptions that unsupported methods exist may fail at compile/runtime.
- Numeric enum values must stay aligned with HTTP standards and existing serialized/logged behavior.

**Study notes**
- Check wrapper layers for any extension methods; likely need separate compatibility handling.
- Confirm whether status-code handling treats unknown numeric values safely.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steamps3params.h`

**Purpose**
Defines PS3-specific initialization and memory callback parameter structs for loading `steam_api_ps3.prx`.

**Important symbols / configuration**
- `SteamPS3Params_t` with versioning (`STEAM_PS3_CURRENT_PARAMS_VER`), app ID, path buffers, NP service/communication fields, language/region strings, optional subsystem init flags.
- Fixed-size limits for paths/IDs/language/region (`STEAM_PS3_*_MAX` constants).
- `m_cSteamInputTTY` enables Steam console command input thread for specific PS3 TTY values.
- `SteamPS3Memory_t`: allocator strategy and required function pointers (`malloc/realloc/free/usable_size`), with flags/macros for allocation state constants.

**Dependencies**
- Relies on primitive typedefs (`uint32`, `size_t`, `bool`) from surrounding include context.
- Platform-targeted to PS3 runtime assumptions.

**Integration role**
Configuration contract between game and PS3 Steam runtime module; likely unused on non-PS3 targets but retained for SDK completeness/ABI compatibility.

**Risks**
- Large fixed char arrays require strict null-termination and bounds discipline.
- Incorrect `m_unVersion` or init flags can break startup path.
- Memory callback misimplementation can destabilize all Steam allocations in process.

**Study notes**
- If this repo does not target PS3, treat as legacy compatibility surface.
- For any emulation/wrapper work, preserve struct layout exactly.

---

## `sources/gaming/proton/lsteamclient/steamworks_sdk_116x/steamtypes.h`

**Purpose**
Defines portable base types and core ID typedefs/constants used across Steam headers.

**Important symbols / configuration**
- Primitive aliases (`uint8/int8/.../uint64`, `intp/uintp`) with `_WIN32` and `X64BITS` branches.
- Platform flags:
  - GCC check for non-POSIX GNU builds.
  - `X64BITS` auto-detect from architecture macros.
  - `VALVE_BIG_ENDIAN` forced for `_PS3` if absent.
- Core identifiers/types:
  - `GID_t`, `JobID_t`, `TxnID_t` and nil/unknown constants.
  - `PackageId_t`, `AppId_t`, `DepotId_t`, `PhysicalItemId_t`, `CellID_t`, `AccountID_t`.
  - `RTime32` (Unix epoch seconds, 32-bit).
  - `SteamAPICall_t` and invalid sentinel.
  - `Salt_t` with fixed size.

**Dependencies**
- No project-local includes; intended as leaf portability header.
- Conditional use of `WCHARTYPES_H` guard.

**Integration role**
Foundational type contract for all other Steamworks headers in this tree; numeric widths and sentinel values define ABI wire/storage compatibility.

**Risks**
- Any divergence in type width across compilers/platforms can corrupt IDs/handles.
- 32-bit `RTime32` has long-term overflow horizon (known epoch-limit concern).
- Duplicate `uint8` typedef appears (guarded then redefined), relying on compatible definition.

**Study notes**
- Validate compiler/platform macros in Proton build toolchain to ensure expected branch selection.
- Treat constants (`k_uAppIdInvalid`, etc.) as protocol invariants, not app-level preferences.

