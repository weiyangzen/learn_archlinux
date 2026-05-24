# Research: sources/gaming/wine/dlls/actxprxy/actxprxy_servprov.idl

Source group: `group-018420-868a90cdc9ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/actxprxy/Makefile.in`
- **Purpose:** Defines build recipe for `actxprxy.dll`, a COM proxy/stub DLL aggregating multiple IDL proxy wrappers plus custom marshaling glue.
- **Important symbols/configuration:** `MODULE=actxprxy.dll`; `IMPORTS=uuid oleaut32 ole32 rpcrt4`; `SOURCES` lists wrapper IDLs + `usrmarshal.c`; `dlldata_EXTRADEFS=-DWINE_REGISTER_DLL -DPROXY_DELEGATION`.
- **Dependencies:** Wine build system IDL/proxy generation, RPC runtime (`rpcrt4`), COM/OLE libs.
- **Integration role:** Central wiring point that ensures generated proxy code and manual proxy/stub overrides link into one registration-capable DLL.
- **Risks:** Source list drift (missing wrapper), wrong import linkage, or macro changes can break registration/proxy delegation behavior.
- **Study notes:** `-DPROXY_DELEGATION` is a key clue that generated proxy code is expected to forward/delegate in standard Wine proxy patterns.

### `sources/gaming/wine/dlls/actxprxy/actxprxy.spec`
- **Purpose:** Exports DLL entrypoints expected of COM proxy/stub modules.
- **Important symbols/configuration:** `GetProxyDllInfo` ordinal `3`; private exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec system and COM class factory lifecycle.
- **Integration role:** Makes proxy DLL discoverable/registerable by COM infrastructure.
- **Risks:** Ordinal/signature mismatch can break loader compatibility or COM activation.
- **Study notes:** Marked `-private`, so interface is internal/runtime-facing rather than app ABI-facing.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_activscp.idl`
- **Purpose:** Wrapper IDL to generate proxy/stub code for `activscp.idl` interfaces.
- **Important symbols/configuration:** `#pragma makedep proxy`, `#pragma makedep register`; includes `activscp.idl`; defines `coclass PSFactoryBuffer { interface IPSFactoryBuffer; }`.
- **Dependencies:** Base `activscp.idl`, MIDL/WIDL proxy generation.
- **Integration role:** Contributes generated marshaling/registration metadata to `actxprxy.dll`.
- **Risks:** Wrapper UUID/coclass duplication across files is intentional but fragile if tooling assumptions change.
- **Study notes:** Pattern is “thin wrapper” only; behavior mostly comes from included IDL.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_comcat.idl`
- **Purpose:** Proxy wrapper for `comcat.idl`.
- **Important symbols/configuration:** Same pragma pair and `PSFactoryBuffer` coclass pattern.
- **Dependencies:** `comcat.idl` category manager interfaces.
- **Integration role:** Adds COM category-related proxy/stub artifacts.
- **Risks:** Generated code compatibility tied to base IDL evolution.
- **Study notes:** Commented UUID label (`IActiveScriptStats`) is reused boilerplate, not file-specific semantics.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_docobj.idl`
- **Purpose:** Proxy wrapper for `docobj.idl`.
- **Important symbols/configuration:** Standard wrapper pragmas + `PSFactoryBuffer`.
- **Dependencies:** OLE document object interfaces.
- **Integration role:** Enables cross-apartment/process marshaling for doc object COM interfaces.
- **Risks:** If docobj interface signatures change upstream, wrapper-generated proxies must stay in sync.
- **Study notes:** No custom methods declared here; all payload comes from included IDL.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_hlink.idl`
- **Purpose:** Proxy wrapper for hyperlink COM interfaces (`hlink.idl`).
- **Important symbols/configuration:** Standard proxy/register pragmas and `PSFactoryBuffer`.
- **Dependencies:** `hlink.idl`.
- **Integration role:** Adds hlink marshaling code into shared proxy DLL.
- **Risks:** Registration collisions possible if equivalent proxies exist elsewhere.
- **Study notes:** Uniform structure suggests automated maintenance expectations.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_htiface.idl`
- **Purpose:** Proxy wrapper for `htiface.idl` interfaces (MSHTML-related).
- **Important symbols/configuration:** Same wrapper pattern.
- **Dependencies:** `htiface.idl`.
- **Integration role:** Supplies proxy/stub code for HTML interface marshaling.
- **Risks:** Browser/HTML COM interfaces are version-sensitive; stale generated proxies can cause subtle RPC failures.
- **Study notes:** Copyright/year differs, but technical structure is identical.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_htiframe.idl`
- **Purpose:** Proxy wrapper for `htiframe.idl`.
- **Important symbols/configuration:** Standard pragmas + `PSFactoryBuffer`.
- **Dependencies:** `htiframe.idl`.
- **Integration role:** Integrates HT iframe COM marshaling into this DLL.
- **Risks:** Same generated-code sync risks as other wrappers.
- **Study notes:** Pure inclusion wrapper; no custom marshaling logic here.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_objsafe.idl`
- **Purpose:** Proxy wrapper for `objsafe.idl`.
- **Important symbols/configuration:** Same proxy/register and factory coclass pattern.
- **Dependencies:** `objsafe.idl`.
- **Integration role:** Supports marshaling for object safety-related COM interfaces.
- **Risks:** Security-sensitive interface families can misbehave if marshaling contracts diverge.
- **Study notes:** Wrapper-only, consistent with aggregate proxy design.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_ocmm.idl`
- **Purpose:** Proxy wrapper for `ocmm.idl`.
- **Important symbols/configuration:** Standard pragmas and `PSFactoryBuffer` declaration.
- **Dependencies:** `ocmm.idl`.
- **Integration role:** Brings OCMM interface proxy stubs under `actxprxy.dll`.
- **Risks:** Depends on correctness of generated code and registration entries.
- **Study notes:** No file-local logic; mostly build metadata for WIDL/MIDL pipeline.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_servprov.idl`
- **Purpose:** Proxy wrapper for `servprov.idl` (service provider interfaces).
- **Important symbols/configuration:** Same pragma + `PSFactoryBuffer` pattern, minimal header/comments.
- **Dependencies:** `servprov.idl`.
- **Integration role:** Supplies base generated RPC proxy for `IServiceProvider` family, complemented by manual overrides in `usrmarshal.c`.
- **Risks:** Interaction between auto-generated and manual proxy/stub functions can break if signatures drift.
- **Study notes:** Key file to read together with `usrmarshal.c` for `QueryService` behavior.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_shldisp.idl`
- **Purpose:** Proxy wrapper for `shldisp.idl`.
- **Important symbols/configuration:** Standard wrapper directives/coclass.
- **Dependencies:** `shldisp.idl` shell dispatch automation interfaces.
- **Integration role:** Adds shell-dispatch COM marshaling support.
- **Risks:** Automation (`oleaut32`) type marshaling edge cases depend on generated/stub correctness.
- **Study notes:** Fits same aggregate-wrapper template.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_shobjidl.idl`
- **Purpose:** Proxy wrapper for `shobjidl.idl`.
- **Important symbols/configuration:** Same proxy/register pragmas and `PSFactoryBuffer`.
- **Dependencies:** `shobjidl.idl` (large shell COM surface).
- **Integration role:** Major source of shell interface proxy definitions; many custom stubs in `usrmarshal.c` are for shell interfaces declared here.
- **Risks:** High change surface in shell interfaces increases maintenance burden.
- **Study notes:** Important pairing with `usrmarshal.c` functions like `IEnumShellItems_*`, `IModalWindow_Show_*`, `IFolderView2_*`, `IParentAndItem_*`.

