# Research: sources/gaming/wine/dlls/scrobj/Makefile.in

Source group: `group-019409-b5e095cb598e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/scrobj/Makefile.in`
- **Purpose:** Build definition for `scrobj.dll` (Wine’s Scriptlet Object implementation).
- **Important symbols/configuration:**  
  - `MODULE = scrobj.dll`  
  - `IMPORTS = uuid urlmon ole32 oleaut32 xmllite advapi32`  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)  
  - `SOURCES = scrobj.c scrobj.idl`
- **Dependencies:** COM/OLE (`ole32`, `oleaut32`, `uuid`), URL binding (`urlmon`), XML parsing (`xmllite`), registry (`advapi32`).
- **Integration role:** Wires source + IDL into a COM DLL with registration/export behavior expected by Wine loader/COM activation.
- **Risks:** `--prefer-native` can mask Wine behavior during runtime debugging because native `scrobj.dll` may be chosen.
- **Study notes:** Track how `.idl` output (typelib/proxies) is consumed by `scrobj.c` (`LoadRegTypeLib`, `ITypeInfo_Invoke` path).

---

### `sources/gaming/wine/dlls/scrobj/scrobj.c`
- **Purpose:** Implements Scriptlet COM activation, XML scriptlet parsing, ActiveScript hosting, dispatch bridging, and install-time registration/unregistration.
- **Important symbols/configuration:**  
  - Core structs: `scriptlet_factory`, `scriptlet_instance`, `script_host`, `scriptlet_member`, `scriptlet_script`, `scriptlet_global`.  
  - COM entrypoints: `DllMain`, `DllInstall`, `DllGetClassObject`.  
  - Parsing pipeline: `parse_scriptlet_file()` -> `parse_scriptlet_registration()` / `parse_scriptlet_public()` / `parse_scriptlet_script()`.  
  - Runtime pipeline: `create_scriptlet_hosts()` -> `parse_scripts()` -> `create_scriptlet_instance()` -> `lookup_object_properties()`.  
  - Dispatch glue: `scriptlet_*` (`IDispatchEx`) forwards to underlying script engine dispatch IDs.  
  - Typelib object: `IGenScriptletTLib` implementation (`scriptlet_typelib_*`) mostly stubs; `get_GUID` generates/caches GUID.
- **Dependencies:** Active Scripting interfaces (`IActiveScript`, `IActiveScriptParse`, `IActiveScriptSite`), XMLLite reader, URLMon moniker/binding, registry APIs, OLE Automation (`BSTR`, `IDispatchEx`, type info/typelib).
- **Integration role:**  
  - For CLSID activation, reads `HKCR\CLSID\{...}\ScriptletURL`, parses referenced scriptlet XML, builds class factory.  
  - At instance creation, hosts per-language engines (via script engine `ProgID`), injects named items (`scriptlet`, `globals`), and exposes script methods/properties as COM dispatch members.  
  - `DllInstall` can register/unregister scriptlet-specific CLSID/ProgID keys from a provided URL.
- **Risks / implementation gaps:**  
  - Many interface methods are `E_NOTIMPL` (`global_*`, several `IActiveScriptSite*` callbacks, `IGenScriptletTLib` methods), so behavior is partial.  
  - `parse_scriptlet_registration()` calls `wcslen(factory->version)` when `progid` exists; `version` is not guaranteed set in parser logic -> potential null dereference.  
  - Property contract mismatch: parser allows `<property>` with only `<get>` or only `<put>`, but `lookup_object_properties()` effectively requires both `get_` and `put_` script functions.  
  - Flag use in `parse_scripts()` mixes `SCRIPTTEXT_*` and `SCRIPTITEM_*` domains (`SCRIPTITEM_ISPERSISTENT` in parse flags), worth validating against native semantics.
- **Study notes:**  
  - Verify behavior against Wine tests for scriptlet/public/property edge cases (getter-only/setter-only).  
  - Compare registry schema written by `register_scriptlet()` with native `scrobj.dll` for compatibility.  
  - Focus debugging on `IDispatchEx` member resolution (`GetDispID`/`InvokeEx`) and multi-language host cloning path.

---

### `sources/gaming/wine/dlls/scrobj/scrobj.idl`
- **Purpose:** Defines Scriptlet type library and automation interface contract used by `scrobj.dll`.
- **Important symbols/configuration:**  
  - `library Scriptlet` UUID `06290c00-48aa-11d2-8432-006008c3fbfc`, version `1.0`.  
  - `interface IGenScriptletTLib : IDispatch` UUID `2de0a190-a1a4-11d1-b382-00a0c911e8b2`.  
  - `coclass TypeLib` UUID `06290bd5-48aa-11d2-8432-006008c3fbfc`, `progid("Scriptlet.TypeLib")`.  
  - DispIDs: `AddURL(0x1)`, `Path(0x2)`, `Write(0x3)`, `Doc(0x4)`, `Name(0x5)`, `MajorVersion(0x6)`, `MinorVersion(0x7)`, `Reset(0x8)`, `GUID(0x9)`.  
  - `#pragma makedep regtypelib` + `header` drives Wine build-time typelib/header generation.
- **Dependencies:** `unknwn.idl`, `objidl.idl`, `oaidl.idl`, `stdole2.tlb`.
- **Integration role:** Source of typelib metadata consumed at runtime by `load_typelib()`/`get_typeinfo()` in `scrobj.c` for `IDispatch` name/Invoke mapping.
- **Risks:** Interface promises far more than current implementation (most methods stubbed), so COM clients expecting full `IGenScriptletTLib` behavior will fail.
- **Study notes:** Match each IDL member to C implementation status; this file is the authoritative ABI contract.

---

### `sources/gaming/wine/dlls/scrobj/scrobj.spec`
- **Purpose:** Declares DLL exports for Wine loader.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllInstall`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Standard COM server lifecycle and self-registration entrypoints.
- **Integration role:** Enables COM activation and registration plumbing to call into `scrobj.c` implementations.
- **Risks:** Export list is minimal; functionality depends entirely on internal logic quality/stub coverage rather than export surface.
- **Study notes:** Cross-check with corresponding implementations and shared registration helpers in Wine COM infrastructure.

