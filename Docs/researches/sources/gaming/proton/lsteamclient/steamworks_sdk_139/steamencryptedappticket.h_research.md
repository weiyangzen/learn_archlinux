# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_139/steamencryptedappticket.h

Source group: `group-018091-d678e6460d9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steamclientpublic.h`
- **Purpose:** Core public Steam client ABI header: shared result enums, identity/account models, app/game identity wrappers, and low-level constants used across Steamworks client/server interfaces.
- **Important symbols/configuration:** `EResult`, `EVoiceResult`, `EDenyReason`, auth/session enums, ownership/app/chat/launch/VR enums, `CSteamID`, `CGameID`, `k_steamID*` sentinel IDs, `#pragma pack(push,1)`, bit masks like `k_unSteamAccountIDMask`, `k_unSteamAccountInstanceMask`.
- **Dependencies:** Directly includes `steamtypes.h` and `steamuniverse.h`; optional behavior gated by macros (`STEAM`, `INCLUDED_STEAM2_USERID_STRUCTS`, `CHECKSUM_CRC_H`, `VALVE_BIG_ENDIAN`, etc.).
- **Integration role:** Defines the wire-compatible types and value domains that `lsteamclient` and callers must agree on; especially crucial for ID parsing/serialization and auth/licensing decisions.
- **Risks:** ABI fragility from packed structs + bitfields + endianness; enum value renumbering would break persistence/protocol assumptions; conditional compilation can change API surface; deprecated/legacy entries may still appear at runtime.
- **Study notes:** Trace all uses of `CSteamID::IsValid`, `SetFromString*`, and `CGameID::IsValid`; verify any wrapper preserves exact integer widths and packing, and never “normalize” enum values.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steamencryptedappticket.h`
- **Purpose:** Public utility API for decrypting and reading encrypted app tickets returned by `ISteamUser` ticket APIs.
- **Important symbols/configuration:** `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`; functions for decrypt, app check, issue time, SteamID extraction, app ownership, VAC flag, and variable user data.
- **Dependencies:** Includes `steam_api.h`; uses SDK typedefs (`uint8`, `uint32`, `AppId_t`, `RTime32`, `CSteamID`, `S_API`).
- **Integration role:** Post-processing layer after ticket retrieval; lets apps validate identity/license/ban state offline from decrypted payload.
- **Risks:** Caller-managed buffers and lengths are error-prone; wrong key size/contents fails decryption; pointer mutability (`uint8*`) suggests caution with const-correctness and lifetime.
- **Study notes:** Confirm expected decrypted buffer sizing contract around `pcubTicketDecrypted`; audit call sites for strict app ID checks and VAC/ownership gating before trust.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steamhttpenums.h`
- **Purpose:** Shared HTTP method and HTTP status code enums for Steam client/server/UI components.
- **Important symbols/configuration:** `EHTTPMethod` (GET/HEAD/POST/PUT/DELETE/OPTIONS/PATCH) and `EHTTPStatusCode` with explicit numeric mappings, including Steam-specific sentinel-like `418` for unknown 4xx and `599` for unknown 5xx.
- **Dependencies:** Standalone except standard preprocessor guards.
- **Integration role:** Common contract for request construction and response interpretation across Steam HTTP interfaces.
- **Risks:** Code may assume only classic methods/statuses; treating enum as exhaustive is unsafe; `401` comment warns semantic misuse vs `403`.
- **Study notes:** Check switch statements for default handling of unknown codes/methods and confirm no renumbering assumptions in serialization.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steamps3params.h`
- **Purpose:** PS3-specific initialization and memory-allocation contract for loading `steam_api_ps3.prx`.
- **Important symbols/configuration:** `SteamPS3Params_t`, versioning via `STEAM_PS3_CURRENT_PARAMS_VER`, fixed-size path/service/language/region buffers, PS3 subsystem init toggles, `SteamPS3Memory_t` allocation callbacks and single-allocation mode.
- **Dependencies:** Relies on base integer/size types and PS3 runtime expectations; no local includes in snippet.
- **Integration role:** Platform bootstrap boundary between game and Steam runtime on PS3, including filesystem, NP identifiers, locale/region, and allocator strategy.
- **Risks:** Buffer size and null-termination requirements; struct version mismatch; incorrect callback implementations can corrupt memory; platform-specific fields are easy to misconfigure.
- **Study notes:** Verify all strings are bounded and terminated, `m_unVersion` is set correctly, and allocator callbacks match Steam’s allocation/free pairing expectations.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steamtypes.h`
- **Purpose:** Fundamental portable type system and global ID typedef/constants for Steamworks headers.
- **Important symbols/configuration:** Fixed-width ints, pointer-sized `intp/uintp`, platform/endianness macros (`X64BITS`, `VALVE_BIG_ENDIAN`), annotation macros (`CLANG_ATTR`, `OUT_*`), and core IDs (`AppId_t`, `DepotId_t`, `SteamAPICall_t`, `GID_t`, etc.) with invalid sentinels.
- **Dependencies:** Self-contained; adapts to compiler/platform macros (`_WIN32`, `__GNUC__`, `_PS3`, `API_GEN`).
- **Integration role:** Base contract consumed by almost every Steam SDK header; ensures cross-platform ABI type consistency.
- **Risks:** Type-width drift if platform macros are wrong; duplicate/legacy typedef patterns can mask subtle signedness bugs; invalid sentinel misuse (`0` vs `0xFFFFFFFF`) can cause logic errors.
- **Study notes:** Map each ID type to its invalid constant during audits; verify wrappers/languages preserve unsigned 64-bit semantics and no implicit narrowing occurs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steamuniverse.h`
- **Purpose:** Defines Steam “universe” partitions (public/beta/internal/dev) for account/environment scoping.
- **Important symbols/configuration:** `EUniverse` enum (`Invalid`, `Public`, `Beta`, `Internal`, `Dev`, `Max`).
- **Dependencies:** Standalone enum header.
- **Integration role:** Used by `CSteamID` and related auth/account logic to distinguish environment domains.
- **Risks:** Treating universe as arbitrary integer instead of validated enum can permit cross-environment ID confusion.
- **Study notes:** Ensure any parser/serializer enforces `k_EUniverseInvalid < value < k_EUniverseMax` consistency with `CSteamID::IsValid`.

