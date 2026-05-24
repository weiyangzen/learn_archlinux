# Research: sources/gaming/wine/dlls/atl80/atl80.manifest

Source group: `group-018482-98f2c6d55cf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/atl80/Makefile.in`
- **Purpose:** Build definition for Wine’s `atl80.dll` (ATL v8 compatibility layer) and its import library `atl80`.
- **Important symbols/config:** `MODULE=atl80.dll`, `IMPORTLIB=atl80`, `EXTRADEFS=-D_ATL_VER=_ATL_VER_80`, `PARENTSRC=../atl`.
- **Dependencies:** Links against `oleaut32`, `user32`, `ole32`, `gdi32`, `advapi32`, `uuid`, `shlwapi`; source set includes ATL core/AX/registrar/IDL/resource files.
- **Integration role:** Connects version-specific ATL80 wrapper (`atl80.c`, `atl80.rc`) to shared ATL implementation from parent ATL sources.
- **Risks:** Tight coupling to `../atl` shared code; wrong `_ATL_VER` define would cause version-behavior drift; missing/incorrect import list can break runtime symbol resolution.
- **Study notes:** Map which listed sources come from shared ATL vs ATL80-specific glue to understand version split boundaries.

### `sources/gaming/wine/dlls/atl80/atl80.c`
- **Purpose:** Implements `AtlComModuleRegisterServer` (exported as `atl80.18`) for COM class/type library registration.
- **Important symbols/config:** `_ATL_COM_MODULE`, `_ATL_OBJMAP_ENTRY`, `_ATL_CATMAP_ENTRY`; parameters `bRegTypeLib` and optional `clsid` filter.
- **Dependencies:** Uses ATL/COM helpers `IsEqualCLSID`, `AtlRegisterClassCategoriesHelper`, `AtlRegisterTypeLib`, object-map callbacks `pfnUpdateRegistry` and `pfnGetCategoryMap`.
- **Integration role:** Registration path for ATL COM servers in Wine, iterating auto object map, writing class/category registry data, then optional typelib registration.
- **Risks:** Early-return failure path leaves partial registration (no rollback); no explicit `mod` null guard; assumes object-map callback pointers are valid; category or typelib failure can produce half-registered state.
- **Study notes:** Compare unregister counterpart behavior (`AtlComModuleUnregisterServer`) to assess cleanup symmetry and failure recovery expectations.

### `sources/gaming/wine/dlls/atl80/atl80.manifest`
- **Purpose:** SxS assembly manifest declaring `Microsoft.VC80.ATL` identity and containing `atl80.dll`.
- **Important symbols/config:** `name="Microsoft.VC80.ATL"`, `version="8.0.50727.4053"`, `publicKeyToken="1fc8b3b9a1e18e3b"`.
- **Dependencies:** Windows activation context / side-by-side loader semantics.
- **Integration role:** Lets consumers bind to VC80 ATL assembly identity compatible with expected native metadata.
- **Risks:** Version/token mismatch can break binding for apps expecting specific assembly identity; empty `processorArchitecture` may rely on wildcard behavior.
- **Study notes:** Validate whether other VC runtimes in this tree use matching identity/version conventions.

### `sources/gaming/wine/dlls/atl80/atl80.rc`
- **Purpose:** Resource script embedding the ATL80 manifest into the DLL.
- **Important symbols/config:** `WINE_MANIFEST 24 atl80.manifest`; `@makedep` tracks manifest dependency.
- **Dependencies:** Resource compiler + manifest file.
- **Integration role:** Ensures built `atl80.dll` carries activation metadata from `atl80.manifest`.
- **Risks:** Stale manifest embedding if dependency handling breaks; no additional resources here, so manifest correctness is critical.
- **Study notes:** Confirm resource ID `24` aligns with expected manifest resource conventions across Wine DLLs.

### `sources/gaming/wine/dlls/atl80/atl80.spec`
- **Purpose:** Export table/ABI contract for `atl80.dll` (ordinals, calling conventions, and stubbed entries).
- **Important symbols/config:** Ordinal-mapped `stdcall` exports such as `AtlComModuleRegisterServer` (18), `AtlRegisterTypeLib` (19), ATL AX helpers, registrar creation, module init/term; multiple `stub` exports (e.g., 25, 29, 45, 46, 55, 62, 63, 66).
- **Dependencies:** Must match implementations in compiled sources and Wine loader expectations for PE export dispatch.
- **Integration role:** Primary compatibility surface for Windows apps importing ATL80 by name/ordinal.
- **Risks:** Stubbed functions may cause app feature gaps; signature/ordinal mismatch would be high-impact ABI break; intentional ordinal gaps require caution when comparing against native.
- **Study notes:** Prioritize auditing stub usage frequency and matching this spec against native ATL80 export lists for compatibility risk ranking.

