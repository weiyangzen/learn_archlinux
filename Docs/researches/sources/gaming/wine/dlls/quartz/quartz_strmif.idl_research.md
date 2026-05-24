# Research: sources/gaming/wine/dlls/quartz/quartz_strmif.idl

Source group: `group-019355-52896959786d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/quartz/memallocator.c`
- **Purpose:** Implements DirectShow-style `IMemAllocator` plus `IMediaSample2` objects used by Quartz filters for buffer lifecycle, timing flags, and media type metadata.
- **Important symbols/config:** `BaseMemAllocator` (core state machine), `StdMemAllocator` (VirtualAlloc-backed concrete allocator), `StdMediaSample2` (sample object), callback hooks (`fnAlloc`, `fnFree`, etc.), semaphore-based wait queue (`hSemWaiting`), lists (`free_list`, `used_list`), commit/decommit flags.
- **Dependencies:** Win32 sync/memory APIs (`CreateSemaphoreW`, `WaitForSingleObject`, `VirtualAlloc`), DirectShow/VFW structures (`ALLOCATOR_PROPERTIES`, `AM_SAMPLE2_PROPERTIES`), Wine list/debug helpers.
- **Integration role:** Shared allocator backend for filters/pins needing `IMemAllocator`; `mem_allocator_create()` exposes COM class object behavior used by factory/class registration path.
- **Risks:** Known TODOs/FIXMEs around alignment correctness and verifying sample/list ownership; potential race sensitivity around decommit + waiting threads; `StdMemAllocator_Alloc()` does not check `StdMediaSample2_Construct()` failure.
- **Study notes:** State transitions are critical: `SetProperties -> Commit -> GetBuffer/ReleaseBuffer -> Decommit`. Sample `Release()` returns buffers to allocator and clears mutable flags/media type each cycle.

## `sources/gaming/wine/dlls/quartz/parser.c`
- **Purpose:** Thin factory wrappers for parser/splitter COM objects.
- **Important symbols/config:** `avi_splitter_create()`, `mpeg1_splitter_create()`, `wave_parser_create()`; each calls `CoCreateInstance()` on WineGStreamer-specific CLSIDs.
- **Dependencies:** COM runtime, internal parser CLSIDs (not standard Quartz CLSIDs).
- **Integration role:** Bridges Quartz class creation APIs to backend parser implementations (likely in another module/component).
- **Risks:** Hard dependency on those CLSIDs being registered/available; failure path is straight COM error propagation.
- **Study notes:** This file contains no parsing logic; it is wiring glue only.

## `sources/gaming/wine/dlls/quartz/passthrough.c`
- **Purpose:** Implements seeking passthrough object exposing `IMediaSeeking`/`IMediaPosition`/`ISeekingPassThru`.
- **Important symbols/config:** `struct seeking_passthrough`, inner `IUnknown` with optional outer aggregation (`outer_unk`), `strmbase_passthrough_init/cleanup`.
- **Dependencies:** `wine/strmbase` passthrough helper framework and COM refcounting.
- **Integration role:** Reusable helper for filters that forward seeking calls to connected pins/graph.
- **Risks:** Limited interface surface (returns `E_NOINTERFACE` for others); behavior correctness depends on `strmbase_passthrough` internals.
- **Study notes:** Classic COM aggregation pattern: returned object is inner unknown, operational interfaces come from embedded `strmbase_passthrough`.

## `sources/gaming/wine/dlls/quartz/quartz.rc`
- **Purpose:** Resource script registering Quartz registry script as a Wine registry resource.
- **Important symbols/config:** `1 WINE_REGISTRY quartz.rgs`.
- **Dependencies:** Wine build/resource tooling.
- **Integration role:** Ensures media type/filter registry entries are installed with the DLL.
- **Risks:** If resource integration fails, filter autoload/media sniffing can break.
- **Study notes:** Minimal but essential packaging linkage to `quartz.rgs`.

