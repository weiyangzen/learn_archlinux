# Research: sources/gaming/proton/lsteamclient/cppISteamInventory_STEAMINVENTORY_INTERFACE_V001.cpp

Source group: `group-017953-0fc8df9bc99f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/cppISteamHTTP_STEAMHTTP_INTERFACE_VERSION001.cpp`
- **Purpose:** Auto-generated thunk layer exposing `ISteamHTTP` v001 methods through a generic `void *args` call boundary.
- **Important symbols/configuration:** `NTSTATUS ISteamHTTP_STEAMHTTP_INTERFACE_VERSION001_*`; `u_ISteamHTTP_STEAMHTTP_INTERFACE_VERSION001`; conditional `wow64_*` thunks under `#if defined(__x86_64__) || defined(__aarch64__)`.
- **Dependencies:** `unix_private.h` for param structs/types; underlying `iface->...` implementation provides real behavior.
- **Integration role:** Bridges Steam HTTP request lifecycle operations (create/configure/send/read/release) between caller ABI and Unix-side interface object.
- **Risks:** `NTSTATUS` always returns `0`, so real success/failure is only in `params->_ret`; bad struct packing or wrong interface pointer causes silent corruption/crash.
- **Study notes:** Baseline HTTP interface; use as diff anchor for v002/v003 feature growth.

## `sources/gaming/proton/lsteamclient/cppISteamHTTP_STEAMHTTP_INTERFACE_VERSION002.cpp`
- **Purpose:** Same thunk pattern for `ISteamHTTP` v002, with expanded API surface.
- **Important symbols/configuration:** Adds wrappers for streaming + cookie + timeout/cert controls: `SendHTTPRequestAndStreamResponse`, `GetHTTPStreamingResponseBodyData`, cookie container APIs, `SetHTTPRequestRequiresVerifiedCertificate`, `SetHTTPRequestAbsoluteTimeoutMS`, `GetHTTPRequestWasTimedOut`.
- **Dependencies:** Same as v001 (`unix_private.h`, generated param structs, `u_ISteamHTTP_STEAMHTTP_INTERFACE_VERSION002`).
- **Integration role:** Extends HTTP bridge to support incremental response reads and stricter transport/session controls expected by newer Steam clients.
- **Risks:** More pointer-heavy out-params and handle management increase ABI mismatch risk; same `NTSTATUS=0` masking pattern.
- **Study notes:** Compare directly with v001 to isolate semantic additions; useful for compatibility matrix by interface version.

## `sources/gaming/proton/lsteamclient/cppISteamHTTP_STEAMHTTP_INTERFACE_VERSION003.cpp`
- **Purpose:** Thunk layer for `ISteamHTTP` v003.
- **Important symbols/configuration:** Function set in this snippet matches v002 (same streaming/cookie/timeout/cert methods, same wow64 guards).
- **Dependencies:** `unix_private.h`; `u_ISteamHTTP_STEAMHTTP_INTERFACE_VERSION003`.
- **Integration role:** Versioned ABI endpoint for clients requesting v003 while keeping the same bridging pattern.
- **Risks:** Apparent API parity with v002 can hide subtle struct/enum ABI differences in headers; cannot assume binary interchangeability without header-level check.
- **Study notes:** Verify whether v003 is semantic alias or ABI-only bump by inspecting generated param struct definitions.

## `sources/gaming/proton/lsteamclient/cppISteamInput_SteamInput001.cpp`
- **Purpose:** Auto-generated thunk wrappers for early Steam Input interface (`SteamInput001`).
- **Important symbols/configuration:** Core controller/action-set methods, digital/analog action data/origins, haptics/LED, origin translation, remote play session ID; `Init()` has no args; `RunFrame()` no args.
- **Dependencies:** `unix_private.h`; `u_ISteamInput_SteamInput001`; wow64 thunk variants.
- **Integration role:** ABI bridge for legacy Steam Input consumers in Proton/lsteamclient.
- **Risks:** Struct-return calls use `*params->_ret = ...` (copy into caller memory), sensitive to layout/alignment; callback cadence depends on caller invoking `RunFrame`.
- **Study notes:** Good baseline for pre-manifest-path, pre-extended-haptics behavior.

