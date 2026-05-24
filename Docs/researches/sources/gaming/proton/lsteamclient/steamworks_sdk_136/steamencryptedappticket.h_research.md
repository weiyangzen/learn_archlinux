# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_136/steamencryptedappticket.h

Source group: `group-018079-0766ad01ad1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/steamclientpublic.h`

- **Purpose**: Core public ABI header for Steam client integration; defines cross-module enums, ID/value objects (`CSteamID`, `CGameID`), callback/result code spaces, and sentinel constants used throughout Steamworks-facing code.
- **Important symbols/configuration**:
  - Massive status/error enums: `EResult`, `EVoiceResult`, `EDenyReason`, auth/session enums, ownership/release/app-type enums.
  - ID masks/instances: `k_unSteamAccountIDMask`, `k_unSteamAccountInstanceMask`, desktop/console/web instance constants, chat instance flags.
  - `CSteamID`: 64-bit packed identity with constructors, parsing/rendering hooks, account-type predicates, validity checks, and conversion helpers.
  - `CGameID`: packed app/mod/shortcut/P2P identifier with type tagging and validity logic.
  - Packing and ABI-sensitive layout: `#pragma pack(push, 1)`, bitfields, endian branches (`VALVE_BIG_ENDIAN`).
  - Sentinels: `k_steamIDNil`, `k_steamIDOutofDateGS`, query-port constants, breakpad callback types.
- **Dependencies**:
  - Direct: `steamtypes.h`, `steamuniverse.h`.
  - Optional/conditional: legacy Steam2 structs, CRC helpers (`CHECKSUM_CRC_H`), Valve utility functions/types (`V_FileBase`, `CRC32_*`, etc.), `Assert` macros.
- **Integration role**:
  - Serves as the type contract between app/game code and Steam client/CM-facing library boundaries.
  - Shared by auth, ownership checks, chat/lobby ID routing, launch option handling, and telemetry/result handling.
- **Risks**:
  - Bitfield packing + endianness + `#pragma pack(1)` create high ABI fragility across compilers/platforms.
  - Enum stability is critical; renumbering breaks wire/protocol/database assumptions.
  - `SetFromString` is intentionally permissive; inconsistent parsing behavior risk vs `SetFromStringStrict`.
  - Sentinel IDs using “invalid” universe/type can be mishandled if callers assume all `CSteamID` are `IsValid()`.
- **Study notes**:
  - Treat this file as ABI/protocol surface, not business logic.
  - Map which enums are persisted/on-wire vs local-only before refactors.
  - Verify any consumer code relies on exact numeric values and struct size/layout.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/steamencryptedappticket.h`

- **Purpose**: Public helper API for decrypting and reading encrypted app tickets returned by Steam user APIs.
- **Important symbols/configuration**:
  - Symmetric key length constant: `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`.
  - Functional API:
    - `SteamEncryptedAppTicket_BDecryptTicket`
    - ticket validators/accessors (`BIsTicketForApp`, `GetTicketIssueTime`, `GetTicketSteamID`, `GetTicketAppID`)
    - ownership/security checks (`BUserOwnsAppInTicket`, `BUserIsVacBanned`)
    - user payload accessor (`GetUserVariableData`).
- **Dependencies**:
  - `steam_api.h` (for exported macro `S_API`, base Steam types such as `AppId_t`, `RTime32`, `CSteamID`).
- **Integration role**:
  - Bridge between raw encrypted ticket bytes from `ISteamUser` APIs and app/server-side entitlement/auth decisions.
- **Risks**:
  - Caller-managed buffers and lengths (`pcubTicketDecrypted`) are error-prone.
  - Key management is external; wrong key/length yields decryption failure.
  - Accessors assume successful decryption and valid ticket buffer lifetime.
- **Study notes**:
  - Audit all call sites for strict decrypt-success checks before any accessor use.
  - Ensure key material handling policy is documented outside this header.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/steamhttpenums.h`

