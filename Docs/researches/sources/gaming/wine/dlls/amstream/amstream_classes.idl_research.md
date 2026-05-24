# Research: sources/gaming/wine/dlls/amstream/amstream_classes.idl

Source group: `group-018469-c4cdcc25692a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/amstream/Makefile.in`
- **Purpose**: Build definition for `amstream.dll` in Wine’s DirectShow/multimedia stream layer.
- **Important configuration**: `MODULE = amstream.dll`; `IMPORTS` includes `strmbase`, `ole32`, `ddraw`, `advapi32`, etc.; `SOURCES` enumerates COM class IDL plus audio/video/filter/runtime C units.
- **Dependencies**: Strong coupling to Wine DirectShow base (`strmbase`, `strmiids`) and legacy DirectDraw path.
- **Integration role**: Assembles all object creation paths exposed via COM class factory in `main.c`.
- **Risks**: Legacy dependency surface (`ddraw`) and multiple subsystem imports increase ABI/behavior sensitivity.
- **Study notes**: Start here to map compilation units and runtime boundaries quickly.

## FILE: `sources/gaming/wine/dlls/amstream/amstream.spec`
- **Purpose**: Defines DLL exports.
- **Important symbols**: Private stdcall exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies**: COM loader/registration expectations.
- **Integration role**: Entry points for COM activation and registration lifecycle.
- **Risks**: Only `DllGetClassObject` is shown in provided sources; registration/unload behavior must be verified elsewhere.
- **Study notes**: Cross-check export implementation completeness during debugging of COM activation failures.

## FILE: `sources/gaming/wine/dlls/amstream/amstream_classes.idl`
- **Purpose**: COM coclass registration metadata for amstream objects.
- **Important symbols**: CLSIDs for `MediaStreamFilter`, `AMDirectDrawStream`, `AMAudioStream`, `AMMultiMediaStream`, `AMAudioData`.
- **Dependencies**: Interfaces from `mmstream.h`, `austream.h`, `amstream.h`.
- **Integration role**: Connects COM CLSIDs to runtime class-factory mapping in `main.c`.
- **Risks**: Interface mismatch between IDL contracts and C implementations can break activation/query patterns.
- **Study notes**: Use UUIDs here as authoritative IDs when tracing registry/class-object issues.

## FILE: `sources/gaming/wine/dlls/amstream/amstream_private.h`
- **Purpose**: Internal shared header for factory functions and core includes.
- **Important symbols**: `multimedia_stream_create`, `AMAudioData_create`, `filter_create`, `ddraw_stream_create`, `audio_stream_create`.
- **Dependencies**: Win32 + DirectShow + mmstream/austream/amstream public headers.
- **Integration role**: Internal ABI between class factory (`main.c`) and implementation modules.
- **Risks**: Any signature drift breaks class instantiation path.
- **Study notes**: Central index for “what objects exist” in this DLL.

## FILE: `sources/gaming/wine/dlls/amstream/audiodata.c`
- **Purpose**: Implements `IAudioData`/`IMemoryData` buffer and PCM format container.
- **Important symbols/config**: `AMAudioDataImpl`; `SetBuffer`, `GetInfo`, `SetActual`, `GetFormat`, `SetFormat`; default format is mono PCM 11025 Hz, 16-bit.
- **Dependencies**: COM refcounting, WinMM `WAVEFORMATEX`, Wine error/debug macros.
- **Integration role**: Backing storage used by `IAudioStreamSample` updates in `audiostream.c`.
- **Risks**: Supports PCM only; no deep validation of full `WAVEFORMATEX`; ownership semantics (`data_owned`) require careful caller behavior.
- **Study notes**: Good first file for understanding expected audio sample lifecycle and HRESULT conventions.

## FILE: `sources/gaming/wine/dlls/amstream/audiostream.c`
- **Purpose**: Audio stream implementation spanning `IAMMediaStream`, `IAudioMediaStream`, `IPin`, and `IMemInputPin`.
- **Important symbols/config**: `audio_stream`, `audio_sample`, receive/update queues, `process_updates()`, stream-time calculation from byte position and `nAvgBytesPerSec`, sink pin id GUID string.
- **Dependencies**: DirectShow pin/meminput contracts, `IMediaStreamFilter` timing/EOS/flush callbacks, `IAudioData`.
- **Integration role**: Accepts audio samples from graph input pin, copies into app-owned `IAudioData` buffers via `IAudioStreamSample::Update`.
- **Risks**: Many unimplemented/stubbed methods (`SetSampleTimes`, allocator-style methods, etc.); async event/APC update paths not implemented; format strictly PCM.
- **Study notes**: Concurrency is CS + event based; EOS/flush paths intentionally avoid lock-order inversion with filter calls.

