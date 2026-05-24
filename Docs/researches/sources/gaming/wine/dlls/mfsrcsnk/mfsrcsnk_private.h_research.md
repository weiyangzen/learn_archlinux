# Research: sources/gaming/wine/dlls/mfsrcsnk/mfsrcsnk_private.h

Source group: `group-019023-4747c079936e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mfsrcsnk/Makefile.in`
- Purpose: Build definition for `mfsrcsnk.dll` (Media Foundation source/sink module in Wine).
- Important symbols/config:
  - `MODULE = mfsrcsnk.dll`, `IMPORTLIB = mfsrcsnk`.
  - `IMPORTS = advapi32 ole32 mfplat mfuuid uuid winedmo`.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native DLL when available).
  - `SOURCES` wires factory/source/sink code + IDL + resources.
- Dependencies: COM (`ole32`), Media Foundation core (`mfplat`, `mfuuid`), demux backend (`winedmo`), registry (`advapi32`).
- Integration role: Central link point binding COM factories, byte-stream handlers, and WAV sink implementation into one DLL.
- Risks: `--prefer-native` can change runtime behavior depending on native/builtin availability.
- Study notes: This file is the quickest map of feature surface (`factory.c`, `media_source.c`, `media_sink.c`, `wave.c`).

## `sources/gaming/wine/dlls/mfsrcsnk/factory.c`
- Purpose: DLL class-object router (`DllGetClassObject`) for known CLSIDs.
- Important symbols/config:
  - `DllGetClassObject` dispatches to `avi/wav/mp3` byte-stream plugin factories and `MFWAVESinkClassFactory`.
  - Unknown CLSIDs return `CLASS_E_CLASSNOTAVAILABLE` with `FIXME` logging.
- Dependencies: `media_source.h` exported factories, `wave_sink_class_factory`, GUID comparison helpers.
- Integration role: Entry point used by COM activation for this DLL.
- Risks: Only a subset of possible CLSIDs handled here; missing ones fail activation.
- Study notes: CLSID registration in `.idl/.rgs` must stay aligned with this dispatch table.

## `sources/gaming/wine/dlls/mfsrcsnk/media_sink.c`
- Purpose: Defines MP3/MPEG4 sink class factories; mostly bridge stubs to external WineGStreamer-like CLSIDs.
- Important symbols/config:
  - `mp3_sink_factory_CreateMediaSink` and `mpeg4_sink_factory_CreateMediaSink` are `E_NOTIMPL`.
  - `*_sink_class_factory_CreateInstance` forwards via `CoCreateInstance` to internal GUIDs (`CLSID_wg_*_sink_factory`).
  - Exposes `IClassFactory *mp3_sink_class_factory` and `*mpeg4_sink_class_factory`.
- Dependencies: `mfsrcsnk_private.h` common factory helpers, COM activation.
- Integration role: Placeholder/forwarder layer for non-WAV sinks.
- Risks: Direct sink creation via `IMFSinkClassFactory` is stubbed; behavior depends on external COM class availability.
- Study notes: Distinguish two paths: `IClassFactory::CreateInstance` forwards; `IMFSinkClassFactory::CreateMediaSink` currently unimplemented.

## `sources/gaming/wine/dlls/mfsrcsnk/media_source.c`
- Purpose: Core Media Foundation byte-stream source implementation (handler + media source + media streams + async/demux pipeline).
- Important symbols/config:
  - Macro infra: `DEFINE_MF_ASYNC_PARAMS`, `DEFINE_MF_ASYNC_CALLBACK` reduce COM async boilerplate.
  - Main types: `struct media_source`, `struct media_stream`, object queue helpers (`object_queue_push/pop/clear`).
  - State machine: `SOURCE_STOPPED/PAUSED/RUNNING/SHUTDOWN`.
  - Async ops: create/start/stop/pause/read/set-rate via `MFPutWorkItem`.
  - Demux integration: `winedmo_demuxer_*` for stream discovery, seek/read, per-stream media types.
  - Byte-stream plugins: ASF/AVI/MP4/WAV/MP3 class factories; fallback to GStreamer handler CLSID based on `winedmo_demuxer_check` and registry `DisableGstByteStreamHandler`.
  - Rate services: exposes `IMFRateSupport` and `IMFRateControl` through `IMFGetService`.
- Dependencies: `mfapi/mfidl/mferror`, Wine list/debug, `wine/winedmo.h`, registry APIs, COM/MF async/event queue facilities.
- Integration role: Main source-side runtime for MF resolution (`IMFByteStreamHandler`) and playback sample delivery.
- Risks:
  - Several intentional stubs/partial behaviors (`SetRate` logs stub; some operations limited).
  - Concurrency sensitivity around `pending_reads`, token/sample queues, and shutdown transitions.
  - Stream ordering logic differs for MP4 vs others (can affect stream selection expectations).
  - Heavy reliance on demuxer and GStreamer fallback availability.
- Study notes:
  - Start with `byte_stream_handler_BeginCreateObject` -> `media_source_async_create`.
  - Then trace `RequestSample` -> async request -> `media_source_read` -> `media_source_send_sample`.
  - Event sequencing (`MESource*`, `MEStream*`, EOS/presentation end) is central for correctness.

## `sources/gaming/wine/dlls/mfsrcsnk/media_source.h`
- Purpose: Public internal header for source-side class factories used by `factory.c`.
- Important symbols/config:
  - Declares `asf/avi/mpeg4/wav/mp3` byte-stream plugin factories.
