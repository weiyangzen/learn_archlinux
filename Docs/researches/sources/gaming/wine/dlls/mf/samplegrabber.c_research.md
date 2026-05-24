# Research: sources/gaming/wine/dlls/mf/samplegrabber.c

Source group: `group-018998-be5600181d4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mf/Makefile.in`
- **Purpose:** Build recipe for `mf.dll` in Wine’s Media Foundation layer.
- **Important config/symbols:** `MODULE=mf.dll`, `IMPORTLIB=mf`, native bias via `EXTRADLLFLAGS = -Wb,--prefer-native`.
- **Dependencies:** Core imports (`mfplat`, `mfuuid`, `strmiids`, `ole32`, `advapi32`, `kernelbase`, `uuid`) plus delayed imports (`evr`, `urlmon`, `user32`) to defer optional runtime linkage.
- **Integration role:** Defines compilation unit list (clock, EVR, sample grabber, topology/session helpers, scheme handlers) and ABI exposure through `mf.spec`.
- **Risks:** `--prefer-native` may route behavior to host/native DLLs, so compatibility can vary by environment.

## FILE: `sources/gaming/wine/dlls/mf/clock.c`
- **Purpose:** Implements `MFCreatePresentationClock` and the core presentation clock object (`IMFPresentationClock`, `IMFRateControl`, `IMFTimer`, `IMFShutdown`).
- **Important symbols/config:** `struct presentation_clock`, `clock_change_state()`, async sink notifications (`sink_notification` + `IMFAsyncCallback`), periodic timer callback key (`MFAddPeriodicCallback`/`MFRemovePeriodicCallback`), state enums and transition rules.
- **Dependencies:** Uses Media Foundation clock/time APIs (`IMFPresentationTimeSource`, `IMFClockStateSink`, async work queue/timer APIs), Wine list helpers, critical sections.
- **Integration role:** Central timing/state coordinator for sinks (e.g., EVR/sample grabber); forwards state/rate changes to time source and registered sinks, and drives `IMFTimer` callbacks off correlated clock time.
- **Risks:** Concurrency-sensitive (state changes + async notifications + timer list mutation). Some behavior is simplified (`GetContinuityKey()` returns 0). Timer tolerance (`<= time + 50000`) could affect precise scheduling edge cases.
- **Study notes:** Follow lock boundaries carefully; code intentionally avoids holding lock across `GetCorrelatedTime()` to prevent deadlocks.

## FILE: `sources/gaming/wine/dlls/mf/copier.c`
- **Purpose:** Implements `MFCreateSampleCopierMFT`, a minimal 1-in/1-out `IMFTransform` that copies sample metadata/data.
- **Important symbols/config:** `struct sample_copier`, flags `SAMPLE_COPIER_INPUT_TYPE_SET`/`OUTPUT_TYPE_SET`, `sample_copier_get_buffer_size()`, `ProcessInput`/`ProcessOutput`.
- **Dependencies:** MF transform/media-type/sample APIs, attribute store (`MFT_SUPPORT_DYNAMIC_FORMAT_CHANGE`).
- **Integration role:** Utility MFT in topology chains, primarily passthrough with explicit type setting and queued single-sample processing.
- **Risks:** Audio path is `E_NOTIMPL`; many optional MFT methods return `E_NOTIMPL`; output copy assumes destination sample buffer exists/works as expected.
- **Study notes:** Type-negotiation behavior depends on shared `buffer_type`; input type set clears output-set flag, forcing renegotiation.

