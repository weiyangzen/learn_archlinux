# Research: sources/gaming/wine/dlls/iertutil/iertutil_classes.idl

Source group: `group-018901-9b2bff363063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/iertutil/Makefile.in`
- **Purpose:** Build definition for `iertutil.dll` in Wine.
- **Key config:** `MODULE = iertutil.dll`, `IMPORTLIB = iertutil`, sources are `classes.idl`, `iertutil_classes.idl`, `main.c`, `uri.c`.
- **Dependencies:** Links against `ole32`, `oleaut32`, `rpcrt4`, `shlwapi`, `combase`.
- **Integration role:** Declares this DLL as both COM/WinRT-facing glue (`main.c`) and URI engine (`uri.c`).
- **Risks:** Dependency set is broad; behavior can drift if URL/COM contracts change upstream but build inputs stay static.
- **Study notes:** Use this file as the authoritative module boundary and source list when mapping call flow.

## `sources/gaming/wine/dlls/iertutil/classes.idl`
- **Purpose:** WinRT runtime class registration metadata for `Windows.Foundation.Uri`.
- **Key symbols/config:** `#pragma winrt ns_prefix`, imports `windows.foundation.idl`, declares `namespace Windows.Foundation { runtimeclass Uri; }`.
- **Dependencies:** WinRT foundation type system and generated registration artifacts.
- **Integration role:** Enables activation/discovery of `Windows.Foundation.Uri` class identity from this DLL.
- **Risks:** Minimal content means implementation responsibility is elsewhere; mismatch risk if factory behavior diverges from declared runtimeclass.
- **Study notes:** Pair with `DllGetActivationFactory` and `IUriRuntimeClassFactory` implementation in `main.c`.

## `sources/gaming/wine/dlls/iertutil/iertutil.spec`
- **Purpose:** Export table for native/COM/private entry points.
- **Key exports:** `CreateUri`, `CreateUriWithFragment`, `CreateIUriBuilder`, `PrivateCoInternetCombineIUri`, `PrivateCoInternetParseIUri`, `wine_get_canonicalized_uri`, plus private COM exports.
- **Dependencies:** ABI compatibility with callers expecting Windows `iertutil` exports.
- **Integration role:** Public contract surface; maps callers into `uri.c` logic and activation/class-factory in `main.c`.
- **Risks:** Any signature/behavior mismatch here is high-impact binary breakage.
- **Study notes:** Treat as the first checklist when validating feature completeness or regression scope.

## `sources/gaming/wine/dlls/iertutil/iertutil_classes.idl`
- **Purpose:** COM coclass registration for `CUri`.
- **Key symbols/config:** `coclass CUri { interface IUri; }`, apartment-threaded, CLSID `df2fce13-25ec-45bb-9d4c-cecd47c2430c`.
- **Dependencies:** `urlmon.idl` for `IUri`.
- **Integration role:** Binds CLSID used by `DllGetClassObject` to `IUri` object construction path.
- **Risks:** Threading model is fixed to apartment; cross-thread assumptions depend on marshal support in `uri.c`.
- **Study notes:** Correlate CLSID with `CUriCF` class factory in `main.c`.

## `sources/gaming/wine/dlls/iertutil/main.c`
- **Purpose:** WinRT activation + COM class-factory front-end for URI objects.
- **Important symbols/configuration:** `struct uri` (WinRT wrapper over `IUri`), `struct iertutil` (activation factory + `IUriRuntimeClassFactory`), `DllGetClassObject`, `DllGetActivationFactory`.
- **Dependencies:** `private.h`, generated `iertutil_classes.h`, `CreateUri`/`Uri_Construct` in `uri.c`, WinRT `WindowsCreateString`.
- **Integration role:** Bridges WinRT `IUriRuntimeClass` property calls to classic `IUri` properties; exposes COM class object for `CLSID_CUri`.
- **Risks:** Many WinRT methods are stubs (`E_NOTIMPL`) like `QueryParsed`, `Equals`, `CombineUri`, `CreateWithRelativeUri`; this limits parity with Windows behavior.
- **Study notes:** Good entry point for end-to-end flow: activation/class object -> wrapper/factory -> `CreateUri` core parser.

## `sources/gaming/wine/dlls/iertutil/private.h`
- **Purpose:** Internal shared header for `iertutil` implementation.
- **Important symbols/configuration:** `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` macros that forward interface methods to an `IInspectable` base; declares `Uri_Construct`.
- **Dependencies:** Win32/COM headers, WinRT headers (`windows.foundation.h`), Wine debug infrastructure.
- **Integration role:** Reduces boilerplate for secondary WinRT interfaces (used in `main.c` for URI runtime-class factory forwarding).
- **Risks:** Macro-heavy forwarding can hide subtle cast/lifetime bugs; correctness depends on consistent object layout.
- **Study notes:** Read this before `main.c` to understand how interface thunks are generated.

## `sources/gaming/wine/dlls/iertutil/uri.c`
- **Purpose:** Core URI subsystem: parse, validate, canonicalize, compare, combine, persist/marshal, and builder APIs.
- **Important symbols/configuration:**  
  - Core objects: `Uri` (implements `IUri`, `IUriBuilderFactory`, `IPersistStream`, `IMarshal`), `UriBuilder`, `parse_data`.  
  - Exported APIs: `CreateUri`, `CreateUriWithFragment`, `CreateIUriBuilder`, `PrivateCoInternetCombineIUri`, `PrivateCoInternetParseIUri`, `wine_get_canonicalized_uri`.  
  - Flag handling: `Uri_CREATE_*`, parse/canonicalization toggles, combine/parse action flags.  
  - Lookup tables: recognized schemes, default ports, recognized TLDs.
- **Dependencies:** URLMon/WinInet/OLE types, `shlwapi`, NLS IDN conversion (`IdnToAscii`, `IdnToUnicode`), RTL IP helpers (`RtlIpv4/6*`), COM stream/marshal infrastructure.
- **Integration role:** This is the behavioral engine behind both COM `IUri` and WinRT URI wrappers; all exported URI behaviors route here.
- **Risks:**  
  - Very large, stateful parser/canonicalizer with many edge-case branches and compatibility quirks.  
  - Multiple intentionally partial behaviors (`E_NOTIMPL` for unknown external `IUri` types in several paths).  
  - Suspicious logic worth targeted verification: `is_default_port()` appears to ignore its `port` argument; `check_dec_octet()` appears to reject `255` via `>=` checks.
- **Study notes:**  
  - Best reading order: `CreateUri` -> `parse_uri` pipeline -> `canonicalize_uri` pipeline -> property getters (`Uri_GetProperty*`).  
  - Then study mutating paths (`IUriBuilder`) and interop paths (`PersistStream_*`, `Marshal_*`, combine/parse helpers).

