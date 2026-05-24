# Research: sources/gaming/wine/dlls/mfplat/mfplat_private.h

Source group: `group-019016-0714e56ef7f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mfplat/Makefile.in`

- **Purpose:** Build config for `mfplat.dll` in Wine’s MF (Media Foundation) layer.
- **Important symbols/configuration:** `MODULE=mfplat.dll`, `IMPORTLIB=mfplat`, `EXTRADLLFLAGS=-Wb,--prefer-native`, source list (`buffer.c`, `main.c`, `mediatype.c`, `queue.c`, `sample.c`).
- **Dependencies:** Static imports: `advapi32`, `ole32`, `dmoguids`, `mfuuid`, `propsys`, `rtworkq`, `kernelbase`; delay import: `bcrypt`.
- **Integration role:** Defines link-time coupling between mfplat implementation and Windows/Wine runtime DLLs; pulls in RT work queue APIs via `rtworkq`.
- **Risks:** `--prefer-native` may change behavior depending on host/native availability; missing implementations in listed sources can still build but export stubs at runtime.
- **Study notes:** Use this file first to map module boundaries and external DLL contracts.

---

## FILE: `sources/gaming/wine/dlls/mfplat/buffer.c`

- **Purpose:** Core Media Foundation buffer implementation: memory buffers, 2D buffers, D3D9 surface buffers, DXGI/D3D11 surface buffers, and legacy `IMediaBuffer` wrapping.
- **Important symbols/configuration:**
  - `struct buffer` with multiple COM interfaces: `IMFMediaBuffer`, `IMF2DBuffer2`, `IMFDXGIBuffer`, `IMFGetService`.
  - Constructors: `MFCreateMemoryBuffer`, `MFCreateAlignedMemoryBuffer`, `MFCreate2DMediaBuffer`, `MFCreateDXSurfaceBuffer`, `MFCreateDXGISurfaceBuffer`, `MFCreateMediaBufferFromMediaType`.
  - Format helpers: `get_2d_buffer_copy_func()`, plane/stride logic, `copy_image_*` variants for IMC/NV12/P010 families.
  - Legacy bridge: `MFCreateLegacyMediaBufferOnMFMediaBuffer` exposes `IMediaBuffer`/`IMFSample` compatibility wrappers.
- **Dependencies:** `mfplat_private.h` attribute helpers, `rtworkq.h` types, `d3d9.h`, `d3d11.h`, `evr.h`, MF APIs (`MFCopyImage`, `MFGetPlaneSize`, `MFMapDXGIFormatToDX9Format`).
- **Integration role:** Adapter layer between MF consumers/producers and raw CPU memory or GPU-backed surfaces; central for decode/render pipelines and interop with EVR/DX.
- **Risks:**
  - Lock/unlock state is complex; mixed `IMFMediaBuffer` and `IMF2DBuffer2` usage can hit `MF_E_INVALIDREQUEST`/`MF_E_UNEXPECTED`.
  - `memory_2d_buffer_ContiguousCopyTo()` always returns `S_OK` even when lock/copy path can fail (error propagation risk).
  - `bottom_up` parameter is ignored in D3D9/DXGI surface constructors.
  - Some `IMFGetService` paths are `E_NOTIMPL`, reducing compatibility.
- **Study notes:** Trace by backend (`memory` vs `d3d9` vs `dxgi`) and by interface vtable; lock semantics and copy direction are the highest-value review areas.

---

## FILE: `sources/gaming/wine/dlls/mfplat/mediatype.c`

- **Purpose:** Media type object model and conversion utilities across MF, DirectShow (`AM_MEDIA_TYPE`), `WAVEFORMATEX`, `MFVIDEOFORMAT`, plus stream/presentation descriptor implementations.
- **Important symbols/configuration:**
  - COM objects: `media_type`, `stream_desc`, `presentation_desc`.
  - Constructors/APIs: `MFCreateMediaType`, `MFCreateStreamDescriptor`, `MFCreatePresentationDescriptor`, `MFCreateVideoMediaType`, `MFCreateAudioMediaType`.
  - Conversion APIs: `MFCreateWaveFormatExFromMFMediaType`, `MFInitMediaTypeFromWaveFormatEx`, `MFInitAMMediaTypeFromMFMediaType`, `MFInitMediaTypeFromAMMediaType`, `MFCreateMFVideoFormatFromMFMediaType`, `MFInitMediaTypeFromMFVideoFormat`.
  - Format math/mapping: stride/image-size helpers, known framerate tables, DXGI<->DX9 format maps.
