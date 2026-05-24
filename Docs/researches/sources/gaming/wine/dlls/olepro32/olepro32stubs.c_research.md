# Research: sources/gaming/wine/dlls/olepro32/olepro32stubs.c

Source group: `group-019313-48fecb0ec2be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/olepro32/Makefile.in`

- **Purpose:** Build definition for Wine’s `olepro32.dll` module (OLE Automation/proxy-related compatibility DLL).
- **Important symbols/configuration:**
  - `MODULE = olepro32.dll`
  - `IMPORTLIB = olepro32`
  - `IMPORTS = oleaut32` (hard dependency for forwarded APIs)
  - Version metadata: `VER_PRODUCTVERSION = 5,0,4522,0`, `VER_OLESELFREGISTER = 1`
  - Sources: `olepro.idl`, `olepro32stubs.c`
- **Dependencies:** Build-time MIDL/IDL tooling and `oleaut32` import linkage.
- **Integration role:** Declares this DLL as mostly IDL/type-library + thin stub/forwarder glue, not a full independent implementation.
- **Risks:** Very small source set suggests limited behavior implemented locally; runtime correctness depends heavily on forwarding and typelib registration behavior.
- **Study notes:** Track how `olepro.idl` output is consumed (typelib/proxy artifacts) and confirm self-registration path is actually wired by exported registration entrypoints.

---

### FILE: `sources/gaming/wine/dlls/olepro32/olepro.idl`

- **Purpose:** Defines COM type library `StdType` (v2.0), canonical OLE typedefs, `IFont`/`IPicture` interfaces, dispinterfaces, and `StdFont`/`StdPicture` coclasses.
- **Important symbols/configuration:**
  - `#pragma makedep regtypelib` indicates typelib registration/build dependency.
  - Library UUID: `bef6e001-a874-101a-8bba-00aa00300cab`.
  - `importlib("stdole2.tlb")` plus `import "oaidl.idl"` and `<olectl.h>`.
  - Public typedef UUID-backed aliases (`OLE_COLOR`, HIMETRIC/container units, `OLE_HANDLE`, font-related aliases).
  - `enum OLE_TRISTATE { Unchecked, Checked, Gray }`.
  - Key COM contracts:
    - `IFont`/`Font` (`DISPID_FONT_*` properties, clone/equality/handle ref methods).
    - `IPicture`/`Picture` (`Handle`, `hPal`, size/type, `Render`, serialization-ish `SaveAsFile`, DC-related methods).
    - Coclasses: `StdFont` and `StdPicture`.
- **Dependencies:** OLE Automation types (`BSTR`, `VARIANT_BOOL`, `CURRENCY`), COM base interfaces (`IUnknown`), OLE control constants (`DISPID_*`) from `olectl.h`.
- **Integration role:** Core ABI/type contract for OLE font/picture interoperability used by Automation clients and ActiveX-style components.
- **Risks:** ABI fragility if any UUID/signature/DISPID diverges from Windows expectations; pointer-typed params (`void *pstm`, `void *prcWBounds`) require exact marshaling assumptions.
- **Study notes:** Compare generated typelib and interface layout against native `stdole` expectations; verify whether implementation lives elsewhere (likely forwarded to `oleaut32`) versus local COM class factories.

---

### FILE: `sources/gaming/wine/dlls/olepro32/olepro32.spec`

- **Purpose:** Export table for `olepro32.dll`, mostly forwarding ordinal exports to `oleaut32`, plus private COM server entrypoints.
- **Important symbols/configuration:**
  - Ordinals `248-254` forwarded:
    - `OleIconToCursor`
    - `OleCreatePropertyFrameIndirect`
    - `OleCreatePropertyFrame`
    - `OleLoadPicture`
    - `OleCreatePictureIndirect`
    - `OleCreateFontIndirect`
    - `OleTranslateColor`
  - Private exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Runtime dependency on `oleaut32` for actual function bodies of public APIs.
- **Integration role:** Compatibility shim preserving expected `olepro32` export surface while delegating implementation.
- **Risks:** Forwarding correctness depends on signatures/calling conventions remaining exact; private entrypoints must still behave correctly for COM registration/class loading flows.
- **Study notes:** Validate that private exports are implemented (or intentionally stubbed) consistently with registration metadata and typelib expectations.

---

### FILE: `sources/gaming/wine/dlls/olepro32/olepro32stubs.c`

- **Purpose:** Local stub implementation file; currently contains only `DllGetClassObject`.
- **Important symbols/configuration:**
  - Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(ole)`.
  - `DllGetClassObject(REFCLSID, REFIID, LPVOID*)` logs `FIXME("stub")` and returns `S_OK`.
- **Dependencies:** Basic Win32/OLE headers (`windef.h`, `winbase.h`, `winuser.h`, `ole2.h`) and Wine debug infrastructure.
- **Integration role:** Placeholder for COM class factory retrieval entrypoint when not handled via forwarding.
- **Risks:**
  - Returning `S_OK` from a stub without populating `ppv` is likely contract-breaking and can cause undefined caller behavior/crashes.
  - Indicates incomplete COM server semantics for class object activation.
- **Study notes:** High-priority audit target: confirm whether this function is reachable in practice; expected failure code for unsupported CLSID is typically `CLASS_E_CLASSNOTAVAILABLE`, not unconditional success.

