# Research: sources/gaming/wine/dlls/wbemprox/Makefile.in

Source group: `group-019611-d55731378bc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wbemprox/Makefile.in`
- **Purpose**: Build definition for `wbemprox.dll` (Wine’s WMI provider/proxy DLL).
- **Key config**:
  - `MODULE = wbemprox.dll`
  - `IMPORTS` pulls in system-facing DLLs for registry, networking, services, setup/devices, printing, COM, graphics, sockets.
  - `SOURCES` includes core provider logic (`builtin.c`, `class.c`, `query.c`, `table.c`) plus method handlers (`process.c`, `service.c`, `sysrestore.c`, `security.c`, `reg.c`) and parser/IDL (`wql.y`, `wbemprox.idl`).
- **Integration role**: Declares compilation/link surface for the entire wbemprox subsystem; source list shows this DLL owns query parsing, class object COM plumbing, and built-in data providers.
- **Risk/study notes**: Large IMPORTS set indicates broad platform coupling; changes in one source can impact multiple WMI classes and COM behaviors.

## FILE: `sources/gaming/wine/dlls/wbemprox/builtin.c`
- **Purpose**: Core built-in WMI data provider. Defines class schemas and populates rows for many `Win32_*`, `CIM_*`, and storage/wmi namespace classes.
- **Important symbols/configuration**:
  - Schema tables: many `col_*` arrays + packed `record_*` structs (must stay synchronized).
  - Static data tables: `data_param`, `data_qualifier`, `data_stdregprov`, `data_winsat`, etc.
  - Dynamic fillers: `fill_*` functions per class (`fill_process`, `fill_operatingsystem`, `fill_networkadapter`, etc.).
  - Namespace wiring: `cimv2_builtin_classes`, `wmi_builtin_classes`, `win_storage_builtin_classes`, `builtin_namespaces`.
  - Lifecycle/API: `init_table_list()`, `free_dynamic_tables()`, `get_namespace_from_string()`.
- **Dependencies**:
  - Heavy Win32/NT APIs: firmware/SMBIOS, registry, services, process snapshotting, networking (`GetAdaptersAddresses`, route table), SetupAPI, storage IOCTLs, printer APIs, display APIs.
  - Internal wbemprox engine hooks: `eval_cond`, `create_query`, `parse_query`, `execute_view`, `get_propval`, `free_row_values`, table/list helpers.
- **Integration role**: Supplies actual row data consumed by query execution and returned through COM class objects; effectively the runtime “database” for supported WMI classes.
- **Risks**:
  - Large amount of fallback/synthetic values (Wine defaults) can diverge from native Windows behavior.
  - Some associations rely on ordering assumptions (explicitly noted for disk/partition mapping).
  - Recursive directory/file enumeration can be expensive and correctness-sensitive.
  - Error/cleanup paths are complex; memory ownership is spread across many dynamic string/array allocations.
  - Several class values are hard-coded or simplified (service/product/network/storage metadata), which may break strict client expectations.
- **Study notes**:
  - Start from `cimv2_builtin_classes` map, then inspect each `fill_*`.
  - Track `COL_FLAG_DYNAMIC`, `COL_FLAG_METHOD`, key columns, and `match_row()` filtering behavior.
  - SMBIOS helpers (`find_smbios_entry`, `get_smbios_string*`) are central for BIOS/system/processor identity fields.

## FILE: `sources/gaming/wine/dlls/wbemprox/class.c`
- **Purpose**: COM implementations for `IEnumWbemClassObject` and `IWbemClassObject`; bridges query/view/table data to WMI object semantics.
- **Important symbols/configuration**:
  - `enum_class_object` and `class_object` structs hold iterator/query state, namespace, row index, and optional uncommitted `record`.
  - `EnumWbemClassObject_create()` and `create_class_object()` construct COM wrappers.
  - Property/method plumbing: `class_object_Get`, `Put`, `GetNames`, property enumeration (`BeginEnumeration`/`Next`), method enumeration/signatures (`GetMethod`, `NextMethod`, `create_signature`).
  - Dynamic method signature generation via `__PARAMETERS` -> dynamic tables (`create_signature_table`, `TABLE_FLAG_DYNAMIC`).
- **Dependencies**:
  - Internal query/view/table helpers (`get_view_table`, `get_propval`, `put_propval`, `get_properties`, `get_method_name`, `add_table`, etc.).
  - Qualifier integration via `WbemQualifierSet_create`.
  - VARIANT/SAFEARRAY conversion utilities (`to_vartype`, `to_safearray`, `to_longlong`).
