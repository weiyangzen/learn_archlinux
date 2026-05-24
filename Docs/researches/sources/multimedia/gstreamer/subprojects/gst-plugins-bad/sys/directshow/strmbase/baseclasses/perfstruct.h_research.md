# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/perfstruct.h

Source group: `group-024557-ba4a0856a392`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `combase.h`
- **Purpose:** Core COM scaffolding for DirectShow base classes: object lifetime tracking, delegating/non-delegating `IUnknown`, and class-factory template metadata.
- **Important symbols/config:** `CBaseObject` (global active-object count), `CUnknown` (owner-aware COM base with `m_cRef`), `INonDelegatingUnknown`, `CFactoryTemplate`, `DECLARE_IUNKNOWN`, global `g_hInst`, `g_amPlatform`, `g_osInfo`.
- **Dependencies:** Win32/COM types, DirectShow registration structs (`REGPINTYPES`, `REGFILTERPINS`), helper macros like `CheckPointer`.
- **Integration role:** Foundation inherited by nearly every filter/pin/helper object; used by DLL entry/class factory and registration paths.
- **Risks:** Mixed delegating/non-delegating lifetime rules are easy to misuse; `CreateInstance`/constructor `HRESULT*` convention must be followed exactly; incorrect `NonDelegatingQueryInterface` exposure leads to broken COM contracts.
- **Study notes:** Understand aggregation flow (`GetOwner()` + `DECLARE_IUNKNOWN`) and the expected factory pattern documented in the header comments.

## `cprop.cpp`
- **Purpose:** Implements `CBasePropertyPage` behavior for `IPropertyPage` UI lifecycle and COM refcounting.
- **Important symbols/config:** `NonDelegatingAddRef/Release`, `SetObjects`, `Activate/Deactivate`, `SetPageSite`, `Apply`, static `DialogProc`, `OnReceiveMessage`.
- **Dependencies:** Win32 dialog APIs (`CreateDialogParam`, `MoveWindow`, `ShowWindow`, style flags), resource string loading, DirectShow globals (`g_hInst`).
- **Integration role:** Shared base for filter property pages used by tools like property-frame hosts.
- **Risks:** Only supports `cObjects` of `0` or `1`; reentrancy-sensitive release path; style hack for `WS_EX_CONTROLPARENT` is fragile; strict call ordering (`SetObjects` before `Activate`).
- **Study notes:** Track page state flags (`m_bObjectSet`, `m_bDirty`, `m_hwnd`, `m_pPageSite`) and which transitions return `E_UNEXPECTED`.

## `cprop.h`
- **Purpose:** Declares `CBasePropertyPage` abstraction and overridable hooks.
- **Important symbols/config:** Virtual hooks `OnConnect/OnDisconnect/OnActivate/OnDeactivate/OnApplyChanges/OnReceiveMessage`; `DECLARE_IUNKNOWN`; `IPropertyPage` methods.
- **Dependencies:** COM `IPropertyPage`, `CUnknown`, Win32 HWND/dialog messaging.
- **Integration role:** Contract for custom property page implementations in DirectShow filters.
- **Risks:** Default hooks are mostly no-ops, so derived classes must implement meaningful connection/apply/message handling.
- **Study notes:** The class embeds both site lifecycle and UI lifecycle; derived code should treat them separately.

## `ctlutil.cpp`
- **Purpose:** Implements automation (`IDispatch`) helpers, position/seeking pass-through, source seeking helpers, and deferred command queue runtime.
- **Important symbols/config:** `CBaseDispatch` (`GetTypeInfo*`, typelibrary load), `CMediaControl/CMediaEvent/CMediaPosition`, `CPosPassThru`, `CRendererPosPassThru`, `CSourceSeeking`, `CSourcePosition`, `CDispParams`, `CDeferredCommand`, `CCmdQueue`.
- **Dependencies:** OLE Automation type libraries (`LoadRegTypeLib`, `LoadTypeLib`), `control.tlb`, COM interfaces (`IMedia*`, `IDispatch`), locking (`CCritSec`, `CAutoLock`), reference clock APIs.
- **Integration role:** Supplies reusable control/seeking plumbing for filters/renderers and deferred `IQueueCommand` execution.
- **Risks:** Manual VARIANT/BSTR deep-copy logic is error-prone; many methods map failures to `E_NOTIMPL`; queue timing correctness depends on clock/Run-state transitions; pointer/member-function dispatch in `GetSeekingLongLong` is subtle.
- **Study notes:** Treat this file as multiple subsystems: automation dispatch, seeking adapters, and timed command queue.

