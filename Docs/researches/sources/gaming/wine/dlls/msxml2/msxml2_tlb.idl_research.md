# Research: sources/gaming/wine/dlls/msxml2/msxml2_tlb.idl

Source group: `group-019197-978a98e4ffbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msxml2/Makefile.in`
- **Purpose**: Declares the Wine module build unit for `msxml2.dll` and limits this DLL’s local source list to a single IDL (`msxml2_tlb.idl`).
- **Important symbols/config**:
  - `MODULE = msxml2.dll`
  - `SOURCES = msxml2_tlb.idl`
- **Dependencies**: Build depends on Wine’s IDL/type library toolchain; no C implementation files are listed here.
- **Integration role**: This DLL appears to be primarily a typelib/COM registration shell, with runtime behavior likely forwarded or implemented elsewhere.
- **Risks**:
  - If typelib generation/registration breaks, COM automation clients may fail even if underlying implementations exist.
  - Minimal local sources imply strong coupling to external modules for real functionality.
- **Study notes**: Check where generated typelib artifacts are consumed and how registration is triggered during Wine install/runtime.

### FILE: `sources/gaming/wine/dlls/msxml2/msxml2.spec`
- **Purpose**: Exposes DLL exports for COM server lifecycle and class factory interaction.
- **Important symbols/config**:
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr) msxml3.DllGetClassObject` (explicit forwarder to `msxml3`)
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
  - All marked `-private`, indicating non-public Win32 API surface but required COM entry points.
- **Dependencies**: Hard runtime dependency on `msxml3` for class object creation.
- **Integration role**: `msxml2.dll` acts as compatibility/export façade; class factory resolution is delegated to `msxml3`, helping old MSXML2 clients bind in Wine.
- **Risks**:
  - Forwarding creates version-coupling: regressions in `msxml3` directly affect `msxml2`.
  - Registration semantics must still match expected MSXML2 ProgIDs/CLSIDs despite implementation indirection.
- **Study notes**: Cross-check registry scripts and CLSID mappings to confirm which classes are truly owned here vs forwarded.

### FILE: `sources/gaming/wine/dlls/msxml2/msxml2_tlb.idl`
- **Purpose**: Defines MSXML 2.6 COM type library (`library MSXML2`, version `2.6`) including DOM, XSLT, XMLHTTP, schema, parse error interfaces, events, and coclass metadata.
- **Important symbols/config**:
  - Library identity: `uuid(f5078f18-c551-11d3-89b9-0000f81fe221)`, `version(2.6)`, helpstring `"Microsoft XML, v2.6"`.
  - Build directive: `#pragma makedep regtypelib` (typelib registration dependency).
  - Imports: `unknwn.idl`, `objidl.idl`, `oaidl.idl`, `stdole2.tlb`, plus local `msxml2did.h` and `idispids.h` for DISPIDs/constants.
  - Core interface families:
    - DOM: `IXMLDOMNode`, `IXMLDOMDocument`, `IXMLDOMDocument2`, `IXMLDOMElement`, `IXMLDOMNodeList`, etc.
    - XSLT: `IXSLTemplate`, `IXSLProcessor`, `IXTLRuntime`.
    - HTTP: `IXMLHTTPRequest`.
    - Validation/errors: `IXMLDOMSchemaCollection`, `IXMLDOMParseError`.
  - Event surface: `dispinterface XMLDOMDocumentEvents` (`ondataavailable`, `onreadystatechange`).
  - Notable coclasses/ProgIDs for v2.6 compatibility:
    - `DOMDocument26` (`Msxml2.DOMDocument.2.6`)
    - `FreeThreadedDOMDocument26` (`Msxml2.FreeThreadedDOMDocument.2.6`)
    - `XMLHTTP26` (`Msxml2.XMLHTTP.2.6`)
    - `XMLSchemaCache26` (`Msxml2.XMLSchemaCache.2.6`)
    - `XSLTemplate26` (`Msxml2.XSLTemplate.2.6`)
- **Dependencies**: Relies on COM/OLE Automation types (`IDispatch`, `VARIANT`, `BSTR`, `IUnknown`) and stable DISPID assignments from included headers to preserve scripting compatibility.
- **Integration role**: This is the contract layer that keeps legacy MSXML2 automation clients working; it defines binary/dispatch-compatible interfaces and class metadata regardless of backend implementation location.
- **Risks**:
  - DISPIDs and UUIDs are compatibility-critical; mismatches break VBScript/JScript/COM clients silently.
  - Threading model differences across coclasses (`both` vs `apartment`) can cause runtime behavior differences in multithreaded hosts.
  - Presence of both base and `*26` coclasses implies aliasing/back-compat complexity in registration and class resolution.
- **Study notes**:
  - Track inheritance chain carefully (`IXMLDOMDocument2 : IXMLDOMDocument : IXMLDOMNode`) for method availability expectations.
  - Validate that ProgID/VI_ProgID and CLSID pairs match Windows behavior.
  - Compare IDL contract with `msxml3` implementation/forwarding to identify unimplemented or partially implemented surfaces.

