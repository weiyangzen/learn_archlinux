# Research: sources/gaming/wine/dlls/qedit/qedit_classes.idl

Source group: `group-019348-8758ff67c713`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/qedit/Makefile.in`
- Purpose: Build definition for `qedit.dll` (DirectShow Editing Services in Wine).
- Important symbols/configuration: `MODULE = qedit.dll`; `IMPORTS` pulls in DirectShow base/IDs (`strmbase`, `strmiids`) plus COM/OLE/CRT libs; `VER_PRODUCTVERSION = 5,3,2600,5512`; `SOURCES` lists implementation units.
- Dependencies: Wine build system + imported DLL libs for COM/media plumbing.
- Integration role: Declares the compilation/link surface for all qedit COM classes (`AMTimeline`, `MediaDet`, `NullRenderer`, `SampleGrabber`).
- Risks: Version/signature drift if sources/IDL exports change without matching build metadata.
- Study notes: Start here to map file-level ownership and external link dependencies quickly.

### `sources/gaming/wine/dlls/qedit/main.c`
- Purpose: DLL entrypoints, COM class factory dispatch, and filter registration/unregistration.
- Important symbols/configuration: `DllMain`; `DllGetClassObject`; `object_creation[]` maps CLSIDs to `timeline_create`, `media_detector_create`, `null_renderer_create`, `sample_grabber_create`; `DSCF_*` class-factory vtable; `DllRegisterServer`/`DllUnregisterServer` register `SampleGrabber` and `NullRenderer` with `IFilterMapper2`.
- Dependencies: COM (`CoTaskMemAlloc`, `CoCreateInstance`), DirectShow filter mapper, Wine resource registration helpers.
- Integration role: Central activation hub that binds CLSID requests to concrete objects and advertises filters to graph builders.
- Risks: `DSCF_LockServer` is a stub (returns `S_OK`); no global unload tracking here; registration calls ignore individual `RegisterFilter` failures.
- Study notes: If class activation or filter discovery fails, inspect this file first.

### `sources/gaming/wine/dlls/qedit/mediadet.c`
- Purpose: Implements `IMediaDet` for stream metadata inspection via a transient filter graph.
- Important symbols/configuration: `MediaDetImpl` state (`graph`, `source`, `splitter`, `filename`, stream selection fields); `MD_cleanup`; `find_splitter()` picks candidate splitters using `IFilterMapper2_EnumMatchingFilters` and attempts pin connection; `MediaDet_put_Filename` / `MediaDet_put_Filter`; stream APIs (`get_OutputStreams`, `put_CurrentStream`, `get_StreamType`, `get_FrameRate`, `get_StreamLength`).
- Dependencies: DirectShow graph builder, filter mapper, pins/media types, COM aggregation pattern (`outer_unk` + inner `IUnknown`).
- Integration role: Exposes file/filter-derived media characteristics to callers without full playback.
- Risks: Several methods are `E_NOTIMPL` (`GetBitmapBits`, `WriteBitmapBits`, `GetSampleGrabber`, bitmap mode); splitter discovery is heuristic and may fail depending on available filters; behavioral divergence between `put_Filter` (fallback to source as splitter) and `put_Filename` (fails if splitter not found).
- Study notes: Follow lifecycle carefully; stream count is cached (`num_streams`) and pin selection is output-pin-order dependent.

### `sources/gaming/wine/dlls/qedit/nullrenderer.c`
- Purpose: Minimal Null Renderer filter that accepts and discards samples.
- Important symbols/configuration: `struct null_renderer` wrapping `strmbase_renderer`; ops: `null_renderer_query_accept()` and `null_renderer_render()` both return `S_OK`; `null_renderer_create()`.
- Dependencies: Wine `strmbase` renderer framework and DirectShow interfaces.
- Integration role: Sink endpoint for graphs/tests where data consumption is needed without rendering.
- Risks: No validation/backpressure behavior beyond base class; always accepting media types may hide upstream format issues.
- Study notes: Good reference for smallest viable renderer built on `strmbase_renderer`.

### `sources/gaming/wine/dlls/qedit/qedit.spec`
- Purpose: Declares DLL exports and calling conventions.
- Important symbols/configuration: Private stdcall exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- Dependencies: Wine PE export/spec pipeline.
- Integration role: Defines external COM server contract visibility for loader/registration flows.
- Risks: Export list and implemented entrypoints must stay aligned; mismatches break COM activation/registration expectations.
- Study notes: Use this when tracing unresolved export/runtime binding issues.

### `sources/gaming/wine/dlls/qedit/qedit_classes.idl`
- Purpose: COM coclass declarations and registration metadata.
- Important symbols/configuration: `#pragma makedep register`; coclasses with `threading(both)` and UUIDs for `AMTimeline`, `MediaDet`, `NullRenderer`, `SampleGrabber`; interface exposure per class.
- Dependencies: MIDL/IDL generation and Wine registration resources.
- Integration role: Supplies typelib/registry class metadata consumed by COM activation and `__wine_register_resources()`.
- Risks: Interface/class declaration drift from implementations can cause activation/QI mismatch.
- Study notes: Cross-check CLSIDs here against `main.c` class factory table and filter registration CLSIDs.

