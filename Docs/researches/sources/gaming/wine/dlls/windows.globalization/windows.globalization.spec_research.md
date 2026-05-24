# Research: sources/gaming/wine/dlls/windows.globalization/windows.globalization.spec

Source group: `group-019666-b026fa9d916b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/windows.globalization/Makefile.in`
- **Purpose:** Build definition for `windows.globalization.dll` in Wine’s WinRT layer.
- **Important config/symbols:** `MODULE = windows.globalization.dll`; `IMPORTS = combase uuid`; sources are `classes.idl`, `geographic_region.c`, `main.c`.
- **Dependencies:** COM/WinRT base support from `combase`; GUID/interface linkage via `uuid`.
- **Integration role:** Declares the compilation unit boundary for the globalization runtime classes and activation factories.
- **Risks:** Minimal at build level; runtime behavior risk comes from source stubs, not this file.
- **Study notes:** Good entry point to identify all implementation files for this DLL.

### FILE: `sources/gaming/wine/dlls/windows.globalization/classes.idl`
- **Purpose:** Declares WinRT runtime classes exposed by this DLL.
- **Important symbols/configuration:** `#pragma winrt ns_prefix`; runtimeclass declarations for `Windows.System.UserProfile.GlobalizationPreferences`, `Windows.Globalization.Language`, `GeographicRegion`, `ApplicationLanguages`.
- **Dependencies:** Imports foundational WinRT IDLs (`inspectable`, `windows.foundation`, `windows.globalization`, `windows.system.userprofile`, etc.).
- **Integration role:** Supplies metadata/type declarations used for generated headers and runtime class naming consistency.
- **Risks:** Only declarations; mismatch risk exists if declared runtime classes are not fully implemented in C factories.
- **Study notes:** Cross-check these runtimeclass names against `DllGetActivationFactory` string comparisons in `main.c`.

### FILE: `sources/gaming/wine/dlls/windows.globalization/geographic_region.c`
- **Purpose:** Implements `Windows.Globalization.GeographicRegion` object and its activation/factory plumbing.
- **Important symbols/configuration:**  
  - `struct geographic_region` (`IGeographicRegion`, `ref`)  
  - `struct geographic_region_factory` (`IActivationFactory`, `IGeographicRegionFactory`, `ref`)  
  - exported global `IActivationFactory *geographic_region_factory`.
- **Dependencies:** `private.h` WinRT/COM interfaces; Windows locale APIs (`GetLocaleInfoEx`); HSTRING API (`WindowsCreateString`); Wine debug/log macros.
- **Integration role:** Provides activation path for `RuntimeClass_Windows_Globalization_GeographicRegion` via `main.c` factory dispatch.
- **Risks:** Heavy partial implementation. Most `IGeographicRegion` and `IInspectable` methods return `E_NOTIMPL`; only `get_CodeTwoLetter` is semi-implemented using user default locale. `CreateGeographicRegion(code, ...)` is unimplemented, reducing compatibility with apps expecting full constructor behavior.
- **Study notes:** Behavior currently approximates host locale rather than per-instance region state; future work likely needs storing/validating region code in object.

### FILE: `sources/gaming/wine/dlls/windows.globalization/main.c`
- **Purpose:** Core WinRT implementation for `Language`, `ApplicationLanguages`, and `GlobalizationPreferences`, plus DLL activation entrypoints.
- **Important symbols/configuration:**  
  - Collection helpers: `hstring_vector`, `iterator_hstring`, `hstring_vector_create`.  
  - Factories/statics: `userprofile_preferences`, `language_factory`, `application_languages`.  
  - DLL exports: `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** `private.h`; WinRT HSTRING and activation APIs; locale/geography Win32 APIs (`GetUserDefaultLocaleName`, `GetUserDefaultGeoName`, `GetLocaleInfoEx`); interface IDs/macros from generated headers.
- **Integration role:** Central class activation router:
  - `GlobalizationPreferences` -> `userprofile_preferences`
  - `Language` -> `language_factory`
  - `GeographicRegion` -> external `geographic_region_factory`
  - `ApplicationLanguages` -> `application_languages`
- **Risks:**  
  - Many methods are stubs (`E_NOTIMPL`) across `IInspectable`, `IActivationFactory`, `ILanguage` display/native/script fields, `ApplicationLanguages` overrides, `WeekStartsOn`, etc.  
  - Some APIs return placeholder empty vectors (calendars/clocks/currencies).  
  - `DllGetClassObject` always unavailable; only activation-factory path is used.  
  - Static singleton refcounts start at `0`/`1` and only interlocked increment/decrement; no destruction path, acceptable for process-lifetime singletons but worth noting.
- **Study notes:** Implemented behavior focuses on minimal host-locale bridging (`LanguageTag`, language list, home region, layout direction). Good file for compatibility triage because all class activation decisions live here.

### FILE: `sources/gaming/wine/dlls/windows.globalization/private.h`
- **Purpose:** Internal shared header for this DLL’s WinRT/COM implementation.
- **Important symbols/configuration:**  
  - Includes WinRT headers with `WIDL_using_*` defines for namespace projections.  
  - Declares `extern IActivationFactory *geographic_region_factory`.  
  - Defines helper macros `DEFINE_IINSPECTABLE_`, `DEFINE_IINSPECTABLE`, `DEFINE_IINSPECTABLE_OUTER` for forwarding interface methods to an underlying `IInspectable`.
- **Dependencies:** `winstring.h`, `activation.h`, `windows.foundation.h`, `windows.globalization.h`, `windows.system.userprofile.h`, Wine debug/list headers.
- **Integration role:** Reduces boilerplate for dual-interface COM objects and ensures consistent forwarding semantics across files.
- **Risks:** Macro-based forwarding can obscure control flow and make interface ownership/refcount bugs harder to inspect if misused.
- **Study notes:** Understanding these macros is key to reading `DEFINE_IINSPECTABLE(...)` call sites in `main.c` and `geographic_region.c`.

### FILE: `sources/gaming/wine/dlls/windows.globalization/windows.globalization.spec`
- **Purpose:** Wine export specification for DLL entrypoints.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** Must match implemented signatures in C sources and Wine loader expectations.
- **Integration role:** Declares callable surface for COM/WinRT activation from outside the module.
- **Risks:** If spec exports functions not implemented (or behavior is stubbed), runtime consumers see activation failures despite correct symbol presence.
- **Study notes:** Confirms this DLL is intended to participate in COM/WinRT activation rather than classic class factory usage alone.

