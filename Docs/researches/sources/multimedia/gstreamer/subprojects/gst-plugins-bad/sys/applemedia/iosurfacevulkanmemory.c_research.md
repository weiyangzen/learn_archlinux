# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/applemedia/iosurfacevulkanmemory.c

Source group: `group-024531-1adee338dfdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `avfassetsrc.h`
- **Purpose:** Declares `avfassetsrc`, a dual-pad AVFoundation asset reader/decoder source (`audio` + `video`).
- **Important symbols/config:** `GstAVFAssetSrc`, `GstAVFAssetReader` Objective-C wrapper, media/error/state enums, URI property storage, ARC bridge macros (`__bridge`/`gpointer` pattern).
- **Dependencies:** GStreamer core/base/audio APIs and AVFoundation reader APIs.
- **Integration role:** Public contract between GObject element lifecycle and ObjC `AVAssetReader` operations.
- **Risks:** Mixed C/ObjC ownership is manual despite ARC; state and lock correctness are critical.

### `avfassetsrc.m`
- **Purpose:** Implements `avfassetsrc` element lifecycle, URI handling, track selection, seek, reading tasks, and AVAssetReader-backed buffer production.
- **Important symbols/config:** Pad templates (`audio/x-raw F32LE`, `video/x-raw NV12`), URI protocols (`avf+file`, `ipod-library`), supplemental decoder registration for VP9/AV1, task-driven read loops, flow-combining logic.
- **Dependencies:** `helpers.h`, `coremediabuffer.h`, `vtutil.h`, AVFoundation/CoreMedia, GStreamer pad/task/event/query APIs.
- **Integration role:** Main Apple local-file/media-library decode source bridging AVAssetReader samples into `GstBuffer`.
- **Risks:** Seek restarts reader state aggressively; unsupported negative-rate seek; per-pad task coordination can deadlock/regress if lock order changes; fixed audio caps are a known limitation.

### `avfdeviceprovider.h`
- **Purpose:** Declares AVFoundation device provider and device types for discovery/monitoring.
- **Important symbols/config:** `GstAVFDeviceProvider`, `GstAvfDevice`, `GstAvfDeviceType` (camera vs screen), provider/device registration macros.
- **Dependencies:** `gstdeviceprovider`, `avfvideosrc.h`.
- **Integration role:** Discovery-side API used by GStreamer device monitor and autoselection flows.
- **Risks:** Macro typo-like cast names (`GstAvfDeviceProvider` spelling variants) are fragile for maintenance.

### `avfdeviceprovider.m`
- **Purpose:** Implements device probing and `GstDevice` objects that create/reconfigure `avfvideosrc`.
- **Important symbols/config:** `gst_avf_device_provider_probe`, per-device props (`avf.unique_id`, model/manufacturer), screen enumeration on macOS, `create_element` + `reconfigure_element`.
- **Dependencies:** AVFoundation, AppKit (macOS), helpers and `avfvideosrc` caps helpers.
- **Integration role:** Enumerates capture devices/screens with caps+properties, enabling `gst-device-monitor-1.0` style workflows.
- **Risks:** Probe-only (no start/stop notifications yet), deprecated AVFoundation enumeration API usage, property compatibility across OS versions.

### `avfvideosrc.h`
- **Purpose:** Declares live AVFoundation video source element and helper APIs for caps/screen info.
- **Important symbols/config:** Enums for position/orientation/device-type, `impl` opaque ObjC bridge field, exported helper functions for device/screen caps.
- **Dependencies:** AVFoundation, GStreamer base classes; AppKit conditionally.
- **Integration role:** ABI/API boundary for video capture element used directly and by device provider.
- **Risks:** Public enums are plugin API; behavior changes must preserve compatibility.

### `avfvideosrc.m`
- **Purpose:** Full implementation of camera/screen capture source with caps negotiation, permission handling, timestamps, GL texture path, and stats.
- **Important symbols/config:** `GstAVFVideoSrcImpl`, properties (`unique-id`, orientation, device-type, screen capture/crop, stats), sample queue + lock, GL context helper, allocation/meta negotiation, timestamp derivation from AVF clock.
- **Dependencies:** AVFoundation/CoreMedia/AppKit, GStreamer video/base/gl, `coremediabuffer`, `videotexturecache-gl`, `helpers`.
- **Integration role:** Core live source for Apple capture pipeline; feeds CPU or GL-backed buffers.
- **Risks:** Complex threading (main queue, worker queue, condition locks), permission wait logic, dynamic caps change path, device lock/unlock sequencing, clock math correctness under drift/jitter.

### `avsamplevideosink.h`
- **Purpose:** Declares sink rendering to `AVSampleBufferDisplayLayer`.
- **Important symbols/config:** `layer` bridge pointer, `force-aspect-ratio`, internal pool and render lock/state.
- **Dependencies:** GStreamer video sink APIs + CoreAnimation/AVFoundation/CoreMedia.
- **Integration role:** UIKit/AppKit/CoreAnimation integration sink.
- **Risks:** Main-thread layer lifecycle and cross-thread render coordination.

### `avsamplevideosink.m`
- **Purpose:** Implements AVSampleBufferDisplayLayer-based rendering sink, including caps discovery, buffer pool proposal, and sample enqueueing.
- **Important symbols/config:** Pixel-format mappings, `prepare`/`show_frame`, asynchronous `requestMediaDataWhenReadyOnQueue`, CVPixelBuffer/CMSampleBuffer conversion.
- **Dependencies:** AVFoundation/CoreVideo/CoreMedia + GStreamer video/basesink.
- **Integration role:** Converts incoming raw `GstBuffer` frames into CoreMedia samples for native layer display.
- **Risks:** Manual CF ownership (`CFRelease` of non-owned values appears in caps enumeration path), render lock discipline, renegotiation note (`FIXME` on pool reuse).

### `coremediabuffer.c`
- **Purpose:** Wraps `CMSampleBufferRef` into `GstBuffer` with metadata and memory wrapping/copy fallback.
- **Important symbols/config:** `GstCoreMediaMeta`, `gst_core_media_buffer_new`, block-buffer wrapping, padding-removal copy when video meta unsupported.
- **Dependencies:** `corevideobuffer`, `corevideomemory`, GStreamer video/meta/memory.
- **Integration role:** Shared conversion utility used by AVF sources/sinks.
- **Risks:** Copy fallback can be expensive; unknown pixel formats fail hard; correctness depends on refcounted CoreFoundation ownership.

### `coremediabuffer.h`
- **Purpose:** Public declarations for CoreMedia meta and buffer creation helpers.
- **Important symbols/config:** `GST_CORE_MEDIA_META_API_TYPE`, `GstCoreMediaMeta`, pixel-buffer extraction API.
- **Dependencies:** GStreamer video/meta, CoreMedia, texture cache abstraction.
- **Integration role:** Header contract for modules consuming CoreMedia-backed `GstBuffer`.
- **Risks:** API consumers must honor ownership rules on returned `CVPixelBufferRef`.

### `corevideobuffer.c`
- **Purpose:** Wraps `CVPixelBuffer`/CoreVideo objects into `GstBuffer` + `GstMemory` + video meta, including GL/Vulkan path selection.
- **Important symbols/config:** `GstCoreVideoMeta`, `gst_core_video_wrap_pixel_buffer`, `_create_glmem`, optional MoltenVK path, stride/padding tracking.
- **Dependencies:** `corevideomemory`, GL memory helpers, optional Vulkan helpers.
- **Integration role:** Central zero-copy bridge from Apple pixel buffers into GStreamer memory model.
- **Risks:** Plane/stride assumptions, platform-specific memory backends, unknown OSType handling.

### `corevideobuffer.h`
- **Purpose:** Declarations for CoreVideo meta APIs and wrapping helpers.
- **Important symbols/config:** `GstCoreVideoMeta`, `gst_core_video_buffer_new`, `gst_core_video_info_init_from_pixel_buffer`.
- **Dependencies:** GStreamer video/meta and texture cache abstraction.
- **Integration role:** Shared interface for Apple source/decoder paths to expose CV buffers.
- **Risks:** Cross-module ABI reliance on struct layout and meta API type.

### `corevideomemory.c`
- **Purpose:** Implements custom `GstAllocator` for `CVPixelBuffer` planes with lock-state tracking and map/unmap semantics.
- **Important symbols/config:** `GstAppleCoreVideoPixelBuffer`, lock state machine (`READONLY` vs `READ_WRITE`), allocator registration name `AppleCoreVideoMemory`, wrapped-memory/share ops.
- **Dependencies:** CoreVideo locking APIs, GStreamer allocator/memory base.
- **Integration role:** Foundation for CPU mapping of Apple video buffers across plugin components.
- **Risks:** Lock-count mismatches cause leaked locks; mixed access modes can fail maps; custom allocator lifecycle must initialize once before use.

### `corevideomemory.h`
- **Purpose:** Public types/APIs for Apple CoreVideo memory wrapper and allocator utilities.
- **Important symbols/config:** lock-state enum, `GstAppleCoreVideoMemory`, init/ref/unref/map classification APIs.
- **Dependencies:** GStreamer + CoreVideo.
- **Integration role:** Shared memory contract across GL/Vulkan and buffer wrappers.
- **Risks:** Direct struct exposure means callers can misuse fields if not disciplined.

### `glcontexthelper.c`
- **Purpose:** Helper to obtain/create/reuse GL context/display for an element.
- **Important symbols/config:** `gst_gl_context_helper_ensure_context`, local-context query, fallback context creation with display lock.
- **Dependencies:** GStreamer GL APIs.
- **Integration role:** Used by `avfvideosrc` GL allocation path before creating texture cache.
- **Risks:** Context ownership churn and display lock ordering can affect stability under multi-threaded GL pipelines.

### `glcontexthelper.h`
- **Purpose:** Declares simple context-helper struct and functions.
- **Important symbols/config:** `GstGLContextHelper` fields (`display`, `context`, `other_context`).
- **Dependencies:** GStreamer GL.
- **Integration role:** Lightweight reusable helper API for Applemedia GL components.
- **Risks:** Struct is mutable and not opaque; misuse outside intended lifecycle can leak refs.

### `helpers.h`
- **Purpose:** Common Applemedia compile/runtime helpers and format conversion declarations.
- **Important symbols/config:** compatibility defines (`kCMVideoCodecType_AV1`, `kCMVideoCodecType_VP9`, `kCVPixelFormatType_64RGBALE`), `GST_APPLEMEDIA_HAVE_64RGBALE`, pixel format conversion APIs, plugin one-time init.
- **Dependencies:** GStreamer video + Apple SDK macros.
- **Integration role:** Shared compatibility shim across all Applemedia sources.
- **Risks:** SDK-version conditionals can silently diverge behavior between toolchains.

### `helpers.m`
- **Purpose:** Implements CV pixel format <-> GstVideoFormat mapping and one-time subsystem init.
- **Important symbols/config:** `gst_applemedia_init_once` initializes core video allocator and iOS GL allocator; enables multithread mode on macOS.
- **Dependencies:** Foundation/CoreVideo, `corevideomemory`, optional `iosglmemory`.
- **Integration role:** Global initialization hook used in element register macros.
- **Risks:** `gst_video_format_to_cvpixelformat` asserts on unknown formats; init side effects are process-global.

### `iosassetsrc.h`
- **Purpose:** Declares deprecated iOS AssetsLibrary-backed byte-stream source (`iosassetsrc`).
- **Important symbols/config:** `GstIOSAssetSrc`, `GstAssetsLibrary` sync wrapper, URI/asset/library bridge pointers.
- **Dependencies:** GStreamer base + deprecated `AssetsLibrary` framework.
- **Integration role:** Legacy iOS media-library source (non-AVFoundation-path).
- **Risks:** Deprecated platform API surface; future iOS compatibility risk.

### `iosassetsrc.m`
- **Purpose:** Implements `iosassetsrc` URI source with random-access reads from `ALAssetRepresentation`.
- **Important symbols/config:** URI protocol enforcement (`assets-library://`), seekable `create(offset,length)`, synchronous asset fetch via semaphore.
- **Dependencies:** GStreamer basesrc, `AssetsLibrary`, `helpers`.
- **Integration role:** Legacy file-like source feeding demux/decoder elements.
- **Risks:** Deprecated framework, blocking semaphore design, fragile state restrictions for URI changes.

