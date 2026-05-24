# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api.json/chunk-94272b49eda0-00001-of-00002_research.md` |
| 2 | 262144-284108 | `Docs/researches/chunks/sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api.json/chunk-94272b49eda0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-94272b49eda0-00001-of-00002`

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

### Chunk 2: `chunk-94272b49eda0-00002-of-00002`

## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api.json` (chunk `00002/00002`)

**Purpose**
- This chunk defines Steamworks SDK 1.40 API surface metadata (JSON) for later interfaces, mainly `ISteamInventory`, `ISteamVideo`, `ISteamGameServer`, and `ISteamGameServerStats`.
- It appears to be binding/schema input: method names, return types, parameter types, and async callback/callresult annotations.

**Important symbols / configuration**
- Inventory result-handle lifecycle and access: `SteamInventoryResult_t`, `GetResultItems`, `GetResultItemProperty`, `GetResultTimestamp`, `CheckResultSteamID`, `DestroyResult`.
- Inventory mutation/query operations: `GetAllItems`, `GetItemsByID`, `SerializeResult`, `DeserializeResult`, `ConsumeItem`, `ExchangeItems`, `TransferItemQuantity`, promo/drop methods.
- Array/buffer sizing contracts are explicit via metadata keys like `array_count`, `out_array_count`, `out_string_count`, `out_buffer_count`.
- Async semantics encoded by `"callresult"`/`"callback"` (for example `SteamInventoryEligiblePromoItemDefIDs_t`, `GSReputation_t`, `GSStatsStored_t`).
- Game server bootstrap and state methods: `InitGameServer`, `LogOn/LogOff`, `BLoggedOn`, `BSecure`, server descriptors (`SetServerName`, `SetMapName`, tags/data/region), networking packets, heartbeat controls.
- Auth/licensing pipeline symbols: `HAuthTicket`, `BeginAuthSession`, `EndAuthSession`, `CancelAuthTicket`, `UserHasLicenseForApp`.
- Stats API overloads captured by repeated method names with different param types (`GetUserStat`, `SetUserStat` for `int32` vs `float`).

**Dependencies**
- Steam primitive and domain types: `AppId_t`, `CSteamID`, `SteamAPICall_t`, `SteamItemDef_t`, `SteamItemInstanceID_t`, `EResult`, `EBeginAuthSessionResult`, `EUserHasLicenseForAppResult`, `HAuthTicket`.
- C/C++ interop assumptions: pointer params, explicit byte/element counts, mutable output buffers.

**Integration role**
- Likely consumed by Proton/lsteamclient codegen or dispatch glue to mirror Steam client/server APIs.
- Serves as authoritative signature map for marshalling, callback wiring, and overload differentiation in generated wrappers.

**Risks**
- Buffer/count mismatch risk is high if generated bindings ignore `*_count` metadata.
- Handle/resource leaks possible if `DestroyResult` is not paired with all inventory result-producing calls.
- Security-sensitive flows (`DeserializeResult`, auth ticket/session methods) can be misused if SteamID and ticket validation are skipped.
- Overloaded methods in JSON require deterministic resolver logic; weak handling can map calls to wrong signatures.
- Deprecated method presence (`SendItemDropHeartbeat`) may cause legacy-path confusion if not filtered.

**Study notes**
- Track full result-handle state machine: creation calls, async completion, read, destroy.
- Map each `callresult`/`callback` symbol to its struct definition and dispatch path elsewhere in the file/repo.
- Verify how this schema encodes overload identity (same `methodname`, different param lists) in downstream tooling.
- Cross-check `DeserializeResult` buffer-count key usage; this chunk shows a likely naming inconsistency (`buffer_count` references `punOutBufferSize` while param is `unBufferSize`).