- **Integration role**: This is the object-model layer exposed to clients after query execution; all `ExecQuery`/enumeration/property access flows through here.
- **Risks**:
  - Many methods intentionally `E_NOTIMPL` (async, clone variants, put/delete methods, inheritance/origin APIs), which can break demanding WMI clients.
  - Type conversion support is partial in `record_get_value`/`record_set_value`; unsupported CIM types can fail at runtime.
  - State correctness depends on iterator/index synchronization, especially for spawned instances and mixed property/system-property enumeration.
- **Study notes**:
  - Read call chain: query execution -> `EnumWbemClassObject` -> per-row `IWbemClassObject`.
  - Focus on method signature path (`__PARAMETERS` + dynamic table creation), since it links builtin metadata to method invocation contracts.

## FILE: `sources/gaming/wine/dlls/wbemprox/main.c`
- **Purpose**: DLL entry/class-factory glue for wbemprox COM classes.
- **Important symbols/configuration**:
  - Global `table_list[WBEMPROX_NAMESPACE_LAST]`.
  - `wbemprox_cf` class factory wrapper with `fnCreateInstance`.
  - Registered factories: `wbem_locator_cf` (`WbemLocator_create`), `wbem_context_cf` (`WbemContext_create`).
  - `DllMain`: calls `init_table_list()` on attach, `free_dynamic_tables()` on detach (non-process-termination path).
  - `DllGetClassObject`: CLSID routing for `CLSID_WbemLocator`, `CLSID_WbemAdministrativeLocator`, `CLSID_WbemContext`.
- **Dependencies**: COM base interfaces and wbemprox private constructors/state.
- **Integration role**: Entry point that exposes wbemprox objects to COM clients and initializes table namespace registry.
- **Risks/study notes**:
  - Factory refcount is constant-style (returns 2/1), typical Wine pattern but nonstandard if reused elsewhere.
  - Proper dynamic table cleanup depends on detach path not being skipped via `lpvReserved` during process shutdown.

## FILE: `sources/gaming/wine/dlls/wbemprox/process.c`
- **Purpose**: Implements `Win32_Process` WMI methods (`GetOwner`, `Create`).
- **Important symbols/configuration**:
  - `process_get_owner()` builds out-signature instance and populates `User`, `Domain`, `ReturnValue`.
  - `process_create()` parses input params (`CommandLine`, `CurrentDirectory`, optional startup info), invokes `CreateProcessW`, maps Win32 errors to WMI return codes, returns `ProcessId` and `ReturnValue`.
  - Uses `create_signature()` to materialize method output object shape.
- **Dependencies**: `IWbemClassObject` APIs, COM `VARIANT`/`BSTR`, process APIs (`CreateProcessW`, `GetUserNameW`, `GetComputerNameW`), wbemprox helpers (`set_variant`).
- **Integration role**: Method callback targets referenced from builtin table rows for `Win32_Process`.
- **Risks**:
  - `FIXME` indicates partial implementation (notably startup info handling).
  - `*out = NULL` is unconditional at function start in `process_create`; caller must pass valid `out`.
  - Error mapping is coarse (many failures collapse to generic WMI code 8).
- **Study notes**:
  - Compare method parameter metadata in `builtin.c` `data_param` with fields used here to verify contract alignment.

## FILE: `sources/gaming/wine/dlls/wbemprox/qualifier.c`
- **Purpose**: `IWbemQualifierSet` implementation backed by `__QUALIFIERS` pseudo-table queries.
- **Important symbols/configuration**:
  - `qualifier_set` object stores namespace + class/member scope.
  - Query builders: `create_qualifier_enum()` for class/member/name combinations.
  - Value resolution: `get_qualifier_value()` maps qualifier `Type` to `StringValue`/`IntegerValue`/`BoolValue`.
  - Constructor: `WbemQualifierSet_create()`.
- **Dependencies**: query executor (`exec_query`), class object creation, COM/WMI interfaces.
- **Integration role**: Used by class/property/method qualifier accessors in `class.c` (`GetQualifierSet`, `GetPropertyQualifierSet`, `GetMethodQualifierSet`).
- **Risks**:
  - Enumeration mutators and several methods are `E_NOTIMPL` (`Put`, `Delete`, `BeginEnumeration`, `Next`, `EndEnumeration`).
  - Type support for qualifiers is limited to a subset of CIM types.
- **Study notes**:
  - Qualifier behavior is data-driven by `__QUALIFIERS` rows (defined in builtin metadata), so correctness depends on that table’s completeness.