### `iosglmemory.c`
- **Purpose:** Custom GL memory allocator for iOS path that wraps CoreVideo memory into GL textures.
- **Important symbols/config:** `GstIOSGLMemoryAllocator`, map/unmap dual behavior (`GST_MAP_GL` vs CPU), wrapped constructor `gst_ios_gl_memory_new_wrapped`.
- **Dependencies:** GStreamer GL, `corevideomemory`.
- **Integration role:** Enables zero-copy GL texture flow on iOS/tvOS.
- **Risks:** Lifetime coupling between GL object and CV memory; incorrect notify/unref can leak or use-after-free.

### `iosglmemory.h`
- **Purpose:** Header for iOS GL memory types and allocator APIs.
- **Important symbols/config:** `GstIOSGLMemory`, allocator type/name (`IOSGLMemory`), init/wrapped helpers.
- **Dependencies:** GStreamer GL/video and `corevideomemory`.
- **Integration role:** Compile-time/API bridge for iOS GL-backed video memory.
- **Risks:** API consumers must obey readonly semantics and ownership callbacks.

### `iosurfaceglmemory.c`
- **Purpose:** macOS IOSurface-backed GL memory allocator with texture binding via `CGLTexImageIOSurface2D`.
- **Important symbols/config:** allocator type `IOSurfaceGLMemory`, map read-only CPU path, async context-thread surface rebinding API.
- **Dependencies:** IOSurface, CGL/OpenGL, GStreamer GL.
- **Integration role:** Zero-copy macOS GL path for CVPixelBuffer/IOSurface-backed frames.
- **Risks:** OpenGL/CGL legacy stack, surface use-count correctness, GL context-thread requirements.

