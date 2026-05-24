## CHUNK: `sources/gaming/proton/lsteamclient/unixlib_generated.h` (tail section)

### Purpose
This chunk appears to be the **end of a generated dispatch enum/list** for `ISteamUtils` interface version `SteamUtils010`, plus C/C++ linkage guards. It defines callable Unix-side entry points (likely RPC/bridge IDs) used by Proton’s `lsteamclient` layer.

### Important symbols / configuration observed
- Large contiguous symbol block:
  - `unix_ISteamUtils_SteamUtils010_*`
- Functional groups present in this tail:
  - Activity/time/state: `GetSecondsSinceAppActive`, `GetServerRealTime`, `GetCurrentBatteryPower`
  - Network/environment: `GetIPCountry`, `GetIPv6ConnectivityState`, `GetConnectedUniverse`
  - Overlay/UI: `SetOverlayNotificationPosition`, `IsOverlayEnabled`, `BOverlayNeedsPresent`, `SetOverlayNotificationInset`
  - Async call plumbing: `IsAPICallCompleted`, `GetAPICallFailureReason`, `GetAPICallResult`, `GetIPCCallCount`
  - Input/text filtering: `ShowGamepadTextInput`, `GetEnteredGamepadTextInput`, `InitFilterText`, `FilterText`, `ShowFloatingGamepadTextInput`
  - Platform/device flags: `IsSteamRunningInVR`, `IsSteamInBigPictureMode`, `IsSteamRunningOnSteamDeck`, `IsSteamChinaLauncher`
- Termination + linkage:
  - Closing `};`
  - `#ifdef __cplusplus` / `extern "C"` close block

### Dependencies
- Depends on generated symbol naming conventions and a matching implementation side that resolves each `unix_ISteamUtils_SteamUtils010_*` entry.
- Depends on Steamworks interface versioning (`SteamUtils010`) staying aligned with caller/callee expectations.
- Depends on C ABI compatibility across C/C++ translation units (via `extern "C"` guards).

### Integration role
- Likely acts as **ABI-stable glue** between higher-level Steam API consumers and Unix-side Steam client shims in Proton/Wine.
- Symbol order is likely significant if used as dispatch IDs; this section is probably part of a larger generated call table.

### Risks
- **Version skew risk**: if Steam interface methods change but generated header/implementation are not regenerated together.
- **Ordering risk**: reordering or insertion in enum-like dispatch lists can silently break call routing.
- **Feature-gating risk**: newer methods (`SteamDeck`, VR streaming, floating gamepad input) may require runtime capability checks outside this header.

### Study notes
- Verify where this list is consumed (dispatcher switch/table) and whether IDs are positional.
- Compare `SteamUtils010` against adjacent versions in the same generated file to track compatibility strategy.
- Trace generation source/script for this header to understand regeneration workflow and update safety checks.
