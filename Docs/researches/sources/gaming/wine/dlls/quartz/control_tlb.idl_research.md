# Research: sources/gaming/wine/dlls/quartz/control_tlb.idl

Source group: `group-019353-1ed7ae4b9bdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/quartz/Makefile.in`
- **Purpose:** Build script for `quartz.dll` (Wine DirectShow/Quartz implementation), declaring module metadata, source list, and linkage.
- **Important symbols/config:** `MODULE=quartz.dll`, `IMPORTLIB=quartz`, broad `IMPORTS` set (DirectShow base + Win32/COM/audio/video libs), `DELAYIMPORTS=ddraw`, version fields, `VER_OLESELFREGISTER=1`, and `dlldata_EXTRADEFS` for proxy/stub registration.
- **Dependencies:** `strmbase`, `strmiids`, `dsound`, `msacm32`, `msvfw32`, COM/OLE/RPC/user/gdi/winmm runtime DLLs.
- **Integration role:** Central compilation unit wiring multiple filter implementations (`filesource`, `avidec`, `acmwrapper`, renderers, graph logic, parsers, VMR).
- **Risks:** Large static import surface means ABI/behavior drift in any dependency can affect filter graph behavior; delay-load `ddraw` implies runtime path differences for features that need it.
- **Study notes:** Map each listed source to CLSID registration paths and runtime graph-building paths (`filtermapper.c`, `main.c`) for end-to-end behavior.

## `sources/gaming/wine/dlls/quartz/acmwrapper.c`
- **Purpose:** Transform filter wrapping ACM codecs to decode compressed audio into PCM in streaming graphs.
- **Important symbols/config:** `struct acm_wrapper`; sink/source pin ops; `acmStreamOpen/Convert/PrepareHeader`; `lasttime_real/lasttime_sent` timestamp continuity logic; source `IQualityControl`; seeking passthrough.
- **Dependencies:** `msacm` (`HACMSTREAM`, `ACMSTREAMHEADER`), DirectShow `IMediaSample`/`IMemAllocator`/`IMemInputPin`, `strmbase_*` helpers.
- **Integration role:** Accepts compressed audio subtype (non-PCM), advertises PCM output, forwards converted samples downstream with adjusted sample/media times.
- **Risks:** `sink_query_accept` is permissive (`S_OK` always) while real checks happen at connect; conversion loop relies on codec reporting `cbSrcLengthUsed` correctly; timestamp interpolation can degrade A/V sync for unusual packetization.
- **Study notes:** Verify behavior with discontinuities/preroll and multi-packet output; compare with native Quartz around `MMSYSERR_MOREDATA` handling and late-quality propagation.

## `sources/gaming/wine/dlls/quartz/avidec.c`
- **Purpose:** AVI video decompressor filter wrapping Video for Windows (VfW) codecs (`IC*` API).
- **Important symbols/config:** `struct avi_decompressor`; `ICLocate`, `ICDecompress*`, `ICM_DECOMPRESSEX*`; media-type enumeration table (`CLJR/UYVY/YUY2/RGB*`); `late_cs` + `late` for quality-driven drop/hurry logic.
- **Dependencies:** VfW (`vfw.h`), DirectShow base/pins/samples, VIDEOINFO(2) format structs, `strmbase` framework.
- **Integration role:** Input compressed video -> output decoded frames; renegotiates output format and restarts decompression if dynamic format changes occur.
- **Risks:** Concurrency is delicate (`Notify` can come from foreign thread); dynamic media-type change path tears down/restarts codec state midstream; limited accepted output format probing may miss some codec-native formats.
- **Study notes:** Validate `needs_decompressex()` rectangle path with cropped/scaled streams and confirm drop-policy parity with native for late frames.

## `sources/gaming/wine/dlls/quartz/control_tlb.idl`
- **Purpose:** Typelib build unit for Quartz control interfaces.
- **Important symbols/config:** `#pragma makedep regtypelib`; includes `control.idl`.
- **Dependencies:** MIDL/typelib generation pipeline and registration machinery.
- **Integration role:** Ensures COM automation/type info for control interfaces is generated/registered with the DLL.
- **Risks:** Minimal code risk; correctness depends on `control.idl` definitions and typelib registration during build/install.
- **Study notes:** Cross-check generated TLB IDs and interface versions against `strmbase_get_typeinfo()` callers.

## `sources/gaming/wine/dlls/quartz/decoder.c`
- **Purpose:** Thin factory bridge to external WineGStreamer-style MPEG decoder COM classes.
- **Important symbols/config:** `mpeg_audio_codec_create()`, `mpeg_video_codec_create()`, hardcoded CLSIDs, `CoCreateInstance(..., CLSCTX_INPROC_SERVER, IID_IUnknown)`.
- **Dependencies:** COM class registration for the two decoder CLSIDs.
- **Integration role:** Quartz can instantiate MPEG decoders without embedding decode logic directly in this DLL.
- **Risks:** Hard dependency on those CLSIDs being registered/available; failure mode is direct `CoCreateInstance` error with no fallback here.
- **Study notes:** Track where these factories are selected (likely mapper/graph-building code) and what fallback chain exists if instantiation fails.

## `sources/gaming/wine/dlls/quartz/dsoundrender.c`
- **Purpose:** DirectSound audio renderer filter implementing sink rendering, clock interaction, and audio control interfaces.
- **Important symbols/config:** `struct dsound_render`; render queue/thread (`render_cs`, `render_cv`, `queued_samples`); `flush_event`/`state_event`; buffer position math (`time_from_pos`, `pos_from_time`, `get_write_pos`); `IBasicAudio`, `IAMDirectSound`, `IQualityControl`.
- **Dependencies:** DirectSound8/DS buffer APIs, DirectShow graph/event interfaces, `system_clock_create`, `strmbase`.
- **Integration role:** Terminal audio renderer in graph; consumes audio samples, schedules writes into looping DS buffer, sends `EC_COMPLETE`, supports pause/run/flush transitions.
- **Risks:** Complex threading/state interactions (EOS + flush + thread restart); several `IAMDirectSound`/`IQualityControl` methods are stubs (`E_NOTIMPL`); underrun handling logs `FIXME` and may affect playback smoothness.
- **Study notes:** Focus review on synchronization between stream state changes and render thread lifecycle, plus correctness of late/early sample positioning heuristics.

## `sources/gaming/wine/dlls/quartz/filesource.c`
- **Purpose:** Async file source filter implementing `IFileSourceFilter` + `IAsyncReader` over overlapped file I/O.
- **Important symbols/config:** `struct async_reader`; default `MEDIATYPE_Stream`; registry-based `get_media_type()` detection; request ring (`struct request` + `OVERLAPPED` events); completion-port IO thread; flush protocol (`BeginFlush/EndFlush`).
- **Dependencies:** Win32 file APIs (`CreateFileW`, `ReadFile`, `GetOverlappedResult`, `CancelIoEx`), I/O completion port, registry (`HKCR\Media Type`), DirectShow allocator/sample contracts.
- **Integration role:** Typical upstream source feeding parsers/splitters with async pull-style reads and optional media-type inference from extension/content signatures.
- **Risks:** Media-type detection logic is registry-dependent and easy to misconfigure; async request bookkeeping assumes `max_requests` slot availability; subtle acceptance logic in `source_query_accept()` is permissive and may allow weak subtype matching.
- **Study notes:** Check media-type detection return semantics and subtype matching behavior against native; verify flush cancellation behavior under high outstanding-I/O pressure.