## `ctlutil.h`
- **Purpose:** Declares the control utility classes implemented in `ctlutil.cpp`.
- **Important symbols/config:** `CBaseDispatch`, `COARefTime`, automation wrappers (`CMediaControl`, `CMediaEvent`, `CMediaPosition`, `CBasicAudio`, `CBaseBasicVideo`, `CBaseVideoWindow`), seeking helpers (`CPosPassThru`, `CRendererPosPassThru`, `CSourcePosition`, `CSourceSeeking`), deferred command types (`CDispParams`, `CDeferredCommand`, `CCmdQueue`).
- **Dependencies:** DirectShow COM interfaces, thread/clock primitives, generic list/event helpers.
- **Integration role:** Central header for filter authors reusing DirectShow base control/seeking/queue behavior.
- **Risks:** Many classes are abstract with required overrides (`ChangeStart/Stop/Rate`, media properties); misuse can compile but fail at runtime.
- **Study notes:** `COARefTime` bridges `double` OLE time and `REFERENCE_TIME`; understand conversion and potential precision implications.

## `ddmm.cpp`
- **Purpose:** Implements DirectDraw device selection/creation for multi-monitor setups.
- **Important symbols/config:** `FindDeviceCallback`, `FindDeviceCallbackEx`, `DirectDrawCreateFromDevice`, `DirectDrawCreateFromDeviceEx`, `FindDeviceData`.
- **Dependencies:** DirectDraw enumerate/create function pointers and Win32 error mode APIs.
- **Integration role:** Utility used where renderer/filter needs DirectDraw object bound to a named display device.
- **Risks:** Device matching is by case-insensitive string equality only; creation failures are mostly silent (`NULL` return); relies on legacy DirectDraw APIs.
- **Study notes:** Note the temporary `SetErrorMode(SEM_FAILCRITICALERRORS)` guard to suppress DirectDraw UI popups in problematic modes.

## `ddmm.h`
- **Purpose:** Public declarations for multi-monitor DirectDraw helpers.
- **Important symbols/config:** `PDRAWCREATE`, `PDRAWENUM`, `DirectDrawCreateFromDevice`, `DirectDrawCreateFromDeviceEx`, fallback define `DDENUM_ATTACHEDSECONDARYDEVICES`.
- **Dependencies:** DirectDraw types/callback signatures.
- **Integration role:** Thin C-linkage utility interface consumed by renderer code.
- **Risks:** API accepts raw `LPSTR` device names and raw function pointers; caller must pass correct function signatures.
- **Study notes:** `extern "C"` keeps linkage simple across C/C++ call sites.

## `dllentry.cpp`
- **Purpose:** Implements COM class-factory entrypoints and DLL lifecycle initialization/teardown.
- **Important symbols/config:** `CClassFactory`, `DllGetClassObject`, `DllCanUnloadNow`, `DllEntryPoint/_DllEntryPoint`, globals `g_hInst`, `g_amPlatform`, `g_osInfo`, template table (`g_Templates`, `g_cTemplates`), `DllInitClasses`.
- **Dependencies:** COM class factory contract, Win32 DLL notifications, debug infrastructure, global factory templates from module.
- **Integration role:** Runtime loader boundary for all COM classes in this DirectShow base-derived DLL.
- **Risks:** Lifetime depends on accurate object counting/lock tracking; aggregation rules enforced in `CreateInstance`; incorrect template tables break class activation.
- **Study notes:** The non-delegating `AddRef/QI/Release` wrapper around first interface query is a key aggregation safety detail.

## `dllsetup.cpp`
- **Purpose:** Implements registration/unregistration of COM servers and filters.
- **Important symbols/config:** `EliminateSubKey`, `AMovieSetupRegisterServer`, `AMovieSetupUnregisterServer`, `AMovieSetupRegisterFilter2`, `RegisterAllServers`, `AMovieDllRegisterServer2`, legacy `AMovieDllRegisterServer/UnregisterServer`.
- **Dependencies:** Registry APIs, `IFilterMapper2`/`IFilterMapper`, COM initialization, factory template metadata.
- **Integration role:** Standard self-registration path for DirectShow filter DLLs.
- **Risks:** Registry operations are broad and recursive; error handling has compatibility exceptions (e.g., `0x80070002` treated as success); behavior differs between old/new register functions.
- **Study notes:** `AMovieDllRegisterServer2` is the modern table-driven path, including mapper registration.

