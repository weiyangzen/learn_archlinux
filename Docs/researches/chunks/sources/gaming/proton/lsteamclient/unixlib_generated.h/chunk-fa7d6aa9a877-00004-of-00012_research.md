## `sources/gaming/proton/lsteamclient/unixlib_generated.h` (chunk `00004/00012`)

### Purpose
This chunk is auto-generated ABI glue for Steamworks calls, defining per-method parameter structs used by Unix-side dispatch in Proton/lsteamclient. It mirrors multiple interface versions and provides both native and WoW64 marshalling layouts.

### Important symbols / configuration
- Core framing:
  - `struct u_iface` present in every call packet (common call metadata/dispatch key).
  - `_ret` field encoded per method (`int8_t`, `uint32_t`, `uint64_t`, or `u_buffer` for string-like returns).
- 32/64-bit bridging:
  - Paired structs: `ISteam..._params` and `wow64_ISteam..._params`.
  - `W32_PTR(...)` macro wraps pointer fields for WoW64-safe translation.
- Major interfaces covered in this chunk:
  - `ISteamUGC` versions `014`, `015`, `016`, `017`, `018`, `020`, `021`.
  - `ISteamUnifiedMessages` v001.
  - `ISteamUserStats` v001–v005 (partially shown).
- Versioned UGC deltas visible here:
  - v017 introduces content descriptor APIs (`Add/RemoveContentDescriptor`, descriptor query retrieval).
  - v018 adds `bAllowAdminTags` in `SetItemTags` and `GetUserContentDescriptorPreferences`.
  - v020 adds admin/game-version controls (`SetAdminQuery`, `SetRequiredGameVersions`, supported game version query calls).
  - v021 adds local subscription state controls (`SetItemsDisabledLocally`, load order, downloaded-item listing, `bIncludeLocallyDisabled` variants).

### Dependencies
- Depends on external type/macro definitions not shown in this chunk:
  - `u_iface`, `u_buffer`, `W32_PTR`.
  - Steam ID/types: `CGameID`, `CSteamID`.
  - Wrapped payload structs: `w_SteamUGCDetails_t_128x`, `w_SteamUGCDetails_t_160`, `w_SteamParamStringArray_t` and wow64 forms.
- Generated naming convention ties directly to Steam interface version strings (e.g., `STEAMUGC_INTERFACE_VERSION021`).

### Integration role
- Acts as stable wire-format contracts between caller stubs and Unixlib handlers.
- Enables runtime selection by interface version while preserving backward compatibility across Steamworks evolution.
- WoW64 variants are critical for Windows 32-bit game binaries calling 64-bit host-side code.

### Risks
- ABI fragility: field order/type changes break marshalling silently.
- Bool-like `int8_t` usage can cause subtle compatibility bugs if callers treat as `bool`/`int`.
- Pointer-bearing calls (`char*`, arrays, output buffers) are high-risk for bounds/ownership errors.
- Suspicious generated identifiers appear (e.g., `eMatchingeMatchingUGCTypeFileType`), suggesting upstream generator quirks.
- Chunk starts mid-symbol (`pdate_params`), so complete correctness needs adjacent chunks.

### Study notes
- Treat this file as generated artifact; investigate generator templates for real logic changes.
- For behavior analysis, trace a single API across:
  1. non-wow64 struct,
  2. wow64 struct,
  3. dispatch implementation using `u_iface`.
- Pay special attention to version-to-version struct diffs in UGC APIs; they indicate compatibility breakpoints and feature rollout timing.
