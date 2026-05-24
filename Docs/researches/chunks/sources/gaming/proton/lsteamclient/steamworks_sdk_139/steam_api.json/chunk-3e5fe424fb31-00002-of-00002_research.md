## `sources/gaming/proton/lsteamclient/steamworks_sdk_139/steam_api.json` (chunk `00002/00002`)

### Purpose
This chunk is API metadata for Steamworks interfaces, likely used for binding/generated wrappers in Proton `lsteamclient`. It enumerates class methods, return types, params, array-size annotations, and async `callresult` types.

### Important symbols and configuration in this chunk
- Interface groups covered:
  - `ISteamInventory` (item generation/consumption/exchange/promo/item-def queries)
  - `ISteamVideo` (video URL lookup, broadcast status)
  - `ISteamGameServer` (server lifecycle, auth, network packet plumbing, metadata/heartbeats, clan/reputation compatibility calls)
  - `ISteamGameServerStats` (server-side user stats/achievements read/write/store)
- Metadata fields with integration significance:
  - `classname`, `methodname`, `returntype`, `params`
  - `callresult` for async APIs returning `SteamAPICall_t`
  - `array_count`, `out_array_count`, `out_string_count` for buffer/length coupling
  - `desc` notes include deprecation/behavior cues (e.g., deprecated heartbeat/drop behavior)
- Types repeatedly used:
  - `CSteamID`, `SteamInventoryResult_t`, `SteamItemDef_t`, `SteamItemInstanceID_t`
  - `AppId_t`, `SteamAPICall_t`, `HAuthTicket`
  - auth/license enums (`EBeginAuthSessionResult`, `EUserHasLicenseForAppResult`)

### Dependencies
- Depends on Steamworks SDK type system and callback/result structs.
- Likely consumed by codegen or dispatch layers that map this JSON schema to ABI-compatible client/server interfaces.
- Uses pointer-heavy C/C++ signatures and explicit buffer sizing contracts.

### Integration role
- Serves as a contract source for:
  - Method signature validation
  - Marshaling/unmarshaling arrays and output buffers
  - Async callresult routing
  - Supporting both game client inventory/video and dedicated game server/stat APIs in one manifest

### Risks
- High footgun risk around size-coupled arrays and output buffers (`*_ArraySize`, `out_string_count`): mismatch can cause truncation or memory issues in bindings.
- Overloaded method names (`GetUserStat`, `SetUserStat`) require unambiguous overload handling in generators.
- Deprecated method presence (`SendItemDropHeartbeat`) can lead to stale integrations if not filtered.
- This is a partial view (chunk starts mid-record), so completeness/cross-reference checks must include earlier bytes.

### Study notes
- Track async patterns: any `SteamAPICall_t` + `callresult` pair should map to callback/result handling paths.
- For inventory flows, distinguish definition IDs (`SteamItemDef_t`) vs instance IDs (`SteamItemInstanceID_t`) to avoid logic bugs.
- For server auth flows, read signatures as a sequence: ticket creation, begin/end session, cancel ticket, license/group checks.
- When reviewing generated bindings, prioritize tests around:
  - array-length coupling
  - out-buffer sizing behavior
  - overloaded stat methods

