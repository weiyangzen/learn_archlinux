# Research: sources/gaming/wine/libs/strmbase/Makefile.in

Source group: `group-020188-ec7548b74182`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/strmbase/Makefile.in`
- **Purpose:** Build script fragment for `libstrmbase.a`, the shared DirectShow/Quartz base support library in Wine.
- **Important symbols/config:** `STATICLIB = libstrmbase.a`; `SOURCES` includes core modules (`dispatch`, `filter`, `mediatype`, `pin`, `pospass`, `renderer`, `seeking`).
- **Dependencies:** Build-system level dependency on Wine make infrastructure and headers used by listed `.c` files.
- **Integration role:** Defines the compilation unit boundary for reusable base classes/utilities used by multiple Wine filters/renderers.
- **Risks/study notes:** Source ordering is straightforward; if new base behavior is added but file omitted here, functionality silently won’t link into `strmbase`.

## FILE: `sources/gaming/wine/libs/strmbase/dispatch.c`
- **Purpose:** Caches COM type library/type info used by `IDispatch` implementations (`IMediaPosition`, etc.).
- **Important symbols/config:** `control_typelib`, `control_typeinfo[last_tid]`, `control_tid_id[]`, `strmbase_get_typeinfo()`, `strmbase_release_typelibs()`.
- **Dependencies:** COM APIs (`LoadRegTypeLib`, `ITypeLib_GetTypeInfoOfGuid`), Quartz typelib GUID (`LIBID_QuartzTypeLib`), thread-safe init via `InterlockedCompareExchangePointer`.
- **Integration role:** Shared helper called by automation-facing interfaces in other files (notably passthrough position interface in `pospass.c`).
- **Risks/study notes:** Global cache lifetime is manual; teardown relies on explicit `strmbase_release_typelibs()`. Concurrent first-use is handled, but release path is not guarded for concurrent callers.

## FILE: `sources/gaming/wine/libs/strmbase/filter.c`
- **Purpose:** Generic `IBaseFilter` + internal `IUnknown` implementation with pin enumeration and state transitions.
- **Important symbols/config:** `struct enum_pins`, `enum_pins_*`, `filter_*` vtables, `strmbase_filter_init/cleanup`, `BaseFilterImpl_IncrementPinVersion`.
- **Dependencies:** `strmbase_filter_ops` callbacks (`filter_get_pin`, stream lifecycle hooks, destroy/query_interface hooks), COM DirectShow interfaces, Win32 critical sections.
- **Integration role:** Central base object used by concrete filters/renderers/sources; provides aggregation behavior and standardized `Stopped/Paused/Running` transitions.
- **Risks/study notes:** Locking is explicit (`filter_cs`, `stream_cs`) and callback-driven; subclass callbacks must avoid deadlocks/reentrancy. `JoinFilterGraph` intentionally stores graph without AddRef (ownership comment explains why), so misuse elsewhere can cause lifetime issues.

## FILE: `sources/gaming/wine/libs/strmbase/mediatype.c`
- **Purpose:** Media type utility layer: debug dumping plus copy/free/create/delete helpers for `AM_MEDIA_TYPE`.
- **Important symbols/config:** `strmbase_dump_media_type()`, `CopyMediaType`, `FreeMediaType`, `CreateMediaType`, `DeleteMediaType`; GUID-name table from `uuids.h`.
- **Dependencies:** COM task allocator (`CoTaskMemAlloc/Free`), DirectShow structs (`WAVEFORMATEX`, `VIDEOINFOHEADER`, `VIDEOINFOHEADER2`), DXVA/DVD headers.
- **Integration role:** Shared by pin connection/enumeration and renderer format-change handling.
- **Risks/study notes:** Copy semantics assume valid `cbFormat`/`pbFormat`; malformed upstream data can overrun expectations. Debug dump is extensive but trace-gated.

## FILE: `sources/gaming/wine/libs/strmbase/pin.c`
- **Purpose:** Generic `IPin`, `IEnumMediaTypes`, output pin (`strmbase_source`), input pin (`strmbase_sink`), and `IMemInputPin` behavior.
- **Important symbols/config:** `enum_media_types_*`, `source_Connect/Disconnect`, `sink_ReceiveConnection/Disconnect`, `BaseOutputPinImpl_AttemptConnection`, `BaseOutputPinImpl_DecideAllocator`, `SendFurther`, `strmbase_source_init`, `strmbase_sink_init`.
- **Dependencies:** DirectShow graph contracts (connection direction/state checks, allocator negotiation), media-type helpers from `mediatype.c`, filter locks from `filter.c`.
- **Integration role:** Core connection and sample-delivery plumbing used by nearly all concrete filters; propagates flush/segment/EOS downstream.
- **Risks/study notes:** Many operations require filter `State_Stopped`; callers violating state sequencing get VFW errors. Error handling in media-type enumeration collapses failures to `E_OUTOFMEMORY` in one path, potentially hiding true cause. Flush/event propagation can recurse via connected pins.

## FILE: `sources/gaming/wine/libs/strmbase/pospass.c`
- **Purpose:** Seeking/position passthrough object implementing `ISeekingPassThru`, `IMediaSeeking`, and `IMediaPosition` by forwarding to connected pin.
- **Important symbols/config:** `get_connected()`, `MediaSeekingPassThru_*`, `MediaPositionPassThru_*`, `strmbase_passthrough_update_time/invalidate_time/eos`, `time_cs`.
- **Dependencies:** Upstream/downstream pins exposing seeking/position interfaces; typeinfo cache (`strmbase_get_typeinfo`) for `IDispatch` pieces.
- **Integration role:** Reusable adapter for renderer-like filters that delegate timeline control instead of owning full seeking logic.
- **Risks/study notes:** File header explicitly notes `/* FIXME: critical sections */`; most forwarding calls are unlocked and depend on external object/thread safety. `Init` stores `pin` without AddRef, so lifetime coupling must be guaranteed by embedding owner.

## FILE: `sources/gaming/wine/libs/strmbase/renderer.c`
- **Purpose:** Base renderer class built on `strmbase_filter` + sink pin, with scheduling, QoS reporting, EOS handling, and passthrough seeking exposure.
- **Important symbols/config:** `perform_qos/reset_qos`, `BaseRenderer_Receive`, renderer `filter_ops`, sink callbacks (`sink_eos`, flush handlers), `IQualityControl` implementation, events (`state_event`, `run_event`, `flush_event`, `advise_event`).
- **Dependencies:** Reference clock (`IReferenceClock_AdviseTime`), graph event sink (`EC_COMPLETE`), passthrough module (`strmbase_passthrough_*`), sink/pin base code.
- **Integration role:** Template superclass for concrete audio/video renderers; standardizes render timing + control-plane behavior.
- **Risks/study notes:** Complex event/lock sequencing around pause/run/flush is sensitive to races. `quality_control_SetSink` stores pointer without AddRef, so external lifetime discipline is required. QoS tuning constants are heuristic (GStreamer-inspired), affecting behavior under jitter.

## FILE: `sources/gaming/wine/libs/strmbase/seeking.c`
- **Purpose:** Generic stateful `IMediaSeeking` implementation for source-like filters, with callbacks on start/stop/rate changes.
- **Important symbols/config:** `SourceSeeking` state (`llCurrent`, `llStop`, `llDuration`, `dRate`, `timeformat`, `dwCapabilities`), `strmbase_seeking_init/cleanup`, `SourceSeekingImpl_*`, `Adjust()`.
- **Dependencies:** Caller-provided callbacks (`fnChangeStart/Stop/Rate`), DirectShow seeking flags/capabilities, critical section protection.
- **Integration role:** Reusable seeking backend for filters that own timeline state rather than passthrough.
- **Risks/study notes:** `SetPositions` uses `Adjust()` based on flags and assumes valid pointer/flag combinations from caller; malformed inputs could be unsafe. `SetRate` accepts a broad but bounded range and returns `VFW_E_UNSUPPORTED_AUDIO` for extremes, which may be semantically odd for non-audio sources.

