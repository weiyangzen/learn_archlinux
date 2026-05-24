# Research: sources/gaming/proton/lsteamclient/cppISteamAppTicket_STEAMAPPTICKET_INTERFACE_VERSION001.cpp

Source group: `group-017944-15373f29604d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/LICENSE`
- **Purpose:** Legal terms for using/distributing Steamworks SDK within this subtree.
- **Important terms/config:** Nonexclusive, royalty-free, terminable license; redistribution allowed only for `redistributable_bin`; no reverse engineering/replacement of SDK; Valve can terminate immediately; WA law/King County venue.
- **Dependencies/Integration role:** Governs all source/build artifacts here that interface with Steamworks.
- **Risks:** Compliance risk if code or packaging distributes non-redistributable SDK pieces, bypasses SDK APIs, or implies Valve partnership.
- **Study notes:** Treat as a hard constraint for downstream packaging and any generated bindings.

## `sources/gaming/proton/lsteamclient/Makefile.in`
- **Purpose:** Build manifest for Wine/Proton `lsteamclient` bridge (`lsteamclient.dll` + `lsteamclient.so`).
- **Important symbols/configuration:**  
  - `MODULE=lsteamclient.dll`, `UNIXLIB=lsteamclient.so`  
  - `IMPORTS=user32 ws2_32`  
  - `EXTRADEFS=-DSTEAM_API_EXPORTS -Dprivate=public -Dprotected=public`  
  - Large `SOURCES` list spanning manual shims, generated glue, per-interface/version wrappers, unixlib entry points.
- **Dependencies:** Wine build system conventions, Steam API headers/types, `unix_private.h`, generated source pipeline.
- **Integration role:** Central composition point tying Windows-facing DLL thunks to Unix-side Steam implementations across many Steam interface versions.
- **Risks:** Version skew or missing generated file breaks ABI coverage; `private/protected -> public` macro hack can mask encapsulation assumptions.
- **Study notes:** Map source families: `win*` (Windows interface), `cppISteam*` (versioned generated thunk), `unix_*`/`unixlib*` (Unix bridge core).

## `sources/gaming/proton/lsteamclient/cppISteamAppList_STEAMAPPLIST_INTERFACE_VERSION001.cpp`
- **Purpose:** Auto-generated thunk layer for `ISteamAppList` v001.
- **Important symbols:** `ISteamAppList_*` and `wow64_*` wrappers for app list/query methods; `steamclient_unix_path_to_dos_path()` used in `GetAppInstallDir`.
- **Dependencies:** `unix_private.h`, `u_ISteamAppList_*` interface structs, path conversion helpers.
- **Integration role:** Converts generic RPC arg blocks into real C++ virtual calls on Unix-side interface object.
- **Risks:** Buffer/path conversion correctness depends on caller-provided sizes; wrappers always return `NTSTATUS 0`, so operational errors only flow through `_ret`.
- **Study notes:** Good reference for output-path normalization pattern in this bridge.

