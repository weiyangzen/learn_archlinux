## `sources/gaming/proton/lsteamclient/unix_private_generated.h` (chunk `aee6e980994c-00005-of-00006`)

- **Purpose**
  - This chunk is a large auto-generated declaration block of Steam API bridge entrypoints, not implementations.
  - It exposes `NTSTATUS` thunk prototypes that map versioned Steam interfaces/methods to Proton/Wine call handlers.
  - The chunk starts mid-symbol (`amAppList( void * );`), confirming this is a partial slice of a much larger generated header.

- **Important symbols / patterns**
  - Every method appears in paired forms:
    - `ISteam..._<InterfaceVersion>_<Method>( void * )`
    - `wow64_ISteam..._<InterfaceVersion>_<Method>( void * )`
  - Naming encodes interface + ABI version + method, e.g.:
    - `ISteamClient_SteamClient020_DestroyAllInterfaces`
    - `ISteamController_SteamController008_GetGlyphForXboxOrigin`
    - `ISteamFriends_SteamFriends018_RequestFriendRichPresence`
    - `ISteamGameServer_SteamGameServer015_SetAdvertiseServerActive`
    - `ISteamInput_SteamInput006_SetDualSenseTriggerEffect`
  - `DEPRECATED_...` and `..._Legacy` methods are preserved, indicating backward ABI coverage.
  - Visible interface-version ranges in this chunk include:
    - `ISteamClient`: `018`–`023`
    - `ISteamController`: `003`–`008`
    - `ISteamFriends`: `001`–`018`
    - `ISteamGameServer`: `002`–`015`
    - `ISteamInput`: `001`, `002`, `005`, `006`
    - plus `ISteamGameCoordinator001`, `ISteamGameServerStats001`, `ISteamGameStats001`, `ISteamMasterServerUpdater001`, `ISteamGameSearch001`, `ISteamMatchMaking001+`

- **Dependencies**
  - Depends on `NTSTATUS` and Wine/Proton low-level calling conventions.
  - Depends on Steamworks interface versioning and generated symbol naming discipline.
  - Depends on matching implementation/dispatch units elsewhere (this header only declares functions).

- **Integration role**
  - Serves as ABI contract glue between Windows-side calls and Unix-side Steam client/server/input subsystems.
  - The `wow64_` variants indicate explicit 32-bit-on-64-bit marshalling paths alongside native paths.
  - Supports broad backward compatibility by retaining many historical interface versions in parallel.

- **Risks**
  - **Version drift risk:** if Steam adds/removes methods, generated declarations and dispatch tables can desync.
  - **wow64 parity risk:** missing or mismatched `wow64_` wrappers can break 32-bit titles under Proton.
  - **Deprecated surface risk:** legacy methods increase maintenance and regression surface.
  - **Mechanical fragility:** this file is too large for manual edits; hand edits are error-prone and likely overwritten by generation.

- **Study notes**
  - Treat as generated artifact; investigate generator scripts/templates rather than editing this header directly.
  - Verify 1:1 mapping between declared symbols here and implementation/export registration files.
  - Track interface evolution by diffing version blocks (`SteamFriends017` vs `018`, `SteamInput005` vs `006`, etc.) to understand feature introduction points.
  - Because this is a partial chunk, confirm boundaries in adjacent chunks before drawing conclusions about complete coverage.