## `sources/gaming/wine/dlls/quartz/quartz.rgs`
- **Purpose:** Registry script defining media type/subtype sniffing patterns and source filter mappings.
- **Important symbols/config:** `HKCR\Media Type\{major}\{subtype}` byte-pattern signatures; extension mapping example for `.mp3`; `Source Filter` often points to Async Reader CLSID `{e436ebb5-...}`.
- **Dependencies:** COM class registration + DirectShow media type GUID conventions.
- **Integration role:** Used by graph building to infer source filter/media subtype from file content or extension.
- **Risks:** Signature mismatches can mis-detect formats; coverage is partial/legacy; registry precedence conflicts can alter behavior.
- **Study notes:** Pattern strings encode offsets/masks/magic bytes; useful when debugging “wrong splitter selected” issues.

## `sources/gaming/wine/dlls/quartz/quartz.spec`
- **Purpose:** Export table for Quartz DLL ABI.
- **Important symbols/config:** Public exports like `AMGetErrorTextA/W`, `AmpFactorToDB`, `DBToAmpFactor`; private COM entry points (`DllGetClassObject`, `DllRegisterServer`, etc.); stub `GetProxyDllInfo`.
- **Dependencies:** Wine loader/spec system and matching implementation units.
- **Integration role:** Defines callable DLL surface for apps and COM infrastructure.
- **Risks:** Stubbed export may break callers expecting proxy metadata.
- **Study notes:** Good quick map of externally visible API vs internal-only exports.

## `sources/gaming/wine/dlls/quartz/quartz_private.h`
- **Purpose:** Internal Quartz-wide header: shared includes, utility macros, factory prototypes, and video window contract.
- **Important symbols/config:** `DECLARE_CRITICAL_SECTION`, media-time conversion macros, all `*_create()` factory declarations, `video_window` struct + `video_window_ops`, large set of `BaseControlWindowImpl_*` declarations.
- **Dependencies:** Win32 headers, DirectShow headers, Wine `strmbase` and list/debug utilities.
- **Integration role:** Central coupling point between filters/renderers and shared window/control infrastructure.
- **Risks:** High fan-out header; API drift here affects many compilation units.
- **Study notes:** Understanding `video_window` + `BaseControlWindowImpl_*` is key for renderer UI behavior across `videorenderer`, `vmr7`, `vmr9`.

## `sources/gaming/wine/dlls/quartz/quartz_strmif.idl`
- **Purpose:** IDL declarations for Quartz COM coclasses and proxy registration metadata.
- **Important symbols/config:** Coclasses for `FilterGraph`, `MemoryAllocator`, `SeekingPassThru`, renderers/splitters/codecs (VMR7/VMR9, AVI/MPEG/WAVE, etc.); `#pragma makedep proxy/register`.
- **Dependencies:** `strmif.idl`, MIDL/Wine IDL toolchain, class factory implementations.
- **Integration role:** Defines COM identity (CLSIDs/threading/interface defaults) used by registration and activation.
- **Risks:** Mismatch between IDL coclass declarations and actual factories causes activation/runtime failures.
- **Study notes:** Acts as canonical class inventory for Quartz module capabilities.

## `sources/gaming/wine/dlls/quartz/systemclock.c`
- **Purpose:** `IReferenceClock` implementation with advise scheduling for events/semaphores.
- **Important symbols/config:** `system_clock` object, `advise_sink` list entries, worker thread `SystemClockAdviseThread`, `add_sink()`, `cookie_counter`.
- **Dependencies:** Win32 timing/sync (`timeGetTime`, condition variables, semaphores/events, thread APIs), Wine list utilities.
- **Integration role:** Provides graph clocking and timed callbacks for streaming synchronization.
- **Risks:** Uses `timeGetTime()` (millisecond granularity, wrap behavior); clock thread lifecycle and sink removal concurrency are delicate.
- **Study notes:** `GetTime()` returns `S_FALSE` if two consecutive reads match; periodic advises release semaphore by number of elapsed periods to catch up.

