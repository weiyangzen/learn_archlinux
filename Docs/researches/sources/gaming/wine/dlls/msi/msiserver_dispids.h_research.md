# Research: sources/gaming/wine/dlls/msi/msiserver_dispids.h

Source group: `group-019101-e2e3603763e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/msi.spec`
- **Purpose:** Export map for `msi.dll` in Wine: declares callable Win32 MSI APIs, calling conventions, private exports, and unimplemented stubs.
- **Important symbols/config:**
  - Very broad API surface (`MsiOpen*`, `MsiView*`, `MsiRecord*`, `MsiSourceList*`, patch/transaction APIs).
  - Heavy `A/W` ANSI/Unicode dual exports.
  - `stub` entries mark intentionally unimplemented APIs (compat surface without functionality).
  - Private exports: `DllGetVersion`, `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`, plus `__wine_msi_call_dll_function`.
- **Dependencies:** Must stay aligned with actual function implementations in C sources; COM exports align with class-factory code and registration metadata.
- **Integration role:** ABI contract layer; mismatches here break loader/linker compatibility for MSI consumers.
- **Risks:** Large stub set can cause runtime feature gaps; signature or calling-convention mismatch is high-impact and hard to debug.
- **Study notes:** Cross-check stubs vs native app expectations to prioritize implementation work.

## `sources/gaming/wine/dlls/msi/msi_main.c`
- **Purpose:** MSI DLL process lifecycle + COM class-factory entry points.
- **Important symbols/config:**
  - Global UI/logging state (`gUILevel`, handlers, filters, `gszLogFile`), module state (`msi_hInstance`, `sysdir`, `is_wow64`).
  - `DllMain`: init wow64/system-dir state; detach cleanup for dialogs, assembly caches, handle table, typelib.
  - `dll_count` + `LockModule`/`UnlockModule` drive `DllCanUnloadNow`.
  - `class_factory` for `CLSID_MsiInstaller` via `create_msiserver`.
- **Dependencies:** `msipriv.h`, `msiserver.h`, OLE/COM headers; cleanup functions from other MSI modules.
- **Integration role:** Entry/exit glue between OS loader, COM activation, and internal MSI runtime.
- **Risks:** Global mutable state and coarse lifetime counting can cause unload/lifetime edge cases; unsupported CLSIDs currently `FIXME`.
- **Study notes:** Inspect `create_msiserver` and registration path to confirm end-to-end COM activation behavior.

## `sources/gaming/wine/dlls/msi/msipriv.h`
- **Purpose:** Central internal contract for Wine MSI: core structs, enums, helpers, and cross-module function declarations.
- **Important symbols/config:**
  - Object/handle model: `MSIOBJECTHDR`, handle type constants, refcount/lock APIs.
  - Core runtime structs: `MSIDATABASE`, `MSIPACKAGE`, `MSIQUERY`, `MSIRECORD`, plus feature/component/file/folder/patch/media models.
  - View abstraction: `MSIVIEWOPS` vtable defines query engine behavior.
  - Platform/version constants and MSI version values (`5.0.6001`).
  - Remote/RPC bridge declarations (`msi_get_remote`, marshal/unmarshal helpers).
- **Dependencies:** Win32, COM storage, Fusion, MSI public headers, Wine list/debug infrastructure.
- **Integration role:** Shared spine across query, package, patch, record, UI, registry, media, and automation subsystems.
- **Risks:** Very high coupling; header changes can trigger broad regressions. Inline Wow64 FS redirection helpers are safety-critical.
- **Study notes:** Treat as architecture index; map each major struct to its constructor/destructor path in `.c` files.

