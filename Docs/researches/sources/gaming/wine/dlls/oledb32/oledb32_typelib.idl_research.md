# Research: sources/gaming/wine/dlls/oledb32/oledb32_typelib.idl

Source group: `group-019309-98a523798bcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/oledb32/Makefile.in`
- **Purpose:** Build definition for `oledb32.dll` in Wine.
- **Important symbols/configuration:** `MODULE = oledb32.dll`, `IMPORTS = uuid oleaut32 ole32 comctl32 user32 advapi32`, `VER_PRODUCTVERSION = 2,81,1117,0`, and source list (`convert.c`, `datainit.c`, `dslocator.c`, `errorinfo.c`, `main.c`, `rowpos.c`, resource/IDL files).
- **Dependencies:** Core COM/OLE (`ole32`, `oleaut32`), UI (`comctl32`, `user32`), registry/security plumbing (`advapi32`), GUID support (`uuid`).
- **Integration role:** Central assembly point wiring all oledb32 subcomponents (conversion, data init, Data Links UI, row position, error objects).
- **Risks:** Import set implies both COM runtime and UI stack requirements; missing/stubbed implementation files still compile into DLL and may expose partial behavior.
- **Study notes:** Source list is a quick map of functional slices; start here before tracing CLSID routing in `main.c`.

### `sources/gaming/wine/dlls/oledb32/convert.c`
- **Purpose:** Implements OLE DB conversion COM object (`IDataConvert`, `IDCInfo`) used for type conversion and conversion capability checks.
- **Important symbols/configuration:** `convert` struct with dual interfaces/refcount/version; key methods `convert_DataConvert`, `convert_CanConvert`, `convert_GetConversionSize`; helpers `get_length`, `get_dbtype_class`, `common_class`; factory `create_oledb_convert`.
- **Dependencies:** Heavy use of `oleaut32` Variant/VarXFromY APIs, Win32 charset/date helpers (`MultiByteToWideChar`, `SystemTimeToVariantTime`, `VariantTimeToSystemTime`), COM allocation (`CoTaskMemAlloc`).
- **Integration role:** Core implementation behind `CLSID_OLEDB_CONVERSIONLIBRARY`; other OLE DB consumers can normalize DBTYPE values and estimate buffer sizes.
- **Risks:** Large switch matrix has many `E_NOTIMPL` paths; behavior differences from native likely for unsupported conversions. Recursive conversion via `DBTYPE_BSTR` intermediates increases complexity. Some edge handling is lossy/truncating (`DBSTATUS_S_TRUNCATED`, ACP conversions).
- **Study notes:** `convert_CanConvert()` is the policy gate; `convert_DataConvert()` is execution. Read those together to understand expected pass/fail paths.

### `sources/gaming/wine/dlls/oledb32/convert.idl`
- **Purpose:** IDL inclusion unit for conversion-related interface/type generation.
- **Important symbols/configuration:** `#include "msdadc.idl"` with `#pragma makedep ident`.
- **Dependencies:** Pulls official IDataConvert/IDCInfo declarations from `msdadc.idl`.
- **Integration role:** Ensures build-time interface metadata for conversion COM class matches expected OLE DB definitions.
- **Risks:** Thin wrapper; any interface drift comes from upstream IDL definitions, not this file.
- **Study notes:** Treat as build glue, not logic.

### `sources/gaming/wine/dlls/oledb32/datainit.c`
- **Purpose:** Implements `IDataInitialize` behavior, including parsing initialization strings, creating providers, and serializing datasource properties.
- **Important symbols/configuration:** COM objects `datainit` and fallback `dbinit`; key functions `get_data_source`, `parse_init_string`, `get_dbpropset_from_proplist`, `datainit_GetInitializationString`; static `dbproperties[]` maps property names to DBPROP IDs/types/options.
- **Dependencies:** COM instantiation (`CoCreateInstance`, `CLSIDFromProgID`), OLE DB property interfaces (`IDBProperties`), registry-independent provider selection via init string parsing, variant conversions.
- **Integration role:** Backend for `CLSID_MSDAINITIALIZE`; also shared by `dslocator.c` through exported `get_data_source()`.
- **Risks:** Several `IDBProperties` methods in fallback `dbinit` are `E_NOTIMPL`; provider mismatch check uses `DBPROP_INIT_DATASOURCE` path that may fail with nonconforming providers; init-string parser is simple and may miss edge quoting cases.
- **Study notes:** The parser drops `Provider=...` into CLSID selection and maps known keys into DBPROPSET_DBINIT; unknown keys are packed into `DBPROP_INIT_PROVIDERSTRING`.

