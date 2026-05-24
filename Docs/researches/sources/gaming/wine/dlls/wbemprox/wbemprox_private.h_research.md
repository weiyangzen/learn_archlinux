# Research: sources/gaming/wine/dlls/wbemprox/wbemprox_private.h

Source group: `group-019612-1086a1cce9e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wbemprox/query.c`
- **Purpose:** Core WQL execution layer: builds/destroys `view`/`query`, evaluates `WHERE` expressions, executes `SELECT` and `ASSOCIATORS OF`, and maps row data to WMI/COM `VARIANT`s (including system properties like `__PATH`).
- **Important symbols/configuration:** `create_view`, `execute_view`, `eval_cond` (+ `eval_binary`/`eval_unary`), `exec_query`, `get_propval`/`put_propval`, `system_props[]`, `to_vartype`, `to_safearray`, `to_longlong`.
- **Dependencies:** Uses table APIs from `table.c` (`create_table`, `get_value`, `set_value`, etc.), parser output from `parse_query` (`wql.y`), COM WBEM interfaces (`IWbemClassObject`, `IEnumWbemClassObject`), and namespace/path helpers from `services.c`.
- **Integration role:** This is the runtime bridge between parsed WQL AST and class-object enumeration returned by `IWbemServices::ExecQuery` / method invocation paths.
- **Risks/gaps:** `LIKE` is partial (no character ranges); many `FIXME`/unsupported operator/type branches; several conversions are lossy/quirky (`CIM_SINT64`/`UINT64` emitted as `BSTR`); associator handling is heuristic and may diverge from native WMI edge behavior.
- **Study notes:** Trace flow as `parse_query -> create_view -> execute_view -> get_propval`; separately trace associator flow (`build_assoc_query`/`get_antecedent_table`) and system property synthesis (`__RELPATH`, `__PATH`).

### `sources/gaming/wine/dlls/wbemprox/reg.c`
- **Purpose:** Implements `StdRegProv` WMI methods over Win32 registry APIs.
- **Important symbols/configuration:** `reg_create_key`, `reg_enum_key`, `reg_enum_values`, `reg_get_stringvalue`, `reg_get_binaryvalue`, `reg_set_stringvalue`, `reg_set_dwordvalue`, `reg_delete_key`; context-driven WOW64 view via `get_access_mask` (`__ProviderArchitecture`).
- **Dependencies:** `IWbemClassObject` input/output signatures (`create_signature`), shared variant helper `set_variant`, Win32 registry APIs (`RegOpenKeyExW`, `RegGetValueW`, etc.).
- **Integration role:** Method backend for the `StdRegProv` class when `IWbemServices::ExecMethod` dispatches through table method metadata.
- **Risks/gaps:** Mixed HRESULT vs WMI `ReturnValue` semantics can mask operation errors; fixed small buffer in `enum_key` (`WCHAR buf[256]`) risks truncation/failure on long key names; limited type coverage (mostly string/binary/DWORD paths shown).
- **Study notes:** Validate behavior by comparing `ReturnValue` population rules vs native WMI (especially when key/value missing and when arrays are empty).

### `sources/gaming/wine/dlls/wbemprox/security.c`
- **Purpose:** Implements `__SystemSecurity` methods, mainly `GetSD`.
- **Important symbols/configuration:** `get_sd` builds a self-relative security descriptor with ACEs for Administrators/NetworkService/LocalService/Authenticated Users; `security_get_sd`; `security_set_sd` is stub.
- **Dependencies:** ADS rights constants (`iads.h`), security APIs (`CreateWellKnownSid`, ACL/SD APIs), SAFEARRAY conversion via `to_byte_array`.
- **Integration role:** Supplies WMI method responses for namespace security class operations.
- **Risks/gaps:** `SetSD` is non-functional stub but reports success-style return path; several Win32 security API return values in `get_sd` are not checked individually.
- **Study notes:** Confirm whether ACL rights/ACE flags match expected WMI namespace ACL defaults and whether callers rely on real `SetSD`.