## `dllsetup.h`
- **Purpose:** Declares default registration helper APIs.
- **Important symbols/config:** `AMovieDllRegisterServer2`, `AMovieDllRegisterServer`, `AMovieDllUnregisterServer`, `EliminateSubKey`, `AMovieSetupRegisterFilter2`.
- **Dependencies:** COM/registry/filter-mapper types and setup structs from base headers.
- **Integration role:** Include this when exporting `DllRegisterServer`/`DllUnregisterServer` stubs.
- **Risks:** Header-level API implies global template table conventions; missing setup metadata causes partial registration.
- **Study notes:** Prefer `AMovieDllRegisterServer2(BOOL)` for explicit register/unregister flow.

## `dxmperf.h`
- **Purpose:** Defines performance logging macros and lightweight event payload construction for DirectShow diagnostics.
- **Important symbols/config:** `_RDTSC()`, flag bits (`DXMPERF_VIDEOREND`, `DXMPERF_AUDIOGLITCH`, etc.), macros like `PERFLOG_VIDEOREND`, `PERFLOG_AUDIORECV`, `PERFLOG_STREAMTRACE`.
- **Dependencies:** `perfstruct.h` event data structs, `perflog.h` tracing runtime, ETW header fields.
- **Integration role:** Compile-time instrumentation hooks used across renderers/filters without requiring call-site boilerplate.
- **Risks:** Mostly macro-based with side effects; platform-specific timestamp (`x86` path active, others mostly stubbed); some macros are no-ops by design.
- **Study notes:** Check `PerflogEnableFlags`/`PerflogModuleLevel` gating before assuming events will emit.

## `fourcc.h`
- **Purpose:** Utility class mapping legacy FOURCC `DWORD` values to/from GUID namespace used in media subtypes.
- **Important symbols/config:** `FOURCCMap` class, fixed GUID tail constants, `Data1` as FOURCC payload.
- **Dependencies:** GUID layout assumptions and DirectShow convention `XXXXXXXX-0000-0010-8000-00AA00389B71`.
- **Integration role:** Used by media-type helpers (e.g., audio subtype creation).
- **Risks:** Reinterpreting GUID pointers (`FOURCCMap*`) assumes canonical mapping format.
- **Study notes:** This is a strict convention-based mapping, not generic GUID conversion.

## `measure.h`
- **Purpose:** Declares optional PERF-time measurement API/macros for incident timing/statistics logging.
- **Important symbols/config:** `MSR_*` macro layer (`MSR_START/STOP/NOTE/...`) toggled by `#ifdef PERF`, functions `Msr_Init/Terminate/Register/...`.
- **Dependencies:** Runtime implementation elsewhere, Win32 handles for dump output.
- **Integration role:** Low-overhead instrumentation hooks that compile out entirely when `PERF` is undefined.
- **Risks:** Mixed use of same incident ID for `NOTE` and `START/STOP` corrupts interpretation (explicitly warned).
- **Study notes:** Header comment is effectively usage manual; IDs should be registered once then reused consistently.

## `msgthrd.h`
- **Purpose:** Declares asynchronous worker-thread message queue base (`CMsgThread`) and message payload (`CMsg`).
- **Important symbols/config:** `CMsg` fields (`uMsg`, `dwFlags`, `lpParam`, optional `CAMEvent*`), queue/semaphore members, `PutThreadMsg`, overridable `GetThreadMsg`, pure `ThreadMessageProc`.
- **Dependencies:** Win32 thread APIs, internal list/event/lock primitives.
- **Integration role:** Reusable thread pattern for components needing serialized command processing.
- **Risks:** Queue uses heap allocation per message; derived classes must implement correct blocking/signaling behavior to avoid stalls.
- **Study notes:** `PutThreadMsg` wakes waiting thread via semaphore count stored in `m_lWaiting`.

