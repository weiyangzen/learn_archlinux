# Research: sources/gaming/wine/include/threadpoolapiset.h

Source group: `group-019953-33eb609eabf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/taskschd.idl`
- **Purpose:** COM IDL surface for Task Scheduler 2.x (`Schedule.Service`) in Wine, defining task registration, querying, triggers, actions, and runtime control.
- **Important symbols/config:** Core enums (`TASK_STATE`, `TASK_LOGON_TYPE`, `TASK_TRIGGER_TYPE2`, `TASK_ACTION_TYPE`, `TASK_CREATION`, `TASK_COMPATIBILITY`), central interfaces (`ITaskService`, `ITaskFolder`, `ITaskDefinition`, `IRegisteredTask`), and coclass `TaskScheduler`.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`, and `stdole2.tlb`; heavy Automation/`IDispatch` usage (`BSTR`, `VARIANT`, `DATE`).
- **Integration role:** Contract used by scheduler clients (script/COM apps) and Wine’s scheduler implementation; IDs/method signatures must match Windows for binary and script compatibility.
- **Risks:** Very broad API surface with many optional/variant parameters; subtle marshalling and security descriptor behavior (`SDDL`, logon modes, run levels) can diverge easily.
- **Study notes:** Map object graph first: `Service -> Folder -> Task/Definition -> Triggers/Actions/Settings/Principal`; then track trigger/action subtype interfaces and collection semantics.

## `sources/gaming/wine/include/tbs.h`
- **Purpose:** Minimal Trusted Base Services type definitions.
- **Important symbols/config:** `TBS_RESULT`, `TBS_CONTEXT_PARAMS { version }`, opaque handle `TBS_HCONTEXT`.
- **Dependencies:** Requires Windows integer typedefs (`UINT32`); no function prototypes here.
- **Integration role:** Shared ABI header for TPM/TBS-facing code expecting these canonical types.
- **Risks:** Sparse header may hide required companion APIs elsewhere; misuse of opaque context type is possible if callers assume structure layout.
- **Study notes:** Treat as foundational typedef header; locate matching function declarations in other TBS-related headers/sources.

## `sources/gaming/wine/include/tchar.h`
- **Purpose:** `_TCHAR` abstraction layer mapping generic-text CRT APIs/macros to narrow, MBCS, or wide variants.
- **Important symbols/config:** `WINE_tchar_routine(...)` selector, thousands of `_t*` macro mappings, `_UNICODE`/`_MBCS` conditional typedefs for `TCHAR` family.
- **Dependencies:** Pulls `<string.h>`, `<mbstring.h>`, or `<wchar.h>` by mode; assumes CRT symbol availability.
- **Integration role:** Compatibility shim for legacy Windows codebases using generic-text APIs without direct ANSI/Unicode binding.
- **Risks:** Macro-heavy behavior can obscure real calls, cause surprising overload/namespace collisions, and differs by compile flags; `gets`-style legacy mappings remain hazardous.
- **Study notes:** Debug issues by expanding preprocessor output and verifying `_UNICODE`/`_MBCS` defines per target.

## `sources/gaming/wine/include/tcpestats.h`
- **Purpose:** Defines `TCP_ESTATS_TYPE` categories for per-connection TCP extended stats APIs.
- **Important symbols/config:** Enum members from `TcpConnectionEstatsSynOpts` through `TcpConnectionEstatsFineRtt` and sentinel `TcpConnectionEstatsMaximum`.
- **Dependencies:** Intended companion to IP Helper APIs (`Get/SetPerTcpConnectionEStats`).
- **Integration role:** Shared enum values for selecting which extended stats block to query/set.
- **Risks:** Enum drift breaks API compatibility; no structs here, so callers must include additional headers for data layouts.
- **Study notes:** Pair this with corresponding per-type RW/RO struct definitions in other TCP/IP helper headers.

## `sources/gaming/wine/include/tcpmib.h`
- **Purpose:** MIB TCP table/state/statistics structures for IPv4/IPv6 and owner PID/module views.
- **Important symbols/config:** `MIB_TCP_STATE`, offload enum `TCP_CONNECTION_OFFLOAD_STATE`, row/table structs (`MIB_TCPROW*`, `MIB_TCP6ROW*`, `*_OWNER_PID`, `*_OWNER_MODULE`, `MIB_TCPSTATS`).
- **Dependencies:** Uses networking/system types (`IN6_ADDR`, `LARGE_INTEGER`, `ULONGLONG`, `DWORD`).
- **Integration role:** ABI contract for IP Helper table enumeration and TCP statistics retrieval.
- **Risks:** Variable-length table pattern `table[1]` requires careful allocation/casting; port/address byte order and state aliasing can be mishandled.
- **Study notes:** Track which Windows API returns which row variant; owner-module structures carry extra provenance fields and timestamp.

## `sources/gaming/wine/include/tdh.h`
- **Purpose:** Initial Trace Data Helper declarations for ETW provider metadata loading/enumeration.
- **Important symbols/config:** `TdhLoadManifest`, `TdhLoadManifestFromBinary`, `TdhEnumerateProviders`, structs `TRACE_PROVIDER_INFO`, `PROVIDER_ENUMERATION_INFO`.
- **Dependencies:** Requires GUID/WinAPI base types and `ANYSIZE_ARRAY` flexible-array idiom.
- **Integration role:** Enables ETW metadata discovery paths in tools/components needing provider enumeration.
- **Risks:** Buffer-size in/out contract on enumeration is error-prone; sparse header suggests partial API coverage.
- **Study notes:** Expect two-call sizing pattern (`buffer=NULL`/size query then fill) for provider enumeration.

## `sources/gaming/wine/include/textserv.h`
- **Purpose:** COM-style interfaces for RichEdit text services host/service interaction (`ITextServices`, `ITextHost`, `ITextHost2`).
- **Important symbols/config:** Host callback surface for painting, caret, scrolling, IME context, property bits (`TXTBIT_*`), and factory `CreateTextServices`.
- **Dependencies:** COM macros/interfaces plus GDI/OLE/UI types (`HDC`, `RECT`, `DVTARGETDEVICE`, `CHARFORMATW`, `PARAFORMAT`).
- **Integration role:** Defines embedding contract between text engine and container/window host.
- **Risks:** Calling-convention sensitivity (`__thiscall` macro path), broad callback contract, and lifecycle/refcount correctness are critical.
- **Study notes:** Understand bidirectional flow: service asks host for environment/state; host relays UI events via `TxSendMessage` and related methods.

## `sources/gaming/wine/include/textstor.idl`
- **Purpose:** TSF Text Store ACP interfaces and related constants/errors for IME/text service integration.
- **Important symbols/config:** `ITextStoreACP`, `ITextStoreACPSink`, lock flags (`TS_LF_*`), async sink masks (`TS_AS_*`), selection/status structs (`TS_SELECTION_ACP`, `TS_STATUS`), TS error codes.
- **Dependencies:** Imports `oaidl.idl`; uses COM, `VARIANT`, `IDataObject`, GUID-based attribute IDs.
- **Integration role:** Core bridge between app text storage and TSF managers/IME components.
- **Risks:** Lock protocol and async notifications are fragile; ACP range math and attribute retrieval semantics can cause correctness bugs.
- **Study notes:** Model the lock lifecycle first (`RequestLock` -> `OnLockGranted`), then selection/text/edit transaction notifications.

## `sources/gaming/wine/include/threadpoolapiset.h`
- **Purpose:** API-set declarations for modern Windows threadpool objects (pool/work/timer/wait/io).
- **Important symbols/config:** Create/close/wait/submit APIs, callback-return helper APIs, stack info setters/query, `PTP_WIN32_IO_CALLBACK`.
- **Dependencies:** Requires threadpool base typedefs from WinBase/WinNT headers; uses `WINBASEAPI`, `TP_*` types.
- **Integration role:** Public ABI for async scheduling infrastructure across many subsystems.
- **Risks:** Resource-lifecycle bugs (missing close, wrong cancellation semantics), race-prone callback timing, and shutdown ordering issues.
- **Study notes:** Pair each `CreateThreadpool*` with matching `CloseThreadpool*`; understand when `WaitForThreadpool*Callbacks(..., cancel_pending)` is needed.

## `sources/gaming/wine/include/thumbcache.idl`
- **Purpose:** Shell thumbnail cache/provision COM contracts.
- **Important symbols/config:** Flags enums (`WTS_FLAGS`, `WTS_CACHEFLAGS`, `WTS_CONTEXTFLAGS`), `WTS_THUMBNAILID`, interfaces `IThumbnailCache`, `ISharedBitmap`, `IThumbnailProvider`, `IThumbnailSettings`, `IThumbnailCachePrimer`, coclasses.
- **Dependencies:** Imports `oaidl.idl`, `shtypes.idl`, `shobjidl.idl`; uses shell types (`IShellItem`) and bitmap handles.
- **Integration role:** Defines extraction/cache lookup behavior for Explorer-like thumbnail workflows.
- **Risks:** Local/remote `[call_as]` dual methods require marshalling correctness; flag combinations affect latency/cache consistency.
- **Study notes:** Distinguish provider vs cache: providers generate bitmaps, cache brokers retrieval/persistence and returns shared bitmap wrappers.

## `sources/gaming/wine/include/timezoneapi.h`
- **Purpose:** Time zone info structures and conversion/query APIs (dynamic and static zones).
- **Important symbols/config:** `TIME_ZONE_INFORMATION`, `DYNAMIC_TIME_ZONE_INFORMATION`, IDs (`TIME_ZONE_ID_*`), conversion APIs (`SystemTimeToTzSpecificLocalTime*`, reverse variants).
- **Dependencies:** Uses `SYSTEMTIME`, `WCHAR`, `WINBASEAPI`.
- **Integration role:** Shared foundation for local/UTC conversion, DST handling, and zone enumeration in user/system code.
- **Risks:** DST boundary edge cases, year-specific rules, and disabled dynamic daylight behavior can cause subtle time bugs.
- **Study notes:** Prefer dynamic-zone APIs for registry-backed named zones; static `TIME_ZONE_INFORMATION` lacks zone key metadata.

## `sources/gaming/wine/include/tlhelp32.h`
- **Purpose:** Tool Help snapshot/process/thread/module/heap enumeration API declarations.
- **Important symbols/config:** `CreateToolhelp32Snapshot`, `TH32CS_*` flags, entry structs (`PROCESSENTRY32*`, `THREADENTRY32`, `MODULEENTRY32*`, `HEAP*`), `*First/*Next` iterators.
- **Dependencies:** Standard Win32 process/module/thread and path types (`MAX_PATH`, `HMODULE`, `HANDLE`).
- **Integration role:** Common diagnostics/introspection interface used by debuggers, launchers, and process-management tools.
- **Risks:** Struct `dwSize` initialization requirements are strict; ANSI/Unicode variant mismatches and cross-bitness module enumeration pitfalls are common.
- **Study notes:** Snapshot scope is fixed at creation time; iteration APIs do not auto-refresh process/module changes.

## `sources/gaming/wine/include/tlogstg.idl`
- **Purpose:** Travel log client contract for navigation/history state handling.
- **Important symbols/config:** `WINDOWDATA` payload and `ITravelLogClient` methods (`FindWindowByIndex`, `GetWindowData`, `LoadHistoryPosition`).
- **Dependencies:** Imports `objidl.idl`, `oleidl.idl`, `shtypes.idl`; uses PIDLs and streams.
- **Integration role:** Supports shell/browser-style back-forward history persistence and restoration.
- **Risks:** Pointer/string members in `WINDOWDATA` imply allocation/ownership sensitivity; PIDL lifetime handling is critical.
- **Study notes:** Investigate caller/callee ownership rules for `LPWINDOWDATA` fields before implementation changes.

## `sources/gaming/wine/include/tmschema.h`
- **Purpose:** Large declarative schema of Windows visual style classes, parts, states, and theme properties.
- **Important symbols/config:** Macro-driven schema blocks (`BEGIN_TM_SCHEMA`, `TM_PROP`, `TM_PART`, `TM_STATE`) spanning control families (`BUTTON`, `TAB`, `WINDOW`, etc.) and property IDs (`TMT_*`).
- **Dependencies:** Includes `schemadef.h`; relies on schema macros generating enums/constants.
- **Integration role:** Canonical ID mapping used by uxtheme/theming code to interpret `.msstyles` data and resolve part/state/property lookups.
- **Risks:** Numeric ID compatibility is mandatory; accidental renumbering or typo changes can break many themed controls.
- **Study notes:** Treat as data table, not algorithmic code; compare against Windows SDK values when validating compatibility.

## `sources/gaming/wine/include/tom.idl`
- **Purpose:** Text Object Model (TOM) COM interfaces for rich text documents, ranges, selection, font/para formatting, and extended TOM2 features.
- **Important symbols/config:** Massive `tomConstants` enum, interfaces `ITextDocument`, `ITextRange`, `ITextSelection`, `ITextFont`, `ITextPara`, plus `ITextDocument2`, `ITextRange2`, `ITextSelection2`, `ITextRow`.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`; Automation-centric COM (`IDispatch`, `BSTR`, `VARIANT`).
- **Integration role:** High-level programmable rich text automation API used by RichEdit-based hosts and scripts.
- **Risks:** Extremely broad and historically evolved surface; semantic fidelity (units, flags, text/story boundaries) is difficult to match exactly.
- **Study notes:** Start with core triad (`Document/Range/Selection`) then add formatting objects and TOM2-only methods incrementally.

## `sources/gaming/wine/include/tpcshrd.h`
- **Purpose:** Shared tablet/pen constants and message IDs.
- **Important symbols/config:** `TABLET_DISABLE_PRESSANDHOLD`, `WM_TABLET_*` message range constants.
- **Dependencies:** Depends on Win32 messaging constants/types.
- **Integration role:** Lets window procedures recognize/handle tablet-specific notifications.
- **Risks:** Message ID collisions/incorrect offsets if constants diverge from Windows.
- **Study notes:** Small but compatibility-critical for gesture/tablet behavior toggles.

## `sources/gaming/wine/include/traffic.h`
- **Purpose:** Traffic Control Interface client registration declarations.
- **Important symbols/config:** Callback typedefs (`TCI_*_COMPLETE_HANDLER`, `TCI_NOTIFY_HANDLER`), function list struct `TCI_CLIENT_FUNC_LIST`, `TcRegisterClient`.
- **Dependencies:** Win32 handles/calling conventions.
- **Integration role:** Entry point for QoS/traffic-control clients to receive async flow notifications.
- **Risks:** Callback contract/lifetime errors can cause crashes; header exposes only registration, so implementation context is external.
- **Study notes:** Confirm threading/callback context guarantees before using handlers for mutable shared state.

## `sources/gaming/wine/include/transact.idl`
- **Purpose:** Core COM transaction interfaces and data structures (DTC-style) for transactional resource coordination.
- **Important symbols/config:** `ITransaction`, `ITransactionDispenser`, `ITransactionOptions`, outcome events, `ITransaction2`, constants/enums for isolation, retention flags, status/state (`ISOLATIONLEVEL`, `ISOFLAG`, `XACTSTAT`), structs (`XACTTRANSINFO`, `XACTOPT`).
- **Dependencies:** Imports `unknwn.idl`; uses `FILETIME`, `HRESULT`, `LPWSTR`, COM marshaling patterns.
- **Integration role:** Base transaction ABI consumed by data providers/resource managers.
- **Risks:** Semantics-heavy API (commit/abort retention, heuristic outcomes); interoperability depends on exact enum/flag behavior.
- **Study notes:** Separate control plane (`Dispenser/Options`) from per-transaction plane (`ITransaction*`) and event sink semantics.

## `sources/gaming/wine/include/trnjoi.idl`
- **Purpose:** OLE DB-style `ITransactionJoin` interface to join ambient/external transactions.
- **Important symbols/config:** `GetOptionsObject`, `JoinTransaction`, plus remote `[call_as]` forms with `IErrorInfo`.
- **Dependencies:** Requires `ITransactionOptions`, `ISOLEVEL` types from transaction headers.
- **Integration role:** Used by transaction-aware components to enlist in an existing transaction context.
- **Risks:** Local/remote dual signatures can mask marshaling differences; error propagation via `IErrorInfo` must be consistent.
- **Study notes:** Ensure this IDL is compiled with transaction type definitions available (include order matters in builds).

## `sources/gaming/wine/include/trnlcl.idl`
- **Purpose:** `ITransactionLocal` interface for starting nested/local transactions from an existing transaction object.
- **Important symbols/config:** Inherits `ITransaction`; methods `GetOptionsObject`, `StartTransaction`, remote counterparts.
- **Dependencies:** Depends on base transaction IDL symbols (`ITransaction`, `ISOLEVEL`, `ITransactionOptions`, `IErrorInfo`).
- **Integration role:** Extends core transaction handling for local transaction control and nesting level reporting.
- **Risks:** Transaction-level (`trans_level`) handling and retention semantics are easy to misimplement.
- **Study notes:** Compare with `ITransactionJoin` and `ITransactionDispenser` to understand where local-start vs join is expected.

## `sources/gaming/wine/include/trnobj.idl`
- **Purpose:** `ITransactionObject` interface to retrieve a transaction object by nesting level.
- **Important symbols/config:** Single method `GetTransactionObject(level, transaction)` plus remote version with `IErrorInfo`.
- **Dependencies:** Requires `ITransaction` and COM base definitions.
- **Integration role:** Utility interface for components needing access to transaction context objects across nesting scopes.
- **Risks:** Ambiguity around valid levels and ownership/refcount expectations if not aligned with Windows behavior.
- **Study notes:** Treat as narrow adapter interface; verify expected level numbering and failure codes from callers/consumers.