### `iosurfaceglmemory.h`
- **Purpose:** Public API for IOSurface GL memory wrapper and allocator.
- **Important symbols/config:** `GstIOSurfaceGLMemory`, init/wrapped/set-surface helpers.
- **Dependencies:** IOSurface + GStreamer GL/video.
- **Integration role:** Interface consumed by core video wrapping and texture cache code.
- **Risks:** External callers can misuse `set_surface` timing relative to GL context lifecycle.

### `iosurfacevulkanmemory.c`
- **Purpose:** IOSurface-backed Vulkan image memory allocator for MoltenVK interop.
- **Important symbols/config:** allocator type `IOSurfaceVulkanMemory`, image creation/import structs (`VkImportMetalTextureInfoEXT`), IOSurface lock map/unmap, use-count management.
- **Dependencies:** GStreamer Vulkan, MoltenVK/Metal Vulkan extension, IOSurface.
- **Integration role:** Optional Vulkan zero-copy path when applemedia is built with Vulkan/MoltenVK.
- **Risks:** Extension/platform compatibility, strict image-extent/format matching, complex error paths and resource teardown.

### `iosurfacevulkanmemory.h`
- **Purpose:** Public declarations for IOSurface Vulkan memory allocator and wrapped-memory constructor.
- **Important symbols/config:** `GstIOSurfaceVulkanMemory`, allocator name/type, wrapper API including Metal texture handle.
- **Dependencies:** IOSurface + GStreamer Vulkan/video.
- **Integration role:** Header contract for optional Vulkan texture-cache components.
- **Risks:** ABI tied to Vulkan memory structures and Apple platform headers.