### `sources/gaming/wine/dlls/oledb32/dslocator.c`
- **Purpose:** Implements Data Links UI object (`IDataSourceLocator`) plus a partial `IDataInitialize` facade.
- **Important symbols/configuration:** `DSLocatorImpl` dual-interface object; property-sheet pages (`IDD_PROVIDER`, `IDD_CONNECTION`, `IDD_ADVANCED`, `IDD_ALL`); provider enumeration via `HKCR\CLSID\...\OLE DB Provider`; `dslocator_PromptNew` is semi-stub returning `S_OK/S_FALSE` from dialog result.
- **Dependencies:** Win32 UI (`PropertySheetW`, listviews, controls), registry APIs for provider/ODBC DSN discovery, shared helper `get_data_source()` from `datainit.c`.
- **Integration role:** Entry for `CLSID_DataLinks`; gives user-facing provider selection UI and forwards datasource creation to common initialization path.
- **Risks:** Many automation/IDispatch methods and several IDataInitialize methods are `E_NOTIMPL`; UI flow does not fully materialize/edit real connection objects; possible mismatch between control IDs and handlers (`IDC_BTN_EDIT` vs resource naming).
- **Study notes:** Provider page is the most implemented piece; connection/advanced/all tabs are mostly scaffolding.

### `sources/gaming/wine/dlls/oledb32/errorinfo.c`
- **Purpose:** Implements OLE DB extended error collection (`IErrorRecords`) and projected `IErrorInfo` views.
- **Important symbols/configuration:** `errorrecords` object stores dynamic array of `error_record`; record access is reverse-chronological (`records[count-index-1]`); helper per-record wrapper `struct error_info`; factories `create_error_object`, `create_error_info`.
- **Dependencies:** COM/OLE error interfaces, registry lookup for `ExtendedErrors` COM service, `IErrorLookup` callbacks for description/help text, `DISPPARAMS` deep copy/cleanup.
- **Integration role:** Backend for `CLSID_EXTENDEDERRORINFO`; lets providers accumulate rich error stack and expose standard `IErrorInfo` data.
- **Risks:** Dynamic memory/ownership is complex (VARIANT arrays, custom error objects, lookup dynamic IDs); partial fallback for SDK errors uses generic text only; failure to find lookup service reduces description/help fidelity.
- **Study notes:** Distinguish container lifetime (`errorrecords`) from projected view lifetime (`error_info`). Cleanup paths in `Release` are critical for leak analysis.

### `sources/gaming/wine/dlls/oledb32/main.c`
- **Purpose:** DLL entry and COM class-factory dispatch for oledb32 classes.
- **Important symbols/configuration:** Global `HINSTANCE instance`; generic `cf` class factory with `create_object` callback; static factories for conversion/datainit/errorinfo/rowpos/dslocator; `DllGetClassObject` CLSID routing.
- **Dependencies:** COM class factory patterns, GUIDs from `msdaguid.h`, object creators declared in `oledb_private.h`.
- **Integration role:** Single runtime switchboard connecting external CLSID activation to concrete constructors.
- **Risks:** `CF_LockServer` is stubbed (`S_OK`); class factory refcount is nonstandard fixed values, acceptable in Wine patterns but worth noting.
- **Study notes:** This file defines the externally visible activation surface; pair with `oledb32_classes.idl` and registry metadata.

### `sources/gaming/wine/dlls/oledb32/oledb32.rc`
- **Purpose:** Resource script for strings and Data Link property sheet dialogs.
- **Important symbols/configuration:** String resources (titles, column labels, permission labels, error messages) and dialog templates `IDD_PROVIDER`, `IDD_CONNECTION`, `IDD_ADVANCED`, `IDD_ALL`.
- **Dependencies:** `resource.h` numeric IDs, common controls (`SysListView32`, comboboxes, buttons), `MS Shell Dlg` font baseline.
- **Integration role:** UI layout/content consumed by `dslocator.c`.
- **Risks:** Contains placeholder UX text for unimplemented actions; dialog/control mismatches can break event handling if IDs diverge.
- **Study notes:** Useful for mapping WM_COMMAND/WM_NOTIFY handlers to concrete controls quickly.