## FILE: `sources/gaming/wine/dlls/amstream/ddrawstream.c`
- **Purpose**: Primary video stream using DirectDraw surfaces; implements `IAMMediaStream`, `IDirectDrawMediaStream`, `IPin`, `IMemInputPin`, and a private `IMemAllocator`.
- **Important symbols/config**: `ddraw_stream`, `ddraw_sample`, format validator `ddrawstream_check_pixel_format()`, media-type builders (`set_mt_from_desc`), allocator queue/condition variables, `IMediaSample` wrapper over stream sample.
- **Dependencies**: DirectDraw, DirectShow graph/pin/media type infrastructure, quality-control notifications.
- **Integration role**: Bridges incoming video frames to DirectDraw surface-backed stream samples; supports allocator negotiation and format renegotiation/reconnect.
- **Risks**: High complexity and threading sensitivity; several stubs (`ReleaseBuffer`, `ReceiveMultiple`, sample methods); legacy DirectDraw assumptions; strict top-down/format acceptance rules can reject real-world filters.
- **Study notes**: Key file for timing, format negotiation, and allocator behavior; read alongside `filter.c` for end-to-end streaming state transitions.

## FILE: `sources/gaming/wine/dlls/amstream/filter.c`
- **Purpose**: Media stream filter implementation (`IMediaStreamFilter`) plus partial `IMediaSeeking`.
- **Important symbols/config**: `filter` struct (streams array, clock, graph, EOS counter), pin enumerator, event pool for `WaitUntil()`, `SupportSeeking()` selecting a seek-capable connected stream.
- **Dependencies**: DirectShow base filter lifecycle, reference clock advise/unadvise, downstream `IMediaSeeking`.
- **Integration role**: Central coordinator for stream state (`Stop/Pause/Run`), timebase, EOS completion signaling (`EC_COMPLETE`), and flush/interrupt behavior.
- **Risks**: Large `IMediaSeeking` surface mostly stubbed; correctness depends on stream count/EOS accounting and connection state; event reuse logic requires robust interruption handling.
- **Study notes**: This is the control-plane hub; most run-state bugs will involve this file plus stream-specific pin code.

## FILE: `sources/gaming/wine/dlls/amstream/main.c`
- **Purpose**: COM class factory plumbing and `DllGetClassObject`.
- **Important symbols/config**: `object_creation[]` mapping CLSIDs to create functions, `IClassFactoryImpl`, `AMCF_CreateInstance`.
- **Dependencies**: OLE/COM activation flow, internal creators in `amstream_private.h`.
- **Integration role**: Only activation entry in provided code; routes each CLSID to corresponding implementation object.
- **Risks**: Any mismatch between IDL CLSIDs and `object_creation[]` breaks activation; `LockServer` is stubbed.
- **Study notes**: Use this to trace “class not available” and wrong-interface activation failures quickly.

## FILE: `sources/gaming/wine/dlls/amstream/multimedia.c`
- **Purpose**: High-level `IAMMultiMediaStream` orchestration object over graph + stream filter.
- **Important symbols/config**: `multimedia_stream` struct (graph/control/seeking/filter/event/state), `create_graph()`, `AddMediaStream()`, `OpenFile()`, `SetState()`, `Seek()`.
- **Dependencies**: `IGraphBuilder`, `IMediaControl`, `IMediaSeeking`, `IMediaEventEx`, stream creators (`audio_stream_create`, `ddraw_stream_create`), `MediaStreamFilter`.
- **Integration role**: User-facing orchestration layer: initialize graph, add streams/renderers, open source files, run/stop, expose EOS handle and timing.
- **Risks**: Several methods are stub/partial (`GetInformation`, `OpenMoniker`, partial `Render`); behavior differs by flags (`AMMSF_*`); lifecycle is delicate (filter is intentionally addref’d extra and released twice).
- **Study notes**: This is the API entry point for app-level usage; combine with `filter.c` for control flow and with stream files for data flow.