- **Purpose**: Shared HTTP method and status-code enums for Steam client/server/UI components.
- **Important symbols/configuration**:
  - `EHTTPMethod`: supports `GET/HEAD/POST/PUT/DELETE/OPTIONS`; explicitly notes limited method support.
  - `EHTTPStatusCode`: broad RFC2616-style mapping plus Steam-specific placeholders (`4xxUnknown=418`, `5xxUnknown=599`).
- **Dependencies**:
  - None beyond standard preprocessing/guards.
- **Integration role**:
  - Normalizes HTTP request/response state across API boundaries and callback/result paths.
- **Risks**:
  - Comments warn not to renumber client API enums.
  - `418` repurposed as “unknown 4xx” can confuse generic HTTP tooling expectations.
- **Study notes**:
  - Keep numeric compatibility stable.
  - Confirm downstream code handles unknown/extended statuses rather than exhaustive switch on legacy set.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/steamps3params.h`

- **Purpose**: PS3-specific Steam initialization and memory-allocation parameter contracts.
- **Important symbols/configuration**:
  - Size/version constants: `STEAM_PS3_*`, `STEAM_PS3_CURRENT_PARAMS_VER`.
  - `SteamPS3Params_t`: app ID, install/cache/data paths, NP service/communication IDs, language/region, optional subsystem init flags, TTY input, news-page toggle.
  - Nested init structs for Net/JPG/PNG/SysUtil user info with `m_bNeedInit` flags.
  - `SteamPS3Memory_t`: allocator hooks and single-allocation mode; validation markers (`STEAMPS3_MALLOC_*`).
- **Dependencies**:
  - Relies on `uint32`, `size_t`, C ABI-compatible function pointers.
- **Integration role**:
  - Defines required boot-time handshake when loading `steam_api_ps3.prx`.
- **Risks**:
  - Fixed-size C string buffers require strict null-termination and bounds discipline.
  - Version mismatch (`m_unVersion`) can break initialization.
  - Allocator callback correctness is safety-critical (fragmentation/leaks/crashes).
- **Study notes**:
  - Build a field-by-field initialization checklist for porting/maintenance.
  - Validate default values for optional subsystem init flags in host code.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/steamtypes.h`

- **Purpose**: Fundamental cross-platform Steam scalar types, IDs, constants, and annotation macros for interface metadata.
- **Important symbols/configuration**:
  - Integer/pointer typedef matrix across `_WIN32`, GCC/POSIX, and 64-bit detection.
  - Endian/platform feature flags (`X64BITS`, `VALVE_BIG_ENDIAN`).
  - Clang annotation macro set (`METHOD_DESC`, `OUT_*`, `CALL_RESULT`, `CALL_BACK`).
  - Canonical ID typedefs and invalid sentinels: `AppId_t`, `DepotId_t`, `SteamAPICall_t`, `ManifestId_t`, `GID_t`, etc.
- **Dependencies**:
  - Compiler/platform predefines; optional `WCHARTYPES_H`.
- **Integration role**:
  - Base type layer included by higher Steam SDK headers; establishes binary and semantic consistency.
- **Risks**:
  - Typedef differences across compilers/architectures can introduce ABI bugs if mixed with mismatched packing or assumptions.
  - Several IDs are “baked into client messages/interfaces”; changing width/value contracts is unsafe.
- **Study notes**:
  - Treat this as foundational ABI schema.
  - Verify all external bindings (FFI, wrappers) mirror exact integer widths and sentinel values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_136/steamuniverse.h`

- **Purpose**: Defines Steam deployment “universe” partitions.
- **Important symbols/configuration**:
  - `EUniverse`: `Invalid`, `Public`, `Beta`, `Internal`, `Dev`, `Max`.
- **Dependencies**:
  - None besides include guards.
- **Integration role**:
  - Used by identity and routing types (notably `CSteamID`) to scope account/environment.
- **Risks**:
  - Incorrect universe selection can silently route identities/auth to wrong environment.
  - Enum ordering/values are used in packed IDs; numeric stability matters.
- **Study notes**:
  - Track where universe defaults are injected (especially string-to-ID parsing paths).
  - Validate test fixtures cover non-public universes where supported.