### `meson.build`
- **Purpose:** Build orchestration for `gstapplemedia` plugin sources, platform gating, framework deps, and optional Vulkan/MoltenVK integration.
- **Important symbols/config:** source groups (`applemedia_sources`, `avcapturedevice_sources`, `ios_deprecated_sources`, `vulkan_sources`), compile defs (`GST_USE_UNSTABLE_API`, symbol renames), ARC requirement, Xcode version guard (`>= 12.4`), subsystem-specific deps, conditional `-DAPPLEMEDIA_MOLTENVK`.
- **Dependencies:** AVFoundation/CoreMedia/CoreVideo/CoreFoundation, Cocoa/OpenGL/IOSurface on macOS, Foundation/AssetsLibrary on iOS, optional VideoToolbox and MoltenVK/Vulkan/Metal.
- **Integration role:** Determines which Applemedia capabilities are built per target OS/toolchain.
- **Risks:** Many conditional branches increase configuration drift risk; deprecated iOS AssetsLibrary still conditionally included; optional Vulkan path can fail silently if partial deps are missing.

### Cross-file study notes
- **Core architectural split:** AVFoundation element implementations (`avfvideosrc`, `avfassetsrc`, `avsamplebufferlayersink`) rely on shared buffer/memory bridge (`coremedia*`, `corevideo*`) plus platform GPU allocators (`iosglmemory`, `iosurface*`).
- **Primary risk themes:** C/ObjC ARC bridging, cross-thread session/render operations, and memory ownership across CoreFoundation/GStreamer boundary.
- **Suggested reading order:** `helpers.*` -> `corevideomemory.*` -> `corevideobuffer.*` -> `coremediabuffer.*` -> `avfvideosrc.*` -> `avfassetsrc.*` -> sink/provider files -> platform GL/Vulkan allocators -> `meson.build`.