### `sources/gaming/wine/dlls/qedit/qedit_private.h`
- Purpose: Internal shared header for qedit compilation units.
- Important symbols/configuration: Includes Win32/DirectShow/qedit headers plus `wine/strmbase.h`; declares factory functions `timeline_create`, `media_detector_create`, `null_renderer_create`, `sample_grabber_create`.
- Dependencies: DirectShow SDK-style types and Wine base frameworks.
- Integration role: Common contract joining `main.c` factory dispatch with per-class implementations.
- Risks: Central include coupling; signature changes here ripple across all object creation paths.
- Study notes: Useful index of object constructors and required subsystem headers.

### `sources/gaming/wine/dlls/qedit/samplegrabber.c`
- Purpose: Implements `SampleGrabber` transform-style filter (`ISampleGrabber`) with optional buffering and callbacks.
- Important symbols/configuration: `struct sample_grabber` contains `strmbase_filter`, sink/source pins, passthrough seeking, `IMemInputPin`, callback state (`grabberIface`, `grabberMethod`), one-shot state machine (`OneShot_*`), buffered sample storage (`bufferLen`, `bufferData`).
- Dependencies: Wine `strmbase` filter/sink/source/passthrough helpers, DirectShow media sample & allocator APIs.
- Integration role: Mid-graph probe point for frame/sample inspection, buffer pull (`GetCurrentBuffer`), and app callback hooks.
- Risks: `GetCurrentSample` intentionally `E_NOTIMPL`; callback refcount misuse is only logged (`ERR`) not prevented; concurrency-sensitive buffering relies on filter critical section; one-shot EOS behavior may surprise pipelines.
- Study notes: Key flow is `IMemInputPin_Receive` -> `SampleGrabber_callback` -> forward to downstream peer; media-type gating handled by `check_filter_mt()` across sink/source negotiation.

### `sources/gaming/wine/dlls/qedit/timeline.c`
- Purpose: Partial implementation of `IAMTimeline` and timeline object/group interfaces.
- Important symbols/configuration: `TimelineImpl` COM shell with aggregation-aware `IUnknown`; `Timeline_IAMTimeline_CreateEmptyNode()` allocates `TimelineObjImpl` and sets `TIMELINE_MAJOR_TYPE`; `TimelineObj_GetTimelineType` and `SetTimelineType` have concrete behavior; large `IAMTimeline`/`IAMTimelineObj`/`IAMTimelineGroup` vtables mostly return `E_NOTIMPL`.
- Dependencies: COM + qedit timeline interface definitions from `qedit.h`.
- Integration role: Provides just enough object creation/type plumbing for basic compatibility; not a functional editing timeline engine.
- Risks: Extensive stubbing means high API-surface compatibility but low feature completeness; callers expecting real group/track/effect management will fail.
- Study notes: Treat this as scaffold status; only rely on node creation, QI/AddRef/Release, and timeline type semantics.