## `sources/gaming/proton/lsteamclient/cppISteamAppTicket_STEAMAPPTICKET_INTERFACE_VERSION001.cpp`
- **Purpose:** Auto-generated thunk for `ISteamAppTicket` v001 ownership ticket query.
- **Important symbols:** `GetAppOwnershipTicketData` (+ `wow64_` variant).
- **Dependencies:** `unix_private.h`, interface struct `u_ISteamAppTicket_*`.
- **Integration role:** Marshals raw pointers/lengths for ownership-ticket data from Windows call surface to Unix interface.
- **Risks:** Heavy pointer/size contract surface (`pvBuffer`, signatures, out-params); no wrapper-side validation.
- **Study notes:** Security-sensitive call path; inspect upstream caller validation if auditing memory safety.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION001.cpp`
- **Purpose:** Minimal v001 `ISteamApps` thunk.
- **Important symbols:** `GetAppData` (+ `wow64_`).
- **Dependencies:** `u_ISteamApps_STEAMAPPS_INTERFACE_VERSION001`.
- **Integration role:** Legacy ABI support for earliest apps interface.
- **Risks:** String buffer sizing delegated to caller/API implementation.
- **Study notes:** Baseline for API surface growth across later versions.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION002.cpp`
- **Purpose:** v002 `ISteamApps` thunk set.
- **Important symbols:** Subscription/state/language methods (`BIsSubscribed`, `BIsVACBanned`, `GetCurrentGameLanguage`, `BIsSubscribedApp`, etc.) plus wow64 variants.
- **Dependencies:** versioned `u_ISteamApps_*` struct.
- **Integration role:** Expands from v001 data query to account/license-state queries.
- **Risks:** Boolean/status semantics entirely delegated; wrapper has no normalization.
- **Study notes:** Mostly pure passthrough; useful for ABI map, not business logic.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION003.cpp`
- **Purpose:** v003 `ISteamApps` thunk set.
- **Important symbols:** Adds `BIsDlcInstalled` over v002 surface.
- **Dependencies:** versioned `u_ISteamApps_*`.
- **Integration role:** Introduces DLC-installed status in legacy-compatible bridge.
- **Risks:** Same passthrough risks; no wrapper guardrails.
- **Study notes:** Track deltas per version to understand client compatibility promises.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION004.cpp`
- **Purpose:** v004 `ISteamApps` thunk set.
- **Important symbols:** Adds DLC management and purchase-time calls (`GetEarliestPurchaseUnixTime`, `GetDLCCount`, `BGetDLCDataByIndex`, `InstallDLC`, `UninstallDLC`, etc.).
- **Dependencies:** `u_ISteamApps_*`.
- **Integration role:** Bridges both read and mutating DLC operations.
- **Risks:** Mutating methods return only transport success (`NTSTATUS 0`) at wrapper layer; failures must be interpreted from API return channel/callbacks.
- **Study notes:** First version here with significant side-effect methods.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION005.cpp`
- **Purpose:** v005 `ISteamApps` thunk set.
- **Important symbols:** Adds proof-of-purchase, beta name, corruption marking, depots list, install-dir conversion, app-installed query.
- **Notable config/logic:** `GetAppInstallDir` applies `steamclient_unix_path_to_dos_path`.
- **Dependencies:** `u_ISteamApps_*`, path conversion helper.
- **Integration role:** Deepens app-content management and filesystem-facing responses.
- **Risks:** Path conversion and output buffer sizing remain key correctness points.
- **Study notes:** Compare `GetInstalledDepots` signature with v006+ (parameter shape changes).

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION006.cpp`
- **Purpose:** v006 `ISteamApps` thunk set.
- **Important symbols:** Adds `GetAppOwner`, `GetLaunchQueryParam`; `GetInstalledDepots` now includes `appID` parameter; previous v005 surface retained.
- **Dependencies:** versioned struct + path conversion helper.
- **Integration role:** Ownership and launch-parameter access for newer clients.
- **Risks:** `GetAppOwner` writes through `*params->_ret`; correctness depends on generated param typing/alignment across arch variants.
- **Study notes:** Signature drift between versions is important for generated bindings and call marshaling tests.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION007.cpp`
- **Purpose:** v007 `ISteamApps` thunk set.
- **Important symbols:** Adds `GetDlcDownloadProgress` and `GetAppBuildId` on top of v006.
- **Dependencies:** `u_ISteamApps_*`.
- **Integration role:** Adds download telemetry/build metadata to apps bridge.
- **Risks:** Out-parameter handling for download byte counters has no local validation.
- **Study notes:** Good checkpoint for when build-id retrieval appears in `ISteamApps` versions.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION008.cpp`
- **Purpose:** v008 `ISteamApps` thunk set with broader launch/beta/trial APIs.
- **Important symbols:** `RequestAllProofOfPurchaseKeys`, `GetFileDetails` (DOS→Unix path conversion + free), `GetLaunchCommandLine`, family sharing/trial checks, DLC context, beta enumeration/info/set.
- **Dependencies:** `steamclient_dos_to_unix_path`, `steamclient_free_path`, versioned interface struct.
- **Integration role:** File/path and beta-management bridge for newer Steam clients.
- **Risks:** Dynamic path conversion memory lifecycle must stay paired; any mismatch would leak or crash.
- **Study notes:** First version here with explicit input path conversion and richer beta metadata APIs.

## `sources/gaming/proton/lsteamclient/cppISteamApps_STEAMAPPS_INTERFACE_VERSION009.cpp`
- **Purpose:** v009 `ISteamApps` thunk set.
- **Important symbols:** Mostly v008 parity; `GetBetaInfo` extended with `punLastUpdated`.
- **Dependencies:** same as v008.
- **Integration role:** Incremental ABI evolution while preserving prior API coverage.
- **Risks:** Extra out-param increases ABI fragility across 32/64-bit thunk structs.
- **Study notes:** Version-to-version deltas are very small; generated code consistency matters more than logic.

## `sources/gaming/proton/lsteamclient/cppISteamBilling_SteamBilling002.cpp`
- **Purpose:** Large auto-generated thunk for legacy `ISteamBilling` v002.
- **Important symbols:** Purchase init/complete/cancel flows, card/billing/shipping CRUD, license/receipt inspection, payment-method-specific methods (PayPal, ClickAndBuy), activation code flows.
- **Dependencies:** `u_ISteamBilling_SteamBilling002`, extensive pointer/string/out-param contracts, wow64 variants.
- **Integration role:** Exposes old Steam billing API surface through Wine/Proton compatibility layer.
- **Risks:** High sensitivity due to PII/payment fields; wrappers perform no validation/sanitization; many raw buffers and out-pointers.
- **Study notes:** Legacy-heavy interface (`Obsolete_*` methods present); prioritize safety review at caller boundaries rather than in these thin thunks.

## `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient006.cpp`
- **Purpose:** Auto-generated thunk for core `ISteamClient` v006 lifecycle/factory API.
- **Important symbols:** Pipe/user lifecycle (`CreateSteamPipe`, `CreateGlobalUser`, `ReleaseUser`), interface factories (`GetISteamUser/Friends/Utils/Apps/...`), frame/tick (`RunFrame`), telemetry (`GetIPCCallCount`), network binding (`SetLocalIPBinding`).
- **Dependencies:** `u_ISteamClient_SteamClient006`, version-string-based interface acquisition.
- **Integration role:** Root entrypoint for obtaining most other Steam subsystem interfaces in this bridge.
- **Risks:** Handle lifecycle misuse (pipes/users) can cascade into invalid interface pointers; wrappers themselves do not enforce sequencing.
- **Study notes:** This file is key for understanding overall object graph and how versioned interfaces are requested/stitched together.

