# Research: sources/gaming/wine/dlls/atl90/atl90.manifest

Source group: `group-018484-11125c24526c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/atl90/Makefile.in`

**Purpose**
- Build definition for Wine’s `atl90.dll` (ATL 9.0 compatibility DLL).

**Important symbols / configuration**
- `MODULE = atl90.dll`: output binary name.
- `IMPORTS = oleaut32 user32 ole32 gdi32 advapi32 uuid shlwapi`: linked Win32/COM-facing dependencies.
- `EXTRADEFS = -D_ATL_VER=_ATL_VER_90`: pins ATL version macro to 9.0 behavior at compile time.
- `PARENTSRC = ../atl`: reuses shared ATL source base from sibling module.
- `SOURCES`: `atl.c`, `atl90.rc`, `atl_ax.c`, `atl_lib.idl`, `registrar.c`.

**Dependencies**
- Heavy COM/OLE surface (`ole32`, `oleaut32`, `uuid`) plus UI/graphics/registry/shell utility DLLs.

**Integration role**
- Connects generic ATL implementation (`../atl`) to a version-specific ATL90 build target and exports (via `.spec`).

**Risks**
- Version skew risk: `_ATL_VER_90` with shared parent sources may diverge from true VC90 behavior.
- ABI risk if imports/source set don’t fully match native ATL90 expectations.

**Study notes**
- Confirm how much logic is inherited from `../atl` vs overridden locally.
- Cross-check exported entry points in `atl90.spec` against implemented functions in listed sources.

---

## `sources/gaming/wine/dlls/atl90/atl90.manifest`

**Purpose**
- Side-by-side assembly manifest metadata for ATL90 runtime identity.

**Important symbols / configuration**
- `assemblyIdentity`:
  - `name="Microsoft.VC90.ATL"`
  - `version="9.0.30729.6161"`
  - `publicKeyToken="1fc8b3b9a1e18e3b"`
  - `type="win32"`
  - `processorArchitecture=""` (empty/unspecified)
- Declares packaged file: `atl90.dll`.

**Dependencies**
- Consumed by resource embedding (`atl90.rc`) and Windows SxS loader semantics.

**Integration role**
- Enables applications expecting VC90 ATL assembly identity to bind to Wine’s `atl90.dll`.

**Risks**
- Identity mismatch (version/token/arch semantics) can break activation context resolution.
- Empty `processorArchitecture` could be compatibility-sensitive for strict consumers.

**Study notes**
- Verify this identity matches intended Windows ATL90 redist target and Wine’s loader behavior.

---

## `sources/gaming/wine/dlls/atl90/atl90.rc`

**Purpose**
- Resource script embedding the ATL90 manifest into the DLL.

**Important symbols / configuration**
- `/* @makedep: atl90.manifest */`: build dependency annotation.
- `WINE_MANIFEST 24 atl90.manifest`: inserts manifest as resource type 24 (`RT_MANIFEST`).

**Dependencies**
- Depends directly on `atl90.manifest`.
- Uses Wine resource tooling/macros.

**Integration role**
- Ensures runtime assembly metadata is carried inside `atl90.dll`, supporting SxS/activation expectations.

**Risks**
- If manifest changes without correct resource regeneration, runtime binding may be stale.
- Wrong resource ID/type would prevent manifest discovery.

**Study notes**
- Validate build pipeline honors `@makedep` and embeds updated manifest deterministically.

---

## `sources/gaming/wine/dlls/atl90/atl90.spec`

**Purpose**
- Export table/ABI contract for `atl90.dll` entry points.

**Important symbols / configuration**
- Ordinal-based `stdcall` exports for ATL/COM helpers (`AtlAdvise`, `AtlComModule*`, `AtlAx*`, persistence helpers, registrar creation, per-user registration toggles).
- Explicit `stub` placeholders for unimplemented APIs:
  - `AtlSetErrorInfo`
  - `AtlDevModeW2A`
  - `AtlWinModuleRegisterWndClassInfoW/A`
  - `AtlWinModuleRegisterClassExW/A`
  - `AtlWinModuleTerm`
- Notable ordinal gaps (e.g., 16, 18, 19, etc.) indicate preserved ordinal compatibility layout.

**Dependencies**
- Tightly coupled to implementation files and to consumers that bind by ordinal/name.
- COM/ActiveX control hosting paths imply reliance on OLE/UI imports from `Makefile.in`.

**Integration role**
- Defines the externally visible ATL90 API surface required by applications built against VC90 ATL runtime.

**Risks**
- Stubbed functions may cause runtime feature loss or app failures when those APIs are used.
- Ordinal/signature mismatch is high-impact ABI breakage.
- API completeness likely uneven; behavior parity risk versus native ATL90.

**Study notes**
- Map each non-stub export to concrete implementation and add coverage for high-usage `AtlAx*`/`AtlComModule*` paths.
- Prioritize replacing stubs that are known to be called by common ATL clients.