- **Dependencies:** `mfplat_private.h` attributes store, many media headers (`dxva`, `strmif`, `dvdmedia`, `ksmedia`, `amvideo`, `wmsdkidl`), COM memory APIs.
- **Integration role:** Canonical translation hub between MF-native metadata and legacy graph/filter representations; used broadly by transforms, sources, sinks, and allocators.
- **Risks:**
  - Multiple `FIXME`/`E_NOTIMPL` paths (e.g., `MFCreateVideoMediaTypeFromVideoInfoHeader2`, some interlace cases).
  - `presentation_descriptor_Clone()` does not check `presentation_descriptor_init()` return before proceeding.
  - Several APIs assume non-null output pointers and rely on caller discipline; argument validation is uneven.
  - Media-type equality intentionally ignores some attrs (e.g., frame rate range min/max, user-data handling nuances), which can surprise strict comparers.
- **Study notes:** Split understanding into three tracks: attribute-backed COM wrappers, format conversion pipelines, and descriptor graph (stream/presentation). The conversion functions are the compatibility-critical core.

---

## FILE: `sources/gaming/wine/dlls/mfplat/mfplat.spec`

- **Purpose:** Export table for `mfplat.dll`; defines which symbols are implemented, forwarded, or stubbed.
- **Important symbols/configuration:**
  - Many implemented stdcall exports map to local C functions in this module.
  - Large set forwarded to `rtworkq` (`Rtwq*`) for async/work-queue behavior.
  - Numerous `@ stub` entries indicate intentionally unimplemented APIs.
- **Dependencies:** Export ABI ties to Wine loader and to `rtworkq` DLL; signatures must match Windows expectations.
- **Integration role:** Runtime contract surface of `mfplat`; governs what apps can dynamically link and what behavior they get.
- **Risks:**
  - Stubbed functions can cause runtime feature gaps even when module loads successfully.
  - Signature/forward mismatches would be ABI-critical regressions.
- **Study notes:** Use spec as a coverage map: compare exported API set against implemented sources to identify missing functionality hotspots.

---

## FILE: `sources/gaming/wine/dlls/mfplat/mfplat_private.h`

- **Purpose:** Internal shared header for mfplat components, especially attribute-store abstraction and utility helpers.
- **Important symbols/configuration:**
  - `struct attributes` and `struct attribute` define the internal MF attribute container.
  - Declares full `attributes_*` API surface used by media types/descriptors/buffers.
  - Utility inlines: `mf_array_reserve()`, `debugstr_propvar()`, `mf_debugstr_fourcc()`, `debugstr_time()`.
  - Declares `mf_format_get_stride()` for cross-file stride calculations.
- **Dependencies:** MF/COM headers (`mfapi`, `mfidl`, `mferror`), D3D9 types, Wine debug helpers.
- **Integration role:** Common contract ensuring consistent attribute semantics and debug formatting across mfplat source files.
- **Risks:** Header-level inline helpers are widely reused; subtle behavior changes here propagate module-wide.
- **Study notes:** Treat this as the internal API index; follow these declarations to find true implementations and locking behavior.

---

## FILE: `sources/gaming/wine/dlls/mfplat/queue.c`

- **Purpose:** Thin wrapper layer exposing MF work-queue APIs on top of Wine’s `rtworkq` subsystem.
- **Important symbols/configuration:**
  - Queue creation/submission: `MFAllocateWorkQueue`, `MFPutWorkItem`, `MFPutWorkItem2`, `MFPutWorkItemEx`, `MFPutWorkItemEx2`.
  - Scheduling/callback: `MFScheduleWorkItem`, `MFInvokeCallback`.
  - Misc: `MFGetTimerPeriodicity` returns fixed `10`.
  - Registration helper: `MFBeginRegisterWorkQueueWithMMCSS` forwards to `RtwqBeginRegisterWorkQueueWithMMCSS`.
- **Dependencies:** `rtworkq.h` (`Rtwq*`, `IRtwqAsyncResult`, `IRtwqAsyncCallback`), `mfplat_private.h` for diagnostics.
- **Integration role:** Keeps MF async API behavior aligned with a shared runtime queue engine; minimizes duplicate scheduling logic inside mfplat.
- **Risks:** Mostly pass-through, so behavior depends heavily on `rtworkq`; any callback interface mismatch can fail at runtime.
- **Study notes:** Debug async issues by following this file into `rtworkq` implementations; local logic is intentionally minimal.