### `sources/gaming/wine/dlls/oledb32/oledb32.spec`
- **Purpose:** Wine export definition file.
- **Important symbols/configuration:** Private exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec system.
- **Integration role:** Declares callable DLL entrypoints and visibility expected by COM infrastructure.
- **Risks:** If implementation coverage of these exports is incomplete elsewhere, runtime registration/activation issues occur.
- **Study notes:** Minimal but essential ABI contract.

### `sources/gaming/wine/dlls/oledb32/oledb32_classes.idl`
- **Purpose:** COM coclass registration metadata for oledb32 classes.
- **Important symbols/configuration:** Coclasses `OLEDB_CONVERSIONLIBRARY`, `OLEDB_EXTENDEDERRORINFO`, `OLEDB_ROWPOSITIONLIBRARY`; threading model `both`; ProgIDs (`MSDADC`, `MSDAER`, `RowPosition.RowPosition`); CLSIDs.
- **Dependencies:** MIDL/register generation (`#pragma makedep register`).
- **Integration role:** Drives COM registration/type metadata consistent with class factory routing.
- **Risks:** Declared interfaces vs implementation gaps can yield activation success but runtime `E_NOINTERFACE`/stub behavior.
- **Study notes:** Cross-check CLSIDs here with `DllGetClassObject` branches in `main.c`.

### `sources/gaming/wine/dlls/oledb32/oledb32_typelib.idl`
- **Purpose:** Typelib generation input for DataLinks/DataInitialize related interfaces.
- **Important symbols/configuration:** Includes `msdasc.idl`; `#pragma makedep regtypelib`.
- **Dependencies:** OLE DB service-component IDL definitions.
- **Integration role:** Produces typelib registration artifacts for automation/interop clients.
- **Risks:** No logic; breakage would be build/registration-level.
- **Study notes:** Companion to class IDL; this is metadata plumbing.

### `sources/gaming/wine/dlls/oledb32/oledb_private.h`
- **Purpose:** Internal shared declarations across oledb32 source files.
- **Important symbols/configuration:** Factory prototypes (`create_oledb_convert`, `create_data_init`, `create_error_object`, `create_oledb_rowpos`, `create_dslocator`), shared `get_data_source`, extern `instance`.
- **Dependencies:** COM types (`IUnknown`, `REFIID`), `HINSTANCE`.
- **Integration role:** Contract layer linking compilation units without exposing external API.
- **Risks:** Signature drift would cause cross-file ABI/compiler mismatches.
- **Study notes:** Quick dependency map for how modules call into each other (notably dslocator -> datainit helper).

### `sources/gaming/wine/dlls/oledb32/resource.h`
- **Purpose:** Numeric resource ID definitions for dialogs/controls/strings.
- **Important symbols/configuration:** IDs grouped by page (`1000` provider, `3000` connection, `4000` advanced, `5000` all) and string IDs (`IDS_*`).
- **Dependencies:** Referenced by `oledb32.rc` and `dslocator.c`.
- **Integration role:** Compile-time binding between UI template resources and runtime handlers.
- **Risks:** ID reuse/mismatch can silently route events to wrong logic; consistency with `.rc` and code is required.
- **Study notes:** Start here when tracing UI message handlers.

### `sources/gaming/wine/dlls/oledb32/rowpos.c`
- **Purpose:** Implements OLE DB Row Position library (`IRowPosition`) with connection point notifications (`IRowPositionChange`).
- **Important symbols/configuration:** `rowpos` state (`rowset`, chapter, current row, flags, `cleared`), event helper `rowpos_fireevent`, connection-point manager `rowpos_cp` with dynamic sink array, factory `create_oledb_rowpos`.
- **Dependencies:** OLE DB rowset/chapter interfaces, COM connection points, event phase/reason enums from OLE DB.
- **Integration role:** Backend for `CLSID_OLEDB_ROWPOSITIONLIBRARY`; mediates row cursor state and publishes change events to listeners.
- **Risks:** Event-phase handling is partial/nonstandard in places (e.g., `SetRowPosition` uses `SYNCHAFTER` before commit); some container CP methods are stubs (`EnumConnectionPoints`, `EnumConnections`); correctness depends on caller respecting `cleared`/init sequencing.
- **Study notes:** Key lifecycle: `Initialize` -> `ClearRowPosition` -> `SetRowPosition`; state transitions and AddRef/Release of row/chapter handles are central.

