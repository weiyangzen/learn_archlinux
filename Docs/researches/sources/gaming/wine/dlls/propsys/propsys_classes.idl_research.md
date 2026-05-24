# Research: sources/gaming/wine/dlls/propsys/propsys_classes.idl

Source group: `group-019334-a46c237b0d56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/propsys/Makefile.in`
- **Purpose:** Build recipe for `propsys.dll` (Wine’s Property System DLL).
- **Important config/symbols:** `MODULE=propsys.dll`, `IMPORTLIB=propsys`, `_PROPSYS_` define, `EXTRADLLFLAGS=-Wb,--prefer-native`, sources: `propstore.c`, `propsys_classes.idl`, `propsys_main.c`, `propvar.c`.
- **Dependencies:** Links against `ole32`, `oleaut32`, `uuid`.
- **Integration role:** Declares which implementation units are compiled and exposes import library used by other Wine modules/apps.
- **Risks:** `--prefer-native` can change runtime behavior by favoring native Windows DLLs when present, potentially hiding Wine-side gaps during testing.
- **Study notes:** Useful anchor for scoping implemented vs exported API surface.

### FILE: `sources/gaming/wine/dlls/propsys/propstore.c`
- **Purpose:** In-memory COM implementation of `IPropertyStoreCache` (`PropertyStore` object).
- **Important symbols/configuration:** `PropertyStore`, `propstore_format`, `propstore_value`, `PropertyStore_LookupValue()`, `PropertyStore_CreateInstance()`, `PSCreatePropertyStoreFromObject()`, special GUID `FMTID_NamedProperties`.
- **Dependencies:** COM interfaces (`IPropertyStore`, `IPropertyStoreCache`), `PROPVARIANT` helpers (`PropVariantCopy/Clear/Init`), Wine list primitives, Win32 heap and critical sections.
- **Integration role:** Backend for `PSCreateMemoryPropertyStore`; enables propsys consumers to store/retrieve keyed property values and state.
- **Risks:** `Commit()` is a no-op; named-property format (`FMTID_NamedProperties`) is explicitly unsupported; several methods lack null-pointer guards (`GetState`, `GetValueAndState`); `SetState` does not insert missing keys.
- **Study notes:** Storage model is two-level (`fmtid` -> `pid`) with per-format counts used by `GetCount/GetAt`; missing key in `GetValue` returns `VT_EMPTY` + `S_OK` by design.

### FILE: `sources/gaming/wine/dlls/propsys/propsys.spec`
- **Purpose:** Export table/ABI contract for `propsys.dll`.
- **Important symbols/configuration:** Large list of `stub` exports plus implemented entries (`DllGetClassObject`, `PSCreateMemoryPropertyStore`, `PSStringFromPropertyKey`, many `PropVariantTo*`, `VariantTo*`, etc.).
- **Dependencies:** Must stay aligned with implementations across `propsys_main.c` and `propvar.c`.
- **Integration role:** Defines what Windows-facing APIs binaries can import and how Wine dispatches calls.
- **Risks:** Very high stub ratio means broad API surface is advertised but partially unimplemented (`E_NOTIMPL`/stub traps likely in real apps).
- **Study notes:** Good checklist source for prioritizing missing functionality by app demand.

### FILE: `sources/gaming/wine/dlls/propsys/propsys_classes.idl`
- **Purpose:** COM coclass declarations and registration metadata.
- **Important symbols/configuration:** `InMemoryPropertyStore` (`IPropertyStoreCache`, CLSID `9a02e012-...`), `PropertySystem` (`IPropertySystem`, CLSID `b8967f85-...`), `threading(both)`, `#pragma makedep register`.
- **Dependencies:** IDL-generated registration/type data; consumed by `DllGetClassObject`.
- **Integration role:** Binds CLSIDs to class factory behavior in `propsys_main.c`.
- **Risks:** If runtime behavior diverges from declared interfaces/threading model, COM activation or caller expectations can break.
- **Study notes:** Confirms intended activation targets for the two factories.

### FILE: `sources/gaming/wine/dlls/propsys/propsys_main.c`
- **Purpose:** DLL entry-side logic for class factories, `IPropertySystem` singleton, property-key string conversions, and public PS* wrappers.
- **Important symbols/configuration:** `DllGetClassObject`, `InMemoryPropertyStoreFactory`, `PropertySystemFactory`, static `propsys` (`IPropertySystemVtbl`), `PSStringFromPropertyKey`, `PSPropertyKeyFromString`, `system_properties[]`, `property_description` COM object.
- **Dependencies:** `propkey.h` predefined `PKEY_*`, `propsys_private.h` factory call, COM APIs, string/GUID helpers.
- **Integration role:** Core dispatcher from exported APIs to property store/description functionality; supplies limited in-process property schema knowledge.
- **Risks:** Many `IPropertySystem` methods are stubs; schema register/unregister/refresh mostly stubbed; linear lookup table and duplicate `"System.Devices.Aep.IsConnected"` entry; intentionally quirky parsing/formatting behavior may surprise non-native callers.
- **Study notes:** `system_properties[]` is the effective supported canonical-name/key subset; add coverage here to expand `PSGetPropertyDescription*` usefulness.

### FILE: `sources/gaming/wine/dlls/propsys/propsys_private.h`
- **Purpose:** Internal shared declarations for propsys compilation units.
- **Important symbols/configuration:** `PropertyStore_CreateInstance()` prototype; `debugstr_propkey()` debug formatter.
- **Dependencies:** `PROPERTYKEY`, Wine debug formatting helpers.
- **Integration role:** Connects `propsys_main.c` and `propstore.c`; standardizes logging of property keys.
- **Risks:** Minimal; primarily internal API coupling.
- **Study notes:** Small but central header for cross-file linkage.

### FILE: `sources/gaming/wine/dlls/propsys/propvar.c`
- **Purpose:** Implementation of many PROPVARIANT/VARIANT conversion, parsing, formatting, and comparison helpers exported by propsys.
- **Important symbols/configuration:** `PROPVAR_ConvertNumber`, `PropVariantChangeType`, `PropVariantTo*` family, `VariantTo*` family, `InitPropVariantFrom*`, `InitVariantFrom*`, GUID parsing helpers, `PropVariantCompareEx`.
- **Dependencies:** OLE automation (`VARIANT`, `SAFEARRAY`, `BSTR`), COM allocator APIs, Win32 string/time conversion, `propvarutil.h`.
- **Integration role:** Provides substantial functional coverage behind numerous exports in `propsys.spec`; reused by property store and external callers.
- **Risks:** Mixed maturity (many paths `FIXME`/`E_NOTIMPL`/semi-stub); `InitPropVariantFromStringVector()` appears to call `wcscpy` unconditionally even when `strs[i]` is null (null-deref risk); several conversions are lossy or narrow in type support.
- **Study notes:** High-value test targets are numeric overflow boundaries, GUID parse/format round-trips, vector/array behavior, and compatibility quirks intentionally mirrored from native Windows.

