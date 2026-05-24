# Research: sources/gaming/wine/dlls/evr/evr_classes.idl

Source group: `group-018822-20480a33dc2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/evr/Makefile.in`
- **Purpose:** Build config for Wine’s `evr.dll` (Enhanced Video Renderer stack).
- **Important symbols/config:** `MODULE=evr.dll`, `IMPORTLIB=evr`, `DELAYIMPORTS=mfplat`, `EXTRADLLFLAGS=-Wb,--prefer-native`, sources include `evr.c`, `main.c`, `mixer.c`, `presenter.c`, `sample.c`, `evr_classes.idl`.
- **Dependencies:** DirectShow/MF GUID libs (`mfuuid`, `strmiids`, `dxguid`), COM/Win32 (`ole32`, `oleaut32`, `user32`), graphics/video (`d3d9`, `dxva2`), CRT (`msvcrt`).
- **Integration role:** Defines the module boundary and link-time dependencies for EVR filter + mixer + presenter + sample allocator implementation.
- **Risks:** `--prefer-native` and `mfplat` delay-load can shift behavior based on runtime availability/native overrides.

## FILE: `sources/gaming/wine/dlls/evr/evr.c`
- **Purpose:** Implements the EVR DirectShow renderer filter (`CLSID_EnhancedVideoRenderer`) that bridges stream input to MF mixer/presenter.
- **Important symbols/config:** `struct evr`; flags `EVR_INIT_SERVICES`, `EVR_MIXER_INITED_SERVICES`, `EVR_PRESENTER_INITED_SERVICES`; renderer ops (`evr_connect`, `evr_render`, `evr_disconnect`); service lookup implementation via `IMFTopologyServiceLookup`.
- **Dependencies:** `strmbase_renderer` infra, COM activation (`CoCreateInstance` for `MFVideoMixer9`/`MFVideoPresenter9`), MF transform/presenter/sample allocator, D3D9 surface copying (`MFCopyImage`).
- **Integration role:** Owns mixer/presenter lifecycle, type negotiation, allocator setup, media-sample copy into D3D-backed samples, and stream notifications to mixer/presenter.
- **Risks:** Limited input subtype support (`ARGB32/RGB32/YUY2/NV12`), many stubs/FIXMEs (`IEVRFilterConfig`, `IMediaEventSink`), TODO on substream mapping, and partial error propagation in stream start/stop path.
- **Study notes:** Track lock boundaries around `filter_cs`; follow service init/release symmetry; check allocator uninit when media type clears.

## FILE: `sources/gaming/wine/dlls/evr/evr.spec`
- **Purpose:** Export table for `evr.dll`.
- **Important symbols/config:** Private COM exports (`DllGetClassObject`, registration/unregistration), public MF helper exports, mixed `-import` forwarding and local implementations.
- **Dependencies:** Relies on MF platform exports for several helpers (e.g., `MFCopyImage`, `MFCreateDXSurfaceBuffer`).
- **Integration role:** ABI contract surface used by apps and by internal COM activation paths.
- **Risks:** Multiple `@ stub` exports indicate incomplete API coverage (runtime `E_NOTIMPL`/missing behavior likely for callers).

## FILE: `sources/gaming/wine/dlls/evr/evr_classes.idl`
- **Purpose:** COM class registration metadata.
- **Important symbols/config:** Coclasses `EnhancedVideoRenderer`, `MFVideoMixer9`, `MFVideoPresenter9`; `threading(both)`; fixed CLSIDs.
- **Dependencies:** IDL-generated registration/type metadata consumed by class factory and COM registration.
- **Integration role:** Binds CLSIDs to interfaces used by `DllGetClassObject` and `CoCreateInstance` flows.
- **Risks:** Registration mismatch would break activation for EVR/mixer/presenter chain.

## FILE: `sources/gaming/wine/dlls/evr/evr_private.h`
- **Purpose:** Internal shared declarations for EVR module units.
- **Important symbols/config:** Factory prototypes (`evr_filter_create`, `evr_mixer_create`, `evr_presenter_create`), allocator constructor `create_video_sample_allocator()`, debug helper `debugstr_normalized_rect()`.
- **Dependencies:** DirectShow (`dshow.h`), EVR/MF headers, `wine/strmbase.h`.
- **Integration role:** Cross-file contract tying `main.c` class factory to concrete object constructors.
- **Risks:** Minimal; correctness depends on keeping declarations aligned with implementation signatures.