## `mtype.cpp`
- **Purpose:** Implements `CMediaType` and media-type memory helpers (copy/create/free/audio initialization).
- **Important symbols/config:** `CMediaType` constructors/assignment/comparison, `SetFormat`/buffer alloc-realloc, `MatchesPartial`, global helpers `CopyMediaType`, `FreeMediaType`, `CreateAudioMediaType`.
- **Dependencies:** COM task allocator (`CoTaskMemAlloc/Free`), GUID comparison, `WAVEFORMATEX`/`WAVEFORMATEXTENSIBLE`, `FOURCCMap`.
- **Integration role:** Core type object used by pins/filters for negotiation and format block ownership.
- **Risks:** Manual memory ownership is delicate; `CopyMediaType` assumes destination is not already owning format memory unless caller handled cleanup.
- **Study notes:** `CreateAudioMediaType` chooses subtype differently for extensible vs non-extensible formats.

## `mtype.h`
- **Purpose:** Declares `CMediaType` API and standalone media-type utility functions.
- **Important symbols/config:** `_AMMediaType`-derived wrapper with format buffer management, partial matching, validity checks; helper APIs for create/copy/free.
- **Dependencies:** AM media type structs and waveform format types.
- **Integration role:** Common include for media type handling across pins/filters.
- **Risks:** Public mutable buffer pointers (`Format()`) require disciplined caller-side memory handling.
- **Study notes:** `GetSampleSize()` semantics depend on fixed-size flag, not just `lSampleSize`.

## `outputq.cpp`
- **Purpose:** Implements `COutputQueue`, a downstream delivery adapter that can queue samples on a worker thread or deliver directly.
- **Important symbols/config:** Constructor queue policy (`bAuto`, `bQueue`), batching (`m_lBatchSize`, `m_bBatchExact`), control packets (`SEND/EOS/RESET/NEW_SEGMENT`), flush lifecycle, sticky `m_hr`.
- **Dependencies:** `IMemInputPin`, thread/semaphore/event primitives, `IMediaSample` list container.
- **Integration role:** Used by output pins to decouple delivery timing/blocking from upstream processing.
- **Risks:** Complex state machine (flush/terminate/batch/thread wait); special-sample sentinel pointer encoding is fragile; sticky error handling can silently drop future samples until reset.
- **Study notes:** Distinguish direct mode and queued mode paths; behavior differs significantly in flush and batching.

## `outputq.h`
- **Purpose:** Declares `COutputQueue` interface and internal queue control packet scheme.
- **Important symbols/config:** Public operations `Receive*`, `BeginFlush/EndFlush`, `EOS`, `NewSegment`, `Reset`, `IsIdle`; protected threading helpers and sentinel constants.
- **Dependencies:** DirectShow sample/pin interfaces and base lock/list/event classes.
- **Integration role:** Header-level contract for filters using queued output delivery.
- **Risks:** Class inherits `CCritSec`; callers must avoid deadlock-prone call sequences around downstream callbacks.
- **Study notes:** `SetPopEvent` is a hook for external monitoring when queue items are consumed.

## `perflog.cpp`
- **Purpose:** Implements ETW/WMI tracing runtime for DirectShow performance logging with down-level dynamic binding.
- **Important symbols/config:** Dynamic ADVAPI32 function pointers (`RegisterTraceGuids`, `TraceEvent`, etc.), globals (`PerflogEnableFlags`, `PerflogEnableLevel`, `PerflogModuleLevel`), `PerflogInitialize`, `PerflogCallback`, `PerflogTraceEvent`.
- **Dependencies:** Registry for module-level enable key (`HKLM\SOFTWARE\Debug\<module>\PERFLOG`), ETW APIs, Win32 module APIs.
- **Integration role:** Backend used by `dxmperf.h` macros and other perf emitters.
- **Risks:** Tracing silently unavailable on platforms missing needed exports; module-level gating logic may disable expected events.
- **Study notes:** Callback updates runtime flags on `WMI_ENABLE_EVENTS`/`WMI_DISABLE_EVENTS` and optionally triggers `OnStateChanged`.

## `perflog.h`
- **Purpose:** Public interface for perflog initialization/shutdown/event emission and state globals.
- **Important symbols/config:** `PERFLOG_LOGGING_PARAMS`, `PerflogInitIfEnabled`, `PerflogInitialize`, `PerflogShutdown`, `PerflogTraceEvent`, `PerflogEvent` macro.
- **Dependencies:** ETW types (`TRACE_GUID_REGISTRATION`, `PEVENT_TRACE_HEADER`).
- **Integration role:** Header consumed by modules that publish ETW performance events.
- **Risks:** Consumers may assume tracing active; should gate on `PerflogTracingEnabled()`.
- **Study notes:** `PerflogEvent(_x_)` macro routes to level-aware emit function.

