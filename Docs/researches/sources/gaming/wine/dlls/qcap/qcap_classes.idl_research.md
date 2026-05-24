# Research: sources/gaming/wine/dlls/qcap/qcap_classes.idl

Source group: `group-019343-96e563760673`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/qcap/Makefile.in`
- Purpose: Build definition for `qcap.dll` plus Unix-side companion `qcap.so`.
- Important symbols/configuration: `MODULE=qcap.dll`, `UNIXLIB=qcap.so`, `IMPORTS` (DirectShow/COM/media libs), `DELAYIMPORTS=msvfw32`, `VER_PRODUCTVERSION=6,5,1,900`.
- Dependencies: `strmbase`, `strmiids`, `uuid`, `ole32`, `oleaut32`, `winmm`, `msvcrt`, delayed `msvfw32`.
- Integration role: Enumerates all source units composing capture graph builder, mux/compressor, file writer, smart tee, V4L backend bridge.
- Risks: Delay-load `msvfw32` can defer failures to runtime; build list order/content must stay aligned with exported CLSIDs and class factory mapping.
- Study notes: Good index for module surface area and feature boundaries.

### `sources/gaming/wine/dlls/qcap/audiorecord.c`
- Purpose: Implements `CLSID_AudioRecord` DirectShow source filter using WinMM `waveIn*` capture.
- Important symbols/configuration: `struct audio_record`; interfaces `IAMStreamConfig`, `IAMBufferNegotiation`, `IKsPropertySet`, `IPersistPropertyBag`; `audio_formats[]`; stream lifecycle (`init/start/stop/cleanup`) and `stream_thread`.
- Dependencies: `strmbase` filter/source plumbing, `winmm` wave input APIs, allocator/sample interfaces, property bag `WaveInID`.
- Integration role: Produces PCM audio samples and timestamps for capture graphs; exposes pin category as `PIN_CATEGORY_CAPTURE`.
- Risks/gaps: Multiple `E_NOTIMPL` stubs (`GetAllocatorProperties`, property set ops); caps table includes 48/96k but `AUDIO_STREAM_CONFIG_CAPS` max frequency reports 44.1k; thread/event/state synchronization is custom and sensitive.
- Study notes: Buffer-size logic intentionally mirrors native quirks (`& ~1` alignment); pause/reset behavior is key for glitch handling.

### `sources/gaming/wine/dlls/qcap/avico.c`
- Purpose: Implements AVI compressor filter (`CLSID_AVICo`) wrapping VfW codec driver (`ICOpen`/`ICCompress`).
- Important symbols/configuration: `AVICompressor` struct with sink/source pins, `fcc_handler`, `hic`, `videoinfo`, `driver_flags`; property bag `FccHandler`; per-frame `ICCompress`.
- Dependencies: VfW (`vfw.h`, `aviriff.h`), DirectShow base pin/sample flow, `IMemAllocator`.
- Integration role: Transcodes incoming video frames before mux/render; advertises output format derived from codec driver.
- Risks/gaps: Temporal compression partly unsupported (`FIXME`); limited media-type support (`FORMAT_VideoInfo`); several stubbed property bag methods.
- Study notes: `sink_connect()` precomputes output `VIDEOINFOHEADER`; output allocator size tracks codec `max_frame_size`.

### `sources/gaming/wine/dlls/qcap/avimux.c`
- Purpose: Implements AVI mux filter (`CLSID_AviDest`) producing AVI stream with OpenDML indexes.
- Important symbols/configuration: `AviMux` and per-input `AviMuxIn`; constants `MAX_PIN_NO`, `AVISUPERINDEX_ENTRIES`, `AVISTDINDEX_ENTRIES`; buffered writer helpers (`out_write/seek/flush`); queue/interleave scheduler (`flush_queue`).
- Dependencies: DirectShow pins/allocators/events, RIFF/AVI structs (`aviriff.h`), downstream `IStream` from output connection.
- Integration role: Accepts multiple streams, interleaves samples, writes `movi`, per-stream std indexes, super index, and legacy `idx1`; dynamically creates additional input pins.
- Risks/gaps: Many COM interfaces are stubs (`IMediaSeeking`, quality, property bags, parts of config); only FULL interleaving supported; queue uses pointer tricks in sample buffers; likely fragile around discontinuities/index rollover.
- Study notes: Stream headers/fourccs are built mostly from connected media type; output finalization rewrites headers via seek-back pass.

### `sources/gaming/wine/dlls/qcap/capturegraph.c`
- Purpose: Minimal `ICaptureGraphBuilder`/`ICaptureGraphBuilder2` implementation for graph wiring.
- Important symbols/configuration: `CaptureGraphImpl`; pin matching helpers (`pin_matches`, `find_interface_recurse`); smart-tee insertion logic (`match_smart_tee_pin`); `RenderStream` core path.
- Dependencies: Filter graph COM APIs (`IGraphBuilder`, `IPin`, media type enumeration), `IKsPropertySet` for pin category checks.
- Integration role: Finds pins/interfaces across upstream/downstream chains, auto-adds `SmartTee` for capture/preview split, can auto-create default audio/video renderer when absent.
- Risks/gaps: Several methods stubbed (`SetOutputFileName`, `ControlStream`, file copy/alloc); behavior diverges from full native builder; relies on category/property availability.
- Study notes: `RenderStream` returns special status (`VFW_S_NOPREVIEWPIN`) in smart-tee preview path and may reconnect pins implicitly.

### `sources/gaming/wine/dlls/qcap/filewriter.c`
- Purpose: Implements `CLSID_FileWriter` sink filter writing stream samples to a file.
- Important symbols/configuration: `file_writer` struct; interfaces `IFileSinkFilter`, `IAMFilterMiscFlags`; sample handler writes at byte offset from sample start time.
- Dependencies: DirectShow sink/sample APIs, Win32 file APIs (`CreateFileW`, `SetFilePointerEx`, `WriteFile`), graph event sink (`EC_COMPLETE`).
- Integration role: Renderer-style endpoint for stream data in capture/mux pipelines.
- Risks/gaps: Assumes `sample duration == byte count` and `sample time == file offset` (non-generic semantics); `GetCurFile` unimplemented; accepts broad media types before filename set.
- Study notes: EOS handling caches completion until running state, then emits `EC_COMPLETE`.

### `sources/gaming/wine/dlls/qcap/qcap.spec`
- Purpose: Export table for COM DLL entry points.
- Important symbols/configuration: Private stdcall exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- Dependencies: Implementations in module C sources.
- Integration role: Enables COM activation and registration lifecycle.
- Risks: Minimal; mismatch with implementation names/signatures would break loading.
- Study notes: All exports are marked `-private`, internal to Wine’s loader semantics.

### `sources/gaming/wine/dlls/qcap/qcap_classes.idl`
- Purpose: Declares COM coclasses and CLSIDs for qcap components.
- Important symbols/configuration: `AudioRecord`, `AVICo`, `AviDest`, `CaptureGraphBuilder`, `CaptureGraphBuilder2`, `FileWriter`, `SmartTee`, `VfwCapture`; `threading(both)`.
- Dependencies: MIDL/registration pipeline; consumed by class factory dispatch and resource registration.
- Integration role: Canonical class identity source for activation/registration.
- Risks: CLSID mismatch vs code mapping would break instantiation.
- Study notes: `#pragma makedep register` signals registration metadata generation.

