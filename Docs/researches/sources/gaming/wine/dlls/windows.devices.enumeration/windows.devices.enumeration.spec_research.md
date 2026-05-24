# Research: sources/gaming/wine/dlls/windows.devices.enumeration/windows.devices.enumeration.spec

Source group: `group-019655-5b72f5bdc24c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## group-019655-5b72f5bdc24c Research Notes

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/Makefile.in`
- Purpose: Build definition for `windows.devices.enumeration.dll` (WinRT `Windows.Devices.Enumeration` in Wine).
- Important symbols/configuration: `MODULE`, `IMPORTS = cfgmgr32 combase propsys uuid`, and source list (`access.c`, `aqs.c/.y`, `async.c`, `information.c`, `main.c`, `vector.c`, `weakref.c`, etc.).
- Dependencies: SetupAPI/device property stack via `cfgmgr32/propsys`, COM/WinRT plumbing via `combase` and `uuid`.
- Integration role: Aggregates parser, async framework, watcher/event logic, and activation-factory entrypoints into one DLL.
- Risks: Build-level coupling is high; adding/removing interfaces requires keeping IDL/C/spec/source alignment.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/access.c`
- Purpose: Implements `DeviceAccessInformation` runtime class and its static factory surface.
- Important symbols/configuration: `struct device_access_information`, `device_access_information_vtbl`, `device_access_information_create`, `struct device_access_information_statics`, exported `device_access_factory`.
- Dependencies: WinRT COM interfaces (`IActivationFactory`, `IDeviceAccessInformation`, `IDeviceAccessInformationStatics`) and runtime class name constants.
- Integration role: `DllGetActivationFactory` (in `main.c`) routes `DeviceAccessInformation` activation to `device_access_factory`.
- Risks: Most behavior is stubbed (`GetIids`, `GetTrustLevel`, event add/remove semantics, status logic); always returns `Allowed` and dummy event token, so app behavior may diverge from Windows.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/aqs.c`
- Purpose: Lexer + expression construction for AQS filters into `DEVPROP_FILTER_EXPRESSION[]`.
- Important symbols/configuration: `get_token`, `aqs_lex`, `aqs_parse_query`, `get_compare_expr`, `propval_to_devprop`, `free_aqs_expr`.
- Dependencies: Bison parser output (`aqs.tab.h`), property system (`IPropertySystem`, `IPropertyDescription`), `PropVariantChangeType`, device filter types.
- Integration role: Converts user AQS strings used by `FindAllAsync`/`CreateWatcher` into native filter arrays for `DevGetObjects`/`DevCreateObjectQuery`.
- Risks: Integer parse is unchecked for overflow; wildcard contains logs FIXME and falls back to verbatim behavior; tokenizer has unusual `legal[] = {5, '#', ...}` entry; unsupported property types degrade to string conversion.
- Study notes: Error mapping intentionally normalizes property lookup/type failures to `E_INVALIDARG` for caller-facing parity.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/aqs.h`
- Purpose: Shared parser data structures/APIs between lexer/parser/callers.
- Important symbols/configuration: `struct aqs_parser`, `struct aqs_expr` (flexible-array filter buffer), constructors (`get_*_expr`) and cleanup (`free_aqs_expr`).
- Dependencies: `devpropdef.h`, `devfiltertypes.h`, Wine debug helpers, `private.h` WinRT declarations.
- Integration role: Contract layer used by `aqs.c`, grammar (`aqs.y`), and call sites in `main.c`.
- Risks: Ownership discipline is manual; callers must respect transfer/clear behavior of `PROPVARIANT`s.
- Study notes: `debugstr_propvar()` is extensive and useful for tracing parser/type-conversion issues.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/aqs.y`
- Purpose: Bison grammar for AQS expression language.
- Important symbols/configuration: `%token` set for comparison/string operators, `%destructor` for `PROPVARIANT`/expr cleanup, grammar rules mapping to `DEVPROP_OPERATOR_*`.
- Dependencies: `aqs.h` helpers (`get_compare_expr`, boolean expr builders, join logic), Wine debug tracing.
- Integration role: Produces `ctx->expr` consumed by device query APIs.
- Risks: Grammar uses implicit concatenation (`expr expr`) and special `TK_NOT expr expr` forms; precedence/association may be non-obvious and differs from user expectations in edge cases.
- Study notes: Parse debugging is wired through `YYFPRINTF -> TRACE`, making live grammar diagnostics easy.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/async.c`
- Purpose: Generic WinRT async substrate for `IAsyncAction` and `IAsyncOperation<IInspectable>`.
- Important symbols/configuration: `struct async_info`, `IAsyncInfoImpl` private interface, threadpool work (`CreateThreadpoolWork`), `HANDLER_NOT_SET` sentinel, `async_operation_inspectable_create`, `async_action_create`.
- Dependencies: `async_private.idl`-generated interfaces, `PROPVARIANT`, Win32 threadpool, COM aggregation/delegation patterns.
- Integration role: Used by enumeration statics (`FindAllAsync*`) to run query callbacks asynchronously and surface WinRT completion patterns.
- Risks: Many `IInspectable` metadata methods are stubs; runtime class string for `IAsyncAction` appears questionable (`IAsyncOperation<Boolean>` text); cancellation only flips status and does not actively abort in-flight callback work.
- Study notes: Supports sync-fast path + async fallback via callback returning `STATUS_PENDING`.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/async_private.idl`
- Purpose: Defines internal Wine-only async interface for type-erased completion/result handling.
- Important symbols/configuration: `Wine.Internal.AsyncOperationCompletedHandlerImpl`, `IAsyncInfoImpl` (`Completed`, `Result`, `Start`), `async_operation_callback` typedef.
- Dependencies: `inspectable.idl`, `asyncinfo.idl`, `propidl.idl`, Windows contracts.
- Integration role: Bridges strongly-typed public WinRT async interfaces to one internal implementation in `async.c`.
- Risks: Private ABI must stay consistent with implementation; mismatch would break all async wrappers.
- Study notes: “Type-pruning” delegate avoids generating many per-T instantiations.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/classes.idl`
- Purpose: Declares runtime classes exported by the DLL for WinRT activation metadata/registration.
- Important symbols/configuration: `runtimeclass DeviceInformation;`, `runtimeclass DeviceAccessInformation;`, `#pragma makedep register`.
- Dependencies: `windows.devices.enumeration.idl`.
- Integration role: Aligns class names with `DllGetActivationFactory` routing in `main.c`.
- Risks: If runtime class list drifts from activation code, class activation fails at runtime.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/event_handlers.c`
- Purpose: Reusable event handler list management (`add/remove/notify/clear`) for typed WinRT events.
- Important symbols/configuration: global `handlers_cs`, monotonic `next_token`, `typed_event_handler_entry`.
- Dependencies: Wine `struct list`, WinRT typed handler interfaces.
- Integration role: Device watcher uses it for `Added`, `EnumerationCompleted`, `Stopped`.
- Risks: Global lock/token counter shared across all handler lists in module (simple but coarse); remove returns `S_OK` even when token not found.
- Study notes: Notify path snapshots handlers before invoking, reducing lock hold and reentrancy side effects.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/information.c`
- Purpose: Implements `IDeviceInformation` wrapper over native `DEV_OBJECT`.
- Important symbols/configuration: `struct device_information`, `device_information_create`, `create_device_properties`.
- Dependencies: WinRT `PropertySet`/`PropertyValue` activation (`RoActivateInstance`, `RoGetActivationFactory`), property-key name resolution (`PSGetNameFromPropertyKey`), DEVPROP type mapping.
- Integration role: Created per device result in both `FindAllAsync` and watcher callbacks.
- Risks: Core getters besides `Id`/`Properties` are mostly stubs (`Name`, `IsEnabled`, thumbnails, update), limiting API completeness.
- Study notes: Unknown property keys are converted to GUID+PID string names so values are still surfaced.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/main.c`
- Purpose: Main implementation hub: activation factory, `DeviceInformation` statics, watcher lifecycle, sync/async query execution.
- Important symbols/configuration: `devquery_params`, `device_watcher`, `device_object_query_callback`, `find_all_async`, `device_watcher_create`, `DllGetActivationFactory`.
- Dependencies: AQS parser, async framework, weak refs, event handler helpers, vector wrapper, native devquery APIs (`DevGetObjects`, `DevCreateObjectQuery`, `DevCloseObjectQuery`).
- Integration role: Entrypoint that binds parser -> devquery -> `DeviceInformation` objects -> WinRT async/event surfaces.
- Risks: Significant surface is still stubbed (`CreateFromIdAsync*`, class-based find/create variants, update/removed events); `devquery_params_QueryInterface` returns `S_OK` on unsupported IID (likely bug; should be `E_NOINTERFACE`); watcher state machine has strict transitions and relies on callback ordering.
- Study notes: Handles whitespace-only AQS specially (`CreateWatcher` succeeds, `Start` fails with `E_INVALIDARG`) to match expected behavior.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/private.h`
- Purpose: Internal shared header for module-wide types, imports, helper APIs, and interface forwarding macros.
- Important symbols/configuration: `struct vector_iids`, function declarations (`typed_event_handlers_*`, `vector_create`, async creators), `DEFINE_IINSPECTABLE*` macro family.
- Dependencies: WinRT headers (`windows.foundation.h`, `windows.devices.enumeration.h`), devquery/property headers, `weakref.h`, internal async header.
- Integration role: Central glue that keeps COM/WinRT boilerplate consistent across files.
- Risks: Macro-heavy forwarding can hide ownership/control-flow mistakes if wrong base member is passed.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/vector.c`
- Purpose: Generic `IVector<IInspectable>`, `IVectorView<IInspectable>`, and iterator implementations with type-IID adaptation.
- Important symbols/configuration: `struct vector`, `struct vector_view`, `struct iterator`, `vector_create`, `vector_iids`.
- Dependencies: WinRT collection interfaces and COM refcounting semantics.
- Integration role: Backing container for `FindAllAsync` result materialization before projecting to `IVectorView<DeviceInformation>`.
- Risks: `InsertAt` lacks explicit bounds check and relies on caller discipline; numerous metadata methods (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`) are stubbed.
- Study notes: View snapshot duplicates element refs, so enumeration is stable against later vector mutation.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/weakref.c`
- Purpose: Implements WinRT-style weak reference control block and `IWeakReferenceSource` helper.
- Important symbols/configuration: `struct weak_reference` with `ref_strong`/`ref_weak`, `weak_reference_Resolve`, `weak_reference_source_init`, `weak_reference_strong_add_ref/release`.
- Dependencies: `weakreference.h`, interlocked primitives, COM `IUnknown`.
- Integration role: Used by `device_watcher` to safely hand callback userdata to devquery async callbacks without extending object lifetime indefinitely.
- Risks: Correctness depends on subtle refcount protocol; misuse by callers can still create lifetime races.
- Study notes: Strong/weak refs are decoupled; control block survives until weak refs drop to zero.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/weakref.h`
- Purpose: Public internal header for weak-reference source struct and lifecycle helpers.
- Important symbols/configuration: `struct weak_reference_source` and three API functions.
- Dependencies: `weakreference.h` COM interface declarations.
- Integration role: Included by `private.h`; enables any object in module to expose `IWeakReferenceSource`.
- Risks: API is minimal and assumes caller provides valid `IUnknown` object lifetime semantics.

### FILE: `sources/gaming/wine/dlls/windows.devices.enumeration/windows.devices.enumeration.spec`
- Purpose: Wine export specification for private DLL entrypoints.
- Important symbols/configuration: exports `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject` as `-private`.
- Dependencies: Must match implemented symbols/signatures in C sources.
- Integration role: Required for runtime loader/export wiring and WinRT activation path.
- Risks: Currently `DllGetClassObject` is stubbed to `CLASS_E_CLASSNOTAVAILABLE`; COM class-object activation path is intentionally incomplete.

