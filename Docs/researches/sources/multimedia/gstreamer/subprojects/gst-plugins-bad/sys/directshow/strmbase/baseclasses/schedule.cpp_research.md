# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/schedule.cpp

Source group: `group-024558-ad15f44de4ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/refclock.cpp`
- **Purpose:** Implements `CBaseReferenceClock` runtime behavior (`IReferenceClock` + timer control), including scheduling thread, advise APIs, and clock delta adjustment.
- **Important symbols/config:** `GetTime`, `GetPrivateTime`, `AdviseTime`, `AdvisePeriodic`, `Unadvise`, `SetTimeDelta`, `SetDefaultTimerResolution`; `MAX_TIME` guard; `m_rtLastGotTime` monotonic clamp; timer resolution via `timeBeginPeriod/timeEndPeriod`.
- **Dependencies:** `CAMSchedule`, Win32 thread/event APIs (`CreateThread`, `WaitForSingleObject`, `SetEvent`), WinMM timing (`timeGetTime`, `timeGetDevCaps`), `CCritSec/CAutoLock`.
- **Integration role:** Core timing/scheduling service used by concrete clocks (e.g., `CSystemClock`) and any renderer/filter waiting on `IReferenceClock` advises.
- **Risks:** Uses system-wide timer period changes; constructor creates high-priority thread; subtle timing/overflow behavior around `timeGetTime` wrap and conversion to `REFERENCE_TIME`; shutdown ordering must remain correct to avoid leaked handles or stuck waits.
- **Study notes:** `GetTime` can return `S_FALSE` when internal time moved backward; `AdviseThread` intentionally waits for first signal before calling virtual/derived timing path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/refclock.h`
- **Purpose:** Declares `CBaseReferenceClock` interface and state.
- **Important symbols/config:** `RESOLUTION`, `ADVISE_CACHE`, `MAX_TIME`, `ConvertToMilliseconds`; class inherits `CUnknown`, `IReferenceClock`, `CCritSec`, `IReferenceClockTimerControl`.
- **Dependencies:** `Schedule.h` (`CAMSchedule`), DirectShow COM interfaces.
- **Integration role:** Base contract for all DirectShow clock providers; provides shared advise scheduling and monotonic `GetTime` policy.
- **Risks:** Shared lock (`CCritSec`) and thread/event model require strict call discipline in derived classes.
- **Study notes:** `GetPrivateTime` is virtual and may go backward; `GetTime` wraps it to enforce nondecreasing output.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/reftime.h`
- **Purpose:** Defines `REFERENCE_TIME` unit constants and lightweight `CRefTime` arithmetic wrapper.
- **Important symbols/config:** `MILLISECONDS`, `NANOSECONDS`, `UNITS`, `MILLISECONDS_TO_100NS_UNITS`, `CRefTime::Millisecs()`.
- **Dependencies:** `Int32x32To64`, `REFERENCE_TIME` type.
- **Integration role:** Used across scheduler/renderer/clock code for readable time math while preserving binary compatibility with `REFERENCE_TIME`.
- **Risks:** Mostly inline integer arithmetic; callers must handle overflow/precision in higher-level logic.
- **Study notes:** Class intentionally has no virtuals and only one data member to match `REFERENCE_TIME` layout.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/renbase.cpp`
- **Purpose:** Implements base renderer pipeline (`CBaseRenderer`), renderer input pin, and advanced video quality scheduler (`CBaseVideoRenderer`).
- **Important symbols/config:** State transitions (`Stop/Pause/Run`), sample scheduling (`ScheduleSample`, `WaitForRenderTime`), EOS handling (`SendEndOfStream`, timer callback), quality heuristics (`ShouldDrawSampleNow`, `SendQuality`), stats APIs (`IQualProp`).
- **Dependencies:** `IReferenceClock`, allocator commit/decommit, WinMM timers (`timeSetEvent/timeKillEvent` wrappers), DirectShow events (`EC_COMPLETE`, `EC_REPAINT`, `EC_DISPLAY_CHANGED`, etc.).
- **Integration role:** Canonical renderer base used by concrete video/audio renderers; centralizes synchronization, flow control, and frame-drop policy.
- **Risks:** Complex lock choreography (`m_InterfaceLock` vs `m_RendererLock`) with deadlock-sensitive code paths; timer/event races; many heuristic constants can affect A/V sync behavior.
- **Study notes:** `PrepareReceive` + `Receive` split is crucial for understanding reentrancy and stop/flush behavior; quality path distinguishes supplier-handled vs renderer-handled degradation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/renbase.h`
- **Purpose:** Declares renderer framework classes (`CRendererInputPin`, `CBaseRenderer`, `CBaseVideoRenderer`).
- **Important symbols/config:** Two-lock design, render/timer events, EOS state flags, quality/perf counters, `AVGPERIOD` averaging.
- **Dependencies:** Core DirectShow base pin/filter classes and `IQualityControl`/`IQualProp`.
- **Integration role:** Public extension points for custom renderers (`DoRenderSample`, `CheckMediaType`, optional scheduling hooks).
- **Risks:** Extensive mutable shared state; derived classes must respect lock and state transition contracts.
- **Study notes:** Header comments explain intended degradation strategy and timing model better than call sites.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/schedule.cpp`
- **Purpose:** Implements `CAMSchedule`, a sorted advise queue for one-shot and periodic notifications.
- **Important symbols/config:** Singly linked list with `head`/`z` sentry, cookie allocation (`m_dwNextCookie`), caching of `CAdvisePacket`, `Advise()` dispatch loop.
- **Dependencies:** `CCritSec`, Win32 event/semaphore signaling (`SetEvent`, `ReleaseSemaphore`).
- **Integration role:** Used by `CBaseReferenceClock` to manage client advisories and next wake time calculation.
- **Risks:** Manual linked-list + cookie bookkeeping; correctness depends on lock discipline and sentinel invariants.
- **Study notes:** `AddAdvisePacket` signals `m_ev` only when new head inserted so clock thread can recompute wait.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/schedule.h`
- **Purpose:** Declares `CAMSchedule` and nested `CAdvisePacket`.
- **Important symbols/config:** `AddAdvisePacket`, `Unadvise`, `Advise`, `GetEvent`, packet cache cap `dwCacheMax=5`.
- **Dependencies:** DirectShow/Win32 handles and `REFERENCE_TIME`.
- **Integration role:** Shared utility for any component needing time-ordered advise dispatch.
- **Risks:** Internal node API (`InsertAfter`, `RemoveNext`) is low-level and easy to misuse if modified.
- **Study notes:** Tail node `z` doubles as sentinel and max-time guard simplifying insertion logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/seekpt.cpp`
- **Purpose:** Implements `CSeekingPassThru`, a helper COM object to expose seeking/position interfaces by delegating to pass-through helpers.
- **Important symbols/config:** `CreateInstance`, `Init(BOOL bRendererSeeking, IPin*)`, conditional creation of `CRendererPosPassThru` vs `CPosPassThru`.
- **Dependencies:** `seekpt.h`, pass-through classes from base framework.
- **Integration role:** Reusable bridge for filters/pins that want standard seeking behavior without full custom implementation.
- **Risks:** `Init` is one-shot (`E_FAIL` if called twice); caller must pass valid pin/lifetime.
- **Study notes:** `NonDelegatingQueryInterface` forwards `IMediaSeeking`/`IMediaPosition` only after successful `Init`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/seekpt.h`
- **Purpose:** Declares `CSeekingPassThru`.
- **Important symbols/config:** Implements `ISeekingPassThru`, stores `CPosPassThru*`.
- **Dependencies:** COM base (`CUnknown`) and seeking pass-through interfaces.
- **Integration role:** Small wrapper object intended for aggregation into filter/pin implementations.
- **Risks:** Ownership of `m_pPosPassThru` is manual.
- **Study notes:** API surface is intentionally minimal: construct, `Init`, QI forwarding.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/source.cpp`
- **Purpose:** Implements source filter skeleton (`CSource`) and threaded source pin (`CSourceStream`).
- **Important symbols/config:** Dynamic pin array (`AddPin`/`RemovePin`), worker thread command loop (`CMD_INIT/PAUSE/RUN/STOP/EXIT`), delivery loop (`DoBufferProcessingLoop`), `FillBuffer` contract.
- **Dependencies:** `CAMThread`, `CBaseFilter`, `CBaseOutputPin`, allocator/sample delivery APIs.
- **Integration role:** Base for push-style source filters that generate media continuously.
- **Risks:** Thread lifecycle and allocator decommit ordering are critical; delivery errors intentionally terminate loop; pin array memory managed manually.
- **Study notes:** Locking strategy centers on filter state lock; `FillBuffer` return semantics (`S_OK`, `S_FALSE`, failure) drive stream/EOS/error behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/source.h`
- **Purpose:** Declares `CSource` and `CSourceStream`.
- **Important symbols/config:** Pin management API, state lock exposure (`pStateLock`), worker thread command wrappers.
- **Dependencies:** Base filter/pin/thread classes.
- **Integration role:** Primary extension surface for custom source filters.
- **Risks:** Derived classes must implement `FillBuffer` and media type methods correctly to avoid negotiation/runtime failures.
- **Study notes:** Header comments document intended usage pattern (derive filter + per-pin stream class).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/streams.h`
- **Purpose:** Umbrella include and compatibility layer for DirectShow base classes.
- **Important symbols/config:** Warning disables, `_DEBUG`/`DEBUG` harmonization, Win32 compatibility shims (`InterlockedExchangePointer`, `GetWindowLongPtr` fallbacks), `_GetWindowLongPtr/_SetWindowLongPtr` templates, massive include graph.
- **Dependencies:** Windows SDK headers + nearly all internal baseclass headers (`amfilter.h`, `source.h`, `renbase.h`, `refclock.h`, etc.).
- **Integration role:** Central include entry-point for this subsystem.
- **Risks:** Broad include scope increases coupling/build sensitivity; compatibility macros can mask platform differences.
- **Study notes:** Explains legacy VC6/old SDK support assumptions still embedded in code.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/strmctl.cpp`
- **Purpose:** Implements `CBaseStreamControl` (`IAMStreamControl`) to time-gate stream flow (start/stop/discard behavior).
- **Important symbols/config:** `StopAt`, `StartAt`, `GetInfo`, `CheckStreamState`, `CheckSampleTimes` (19-case logic), event notifications (`EC_STREAM_CONTROL_STARTED/STOPPED`), `bSendExtra` handling.
- **Dependencies:** Reference clock for timed discard, filter state callbacks, `IMediaEventSink`.
- **Integration role:** Helper used by pins/filters needing runtime muting/unmuting with precise timing.
- **Risks:** State-machine complexity; correctness depends on owner filter calling `SetSyncSource`, `NotifyFilterState`, and `Flushing` consistently.
- **Study notes:** Discard path can block waiting for event/clock to avoid “discard whole file instantly” behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/strmctl.h`
- **Purpose:** Declares `CBaseStreamControl` API and owner obligations.
- **Important symbols/config:** `StreamControlState` enum, timing fields (`m_tStartTime/m_tStopTime`), event handle, helper methods for state transitions.
- **Dependencies:** `IAMStreamControl`, `IReferenceClock`, `IMediaEventSink`, filter state.
- **Integration role:** Reusable control block for stream gating behavior inside filter pins.
- **Risks:** Internal volatile flags are not a full synchronization model; relies on critical section and disciplined call patterns.
- **Study notes:** Documentation explicitly tells filter authors when to call lifecycle methods.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/sysclock.cpp`
- **Purpose:** Implements `CSystemClock`, concrete system reference clock class/factory.
- **Important symbols/config:** `CreateInstance`, QI for `IPersist` and `IAMClockAdjust`, `GetClassID`, `SetClockDelta`.
- **Dependencies:** Inherits all behavior from `CBaseReferenceClock`; optional `FILTER_DLL` factory template exports.
- **Integration role:** Default graph clock implementation used by DirectShow graphs.
- **Risks:** Minimal local risk; behavior largely inherited from base clock (timer/thread caveats apply).
- **Study notes:** `SetClockDelta` simply forwards to base `SetTimeDelta`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/sysclock.h`
- **Purpose:** Declares `CSystemClock`.
- **Important symbols/config:** Multiple inheritance from `CBaseReferenceClock`, `IAMClockAdjust`, `IPersist`.
- **Dependencies:** Base clock + COM interfaces.
- **Integration role:** Type definition for system-wide reference clock object.
- **Risks:** Standard COM multi-interface exposure; must preserve QI correctness.
- **Study notes:** No extra state beyond base class.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/transfrm.cpp`
- **Purpose:** Implements one-input/one-output transform filter base (`CTransformFilter`) and its input/output pins.
- **Important symbols/config:** Dynamic pin creation, sample init/copy (`InitializeOutputSample`), core `Receive -> Transform -> Deliver` path, flush/EOS forwarding, quality notification forwarding (`Notify`/`AlterQuality`).
- **Dependencies:** `CBaseFilter`, `CBaseInputPin`, `CBaseOutputPin`, allocators/samples, optional perf macros.
- **Integration role:** Foundation for codecs/decompressors/simple transforms in DirectShow-style pipelines.
- **Risks:** Lock ordering between `m_csFilter` and `m_csReceive` is critical; derived `Transform`/media negotiation methods must be consistent; skipped-sample behavior interacts with quality events.
- **Study notes:** `Transform` default is intentional trap (`E_UNEXPECTED`); derived classes must implement `CheckInputType`, `CheckTransform`, `DecideBufferSize`, `GetMediaType`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/directshow/strmbase/baseclasses/transfrm.h`
- **Purpose:** Declares transform filter/pin base classes and required overrides.
- **Important symbols/config:** `CTransformInputPin`, `CTransformOutputPin`, `CTransformFilter`; pure virtuals for type negotiation + transform + buffer sizing.
- **Dependencies:** DirectShow pin/filter interfaces, quality control interface, sample/media type classes.
- **Integration role:** Public template API for implementing custom transform filters.
- **Risks:** Derived classes can easily violate negotiation or threading assumptions if they override `Receive`/state methods incorrectly.
- **Study notes:** Header clearly separates required vs optional override points, useful for implementation checklist.

