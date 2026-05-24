# Research: sources/gaming/wine/dlls/msxml4/msxml4.manifest

Source group: `group-019207-c1b2d50a18f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msxml4/Makefile.in`
- **Purpose:** Build recipe for `msxml4.dll` in Wine.
- **Important symbols/configuration:**
  - `MODULE = msxml4.dll`
  - `IMPORTS = ole32 advapi32`
  - Version metadata: `VER_FILEDESCRIPTION_STR = "Wine MSXML 4.0"`, `VER_PRODUCTVERSION = 4,20,9818,0`
  - `SOURCES` only includes `msxml4_tlb.idl` and `rsrc.rc` (no C source listed).
- **Dependencies:** COM/runtime support via `ole32`; registry/security APIs via `advapi32`; IDL and resource compilation pipeline.
- **Integration role:** Produces a largely metadata/registration-oriented DLL artifact (typelib + resources) for MSXML4 compatibility.
- **Risks:** Minimal source set implies behavior likely relies on forwarding/shared implementation elsewhere; version/resource mismatches can break installer/app compatibility checks.
- **Study notes:** This is a thin packaging layer, not a full standalone XML engine implementation.

### `sources/gaming/wine/dlls/msxml4/msxml4.manifest`
- **Purpose:** Side-by-side assembly identity for `msxml4.dll`.
- **Important symbols/configuration:**
  - Assembly identity name: `Microsoft.MSXML2`
  - Version: `4.1.0.0`
  - Public key token: `6bd6b9abf345378f`
  - Declares file `msxml4.dll`.
- **Dependencies:** Windows/Wine manifest loader and SxS identity resolution.
- **Integration role:** Lets applications bind to expected MSXML assembly identity/version metadata.
- **Risks:** Identity/version/token mismatch vs app expectations can cause activation/loading failures.
- **Study notes:** `processorArchitecture=""` keeps identity broad but may differ from strict native packaging behavior in edge cases.

### `sources/gaming/wine/dlls/msxml4/msxml4.spec`
- **Purpose:** Export table definition for DLL entry points.
- **Important symbols/configuration:**
  - Private COM exports: `DllCanUnloadNow`, `DllRegisterServer`, `DllUnregisterServer`
  - `DllGetClassObject` is forwarded to `msxml3.DllGetClassObject`.
- **Dependencies:** Runtime dependency on `msxml3` for class factory resolution.
- **Integration role:** Exposes standard COM DLL hooks while delegating class-object creation to MSXML3 implementation.
- **Risks:** Tight coupling to `msxml3` behavior; MSXML4-vs-MSXML3 semantic differences may surface as compatibility gaps.
- **Study notes:** Strong indicator this DLL is a compatibility facade rather than independent implementation.

### `sources/gaming/wine/dlls/msxml4/msxml4_tlb.idl`
- **Purpose:** Defines the MSXML4 type library (`library MSXML2`, version `4.0`) used for COM/Automation contracts and typelib registration.
- **Important symbols/configuration:**
  - `#pragma makedep regtypelib` (build/registration dependency marker).
  - Imports: `unknwn.idl`, `objidl.idl`, `oaidl.idl`, and `stdole2.tlb`.
  - Core interface families:
    - DOM: `IXMLDOMNode`, `IXMLDOMDocument(2/3)`, collections/maps/errors, events.
    - HTTP: `IXMLHTTPRequest`, `IServerXMLHTTPRequest(2)`.
    - SAX: native `ISAX*` and Automation `IVBSAX*`.
    - Schema Object Model: `ISchema*`, `IXMLDOMSchemaCollection2`.
    - Writer/namespace tooling: `IMXWriter`, `IMXAttributes`, `IMXNamespaceManager`, etc.
  - Many coclasses with versioned aliases (`26`, `30`, `40`) and MSXML4 progids like `Msxml2.DOMDocument.4.0`, `Msxml2.XMLHTTP.4.0`, `Msxml2.SAXXMLReader.4.0`.
  - Threading metadata on coclasses (`apartment`/`both`).
- **Dependencies:** `msxml2did.h` and `idispids.h` for DISPIDs/constants; COM marshaling/automation infrastructure.
- **Integration role:** Primary ABI/API contract surface consumed by script hosts and native COM clients; drives typelib and registration shape for compatibility.
- **Risks:** Extremely high compatibility sensitivity (UUIDs, DISPIDs, inheritance, enum values, coclass threading/progid metadata). Any drift breaks binary/script clients.
- **Study notes:** This file is the authoritative interface map for MSXML4 exposure in Wine; most compatibility work should trace back to these contracts first.

### `sources/gaming/wine/dlls/msxml4/rsrc.rc`
- **Purpose:** Resource script embedding the manifest into the DLL.
- **Important symbols/configuration:**
  - `WINE_MANIFEST 24 msxml4.manifest`
  - `@makedep` comment ties resource rebuild to manifest changes.
- **Dependencies:** Resource compiler + `msxml4.manifest`.
- **Integration role:** Ensures runtime assembly metadata is present in DLL resources (RT_MANIFEST ID `24`).
- **Risks:** Missing/stale embedding causes activation/identity issues even if exports/interfaces are correct.
- **Study notes:** Small but critical glue between manifest metadata and the built binary.

