# Research: sources/gaming/wine/dlls/activeds/activeds_main.c

Source group: `group-018417-c598347b0612`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/activeds/Makefile.in`
- **Purpose:** Build recipe for Wine’s `activeds.dll` module and import library.
- **Important config/symbols:**  
  - `MODULE = activeds.dll`, `IMPORTLIB = activeds`  
  - `IMPORTS = advapi32 ole32 oleaut32 uuid`  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (biases to native DLL when available)  
  - `SOURCES`: `activeds.idl`, `activeds_main.c`, `dnwithbinary.c`, `pathname.c`
- **Dependencies:** Win32 registry/COM (`advapi32`, `ole32`, `oleaut32`) and GUID support (`uuid`).
- **Integration role:** Declares the exact compilation/link surface; IDL + C files define both COM classes and exported ADSI helper APIs.
- **Risks:** `--prefer-native` can mask Wine implementation behavior during runtime debugging/compat testing.
- **Study notes:** Start here to map what is built vs what is only declared in `.spec`/IDL.

---

### `sources/gaming/wine/dlls/activeds/activeds.idl`
- **Purpose:** COM class declarations for ADSI-related coclasses exposed by `activeds`.
- **Important symbols/configuration:**  
  - `Pathname` (`CLSID 080d0d78-...`), interface `IADsPathname`, `progid("Pathname")`  
  - `DNWithString` (`CLSID 334857cc-...`), interface `IADsDNWithString`  
  - `DNWithBinary` (`CLSID 7e99c0a3-...`), interface `IADsDNWithBinary`  
  - `threading(both)`, `version(1.0)`
- **Dependencies:** ADSI interface definitions from included platform headers/tooling (`iads.h` at C side).
- **Integration role:** Supplies COM metadata/registration-facing type info used by class factory and consumers.
- **Risks:** Declares `DNWithString` coclass, but implementation coverage in provided C files appears incomplete.
- **Study notes:** Compare this file with `class_info[]` in `pathname.c` and `DllGetClassObject` coverage.

---

### `sources/gaming/wine/dlls/activeds/activeds.spec`
- **Purpose:** Export table for `activeds.dll` (stdcall ordinals and private COM entry points).
- **Important symbols/configuration:**  
  - Public exports include `ADsGetObject`, `ADsOpenObject`, vararray helpers, memory/string allocators.  
  - Many entries are `stub` (e.g., `PropVariantToAdsType`, `ADsDecodeBinaryData`, security descriptor conversions).  
  - Private exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** ABI contract with Windows applications expecting ADSI ordinals/signatures.
- **Integration role:** Connects external callers to implementations in `activeds_main.c` and COM plumbing.
- **Risks:** Large stub surface means runtime `E_NOTIMPL` paths likely; compatibility depends on app call patterns.
- **Study notes:** Use as a checklist for implementation completeness and testing prioritization.

---

### `sources/gaming/wine/dlls/activeds/activeds_main.c`
- **Purpose:** Core ADSI helper API implementations and utility allocation APIs.
- **Important symbols/configuration:**  
  - `ADsGetObject()` calls `ADsOpenObject()` with secure auth first, fallback to flags `0` unless bad pathname.  
  - `ADsOpenObject()` discovers provider via registry key `HKLM\Software\Microsoft\ADs\Providers`, resolves ProgID→CLSID, creates `IADsOpenDSObject`, calls `OpenDSObject`, then QI to requested `riid`.  
  - Implemented helpers: `ADsBuildVarArrayStr`, `ADsBuildVarArrayInt`, `AllocADsMem/FreeADsMem/ReallocADsMem`, `AllocADsStr/FreeADsStr`.  
  - Multiple stubs: enumerator APIs, last-error APIs, `ReallocADsStr`, `ADsEncodeBinaryData`.
- **Dependencies:** COM (`CoCreateInstance`, `IDispatch`, `IADsOpenDSObject`), OLE automation (`BSTR`, `VARIANT`, `SAFEARRAY`), registry APIs.
- **Integration role:** Runtime entry path for non-class-factory ADSI calls; bridges provider string prefix (e.g., `LDAP:`) to provider COM objects.
- **Risks:**  
  - Provider discovery is registry-driven and prefix-sensitive; malformed/absent registry config yields `E_FAIL`.  
  - Many exported APIs remain stubs.  
  - `AllocADsStr` uses `wcsdup` and will fault if passed `NULL` (no guard).
- **Study notes:** Key behavior to validate: path-prefix matching, secure-auth fallback logic, and memory ownership of returned variants/BSTRs.

---

### `sources/gaming/wine/dlls/activeds/dnwithbinary.c`
- **Purpose:** COM implementation of `IADsDNWithBinary`.
- **Important symbols/configuration:**  
  - Object struct `ADsDNWithBinary { iface, ref, BSTR dn, VARIANT bin }`.  
  - Implemented: `QueryInterface/AddRef/Release`, `get/put_BinaryValue`, `get/put_DNString`, creator `ADsDNWithBinary_create()`.  
  - IDispatch/type-info methods are stubs (`E_NOTIMPL`).
- **Dependencies:** OLE automation memory and variant APIs (`SysAllocString`, `VariantCopy`, `VariantClear`), COM refcounting.
- **Integration role:** Instantiated via class factory wiring in `pathname.c` (`CLSID_DNWithBinary`).
- **Risks:**  
  - Getter/setter methods assume non-NULL out/in pointers (`value` checks absent).  
  - Automation invocation paths unsupported due to IDispatch stubs.
- **Study notes:** Good example of minimal Wine COM object pattern; compare with `ADsPathname` for shared lifecycle idioms.

---

### `sources/gaming/wine/dlls/activeds/pathname.c`
- **Purpose:** `IADsPathname` implementation plus DLL class factory / `DllGetClassObject`.
- **Important symbols/configuration:**  
  - `ADsPathname` stores parsed `provider`, `server`, `dn`.  
  - `parse_path()` currently accepts only `LDAP:` syntax and parses `LDAP://server/dn`; returns `E_ADS_BAD_PATHNAME` for other formats.  
  - Implemented pathname methods: `Set`, `Retrieve`, `GetNumElements`, `GetElement`; several advanced methods are stubs (`SetDisplayType`, escape handling, leaf edits, copy).  
  - `class_info[]` maps only `CLSID_Pathname` and `CLSID_DNWithBinary`; `DllGetClassObject()` dispatches through `factory_constructor`.
- **Dependencies:** ADSI constants/enums (`ADS_SETTYPE_*`, `ADS_FORMAT_*`), COM class factory interfaces, OLE string APIs.
- **Integration role:** Primary COM class exposure layer; central place where coclass CLSIDs are actually made creatable.
- **Risks:**  
  - **Coverage gap:** IDL declares `DNWithString`, but `class_info[]` does not expose it here.  
  - `Retrieve(ADS_FORMAT_SERVER)` checks `path->provider` but allocates from `path->server`; potential null-handling inconsistency.  
  - Parser is LDAP-specific; non-LDAP ADS paths rejected.
- **Study notes:** This file is both object logic and activation logic; when debugging COM creation failures, inspect `class_info[]` first.