### `sources/gaming/wine/dlls/wbemprox/service.c`
- **Purpose:** Implements `Win32_Service` control methods.
- **Important symbols/configuration:** `service_pause_service`, `service_resume_service`, `service_start_service`, `service_stop_service`; `map_error` maps SCM errors to Win32_Service return codes.
- **Dependencies:** Service Control Manager APIs (`OpenSCManagerW`, `OpenServiceW`, `ControlService`, `StartServiceW`) and WBEM signature/object helpers.
- **Integration role:** Method execution backend for service-management methods invoked through WMI.
- **Risks/gaps:** Error mapping is partial (`default -> 8` “unknown failure”); uses minimal SCM access rights; no async status polling for transition states.
- **Study notes:** Compare mapped codes against official `Win32_Service` method return contract for compatibility-sensitive callers.

### `sources/gaming/wine/dlls/wbemprox/services.c`
- **Purpose:** Main `IWbemServices` and `IWbemContext` implementation; handles query/object/method calls and limited async execution.
- **Important symbols/configuration:** `wbem_services_*` vtable methods, async framework (`async_header`, `queue_async`, `CancelAsyncCall`), path handling (`parse_path`, `query_from_path`), method dispatch (`ExecMethod`), context storage (`wbem_context_SetValue/GetValue/Clone`).
- **Dependencies:** Query engine (`exec_query`, `parse_query`, `execute_view`), class-object creation, table metadata/method lookup, COM threading primitives and Wine lists.
- **Integration role:** Central orchestration layer exposed to clients after `IWbemLocator::ConnectServer`.
- **Risks/gaps:** Many COM methods are unimplemented stubs; only one pending async request supported; `ExecNotificationQueryAsync` does not initialize `query->ns` before reuse of `async_exec_query`; global `client_security` is semi-stub with non-real refcounting.
- **Study notes:** Highest-value path to study is `ExecQuery/ExecMethod` plus lifecycle (`AddRef/Release`, async cancel). Audit all `FIXME` methods for feature parity gaps.

### `sources/gaming/wine/dlls/wbemprox/sysrestore.c`
- **Purpose:** Skeleton for `SystemRestore` class methods.
- **Important symbols/configuration:** `sysrestore_enable` partially wires signature/out params; `sysrestore_create`, `disable`, `restore` are stubs; `get_last_status` returns `E_NOTIMPL`.
- **Dependencies:** WBEM signature/spawn helpers and variant helper.
- **Integration role:** Placeholder method targets for `SystemRestore` WMI class metadata.
- **Risks/gaps:** Mostly non-functional but some methods return `S_OK`, which can mislead callers into believing behavior exists.
- **Study notes:** Prioritize strict stub signaling consistency (prefer explicit unsupported errors where behavior is absent).

### `sources/gaming/wine/dlls/wbemprox/table.c`
- **Purpose:** In-memory table storage/duplication/value-access layer used by query execution and method dispatch.
- **Important symbols/configuration:** `get_value`/`set_value`, `get_value_bstr`, `get_method`, `create_table`/`add_table`, row/column sizing helpers, refcounting (`grab_table`/`release_table`), key/method lookup helpers.
- **Dependencies:** Global `table_list` registry from broader wbemprox init path, `destroy_array`, Wine list/critical-section primitives.
- **Integration role:** Data plane backing WMI classes and query row materialization.
- **Risks/gaps:** `dup_table` shallow-copies row payload (pointer fields shared), which can create aliasing/lifetime hazards for dynamic data; limited type handling in `set_value`; conversion helpers have partial coverage.
- **Study notes:** Verify ownership model for dynamic column pointers after `create_table` duplication and `free_row_values` cleanup to avoid double-free/use-after-free patterns.

