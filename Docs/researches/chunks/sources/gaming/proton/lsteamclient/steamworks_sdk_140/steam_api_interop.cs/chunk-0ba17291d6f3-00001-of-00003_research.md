## `sources/gaming/proton/lsteamclient/steamworks_sdk_140/steam_api_interop.cs` (chunk 1/3)

### Purpose
Auto-generated C# interop layer for Steamworks SDK 1.40. It bridges managed code to native `Steam_api` exports via P/Invoke and defines managed API surface types (`ISteam*`) plus concrete wrapper classes (`CSteamClient`, `CSteamUser`, `CSteamFriends` in this chunk).

### Important symbols and configuration
- `Valve.Interop.NativeEntrypoints`: very large set of `[DllImport("Steam_api", EntryPoint=...)]` declarations.
- Callback plumbing: many `delegate` types plus paired `C..._SetCallback` / `C..._SetCallResult` and `..._Remove...` native bindings.
- Managed API contracts: abstract classes like `ISteamClient`, `ISteamUser`, `ISteamFriends`, etc., mirroring Steam interfaces.
- Concrete wrappers (partial in this chunk): `CSteamClient`, `CSteamUser`, `CSteamFriends`.
- Guard pattern: each wrapper uses `CheckIfUsable()` to throw if backing pointer is `IntPtr.Zero`.

### Dependencies
- Native dependency: `Steam_api` dynamic library must be present/loadable.
- Managed namespaces: `System.Runtime.InteropServices`, `Valve.Steamworks`, `Valve.Interop`.
- Many Steamworks model types referenced but defined elsewhere: `CSteamID`, `FriendGameInfo_t`, `LeaderboardEntry_t`, `SteamUGCDetails_t`, `SteamParamStringArray_t`, etc.

### Integration role
This file is the low-level boundary between managed gameplay/integration code and Steam runtime APIs (user auth, friends, UGC, stats, networking, overlays, inventory, game server, callbacks). Higher-level code would call wrapper methods rather than raw P/Invoke.

### Risks / quality concerns observed in this chunk
- Marshaling risk: many port-like parameters are typed as `char` (e.g., `usPort`, `nPort`), which is unusual for C/C++ `uint16` ports and may cause interop mismatch.
- String buffer patterns: several signatures use `string` where mutable buffers are typically expected in native APIs; some use `StringBuilder`, but consistency is uneven.
- High-risk construction pattern: methods like `CSteamClient.GetISteamUser()` do `Marshal.PtrToStructure(result, typeof(ISteamUser))` on abstract `ISteam*` types; this is likely invalid/useless at runtime unless special handling exists elsewhere.
- Large generated surface increases maintenance/debug difficulty; single signature mismatch can create silent runtime faults.
- Chunk is partial and cuts off mid-`CSteamFriends`, so full implementation behavior is not yet visible.

### Study notes
- Treat this as generated artifact; changes should usually be made in the generator/source schema, not directly here.
- Verify interop correctness by checking:
  - native Steamworks C signatures vs C# types,
  - callback lifetime/GC pinning strategy,
  - whether returned interface pointers should be wrapped via `new CSteamX(ptr)` instead of `PtrToStructure`.
- When reading next chunks, focus on whether this pattern repeats and whether there are helper marshaling utilities that mitigate these issues.