## `sources/gaming/wine/dlls/msi/msiquery.c`
- **Purpose:** Implementation of MSI database view/query APIs (`OpenView`, `Execute`, `Fetch`, `Modify`, `GetColumnInfo`, transform apply, primary-key helpers).
- **Important symbols/config:**
  - Query object lifecycle via `MSIQUERY` and `MSI_CloseView`.
  - SQL path: `MSI_ParseSQL` -> `MSIVIEW` ops-based execution.
  - `msi_view_refresh_row` converts internal typed storage to `MSIRECORD` fields (string table lookup, integer transforms, stream handling).
  - Remote-awareness: most public APIs fall back to `remote_*` RPC calls when local handle lookup fails.
  - Update safety: `MSI_ViewModify` checks record `cookie` for update-origin consistency.
- **Dependencies:** `query.h` parser/view constructors, record APIs, handle subsystem, RPC wrappers, COM storage for transforms.
- **Integration role:** Core relational/data-access engine used by package/property/patch workflows.
- **Risks:** Local/remote dual paths can diverge; partial error handling logs-and-continues in row refresh may mask data issues.
- **Study notes:** Follow `MSI_ParseSQL` and concrete view implementations for full SQL feature coverage.

## `sources/gaming/wine/dlls/msi/msiserver.idl`
- **Purpose:** IDL/type library definition for MSI COM automation objects, enums, dispinterfaces, CLSIDs.
- **Important symbols/config:**
  - Automation interfaces (`Installer`, `Session`, `Database`, `View`, `Record`, etc.) and DISPIDs-backed methods/properties.
  - Enum surface for install state, UI levels, modify modes, run modes, message types/status.
  - Placeholder interfaces (`IMsiServer`, `IMsiMessage`, etc.) marked `FIXME`.
  - CLSIDs include `MsiInstaller`, `MsiTransform`, `MsiDatabase`, `PSFactoryBuffer`, etc.
- **Dependencies:** `msiserver_dispids.h`, OLE/COM IDL imports.
- **Integration role:** Defines binary automation contract consumed by scripting/COM clients.
- **Risks:** Stub/placeholder interfaces imply incomplete COM server behavior despite declared type library.
- **Study notes:** Compare dispinterface coverage with implemented automation objects in C (e.g., missing methods/property handlers).

## `sources/gaming/wine/dlls/msi/msiserver.rgs`
- **Purpose:** COM registration script fragment for MSI classes.
- **Important symbols/config:**
  - Registers specific CLSIDs under `HKCR\CLSID`.
  - Sets `DllVersion` for message class and TypeLib/Version/InProcHandler for installer CLSID.
- **Dependencies:** Used by registration entry points (`DllRegisterServer`/`DllUnregisterServer`).
- **Integration role:** Enables COM activation metadata in registry.
- **Risks:** Very minimal registration set; missing keys may limit client compatibility.
- **Study notes:** Verify generated registry vs native expectations for automation-heavy installers.

## `sources/gaming/wine/dlls/msi/msiserver_dispids.h`
- **Purpose:** Central DISPIDs for MSI automation dispatch interfaces.
- **Important symbols/config:** Numeric constants for `Installer`, `Record`, `View`, `Database`, `Session`, `SummaryInfo`, list enumeration.
- **Dependencies:** Referenced by IDL and dispatch implementation code.
- **Integration role:** Maintains stable late-binding method/property identifiers.
- **Risks:** Any renumbering breaks script clients relying on dispatch IDs.
- **Study notes:** Ensure IDL and implementation use these constants consistently.

## `sources/gaming/wine/dlls/msi/package.c`
- **Purpose:** Package/session lifecycle, installer property initialization, UI/log messaging, property get/set APIs, package open/caching/validation flow.
- **Important symbols/config:**
  - Destruction/cleanup: `MSI_FreePackage`, `free_package_structures`, list teardown for features/components/files/patches/media/binaries.
  - Package creation: temp `_Property` table, clone properties, privilege/property bootstrap, summary-info parse, UI level property.
  - Open flow: `MSI_OpenPackageW` handles local path/URL/cache/localpackage, version checks, context detection, registered patch application.
  - Messaging stack: `MSI_ProcessMessage*`, external UI callbacks, internal UI fallback, logging.
  - Property API core: `msi_set_property`, `msi_get_property`, `MsiGet/SetProperty[A/W]`, special `Date`/`Time`.