## `sources/gaming/proton/lsteamclient/cppISteamInput_SteamInput002.cpp`
- **Purpose:** Same thunk model for `SteamInput002`.
- **Important symbols/configuration:** API set in snippet is effectively same shape as `SteamInput001` (still no-arg `Init`, no-arg `RunFrame`).
- **Dependencies:** `unix_private.h`; `u_ISteamInput_SteamInput002`; wow64 wrappers.
- **Integration role:** Provides version-specific ABI compatibility for slightly newer Steam Input clients.
- **Risks:** Version bump without obvious method changes can still imply enum/struct changes elsewhere; requires header comparison.
- **Study notes:** Treat as compatibility checkpoint between early and later (005/006) input APIs.

## `sources/gaming/proton/lsteamclient/cppISteamInput_SteamInput005.cpp`
- **Purpose:** Thunk layer for richer `SteamInput005` interface.
- **Important symbols/configuration:**  
  `Init(bool bExplicitlyCallRunFrame)`, `SetInputActionManifestFilePath`, `RunFrame(bool bReservedValue)`, `BWaitForData`, `BNewDataAvailable`, device callbacks, digital/analog action-name string helpers, extended vibration/haptics, session config query.
- **Dependencies:** `unix_private.h`; `u_ISteamInput_SteamInput005`; path helpers `steamclient_dos_to_unix_path` + `steamclient_free_path` for manifest path translation.
- **Integration role:** Bridges newer Steam Input model with explicit frame/data flow and action-manifest path handling across Windows/Unix path conventions.
- **Risks:** Path translation/memory lifetime bugs are possible around manifest path conversion; more optional polling/wait APIs can cause deadlocks or missed input if misused.
- **Study notes:** Key transition point from legacy input API to modern feature set; inspect path helper behavior for edge cases.

## `sources/gaming/proton/lsteamclient/cppISteamInput_SteamInput006.cpp`
- **Purpose:** Thunk wrappers for `SteamInput006`, continuing 005 model.
- **Important symbols/configuration:** Largely same as 005 plus `SetDualSenseTriggerEffect` wrapper for PS5 trigger effects.
- **Dependencies:** Same as 005, including DOS→Unix path conversion for manifest file path.
- **Integration role:** Latest shown input bridge, adding device-specific advanced capability while keeping versioned ABI stability.
- **Risks:** New device-effect struct pointer (`pParam`) is ABI-sensitive; wow64 path requires strict packing correctness for effect params.
- **Study notes:** Compare with 005 to isolate only incremental additions; validate DualSense param struct definitions in headers.

## `sources/gaming/proton/lsteamclient/cppISteamInventory_STEAMINVENTORY_INTERFACE_V001.cpp`
- **Purpose:** Auto-generated thunk layer for Steam Inventory v001 API.
- **Important symbols/configuration:** Result-handle lifecycle (`GetResult*`, `DestroyResult`, serialize/deserialize), item queries, generation/promo/drop/trade/exchange/consume ops, item-definition property queries, promo eligibility queries.
- **Dependencies:** `unix_private.h`; `u_ISteamInventory_STEAMINVENTORY_INTERFACE_V001`; wow64 thunks for cross-arch calls.
- **Integration role:** ABI bridge enabling game-side inventory operations to reach Unix Steam client implementation.
- **Risks:** Handle/resource lifecycle errors if callers skip `DestroyResult`; buffer-size out-params (`pun*Size`) require strict two-pass usage to avoid truncation/overflow; `NTSTATUS=0` again hides transport-level failure in wrapper layer.
- **Study notes:** Inventory API is async-handle heavy; map which methods trigger callbacks vs immediate data by reviewing corresponding interface docs/headers.