## FILE: `sources/gaming/wine/dlls/evr/main.c`
- **Purpose:** DLL entry/class-factory layer and small global MF helpers.
- **Important symbols/config:** `object_creation[]` maps CLSIDs to create funcs; `DllGetClassObject`; `MFCreateVideoMixerAndPresenter`; `MFIsFormatYUV`.
- **Dependencies:** COM (`IClassFactory`, `CoCreateInstance`), D3D format constants.
- **Integration role:** Activation hub for the three EVR COM classes and convenience creation path for paired mixer/presenter.
- **Risks:** `classfactory_LockServer` is stubbed behavior; no server lifetime lock semantics beyond refcounts.

## FILE: `sources/gaming/wine/dlls/evr/mixer.c`
- **Purpose:** Full `MFVideoMixer9` implementation as an `IMFTransform` + control/service interfaces backed by DXVA2 video processor.
- **Important symbols/config:** `struct video_mixer`; stream limits (`MAX_MIXER_INPUT_STREAMS`); input/z-order maps; output RT format catalog; D3D manager/processor fields; message handling in `ProcessMessage`; core composition in `video_mixer_render()`/`ProcessOutput()`.
- **Dependencies:** MF transform APIs, DXVA2 processor service/device GUID enumeration, D3D9 device manager handles, renderer event sink (`EC_SAMPLE_NEEDED`).
- **Integration role:** Negotiates input/output media types, creates processor for selected RT format, composites input stream surfaces into output sample surface, requests further input via event sink.
- **Risks:** Many interfaces partially stubbed (`IMFVideoMixerBitmap`, position mapping, quality advise, clock sink methods), substream type handling not implemented, and tight coupling to D3D manager state/device reset flows.
- **Study notes:** Focus on `SetInputType` -> output format collection -> `SetOutputType` processor creation chain; then `ProcessInput/ProcessOutput` gating (`output_rendered`, `is_streaming`, sample-needed notifications).

## FILE: `sources/gaming/wine/dlls/evr/presenter.c`
- **Purpose:** `MFVideoPresenter9` implementation handling scheduling, swapchain presentation, display control, and mixer pull/present loop.
- **Important symbols/config:** Presenter state machine (`INITIAL/SHUT_DOWN/STARTED/STOPPED/PAUSED`), streaming thread + queue, `MFVP_MESSAGE_*` handling, allocator callback path, `IDirect3DDeviceManager9` wrapper exposure.
- **Dependencies:** Mixer via `IMFTopologyServiceLookup`, MF clock correlation for timing, DXVA2 D3D device manager, D3D swapchain for blit/present to window.
- **Integration role:** Receives mixer output notification, allocates output samples, calls mixer `ProcessOutput`, schedules/presents frames according to clock, exposes `IMFVideoDisplayControl` API to host.
- **Risks:** Threading/queue timing complexity, several control/rate/quality APIs stubbed, and repaint/fullscreen/border behavior incomplete.
- **Study notes:** Follow lifecycle `InitServicePointers` -> `INVALIDATEMEDIATYPE` -> `BEGINSTREAMING` -> `PROCESSINPUTNOTIFY`; verify queue/clock wait logic and `last_presented` handling for `GetCurrentImage`.

## FILE: `sources/gaming/wine/dlls/evr/sample.c`
- **Purpose:** Implements EVR sample primitives: video sample allocator, tracked samples, desired sample metadata, and surface-backed media buffer service bridge.
- **Important symbols/config:** `create_video_sample_allocator()`, `MFCreateVideoSampleAllocator()`, `MFCreateVideoSampleFromSurface()`, `struct sample_allocator` free/used lists, global tracking thread (`TRACKM_INVOKE`) for allocator release callbacks, `surface_buffer` exposing `MR_BUFFER_SERVICE`.
- **Dependencies:** MF sample/async interfaces, Wine list utilities, D3D9/DXVA2 surface allocation path via `IDirectXVideoProcessorService`.
- **Integration role:** Supplies reusable GPU-backed samples to EVR filter/presenter/mixer pipeline and notifies allocator owner when samples return.
- **Risks:** Global tracking thread/refcount lifecycle is subtle, several buffer/sample methods are `E_NOTIMPL` (`Lock`, `Unlock`, `GetMaxLength`, contiguous copy paths), and callback invocation path has lock-mode behavioral differences (`lock_notify_release`).
- **Study notes:** Key path is allocator `AllocateSample()` -> tracked callback `Invoke()` -> sample moved from used to free list -> owner `NotifyRelease()`.