## `sources/gaming/wine/dlls/quartz/videorenderer.c`
- **Purpose:** Legacy video renderer filter using GDI (`StretchDIBits`) with `IVideoWindow`/`IBasicVideo` support.
- **Important symbols/config:** `struct video_renderer`, `video_renderer_render()`, media accept policy (RGB formats only), fullscreen toggling via `VideoWindow_put_FullScreenMode()`, `IOverlay` exposure (mostly stubs).
- **Dependencies:** `strmbase_renderer`, Win32 windowing/GDI, DirectShow sample APIs.
- **Integration role:** Fallback/basic renderer; `video_renderer_default_create()` prefers VMR7 and falls back to this.
- **Risks:** Many overlay methods are `E_NOTIMPL`; fullscreen path marked `FIXME`; software blit path may be slow and format-limited.
- **Study notes:** `GetCurrentImage()` only valid while paused and when a current sample exists.

## `sources/gaming/wine/dlls/quartz/vmr7.c`
- **Purpose:** VMR7 filter implementation (DirectDraw-based), including render/windowless/renderless modes and multiple COM control interfaces.
- **Important symbols/config:** `struct vmr7`, renderer ops (`vmr_render`, `vmr_query_accept`, connect/disconnect), mode control via `IVMRFilterConfig`, allocator/presenter handoff via `IVMRSurfaceAllocatorNotify`, monitor/windowless controls, `IAMVideoAccelerator` + `IOverlay` interfaces (mostly stubs).
- **Dependencies:** `strmbase_renderer`, DirectDraw7, VMR7 interfaces, `video_window` helpers.
- **Integration role:** Primary modern renderer path before VMR9; used by default renderer selection logic.
- **Risks:** Large unimplemented surface (many `E_NOTIMPL` methods), mode/state transitions are strict (`VFW_E_WRONG_STATE`), manual surface copy logic for various pixel formats can be fragile.
- **Study notes:** Render path locks DirectDraw surface and copies planes (NV12/YV12/RGB). Allocation strategy depends on rendering mode and clipping window setup.

## `sources/gaming/wine/dlls/quartz/vmr7_presenter.c`
- **Purpose:** Default allocator-presenter for VMR7 (`IVMRSurfaceAllocator` + `IVMRImagePresenter` + partial `IVMRWindowlessControl`).
- **Important symbols/config:** `struct vmr7_presenter`, DirectDraw primary/frontbuffer management, `surface_allocator_AllocateSurface()`, `image_presenter_PresentImage()` blit to primary.
- **Dependencies:** DirectDraw7 device/surface APIs, VMR7 notify contract.
- **Integration role:** Instantiated by `vmr7` in windowed/windowless modes when app does not provide custom allocator-presenter.
- **Risks:** Start/stop presenting and many windowless methods are stubs; limited RGB bit-depth handling (notably 32-bit path); potential lifetime assumptions on `notify`.
- **Study notes:** `AdviseNotify()` immediately calls `SetDDrawDevice`; frontbuffer created as flipping chain with backbuffers.

## `sources/gaming/wine/dlls/quartz/vmr9.c`
- **Purpose:** VMR9 filter implementation (Direct3D9), with internal default presenter (`IVMRImagePresenter9`/`IVMRSurfaceAllocator9`) and broad control interface surface.
- **Important symbols/config:** `struct quartz_vmr`, renderer ops (`vmr_render`, allocate/deallocate surfaces), mode/config interfaces (`IVMRFilterConfig9`, `IVMRWindowlessControl9`, `IVMRSurfaceAllocatorNotify9`, mixer/aspect/monitor controls), special separate refcount for `IVMRSurfaceAllocatorNotify9`.
- **Dependencies:** D3D9 (`LoadLibraryA("d3d9.dll")`, `IDirect3D9/Device9/Surface9`), DirectShow/VMR9 contracts, `strmbase_renderer`.
- **Integration role:** Higher-end renderer path supporting more formats and modern composition semantics than legacy renderer/VMR7.
- **Risks:** Many APIs still stubs (`mixer bitmap/control`, COPP, video accelerator, border/current image in windowless); complex lifetime interplay (explicit workaround for Devil May Cry 3 reference behavior); device-loss/reinit paths only partial.
- **Study notes:** Surface allocation chooses texture/offscreen based on subtype map; presenter letterboxes when `aspect_mode == VMR9ARMode_LetterBox`; render path handles planar YUV and pitch mismatch carefully.

