# Research: sources/gaming/wine/dlls/ia2comproxy/oleacc_classes.idl

Source group: `group-018887-0ab4cb9aa1c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ia2comproxy/Makefile.in`
- **Purpose:** Defines build metadata for `ia2comproxy.dll`, a COM proxy/stub DLL for IA2/OLEACC-related interfaces.
- **Important symbols/config:**
  - `MODULE = ia2comproxy.dll`
  - `IMPORTS = uuid oleacc oleaut32 ole32 rpcrt4`
  - `SOURCES = ia2_classes.idl oleacc_classes.idl`
  - `dlldata_EXTRADEFS = -DWINE_REGISTER_DLL -DPROXY_DELEGATION`
- **Dependencies:** RPC/COM runtime (`rpcrt4`, `ole32`, `oleaut32`), accessibility base (`oleacc`), GUID support (`uuid`), plus generated code from the two IDLs.
- **Integration role:** Wires Wine’s IDL-driven proxy generation and registration path into one DLL, with proxy delegation enabled.
- **Risks:** Build/runtime breakage if IDL-generated proxy data and imports diverge; registration behavior depends on `WINE_REGISTER_DLL` and correct proxy metadata generation.
- **Study notes:** Follow generated `dlldata`/proxy outputs and compare with registered CLSID/IID coverage to verify interface completeness.

## `sources/gaming/wine/dlls/ia2comproxy/ia2_classes.idl`
- **Purpose:** Declares COM proxy factory class metadata for IA2 interfaces.
- **Important symbols/config:**
  - `#pragma makedep ident`, `proxy`, `register` (drives identity/proxy/registration artifacts)
  - `cpp_quote("#include \"oleacc.h\"")`
  - `#include "wine/iaccessible2.idl"`
  - `coclass PSFactoryBuffer { interface IPSFactoryBuffer; }`
  - `uuid(01c20f2b-3dd2-400f-949f-ad00bdab1d41)` (commented as `IAccessibleHyperLink`)
  - `threading(both)`
- **Dependencies:** IA2 IDL definitions from `wine/iaccessible2.idl`, COM proxy infrastructure (`IPSFactoryBuffer`), and OLEACC headers.
- **Integration role:** Central class declaration that lets COM locate a proxy/stub factory for marshaling IA2-related interfaces.
- **Risks:** UUID/interface association errors are high-impact (wrong class object lookup, marshaling failures); threading model mismatch can cause subtle COM behavior issues.
- **Study notes:** Cross-check UUID usage against IA2 specs and Wine registration outputs; inspect how included IA2 interfaces expand into proxy tables.

## `sources/gaming/wine/dlls/ia2comproxy/ia2comproxy.spec`
- **Purpose:** Exposes required COM server entry points from the DLL.
- **Important symbols/config:**
  - `DllCanUnloadNow`
  - `DllGetClassObject`
  - `DllRegisterServer`
  - `DllUnregisterServer`
  - All marked `stdcall -private`
- **Dependencies:** COM loader/registration conventions in Wine/Windows.
- **Integration role:** Enables runtime class-object retrieval and install/uninstall of registry entries for the proxy DLL.
- **Risks:** Missing/miswired exports would prevent COM activation or registration; private export status means use is internal/system-facing rather than public API.
- **Study notes:** Confirm these map to generated/implemented proxy server glue and that registration data matches IDL-defined classes/interfaces.

## `sources/gaming/wine/dlls/ia2comproxy/oleacc_classes.idl`
- **Purpose:** Pulls in OLEACC IDL class/interface definitions into this proxy build context.
- **Important symbols/config:**
  - `#pragma makedep ident`
  - `#include "oleacc.idl"`
- **Dependencies:** `oleacc.idl` definitions (Microsoft Active Accessibility interfaces/types).
- **Integration role:** Supplements IA2 proxy coverage with OLEACC-side definitions needed by combined accessibility marshaling in this DLL.
- **Risks:** If OLEACC IDL revisions drift from expected IA2 interop assumptions, proxy registration or marshaling compatibility could regress.
- **Study notes:** Compare generated proxy/interface lists from this include against expected accessibility interface set used by Wine clients.