## FILE: `sources/gaming/wine/dlls/mf/evr.c`
- **Purpose:** Large implementation of Enhanced Video Renderer-like sink (`MFCreateVideoRenderer`, `MFCreateVideoRendererActivate`), with stream sinks, mixer/presenter wiring, and clock integration.
- **Important symbols/config:** `struct video_renderer`, `struct video_stream`; flags (`EVR_SHUT_DOWN`, service-init flags, stream preroll flags); interfaces exposed include `IMFMediaSink`, `IMFVideoRenderer`, `IMFClockStateSink`, `IMFGetService`, `IMFTopologyServiceLookup`, `IMediaEventSink`, `IMFQualityAdvise`, `IMFRateSupport`.
- **Dependencies:** Mixer/presenter COM objects (`CLSID_MFVideoMixer9`, `CLSID_MFVideoPresenter9` by default), D3D9 device manager service (`MR_VIDEO_ACCELERATION_SERVICE`), event queues, topology service lookup contracts.
- **Integration role:** Endpoint sink in playback topology; receives samples on stream sinks, pushes to mixer/presenter, manages preroll/start/pause/stop transitions from presentation clock, and forwards service lookups/events between pipeline components.
- **Risks:** Many quality methods are `E_NOTIMPL`; service/interface support is selective with multiple `FIXME` paths; complex state and lock interactions across renderer and per-stream critical sections.
- **Study notes:** Understand lifecycle in order: create mixer/presenter → init service pointers → create streams from mixer inputs → clock sink transitions drive sample request flow.

## FILE: `sources/gaming/wine/dlls/mf/main.c`
- **Purpose:** Main `mf.dll` glue: activation-object framework, class factory routing, exported helper APIs, sink factory wrappers, device/source enumeration helpers, simple media type handler.
- **Important symbols/config:** `create_activation_object()`, `activate_object` vtbl, `DllGetClassObject()`, `MFGetSupportedMimeTypes/Schemes()`, `MFGetService()`, `MFShutdownObject()`, `MFCreateSimpleTypeHandler()`, media sink wrappers (`MFCreate3GPMediaSink`, etc.).
- **Dependencies:** COM class factories, registry traversal for handler discovery, MF transform enumeration (`MFTEnumEx`) in transcode helper, external constructors (`file_scheme_handler_construct`, `urlmon_scheme_handler_construct`), audio source enumeration in `sac.c`.
- **Integration role:** Entry-point layer tying registry/COM activation and higher-level MF exports to specific implementations in this DLL and other COM classes.
- **Risks:** Several APIs are stubs (`MFCreateDeviceSource`, many spec stubs elsewhere); supported MIME/scheme lists depend on registry state; activation object detachment unimplemented.
- **Study notes:** `debugstr_mf_guid()` table is for diagnostics; not behavior-critical but useful during tracing.

## FILE: `sources/gaming/wine/dlls/mf/mf.idl`
- **Purpose:** Declares COM coclasses for scheme handlers.
- **Important symbols/config:** `FileSchemePlugin` (`477ec299-...21ad`), `UrlmonSchemePlugin` (`9ec4b4f9-...49e2`), both `threading(both)`.
- **Dependencies:** Consumed by registration/class-factory plumbing in `main.c` and `mf.rgs`.
- **Integration role:** Defines CLSIDs used for MF scheme-handler activation.
- **Risks:** Minimal; correctness depends on CLSID consistency with `.rgs` and class object table.

## FILE: `sources/gaming/wine/dlls/mf/mf.rc`
- **Purpose:** Resource script embedding registry script into the DLL.
- **Important symbols/config:** `1 WINE_REGISTRY mf.rgs`; neutral language.
- **Dependencies:** Build tooling processes `mf.rgs` into install-time registration data.
- **Integration role:** Ensures scheme-handler registry entries are shipped with `mf.dll`.
- **Risks:** If resource linkage fails, runtime handler discovery APIs can report missing schemes.

## FILE: `sources/gaming/wine/dlls/mf/mf.rgs`
- **Purpose:** Registry script for Windows Media Foundation scheme handlers.
- **Important symbols/config:** Under `HKLM\Software\Microsoft\Windows Media Foundation\SchemeHandlers`: maps `file:` to `FileSchemePlugin`; `http:`/`https:` to `UrlmonSchemePlugin`.
- **Dependencies:** CLSIDs from `mf.idl`.
- **Integration role:** Backing data for `MFGetSupportedSchemes()` and scheme-handler selection.
- **Risks:** Static registration only for these schemes; no broader protocol coverage here.