- Dependencies: `mfsrcsnk_private.h`, Wine debug headers.
- Integration role: Minimal cross-file linkage for factory objects.
- Risks: Missing declarations for newly added factories would break `DllGetClassObject` wiring.
- Study notes: Lightweight manifest of exported source-plugin factory objects.

## `sources/gaming/wine/dlls/mfsrcsnk/mfsrcsnk.idl`
- Purpose: COM coclass declarations for registration/type library generation.
- Important symbols/config:
  - Declares `AVIByteStreamPlugin`, `MFWAVESinkClassFactory`, `WAVByteStreamPlugin`, `MP3ByteStreamPlugin` with UUIDs.
  - `#pragma makedep register` ties into Wine registration generation.
- Dependencies: Wine IDL toolchain and registry scripts.
- Integration role: Defines CLSIDs consumed by COM activation and `.rgs` registry mapping.
- Risks: UUID mismatch with C-side checks/factories would break activation.
- Study notes: Not all runtime factories in C are necessarily declared here (watch for ASF/MP4 handling gaps).

## `sources/gaming/wine/dlls/mfsrcsnk/mfsrcsnk.rc`
- Purpose: Resource script embedding registry script.
- Important symbols/config:
  - Includes `mfsrcsnk.rgs` as `WINE_REGISTRY` resource.
  - Neutral language resource.
- Dependencies: Wine resource/registration infrastructure.
- Integration role: Enables `DllRegisterServer`/`DllUnregisterServer` to apply handler registrations.
- Risks: If `.rgs` and code diverge, registration succeeds but activation behavior may be wrong.
- Study notes: Minimal wrapper; actual registration content is in `.rgs`.

## `sources/gaming/wine/dlls/mfsrcsnk/mfsrcsnk.rgs`
- Purpose: Registry entries under Media Foundation ByteStreamHandlers.
- Important symbols/config:
  - Maps AVI/WAV/MP3 extensions and MIME types to CLSIDs.
  - Paths under `HKLM\Software\Microsoft\Windows Media Foundation\ByteStreamHandlers`.
- Dependencies: CLSIDs from IDL/factory implementation.
- Integration role: Drives MF source resolver choosing this DLL’s byte-stream handlers.
- Risks:
  - No entries here for ASF/MP4 despite C factories existing; may indicate partial/in-progress registration scope.
  - Incorrect MIME/extension mapping can prevent handler resolution.
- Study notes: Compare this file against `DllGetClassObject` and IDL to detect registration coverage gaps.

## `sources/gaming/wine/dlls/mfsrcsnk/mfsrcsnk.spec`
- Purpose: Export table for Wine DLL.
- Important symbols/config:
  - Private exports: `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
  - Public API export: `MFCreateWAVEMediaSink`.
- Dependencies: Implementations across `factory.c`, registration framework, `wave.c`.
- Integration role: Defines external callable ABI surface.
- Risks: Export/signature drift breaks loader or callers.
- Study notes: Confirms WAV sink creation is intended callable API, not only COM pathway.

## `sources/gaming/wine/dlls/mfsrcsnk/mfsrcsnk_private.h`
- Purpose: Shared internal helpers/types for source/sink factory plumbing and debug formatting.
- Important symbols/config:
  - Declares sink class factories (`wave/mp3/mpeg4`).
  - Inline static class factory and sink-factory COM methods (non-refcounted singleton-style returns).
  - `struct sink_class_factory` dual-interface wrapper.
  - Debug helpers: `debugstr_time`, `debugstr_propvar`.
- Dependencies: MF headers, Wine internal headers (`wine/mfinternal.h`).
- Integration role: Common glue reducing duplication across `wave.c` and `media_sink.c`.
- Risks:
  - Inline faux-refcounting (`AddRef` returns constant) assumes static lifetime; unsafe if reused for dynamic objects.
  - Duplicate include of `mfapi.h` (harmless but noisy).
- Study notes: Critical to understand interface bridging between `IClassFactory` and `IMFSinkClassFactory`.

## `sources/gaming/wine/dlls/mfsrcsnk/wave.c`
- Purpose: Concrete WAV media sink implementation plus WAV sink class factory and `MFCreateWAVEMediaSink`.
- Important symbols/config:
  - `struct wave_sink` implements multiple interfaces: `IMFFinalizableMediaSink`, `IMFMediaEventGenerator`, `IMFClockStateSink`, `IMFStreamSink`, `IMFMediaTypeHandler`.
  - File-writing pipeline: writes RIFF/WAVE header, `fmt ` chunk, `data` chunk, tracks offsets, finalizes sizes in `BeginFinalize`.
  - Stream model fixed to one stream (`id=1`), fixed-stream/rate-less characteristics.
  - Uses critical section + event queues for thread-safe sink/state signaling.
  - Class factory exposes both `IClassFactory` and `IMFSinkClassFactory`.
- Dependencies: MF byte stream writable capability, media type conversion `MFCreateWaveFormatExFromMFMediaType`.
- Integration role: Only fully implemented sink in this module; also bound to CLSID `MFWAVESinkClassFactory` and exported API.
- Risks:
  - Several stream/type-handler methods are stubs (`PlaceMarker`, `Flush`, type negotiation functions).
  - Minimal media type validation (`FIXME` notes) may accept invalid inputs.
  - Finalization is essential to patch RIFF/data lengths; missing finalize can yield malformed output.
- Study notes:
  - Functional path: `MFCreateWAVEMediaSink` -> `ProcessSample` writes payload -> `BeginFinalize` patches header sizes.
  - Clock callbacks mostly emit stream events; rate-change clock callback is unimplemented.

