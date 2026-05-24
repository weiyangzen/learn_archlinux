## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api.json` (chunk `00001/00002`)

### Purpose
This is a machine-readable Steamworks SDK API schema (v1.40) used to describe ABI-facing types and interfaces for `lsteamclient`/Proton integration.  
This chunk defines core metadata blocks: `typedefs`, `enums`, `consts`, `structs`, and the beginning of `methods`.

### Important Symbols / Configuration
- **Type aliases/handles**: `SteamAPICall_t`, `HSteamPipe`, `HSteamUser`, `AppId_t`, `PublishedFileId_t`, controller handles, HTTP handles, etc.
- **Core status enums**: `EResult`, `EVoiceResult`, auth/session enums, HTTP status/method enums, matchmaking/lobby enums, UGC/workshop enums.
- **Callback index constants**: `k_iSteam*Callbacks` families (100..4800 range) indicate callback category ID ranges used in callback dispatch.
- **ABI-sensitive structs**:
  - Identity/composite IDs: `CSteamID`, `CGameID`
  - Callback payloads: many `*_t` event structs (friends, matchmaking, remote storage, UGC, HTTP, controller, HTML surface, etc.)
  - API context/wiring: `CSteamAPIContext` holds pointers to major Steam interfaces.
- **Method metadata pattern**:
  - Interface + method signatures for `ISteamClient`, `ISteamUser`, `ISteamFriends`, `ISteamUtils`, `ISteamMatchmaking*`, `ISteamRemoteStorage`, `ISteamUserStats`, `ISteamApps`, `ISteamNetworking`, `ISteamHTTP`, `ISteamUGC`, `ISteamHTMLSurface`, etc.
  - Async conventions captured via `callresult` and callback structs.
  - Parameter annotations like `array_count`, `out_string_count`, `out_struct`.

### Dependencies
- Depends on Steamworks C/C++ ABI conventions (pointer types, callback IDs, packed structs, integer widths).
- Consumed by tooling that likely generates bindings, marshalling code, or proxy/shim dispatch in Proton/lsteamclient.
- Relies on consistent enum values and struct field order for binary compatibility.

### Integration Role
This file is effectively the source-of-truth contract between Steam client interfaces and generated/interposed runtime code.  
Any wrapper, bridge, or thunk layer can use this metadata to:
- expose interface methods,
- route callbacks/callresults,
- encode/decode structs safely across boundaries.

### Risks / Pitfalls
- **ABI fragility**: wrong packing/field width/order breaks callbacks and method interop.
- **Duplicate/odd entries**: repeated typedefs (`uint8`, `SteamAPIWarningMessageHook_t`, `compile_time_assert_type`) may confuse strict parsers.
- **Signedness edge cases**: enums include negative values (e.g., `k_EAppType_DepotOnly`, `k_ESteamAPICallFailureNone`).
- **Legacy/deprecated surfaces**: older networking (`ISteamNetworking` P2P sockets), deprecated voice params, old workshop paths coexist with newer APIs.
- **Buffer-size constraints**: many fixed char arrays (`[64]`, `[128]`, `[260]`, `[8000]`) require strict bounds handling.
- **Chunk is incomplete**: ends mid-method list at `ISteamInventory::GetResultStatus`; full interface coverage requires chunk 2.

### Study Notes
- Verify parser behavior for duplicate typedef names and overloaded methods (`GetStat`, `SetStat`, etc.).
- Track callback ID constants against runtime dispatch code to confirm category mapping.
- In next chunk, focus on completion of `ISteamInventory` and remaining interfaces to ensure no missing async/result patterns.