### `sources/gaming/wine/dlls/qcap/qcap_main.c`
- Purpose: DLL entry logic for class factories and filter registration.
- Important symbols/configuration: Generic `class_factory`; `DllGetClassObject` CLSID switch; `DllRegisterServer`/`DllUnregisterServer`; static `REGFILTER2` descriptors for AviDest/FileWriter/SmartTee.
- Dependencies: COM class factories, `IFilterMapper2`, resource registration helpers (`__wine_register_resources`).
- Integration role: Binds CLSIDs to create functions and exposes filters to DirectShow mapper.
- Risks/gaps: Only subset of classes registered as filters; unknown CLSIDs return `CLASS_E_CLASSNOTAVAILABLE`.
- Study notes: `CaptureGraphBuilder` and `CaptureGraphBuilder2` share same factory.

### `sources/gaming/wine/dlls/qcap/qcap_private.h`
- Purpose: Internal shared header for qcap module.
- Important symbols/configuration: Create function prototypes; Unix-call parameter structs; `enum unix_funcs`; `video_capture_device_t`.
- Dependencies: `dshow.h`, `winternl.h`, Wine unixlib/strmbase/debug headers.
- Integration role: Contract boundary between Windows-side filter code and Unix-side V4L backend.
- Risks: ABI drift between this header and `v4l.c` entry tables will cause runtime miscalls.
- Study notes: Defines full command surface for capture device creation/format/caps/property/frame-read operations.