- **Dependencies:** Query engine, registry helpers, patch subsystem, summary-info, media/UI/event modules, RPC remoting.
- **Integration role:** Orchestrator linking DB, execution context, user-visible UI/log output, and remote custom-action boundary.
- **Risks:** Huge responsibility concentration; many side effects and environment probes (registry/filesystem/locale/system info). Error paths can leak subtle state if not mirrored across remote/local flows.
- **Study notes:** Trace `MSI_OpenPackageW` end-to-end first; it is the best entry point for runtime behavior understanding.

## `sources/gaming/wine/dlls/msi/patch.c`
- **Purpose:** MSI patch and transform applicability, application, media/sequence adjustment, and registered patch integration.
- **Important symbols/config:**
  - Transform validation via summary info flags (`MSITRANSFORM_VALIDATE_*`) and parsed transform descriptor triplet (product/version/upgrade).
  - Patch metadata parsing (`PID_REVNUMBER`, `PID_TEMPLATE`, `PID_LASTAUTHOR`) into `MSIPATCHINFO`.
  - DB mutation routines: apply substorage transforms, recalculate `File`/`Patch` sequences, rewrite `Media`, add cabinet streams.
  - `msi_apply_patches` from `PATCH` property and `msi_apply_registered_patch` from product registration.
- **Dependencies:** Query APIs, summary-info helpers, storage APIs, package property APIs, registry-backed patch discovery.
- **Integration role:** Extends base package DB at runtime with patch transforms and media adjustments before execution.
- **Risks:** Sequence/media offset logic is complex and mutation-heavy; mistakes can corrupt install ordering. Some validation deliberately diverges from strict platform checks.
- **Study notes:** Focus on `patch_set_offsets` + `patch_add_media` for correctness-critical behavior.

## `sources/gaming/wine/dlls/msi/query.h`
- **Purpose:** Internal SQL parser/query-engine interfaces and expression model.
- **Important symbols/config:**
  - Token/operator/expr type constants (`OP_*`, `EXPR_*`).
  - AST-ish structs (`expr`, `complex_expr`, `column_info`) and parser input state (`SQL_input`).
  - View-construction APIs for SQL verbs (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `CREATE`, `ALTER`, `DROP`, etc.).
- **Dependencies:** `msipriv.h`, MSI query/record types, Wine list infra.
- **Integration role:** Contract between SQL parser and concrete `MSIVIEW` implementations.
- **Risks:** C-style parser interface with shared memory list (`mem`) is fragile under parse errors if ownership is mishandled.
- **Study notes:** Pair with parser implementation (`MSI_ParseSQL`) to understand supported SQL subset and edge-case handling.

## `sources/gaming/wine/dlls/msi/record.c`
- **Purpose:** MSI record object implementation (field storage, conversion, stream handling, clone/equality, RPC marshalling).
- **Important symbols/config:**
  - Field model: `MSIFIELD_NULL/INT/WSTR/STREAM`; per-field destructor in `MSI_FreeField`.
  - API surface: create/clear/get/set integer/string/stream, data size, null checks.
  - Stream support includes file-to-stream and stream-to-file helpers.
  - Remote transport helpers: `marshal_record`, `unmarshal_record`, `copy_remote_record`, `free_remote_record`.
- **Dependencies:** Handle/object framework, COM `IStream`, conversion helpers from `msipriv.h`, RPC allocator hooks.
- **Integration role:** Fundamental data container used by view execution, messaging, properties, and remote API calls.
- **Risks:** Mixed ownership/refcount paths for streams/strings are error-prone; conversion behaviors (embedded null handling, size semantics) must match native MSI quirks.
- **Study notes:** Validate field-0 semantics and cookie usage with `MsiViewModify` update path in `msiquery.c`.

