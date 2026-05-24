# Research: sources/gaming/proton/lsteamclient/cppISteamController_STEAMCONTROLLER_INTERFACE_VERSION.cpp

Source group: `group-017946-887a693a12f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient017.cpp`
- **Purpose:** Auto-generated thunk layer for `ISteamClient` interface version `SteamClient017`; unpacks RPC-style param structs, calls native Unix-side vtable (`u_ISteamClient_SteamClient017`), writes return values back.
- **Important symbols/configuration:** `NTSTATUS ISteamClient_SteamClient017_*`; paired `wow64_*` entrypoints behind `#if defined(__x86_64__) || defined(__aarch64__)`; callback pointer adapters like `manual_convert_SetWarningMessageHook_pFunction` and `manual_convert_*CPostAPIResultInProcess*`.
- **Dependencies:** `unix_private.h`; generated param structs (`*_params`); Unix interface object `u_ISteamClient_SteamClient017`; manual callback conversion helpers.
- **Integration role:** Compatibility boundary between Windows ABI callers and Proton’s Unix Steam client implementation for older Steam client API surface.
- **Risks:** `NTSTATUS` always returns `0` (transport success only), so method-level failures are only in `_ret`; ABI/pointer-size mismatch risk in wow64 paths; callback conversion correctness is critical for stability.
- **Study notes:** Version includes older/deprecated hooks (`DEPRECATED_GetISteamUnifiedMessages`, API result callback registration helpers) and lacks later interfaces like `GetISteamInput`, `GetISteamParties`, `GetISteamRemotePlay`.

### `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient018.cpp`
- **Purpose:** Same thunk pattern for `SteamClient018`.
- **Important symbols/configuration:** Same naming and wow64 duplication pattern; retains callback-conversion entrypoints and deprecated unified messages APIs.
- **Dependencies:** Same generated struct/vtable plumbing as v017.
- **Integration role:** Versioned ABI bridge for titles expecting `SteamClient018`.
- **Risks:** Same as v017 (silent `NTSTATUS 0`, conversion fragility, lifetime/handle misuse if caller violates contract).
- **Study notes:** Compared with v017, this adds newer accessors including `GetISteamGameSearch`, `GetISteamInput`, and `GetISteamParties`.

### `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient019.cpp`
- **Purpose:** Auto-generated bridge for `SteamClient019`.
- **Important symbols/configuration:** Mirrors v018 structure with full base + wow64 wrappers and manual callback adapters.
- **Dependencies:** `unix_private.h`, `u_ISteamClient_SteamClient019`, generated params/conversion helpers.
- **Integration role:** Maintains binary compatibility for another Steam client ABI revision.
- **Risks:** Same cross-ABI and callback thunking risks; wrapper uniformity means generator defects would replicate broadly.
- **Study notes:** Adds `GetISteamRemotePlay` relative to v018 while keeping prior newer calls (`GameSearch`, `Input`, `Parties`) and deprecated callback-related APIs.

### `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient020.cpp`
- **Purpose:** Wrapper set for `SteamClient020`.
- **Important symbols/configuration:** Same call-through form; includes `DestroyAllInterfaces`; still has `DEPRECATED_GetISteamUnifiedMessages`.
- **Dependencies:** Same generated interface and params model.
- **Integration role:** Transition ABI where interface lifecycle control (`DestroyAllInterfaces`) is surfaced in this version family.
- **Risks:** Destructive lifecycle call (`DestroyAllInterfaces`) raises ordering/lifetime risk if invoked unexpectedly; still opaque error mapping due to constant `NTSTATUS 0`.
- **Study notes:** Compared with v019, `Set_SteamAPI_CCheckCallbackRegisteredInProcess` wrappers are absent, but `DestroyAllInterfaces` appears.

### `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient021.cpp`
- **Purpose:** Auto-generated compatibility wrapper for `SteamClient021`.
- **Important symbols/configuration:** Same base/wow64 dual entrypoints; includes `DestroyAllInterfaces`; no `DEPRECATED_GetISteamUnifiedMessages` wrapper.
- **Dependencies:** `unix_private.h`, `u_ISteamClient_SteamClient021`, generated params and callback conversion helpers used by remaining methods.
- **Integration role:** Maintains API continuity while reflecting a pruned/de-evolved method set.
- **Risks:** Same ABI thunk risks; removal of methods across versions means wrong interface-version negotiation can fail at runtime.
- **Study notes:** Keeps `Input`, `Parties`, `RemotePlay`, `GameSearch`; drops deprecated unified messages getter seen in earlier versions.

### `sources/gaming/proton/lsteamclient/cppISteamClient_SteamClient023.cpp`
- **Purpose:** Wrapper implementation for `SteamClient023`.
- **Important symbols/configuration:** Same generated thunk template and wow64 duplication; includes `DestroyAllInterfaces`.
- **Dependencies:** Same as other `SteamClient` wrappers.
- **Integration role:** Later ABI bridge with a reduced surface compared to earlier versions.
- **Risks:** Version skew risk increases because several older accessors are gone; callers compiled for other versions must negotiate correctly.
- **Study notes:** In this snapshot, wrappers for `GetISteamGameSearch`, `GetISteamAppList`, `GetISteamMusicRemote`, and `DEPRECATED_GetISteamUnifiedMessages` are absent, indicating continued API surface cleanup.

### `sources/gaming/proton/lsteamclient/cppISteamController_STEAMCONTROLLER_INTERFACE_VERSION.cpp`
- **Purpose:** Wrapper for macro-named Steam Controller interface version (`STEAMCONTROLLER_INTERFACE_VERSION`), older controller API style.
- **Important symbols/configuration:** `Init` converts Windows path to Unix via `steamclient_dos_to_unix_path(..., 0)` and frees with `steamclient_free_path`; includes `GetControllerState`, haptics, and `SetOverrideMode`; wow64 duplicates.
- **Dependencies:** `unix_private.h`; path conversion helpers; `u_ISteamController_STEAMCONTROLLER_INTERFACE_VERSION`.
- **Integration role:** Handles ABI and path-semantic translation for controller config initialization and frame/haptic forwarding.
- **Risks:** Path conversion ownership must remain balanced (allocated/freed once); malformed DOS path inputs could fail before native call.
- **Study notes:** This interface is much narrower than `SteamController003` and is index-based (`unControllerIndex`) rather than handle/action-set oriented.

### `sources/gaming/proton/lsteamclient/cppISteamController_SteamController003.cpp`
- **Purpose:** Auto-generated thunk layer for `ISteamController` version `SteamController003` (action-set/action-origin era API).
- **Important symbols/configuration:** Wrappers for action sets (`GetActionSetHandle`, `ActivateActionSet`), digital/analog actions, origins, and haptics; struct-return methods write through `*params->_ret` (not scalar assignment).
- **Dependencies:** `unix_private.h`; `u_ISteamController_SteamController003`; generated param structs; wow64 variants.
- **Integration role:** Provides richer controller input interoperability for games using Steam Input action mapping APIs.
- **Risks:** Returned-struct copy semantics (`*params->_ret = ...`) depend on exact layout compatibility; handle validity and output buffer sizing (`originsOut`, `handlesOut`) are caller-sensitive.
- **Study notes:** Compared with the macro interface wrapper, this file reflects newer Steam Input concepts (controller handles + action metadata) and a significantly larger callable surface.