### `sources/gaming/wine/dlls/qcap/smartteefilter.c`
- Purpose: Implements `CLSID_SmartTee` splitter with one input and two outputs (`Capture`, `Preview`).
- Important symbols/configuration: `SmartTeeFilter`; `copy_sample()` clones payload/timestamps/flags; preview path clears sample timestamps.
- Dependencies: `strmbase` sink/source, `IMemAllocator`, `IMemInputPin`.
- Integration role: Inserted by capture graph builder when source lacks separate capture/preview pins.
- Risks/gaps: Query-accept for output pins is stub-like permissive; synchronous dual-delivery (no per-output worker thread) can block; copy cost for every sample.
- Study notes: Both outputs use input allocator by default via `DecideAllocator`.

### `sources/gaming/wine/dlls/qcap/v4l.c`
- Purpose: Unix-side V4L2 backend for `VfwCapture`, exported through Wine unixlib call table.
- Important symbols/configuration: `video_capture_device` state; capabilities enumeration; format conversion to `MEDIASUBTYPE_RGB24`; property bridge (`VideoProcAmp`↔`V4L2_CID_*`); frame read + vertical flip; WOW64 thunk layer.
- Dependencies: Linux V4L2 ioctls, optional `libv4l2` dynamic loading, Wine unixlib ABI.
- Integration role: Performs actual device I/O, capability probing, and frame acquisition for Windows-side DirectShow source filter.
- Risks/gaps: Requires read()-capable devices or libv4l2 fallback; only subset of proc-amp properties handled; assumes BGR24 support; partial handling for non-discrete frame interval/size modes.
- Study notes: Uses static dispatch arrays (`__wine_unix_call_funcs` and wow64 variant) that must match `unix_funcs_count`.

### `sources/gaming/wine/dlls/qcap/vfwcapture.c`
- Purpose: Implements `CLSID_VfwCapture` DirectShow source filter bridging to Unix V4L backend.
- Important symbols/configuration: `struct vfw_capture`; interfaces `IAMStreamConfig`, `IAMVideoControl`, `IAMVideoProcAmp`, `IKsPropertySet`, `IPersistPropertyBag`; `V4L_CALL` macro; stream thread and state machine.
- Dependencies: `qcap_private.h` unix call contract, `strmbase`, allocator/sample flow, property bag key `VFWIndex`.
- Integration role: Exposes camera formats/caps and delivers captured frames downstream in graph.
- Risks/gaps: Many `IAMVideoControl` and persistence methods are `E_NOTIMPL`; capture starts only after property bag load/`create`; synchronization complexity around pause/stop thread state.
- Study notes: Format negotiation and caps are delegated to Unix backend; `IKsPropertySet::Get` returns only capture category (preview category not exposed).