### `sources/gaming/wine/dlls/actxprxy/actxprxy_urlhist.idl`
- **Purpose:** Proxy wrapper for `urlhist.idl`.
- **Important symbols/configuration:** Standard wrapper pragmas and `PSFactoryBuffer`.
- **Dependencies:** `urlhist.idl`.
- **Integration role:** Adds URL history COM marshaling proxies to module.
- **Risks:** Mostly low local complexity; risk is upstream IDL drift or registration omissions.
- **Study notes:** Another pure include wrapper in the unified proxy DLL strategy.

### `sources/gaming/wine/dlls/actxprxy/usrmarshal.c`
- **Purpose:** Manual proxy/stub implementations for interface methods where generated defaults need adjustment or explicit remote/local forwarding behavior.
- **Important symbols/configuration:** `WINE_DEFAULT_DEBUG_CHANNEL(actxprxy)`; pairs of `*_Proxy` and `*_Stub` functions; frequent use of `Remote*` proxy calls; explicit casts for `IUnknown**`/`void**` and `STGMEDIUM`/`RemSTGMEDIUM`.
- **Dependencies:** COM/RPC headers (`objbase`, `servprov`, `comcat`, `docobj`, `shobjidl`), Wine debug macros.
- **Integration role:** Complements generated IDL proxies, handling edge semantics for methods such as:
  - `IServiceProvider_QueryService`
  - `ICatInformation_*`
  - `IPrint_Print`
  - `IEnumOleDocumentViews_Next`
  - `IEnumShellItems_Next`
  - `IModalWindow_Show`
  - `IFolderView2_GetGroupBy`
  - `IParentAndItem_GetParentAndItem`
  - `IEnumObjects_Next`
- **Risks:** Pointer/count handling is delicate (`pceltFetched` initialization, optional out params, cast correctness); subtle ABI mismatches could cause RPC memory corruption or logic bugs.
- **Study notes:** Good file for marshaling-pattern study: it shows common Wine idioms for fixing proxy semantics (defaulting fetched count pointers, translating between `Remote*` and local interface calls, and preserving COM-style HRESULT contracts).

