## `sources/gaming/proton/lsteamclient/unix_private_generated.h` (chunk `aee6e980994c-00003-of-00006`)

### Purpose
This chunk is a generated declaration block for Proton’s `lsteamclient` Unix bridge, listing syscall/thunk entry points for many Steam interfaces and interface versions. It is declaration-only (function prototypes), not implementation.

### Important symbols / configuration
- Core naming pattern: `ISteam<Interface>_<INTERFACE_VERSION>_<Method>(void *)`.
- WoW64 parallel entry points: `wow64_ISteam<...>(void *)` for 32-bit caller support on 64-bit hosts.
- Return type is uniformly `NTSTATUS`, suggesting Wine/NT-style call boundary handling.
- Interface-version tokens are embedded in names (examples: `STEAMHTTP_INTERFACE_VERSION001..003`, `STEAMREMOTESTORAGE_INTERFACE_VERSION001..016`, `STEAMUGC_INTERFACE_VERSION001..010`).
- Methods are grouped by Steam subsystem:
  - `ISteamHTMLSurface` input/UI methods.
  - `ISteamHTTP` request/response/cookie/timeout methods across versions.
  - `ISteamInventory` result/item/property/price/purchase/update flows.
  - `ISteamMusic`, `ISteamMusicRemote`, `ISteamParentalSettings`.
  - `ISteamRemotePlay` session/invite/direct-input/mouse APIs.
  - `ISteamRemoteStorage` cloud file + workshop publishing APIs (large version progression).
  - `ISteamScreenshots`, `ISteamTimeline`, `ISteamUGC`.
- Chunk starts/ends mid-symbol stream (first token is truncated; tail truncates in `...INTERFACE_VERSION010_StopPlaytimeTracking...`).

### Dependencies
- Depends on `NTSTATUS` definition and the generated marshalling/dispatch implementation elsewhere.
- Depends on Steamworks interface versioning semantics; these names must match the runtime ABI exactly.
- Implies dependence on WoW64 thunk machinery for `wow64_` variants.

### Integration role
This header is likely consumed by generated dispatcher/thunk source that:
- unmarshals `void *` argument blobs,
- routes by exact symbol/version,
- bridges Windows-side Steam API calls to Unix-side Steam client behavior in Proton/Wine.

### Risks
- Very high ABI fragility: symbol/version mismatch breaks calls silently or at runtime.
- `void *` parameter shape is opaque here; any marshalling drift is hard to detect at compile time.
- Duplication across many versions increases generator-maintenance risk.
- Incomplete chunk context means no visibility here into guards, typedefs, or dispatch table linkage.

### Study notes
- Track API evolution by diffing method sets per interface version (good examples in this chunk):
  - `ISteamHTTP` adds streaming/cookie/cert/timeout controls over v001→v003.
  - `ISteamRemoteStorage` expands from basic file ops to async IO, workshop publishing, vote/query APIs, local change tracking, and batch writes by v016.
  - `ISteamUGC` grows from query-only to full authoring/subscription/playtime-tracking flows by v010.
- For reverse-engineering call paths, use naming triplet as key: `<interface> + <version> + <method>`.
- Validate that each non-`wow64_` symbol has a corresponding `wow64_` symbol when auditing generator completeness.
