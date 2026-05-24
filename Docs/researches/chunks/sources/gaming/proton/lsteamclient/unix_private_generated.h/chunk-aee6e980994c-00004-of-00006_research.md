## Chunk Notes: `sources/gaming/proton/lsteamclient/unix_private_generated.h` (chunk-aee6e980994c-00004-of-00006)

- **Purpose**
  - This chunk is an auto-generated export/thunk declaration block: a large list of `NTSTATUS ... (void *)` entry points for Steam interfaces.
  - It maps many Steamworks interface-version/method combinations into uniform wrapper symbols, including `wow64_` variants.

- **Important symbols / configuration patterns**
  - Naming pattern: `ISteam<Interface>_<INTERFACE_VERSION>_<Method>` and `wow64_ISteam...`.
  - All prototypes use `NTSTATUS` return and erased `void *` argument, implying shared marshalling/unmarshalling infrastructure elsewhere.
  - Versioning is embedded in symbol names (e.g., `STEAMUGC_INTERFACE_VERSION010` through `021`, `STEAMUSERSTATS_INTERFACE_VERSION001` through `013`, `SteamClient006`+).
  - `wow64_` siblings indicate explicit 32-bit-on-64-bit thunk paths.
  - Some symbols are marked `DEPRECATED` in-name, showing compatibility retention.

- **Observed API surface in this chunk**
  - Heavy `ISteamUGC` coverage across many versions: query APIs, item update/upload, subscriptions, dependencies, content descriptors, workshop EULA, load-order/local-disable controls.
  - `ISteamUnifiedMessages` v001 methods.
  - `ISteamUserStats` versions with progressive feature growth: achievements/stats, user stats, leaderboards, global stats, progress limits.
  - `ISteamVideo` versions (`V001`, `V002`, `V007`).
  - Legacy `ISteamBilling_SteamBilling002` purchase/license/receipt methods.
  - `ISteamClient` version ladder (`SteamClient006` onward) adding interface getters over time (`UGC`, `Inventory`, `Video`, `AppList`, `Music`, `HTMLSurface`, etc.).

- **Dependencies and integration role**
  - Depends on shared type definitions (`NTSTATUS`) and generated dispatch runtime that interprets the `void *` call payload.
  - Acts as ABI glue between Windows-facing Steam client calls and Unix/Proton implementation, with per-interface-version compatibility.
  - Serves as a symbol contract for loader/dispatcher code generated in companion files.

- **Risks**
  - ABI fragility: wrong marshalling layout behind a `void *` prototype can silently break calls.
  - Version drift risk: adding/removing Steamworks methods requires regeneration to keep wrappers in sync.
  - Large surface area increases maintenance/debug complexity; duplicate near-identical symbols are easy to misroute in dispatch tables.
  - Chunk starts mid-token (`ION010_StopPlaytimeTracking`), confirming this is a partial view and not safe for structural conclusions beyond declarations.

- **Study notes**
  - Treat as generated artifact; primary logic likely lives in shared thunk/dispatch implementation files.
  - For deeper analysis, cross-reference where these symbol names are bound to handler tables and argument codecs.
  - Useful for tracking Steamworks feature evolution by interface version without reading SDK docs directly.
