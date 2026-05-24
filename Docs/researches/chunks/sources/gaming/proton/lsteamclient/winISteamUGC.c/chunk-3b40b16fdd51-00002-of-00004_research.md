## CHUNK: `sources/gaming/proton/lsteamclient/winISteamUGC.c` (bytes 262144–524288)

### Purpose
This chunk implements Windows-facing `ISteamUGC` adapter methods for interface versions `009`, `010`, `012`, `013`, `014`, and beginning of `015`.  
Each method packages args into a versioned `*_params` struct, calls `STEAMCLIENT_CALL(...)` against `u_iface`, then returns `_ret` (or void).

### Important symbols / configuration
- `DEFINE_THISCALL_WRAPPER(...)`: declares x86 thiscall ABI wrappers with explicit stack sizes.
- `STEAMCLIENT_CALL(...)`: core bridge call into underlying Steam client backend.
- `struct w_iface` + `u_iface`: wrapper object holds backend interface handle.
- `IsBadStringPtrA(...)`: pre-call pointer/string probing on many `const char *` args.
- Vtable machinery:
  - `__ASM_VTABLE(...)` with strict function ordering per interface version.
  - `create_winISteamUGC_STEAMUGC_INTERFACE_VERSION00X(...)` allocates iface + vtable.
  - Vtable sizes shown here: `v009=67`, `v010=74`, `v012=76`, `v013=78`, `v014=79`.
- RTTI metadata via `DEFINE_RTTI_DATA0(..., ".?AVISteamUGC@@")`.

### Version evolution visible in this chunk
- `v010` adds dependency/app-dependency/delete-item APIs.
- `v012` adds cursor-based query variant (`CreateQueryAllUGCRequest_2`) and `SetAllowLegacyUpload`.
- `v013` adds `GetQueryUGCKeyValueTag_2` and `RemoveAllItemKeyValueTags`.
- `v014` adds `AddRequiredTagGroup`.
- `v015` begins adding tag display/query methods and EULA methods (`ShowWorkshopEULA`, `GetWorkshopEULAStatus`), though chunk ends mid-implementation.

### Dependencies
- Internal macro/framework dependencies: wrapper macros, asm vtable builders, allocation helpers.
- Version-specific param structs/types such as:
  - `ISteamUGC_STEAMUGC_INTERFACE_VERSION0XX_*_params`
  - `w_SteamUGCDetails_t_128x`, `w_SteamParamStringArray_t`
- Likely tied to Wine/Proton ABI compatibility layer and generated Steam API bindings.

### Integration role
This is the ABI boundary layer: it exposes Windows-compatible `ISteamUGC` objects/method tables to games while forwarding behavior to a Unix-side Steam client implementation through `u_iface`.

### Risks
- ABI fragility: vtable order/count must exactly match each Steam interface version.
- High duplication across versions increases drift/copy-paste bug risk.
- Symbol oddities like `eMatchingeMatchingUGCTypeFileType` suggest generated-name artifacts; easy to misread/mis-map.
- `IsBadStringPtrA` is legacy/heuristic validation and may not guarantee safe memory access semantics.
- Chunk is partial (`v015` cut mid-function), so full behavior for later methods is not visible here.

### Study notes
- Build a per-version method matrix from this file to verify additions/reordering.
- Audit generated param structs and vtable entries together; mismatches here are high-severity runtime bugs.
- If refactoring, preserve binary layout first; de-dup should be template/generated, not manual abstraction that can reorder entries.