## `perfstruct.h`
- **Purpose:** Defines ETW GUIDs and payload structs for DirectShow perf events.
- **Important symbols/config:** Control/event GUID constants (`GUID_DSHOW_CTL`, `GUID_VIDEOREND`, `GUID_DSOUNDGLITCH`, etc.), event payload structs (`PERFINFO_WMI_*`), stream trace ID constants.
- **Dependencies:** `wmistr.h`, `evntrace.h`.
- **Integration role:** Shared schema between instrumentation call sites and perflog transport.
- **Risks:** Schema changes would break tooling compatibility; some GUID blocks are marked as currently not useful.
- **Study notes:** `PERFINFO_STREAMTRACE_*` IDs map semantic checkpoints for specific pipeline components.

## `pstream.cpp`
- **Purpose:** Implements `CPersistStream` base behavior and helpers for stream integer serialization.
- **Important symbols/config:** `CPersistStream::Load/Save`, `WriteToStream/ReadFromStream` defaults, dirty flag management, `WriteInt`, `ReadInt`.
- **Dependencies:** COM `IStream`, Unicode formatting/parsing (`StringCchPrintfW`).
- **Integration role:** Reusable persistence layer for filter properties in saved graphs.
- **Risks:** `ReadInt` uses manual parser with strict format expectations; malformed stream yields `VFW_E_INVALID_FILE_FORMAT`.
- **Study notes:** First persisted field is software/data version (`mPS_dwFileVersion`) for forward/backward format handling.

## `pstream.h`
- **Purpose:** Declares `CPersistStream` abstract base for `IPersistStream`-based filter state persistence.
- **Important symbols/config:** Required override `GetClassID`, optional override `GetSoftwareVersion`, extension hooks `SizeMax`, `WriteToStream`, `ReadFromStream`, helper `SetDirty`.
- **Dependencies:** COM `IPersistStream` and stream helpers.
- **Integration role:** Standard pattern for filters that need to save/load configuration in graph files.
- **Risks:** Derived class must expose `IPersistStream` in `NonDelegatingQueryInterface`; otherwise implementation exists but is unreachable.
- **Study notes:** `GetSizeMax` includes fixed 12-wide-char overhead used by version serialization helper.

## `pullpin.cpp`
- **Purpose:** Implements `CPullPin` logic for pulling media from `IAsyncReader` using worker-thread async/sync read loops.
- **Important symbols/config:** `Connect/Disconnect`, allocator negotiation (`DecideAllocator`), thread controls (`StartThread/PauseThread/StopThread`), main `Process` loop, `QueueSample`/`CollectAndDeliver`/`DeliverSample`, `Seek`.
- **Dependencies:** `IAsyncReader`, `IMemAllocator`, `CAMThread` messaging, sample time alignment helpers, optional `DXMPERF`.
- **Integration role:** Used when an input side must actively pull from async source rather than receiving push deliveries.
- **Risks:** Flush sequencing is critical to break blocked waits; duration/start/stop converted as bytes-to-time via `UNITS` assumption; mixed async/sync modes change behavior and failure surfaces.
- **Study notes:** Async mode pipelines requests for overlap; sync mode performs `SyncReadAligned` one sample at a time.

## `pullpin.h`
- **Purpose:** Declares `CPullPin` abstraction and extension points for pull-based streaming.
- **Important symbols/config:** Thread state enum (`TM_Pause/Start/Exit`), public control APIs (`Connect`, `Seek`, `Active/Inactive`), helper alignment functions, pure virtual callbacks (`Receive`, `EndOfStream`, `OnError`, `BeginFlush`, `EndFlush`).
- **Dependencies:** `CAMThread`, `IAsyncReader`, allocator/sample interfaces.
- **Integration role:** Base class for components that need generic pull orchestration but custom downstream handling.
- **Risks:** Derived class must implement all pure callbacks correctly; incorrect flush/error behavior can deadlock pull thread.
- **Study notes:** `GetReader()` returns addref’d pointer; callers must release.

