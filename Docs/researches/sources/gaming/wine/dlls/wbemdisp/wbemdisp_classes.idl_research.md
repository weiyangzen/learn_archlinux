# Research: sources/gaming/wine/dlls/wbemdisp/wbemdisp_classes.idl

Source group: `group-019609-b5b9dc194f7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wbemdisp/Makefile.in`
- **Purpose:** Build definition for `wbemdisp.dll` (Wine’s WMI Automation/`SWbem*` COM layer).
- **Important config:** `MODULE=wbemdisp.dll`, `IMPORTS=oleaut32 ole32`, `EXTRADLLFLAGS=-Wb,--prefer-native`, sources are `locator.c`, `main.c`, and two IDL inputs.
- **Dependencies:** COM/OLE automation runtime (`ole32`, `oleaut32`), generated typelib/class registration from IDL files.
- **Integration role:** Wires C implementation + typelib/class metadata into one COM DLL.
- **Risks:** `--prefer-native` can change behavior in mixed native/builtin setups; IDL/runtime interface drift can break `IDispatch` behavior.
- **Study notes:** Treat this as the module contract for what gets compiled and how it is preferred at load time.

### FILE: `sources/gaming/wine/dlls/wbemdisp/locator.c`
- **Purpose:** Core implementation of `SWbem*` automation objects over native WMI COM interfaces (`IWbemLocator`, `IWbemServices`, `IWbemClassObject`, `IWbemContext`).
- **Important symbols/configuration:**
  - Typelib dispatch plumbing: `get_typeinfo()`, `wbemdisp_typelib`, `wbemdisp_typeinfo[]`, `wbemdisp_tid_id[]`.
  - Main wrapper types: `locator`, `services`, `object`, `objectset`, `property`, `propertyset`, `methodset`, `method`, `security`, `namedvalueset`, `namedvalue`, `enumvar`.
  - Key factories: `SWbemLocator_create`, `SWbemServices_create`, `SWbemObject_create`, `SWbemObjectSet_create`, `SWbemNamedValueSet_create`.
  - Dynamic member dispatch: `init_members()`, `get_member_dispid()`, `object_Invoke()`.
- **Dependencies:** `wbemcli.h`, `wmiutils.h`, `wbemdisp.h`; COM APIs (`CoCreateInstance`, `ITypeInfo_Invoke`, `IWbem*` calls), Wine debug/log macros.
- **Integration role:** Implements most runtime behavior exposed by classes from `main.c`; bridges script-style `IDispatch` access to underlying WMI operations.
- **Risks/gaps:**
  - Many methods are stubs (`E_NOTIMPL`/`FIXME`) across async ops, qualifiers, clone/enumeration helpers, many property/method metadata calls.
  - `unsafe_*_impl_from_IDispatch()` only accepts internal vtable identity; external COM implementations for input/context are rejected.
  - `object_GetTypeInfo()` is unimplemented even though many peers support it.
  - Type conversion coverage is partial in `to_vartype()` (notably arrays/complex CIM forms).
  - `security` object stores levels locally; no evident propagation to underlying proxy blanket in this file.
- **Study notes:**
  - Happy-path flow: `SWbemLocator.ConnectServer` -> `ISWbemServices` -> `Get`/`ExecQuery` -> wrapped `ISWbemObject`/`ISWbemObjectSet`.
  - `ExecMethod` supports passing context via `SWbemNamedValueSet` (converted to `IWbemContext`) and optional wrapped in/out objects.
  - Enumeration path is `IEnumWbemClassObject` -> custom `IEnumVARIANT` -> `VT_DISPATCH` `ISWbemObject`.

### FILE: `sources/gaming/wine/dlls/wbemdisp/main.c`
- **Purpose:** COM entrypoint/class-factory layer plus `WinMGMTS` moniker parser implementation.
- **Important symbols/configuration:**
  - `WinMGMTS_ParseDisplayName()` parses `winmgmts:` strings, optional `{...}` security block (ignored), connects and returns pointer monikers.
  - `parse_path()` uses `IWbemPath` (`CLSID_WbemDefPath`) to split server/namespace/relative object path.
  - Generic `factory` with `fnCreateInstance`; instances: `swbem_locator_cf`, `swbem_namedvalueset_cf`, `winmgmts_cf`.
  - `DllGetClassObject()` maps CLSIDs to factories.
- **Dependencies:** `wmiutils` path parser, classes from `locator.c` via `wbemdisp_private.h`, COM moniker APIs (`CreatePointerMoniker`).
- **Integration role:** Public COM activation boundary for the DLL; routes CLSID requests to concrete object constructors.
- **Risks/gaps:**
  - `WinMGMTS` security settings in display-name syntax are explicitly ignored.
  - `AddRef/Release` on static parser/factory objects are non-owning constants (fine for static singleton pattern, but non-standard semantics).
- **Study notes:** If debugging activation/moniker issues, start at `DllGetClassObject()` and `WinMGMTS_ParseDisplayName()`.

### FILE: `sources/gaming/wine/dlls/wbemdisp/wbemdisp.spec`
- **Purpose:** Export table for DLL entrypoints used by COM registration/activation.
- **Important symbols/configuration:** Private exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec mechanism and corresponding implementation symbols (some may come from shared COM helpers).
- **Integration role:** Connects built DLL to COM runtime lifecycle.
- **Risks:** Export/signature mismatch would break COM registration or activation immediately.
- **Study notes:** Confirms this is a COM server module, not a general API DLL.

### FILE: `sources/gaming/wine/dlls/wbemdisp/wbemdisp_classes.idl`
- **Purpose:** COM class registration metadata for `WinMGMTS`.
- **Important symbols/configuration:** `coclass WinMGMTS { interface IParseDisplayName; }`, apartment threading, CLSID `172bddf8-ceea-11d1-8b05-00600806d9b6`, ProgID/VersionIndependentProgID.
- **Dependencies:** MIDL/Wine IDL build tooling (`#pragma makedep register`).
- **Integration role:** Drives registry/class metadata consumed during COM activation.
- **Risks:** CLSID/ProgID drift from implementation breaks client activation.
- **Study notes:** This IDL covers class registration metadata, separate from interface typelib definitions.

### FILE: `sources/gaming/wine/dlls/wbemdisp/wbemdisp_private.h`
- **Purpose:** Internal constructor declarations shared across translation units.
- **Important symbols/configuration:** `SWbemLocator_create(LPVOID *)`, `SWbemNamedValueSet_create(void **)`.
- **Dependencies:** Used by `main.c` class factories and implemented in `locator.c`.
- **Integration role:** Minimal internal ABI between activation layer and object implementation.
- **Risks:** Signature mismatch would surface at compile/link or runtime `QueryInterface` path.
- **Study notes:** Small but critical seam for factory dispatch.

### FILE: `sources/gaming/wine/dlls/wbemdisp/wbemdisp_tlb.idl`
- **Purpose:** Typelib build trigger for wbemdisp interfaces.
- **Important symbols/configuration:** `#pragma makedep regtypelib`; includes `wbemdisp.idl`.
- **Dependencies:** Interface definitions from `wbemdisp.idl` (not shown here), typelib registration tooling.
- **Integration role:** Supplies type information consumed by `get_typeinfo()`/`IDispatch` in `locator.c`.
- **Risks:** Typelib version/registration mismatch causes late-binding failures (`LoadRegTypeLib`/`GetTypeInfoOfGuid`).
- **Study notes:** This file is the bridge between IDL interface definitions and runtime `IDispatch` invocation.