## FILE: `sources/gaming/wine/dlls/mf/mf.spec`
- **Purpose:** Export table and ABI contract for `mf.dll`.
- **Important symbols/config:** Marks many APIs as `stub`; real implementations include presentation clock, sample copier, sample grabber activate, EVR, quality manager, topology/session helpers, service/scheme queries.
- **Dependencies:** Links exports to local implementations and one forwarder (`MFCreateSourceResolver` to `mfplat`).
- **Integration role:** Defines what external callers can import and current implementation completeness.
- **Risks:** Large stub surface means applications may hit `E_NOTIMPL` despite symbol presence.

## FILE: `sources/gaming/wine/dlls/mf/mf_private.h`
- **Purpose:** Internal shared helpers/prototypes for mf module sources.
- **Important symbols/config:** `mf_array_reserve()` dynamic growth helper; `activate_funcs` callbacks; `create_activation_object()`; debug helpers `debugstr_time()` / `debugstr_propvar()`; many cross-file externs.
- **Dependencies:** Core MF headers and Wine debug utilities.
- **Integration role:** Common contract layer connecting disparate implementations (topology, sinks, transforms, device enumeration).
- **Risks:** Inline helpers are widely reused; mistakes here propagate broadly (especially allocation/reserve behavior).

## FILE: `sources/gaming/wine/dlls/mf/quality.c`
- **Purpose:** Implements `MFCreateStandardQualityManager` (`IMFQualityManager` + `IMFClockStateSink`).
- **Important symbols/config:** `quality_manager` state (`READY`/`SHUT_DOWN`), topology/clock tracking, shutdown semantics.
- **Dependencies:** Presentation clock sink registration, topology object references.
- **Integration role:** Provides pluggable quality manager object for media session pipelines.
- **Risks:** Most quality decision logic is unimplemented (`NotifyProcessInput/Output`, `NotifyQualityEvent` return `E_NOTIMPL`), so behavior is mostly structural.
- **Study notes:** Useful as lifecycle scaffold; not yet a full adaptive-quality controller.

## FILE: `sources/gaming/wine/dlls/mf/sac.c`
- **Purpose:** Audio capture source enumeration and activate-object setup (`enum_audio_capture_sources`).
- **Important symbols/config:** Uses MMDevice API enumeration (`eCapture`, `DEVICE_STATE_ACTIVE`), populates activate attributes for endpoint ID and friendly name.
- **Dependencies:** `IMMDeviceEnumerator`, `IMMDeviceCollection`, property store (`DEVPKEY_Device_FriendlyName`), activation framework from `main.c`.
- **Integration role:** Backend for `MFEnumDeviceSources()` when source type is audio capture.
- **Risks:** Actual capture object creation is stubbed (`audio_capture_create_object -> E_NOTIMPL`); role filtering unsupported (`FIXME`).
- **Study notes:** Enumeration works for discovery UX, but activation to usable `IMFMediaSource` is incomplete.

## FILE: `sources/gaming/wine/dlls/mf/samplegrabber.c`
- **Purpose:** Implements sample grabber sink activation and runtime sink object (`MFCreateSampleGrabberSinkActivate`), including stream sink, clock sink, event generator, get-service, and rate support.
- **Important symbols/config:** `struct sample_grabber`; queued `scheduled_item` list for samples/markers; timer-driven delivery (`IMFTimer` + async callback); `MAX_SAMPLE_QUEUE_LENGTH` and pending request accounting.
- **Dependencies:** Callback interfaces (`IMFSampleGrabberSinkCallback`/`...Callback2`), presentation clock/timer interfaces, media event queues, media type matching.
- **Integration role:** Sink for apps needing sample callbacks from topology playback/capture; supports clocked and `MF_SAMPLEGRABBERSINK_IGNORE_CLOCK` modes.
- **Risks:** Complex queue/timer/state coordination; callback errors are propagated but delivery bookkeeping still advances; some operations are no-op/minimal (`Flush`, limited media-type enumeration).
- **Study notes:** Key path is `ProcessSample` -> queue/schedule -> timer callback -> `OnProcessSample(Ex)` -> issue next `MEStreamSinkRequestSample`.

