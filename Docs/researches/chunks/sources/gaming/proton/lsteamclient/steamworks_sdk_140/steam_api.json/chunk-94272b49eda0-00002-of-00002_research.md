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
