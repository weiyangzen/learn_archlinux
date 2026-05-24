# Research: sources/gaming/wine/dlls/atl100/Makefile.in

Source group: `group-018478-2888f2022bc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/atl100/Makefile.in`

**Purpose**
- Build definition for Wine’s `atl100.dll` (ATL v10.0-compatible module) and its import library `atl100`.
- Indicates this DLL is part of the ATL family via `PARENTSRC = ../atl`.

**Important symbols / configuration**
- `MODULE = atl100.dll`
- `IMPORTLIB = atl100`
- `EXTRADEFS = -D_ATL_VER=_ATL_VER_100` forces ATL version macro for this build target.
- `SOURCES`: `atl.c`, `atl_ax.c`, `atl_lib.idl`, `registrar.c` suggests core ATL helpers, ActiveX hosting, type/interface definitions, and COM registration logic.

**Dependencies**
- Linked Wine/Win32 imports: `uuid`, `ole32`, `oleaut32`, `user32`, `gdi32`, `advapi32`, `shlwapi`.
- Dependency profile points to COM/OLE, UI/windowing, graphics-unit conversion, registry and shell-path utility usage.

**Integration role**
- Acts as a versioned ATL runtime shim used by Windows software expecting `atl100.dll`.
- Import library enables link-time resolution for ATL100 exports in Wine builds/tests.

**Risks**
- Version-macro mismatch (`_ATL_VER_100`) can cause behavioral drift from expected ATL100 semantics.
- Cross-module coupling to shared ATL parent sources may introduce regressions if shared code changes.
- Heavy COM/registration dependencies increase compatibility risk for installer/control-hosting scenarios.

**Study notes**
- Next files to inspect for behavior: `atl.c` (core exported logic), `atl_ax.c` (ActiveX window/control hosting), `registrar.c` (registry/COM class registration), and generated IDL artifacts.

---

## `sources/gaming/wine/dlls/atl100/atl100.spec`

**Purpose**
- Export table for `atl100.dll`; defines ordinal-to-symbol ABI and calling conventions (`stdcall`), including implemented vs `stub` entries.

**Important symbols / configuration**
- Core COM module lifecycle exports:  
  `AtlComModuleGetClassObject`, `AtlComModuleRegisterClassObjects`, `AtlComModuleRevokeClassObjects`, `AtlComModuleUnregisterServer`.
- Marshaling/query helpers:  
  `AtlMarshalPtrInProc`, `AtlUnmarshalPtr`, `AtlInternalQueryInterface`, `AtlComPtrAssign`, `AtlComQIPtrAssign`.
- ActiveX hosting/dialog/control APIs:  
  `AtlAxCreateControl*`, `AtlAxAttachControl`, `AtlAxGetControl`, `AtlAxGetHost`, `AtlAxWinInit`, dialog creation variants (`A/W`).
- Persistence helpers:  
  `AtlIPersistStreamInit_*`, `AtlIPersistPropertyBag_*`.
- Registration mode controls:  
  `AtlSetPerUserRegistration`, `AtlGetPerUserRegistration`.
- Notable stubs (unimplemented placeholders):  
  `AtlSetErrorInfo`, `AtlDevModeW2A`, `AtlWinModuleRegisterWndClassInfoW/A`, `AtlWinModuleRegisterClassExW/A`, `AtlWinModuleTerm`.

**Dependencies**
- Implied by exported surface: COM/OLE runtime, window class registration, persistence streams/property bags, registry/class-category management, and type library loading.

**Integration role**
- This file is the contract guaranteeing binary compatibility for consumers expecting ATL100 ordinals and names.
- Ordinal stability is critical: callers may bind by ordinal rather than symbol name.

**Risks**
- Stubbed exports may break apps that require full ATL behavior (especially window class registration and error info paths).
- Missing ordinal(s) (e.g., gaps like 16, 18, 19, etc.) are likely intentional for ABI parity, but accidental changes would be high risk.
- Any signature mismatch in `spec` vs implementation can cause hard runtime failures.

**Study notes**
- Validate each non-stub export implementation in `atl.c` / `atl_ax.c` / `registrar.c`.
- Cross-check with native ATL100 export set to confirm ordinal and stub parity.
- Prioritize testing around ActiveX hosting and COM registration flows, where most high-impact exports cluster.