### `sources/gaming/wine/dlls/wbemprox/wbemlocator.c`
- **Purpose:** Implements `IWbemLocator` entrypoint (`ConnectServer`) and namespace resource parsing.
- **Important symbols/configuration:** `parse_resource`, `is_local_machine`, `wbem_locator_ConnectServer`, `WbemLocator_create`.
- **Dependencies:** `WbemServices_create`; COM boilerplate; local machine name resolution.
- **Integration role:** Front door for clients obtaining `IWbemServices`.
- **Risks/gaps:** Remote hosts unsupported (`WBEM_E_TRANSPORT_FAILURE`); auth/locale/security flags largely ignored with `FIXME`; resource parser accepts only limited namespace forms.
- **Study notes:** Useful for understanding what connection strings are accepted and why many remote/auth scenarios fail in Wine.

### `sources/gaming/wine/dlls/wbemprox/wbemprox.idl`
- **Purpose:** Registers COM coclasses exposed by wbemprox.
- **Important symbols/configuration:** `WbemLocator` CLSID `4590f811-...`, `WbemContext` CLSID `674b6698-...`, `WbemAdministrativeLocator` CLSID `cb8555cc-...`; all `threading(both)`.
- **Dependencies:** `wbemcli` interface definitions at build/registration time.
- **Integration role:** COM class identity contract consumed by CoCreateInstance/registry.
- **Risks/gaps:** `WbemAdministrativeLocator` maps to `IWbemLocator` but backend feature differences are not visible here.
- **Study notes:** Keep aligned with implementation support to avoid exposing classes with major behavioral gaps.

### `sources/gaming/wine/dlls/wbemprox/wbemprox.spec`
- **Purpose:** Wine export specification for DLL entrypoints.
- **Important symbols/configuration:** Private exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** COM server lifecycle implementation in other translation units.
- **Integration role:** Loader/registration contract for Wine module.
- **Risks/gaps:** Marked `-private`; external ABI expectations should rely on COM activation, not direct linking.
- **Study notes:** Minimal file; mainly confirms this DLL is COM-registered rather than exposing public Win32 API surface.

### `sources/gaming/wine/dlls/wbemprox/wbemprox_private.h`
- **Purpose:** Internal shared contract for wbemprox (types, flags, function prototypes).
- **Important symbols/configuration:** Namespace enum, column/type flags (`COL_FLAG_DYNAMIC/KEY/METHOD`), AST structures (`expr`, `view`, `query`), table/record/path structures, method typedef `class_method`, global `system_props`.
- **Dependencies:** Wine list/debug headers, WBEM/CIM constants.
- **Integration role:** Glue between parser (`wql.y`), query engine (`query.c`), data layer (`table.c`), COM frontends (`services.c`, `wbemlocator.c`), and class-method modules (`reg.c`, `service.c`, etc.).
- **Risks/gaps:** Extensive pointer-heavy shared structs require strict ownership discipline across modules; many APIs imply caller-managed memory.
- **Study notes:** This is the quickest map of subsystem boundaries and call graph entrypoints.

### `sources/gaming/wine/dlls/wbemprox/wql.y`
- **Purpose:** Bison grammar + lexer for WQL subset parsing into internal AST/view structures.
- **Important symbols/configuration:** Grammar supports `SELECT ... FROM ... [WHERE ...]` and `ASSOCIATORS OF ... [WHERE ...]`; expression operators include `AND/OR/NOT`, comparisons, `LIKE`, `IS [NOT] NULL`; parser memory arena via `alloc_mem` linked to `query->mem`.
- **Dependencies:** `create_view`, AST structs from `wbemprox_private.h`, tokenization helpers (`get_token`, keyword table), Wine diagnostics.
- **Integration role:** Converts query strings passed to `ExecQuery`/`exec_query` into executable `view`+expression trees used by `query.c`.
- **Risks/gaps:** Grammar/tokenizer cover only a subset of WQL; lexical handling is permissive in places and may diverge on edge syntax; parse errors map broadly to `WBEM_E_INVALID_QUERY`.
- **Study notes:** For behavior debugging, inspect parser output shape (`EXPR_*`, property lists) then follow into `eval_cond` in `query.c`.

