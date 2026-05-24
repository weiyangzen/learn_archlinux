# Research: sources/multimedia/libcamera/src/android/frame_buffer_allocator.h

Source group: `group-025373-9de2e5f28422`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/android/camera3_hal.cpp`
- **Purpose:** Exposes Android HAL module entry points (`HAL_MODULE_INFO_SYM`) and bridges top-level camera module callbacks to `CameraHalManager`.
- **Important symbols/config:** `hal_init()`, `hal_dev_open()`, `hal_get_number_of_cameras()`, API version `CAMERA_MODULE_API_VERSION_2_4`; legacy/torch are stubbed with `-ENOSYS`.
- **Dependencies/integration:** Depends on Android HAL C structs and `CameraHalManager` singleton; returns `camera3_device_t` via `CameraDevice`.
- **Risks/study notes:** `atoi(name)` has weak validation; open maps `-EBUSY` to `-EUSERS` for framework behavior compatibility.

### FILE: `sources/multimedia/libcamera/src/android/camera_buffer.h`
- **Purpose:** Abstracts Android `buffer_handle_t` into plane-based accessors used by post-processors/HAL buffer handling.
- **Important symbols/config:** `CameraBuffer` API (`plane/stride/offset/size/jpegBufferSize`) and `PUBLIC_CAMERA_BUFFER_IMPLEMENTATION` macro for platform-specific private impl wiring.
- **Dependencies/integration:** Uses `Extensible` pimpl, `libcamera::PixelFormat`, `Size`, `Span`; consumed by `camera_device`, `camera_stream`, JPEG/YUV paths.
- **Risks/study notes:** Behavior is implementation-dependent via hidden `Private`; correctness hinges on per-platform mapping of gralloc handle layout.

### FILE: `sources/multimedia/libcamera/src/android/camera_capabilities.cpp`
- **Purpose:** Builds Android static metadata, stream format/size maps, camera capability set, hardware level, and request templates from libcamera controls/properties.
- **Important symbols/config:** `camera3FormatsMap`, `camera3Resolutions`, `initializeStreamConfigurations()`, `initializeStaticMetadata()`, `computeCapabilities()`, `requestTemplate*()`.
- **Dependencies/integration:** Heavy use of Android camera metadata tags plus libcamera controls/properties/formats; feeds `CameraDevice::getStaticMetadata()` and default request settings.
- **Risks:** Many TODO-based partial implementations force LIMITED-level behavior; hardcoded policy choices (30 FPS cap, focal/aperture defaults, max faces=10, JPEG buffer formula) may mismatch hardware.
- **Notable code issue:** vector overload of `setMetadata()` pre-sizes then `push_back`s, producing extra default-initialized elements; likely metadata value corruption.
- **Study notes:** Key file for CTS behavior and framework compatibility; review sync latency, FPS-range generation, RAW gating, and JPEG stall/duration modeling first.

### FILE: `sources/multimedia/libcamera/src/android/camera_capabilities.h`
- **Purpose:** Declares capability manager state and APIs for static metadata, format translation, and request templates.
- **Important symbols/config:** `Camera3StreamConfiguration`, `formatsMap_`, `streamConfigurations_`, `capabilities_`, `hwLevel_`, metadata key sets.
- **Dependencies/integration:** Owned by `CameraDevice`; bridges libcamera camera object to Android metadata contract.
- **Risks/study notes:** Central stateful object; initialization ordering (`initializeStreamConfigurations` before `initializeStaticMetadata`) is critical.

### FILE: `sources/multimedia/libcamera/src/android/camera_device.cpp`
- **Purpose:** Core HALv3 device implementation: initialize/open/close/flush, stream configuration, request queuing, completion, metadata result packaging, and callbacks.
- **Important symbols/config:** `configureStreams()`, `processCaptureRequest()`, `requestComplete()`, `sendCaptureResults()`, `getResultMetadata()`, `sortCamera3StreamConfigs()`, state machine (`Stopped/Flushing/Running`).
- **Dependencies/integration:** Integrates `CameraCapabilities`, `CameraStream`, `Camera3RequestDescriptor`, `HALFrameBuffer`, Android callbacks, and libcamera request pipeline.
- **Risks:** Concurrency is complex (multiple mutexes, async post-processing, ordered completion queue); fence handling and mapped/internal stream lifecycles are failure-prone.
- **Study notes:** Focus on request descriptor queue ordering guarantees and error propagation (`notifyError`, buffer status transitions) when debugging frame drops/CTS failures.

### FILE: `sources/multimedia/libcamera/src/android/camera_device.h`
- **Purpose:** Public/privately synchronized interface for `CameraDevice`.
- **Important symbols/config:** Thread-safety annotations, private helpers (`completeDescriptor`, `sendCaptureResults`, `processControls`), persistent request template cache.
- **Dependencies/integration:** Used by HAL ops and manager; includes camera metadata/capabilities/stream/request components.
- **Risks/study notes:** Lock-ordering intent documented (`descriptorsMutex_` acquired after `stateMutex_`); maintain this to avoid deadlocks.

### FILE: `sources/multimedia/libcamera/src/android/camera_hal_config.cpp`
- **Purpose:** Parses `camera_hal.yaml` into per-camera config (`facing`, `rotation`) used when libcamera properties are absent/overridden.
- **Important symbols/config:** `parseConfigurationFile()`, YAML key schema `cameras -> "<camera id>" -> location/rotation`.
- **Dependencies/integration:** Uses internal YAML parser and `LIBCAMERA_SYSCONF_DIR`; consumed by `CameraHalManager` and `CameraDevice::initialize`.
- **Risks/study notes:** Strict validation (missing keys => error) can disable internal cameras; location only accepts `front`/`back` (no direct `external` value here).

### FILE: `sources/multimedia/libcamera/src/android/camera_hal_config.h`
- **Purpose:** Declares camera HAL config container and per-camera struct.
- **Important symbols/config:** `CameraConfigData{facing,rotation}`, `exists()/isValid()/cameraConfigData()`.
- **Dependencies/integration:** Embedded in `CameraHalManager`.
- **Risks/study notes:** Sentinel `-1` values are meaningful and used for override logic downstream.

### FILE: `sources/multimedia/libcamera/src/android/camera_hal_manager.cpp`
- **Purpose:** Singleton manager for camera discovery, ID assignment, hotplug events, metadata lookup, and camera open orchestration.
- **Important symbols/config:** `firstExternalCameraId_` logic, `cameraAdded/cameraRemoved`, `open()`, `numInternalCameras_`.
- **Dependencies/integration:** Wraps libcamera `CameraManager`, owns `CameraDevice` instances, interacts with module callbacks.
- **Risks:** Behavior differs for internal vs external cameras; config-file requirements can block internal camera exposure; open requires callbacks set first.
- **Study notes:** ID persistence map (`cameraIdsMap_`) is key for hotplug stability.

### FILE: `sources/multimedia/libcamera/src/android/camera_hal_manager.h`
- **Purpose:** Declares lifecycle/API of global HAL manager plus synchronization-protected camera registry.
- **Important symbols/config:** singleton `instance()`, `open/getCameraInfo/setCallbacks`, guarded vectors/maps.
- **Dependencies/integration:** Ties Android module layer to libcamera manager and HAL config.
- **Risks/study notes:** Ownership boundaries matter: manager owns `CameraDevice` objects and callback pointer lifetime assumptions.

### FILE: `sources/multimedia/libcamera/src/android/camera_metadata.cpp`
- **Purpose:** Safe wrapper around Android `camera_metadata_t` allocation, clone/copy, add/update/find, and dynamic resize.
- **Important symbols/config:** `resize()`, `addEntry()`, `updateEntry()`, `entryContains<uint8_t>()`, `valid_`/`resized_`.
- **Dependencies/integration:** Used across capabilities, request/result metadata, and settings caching.
- **Risks:** `valid_` flips false on metadata operation failure and then suppresses output (`getMetadata()` returns null), which can cascade into higher-level failures.
- **Study notes:** Resize doubles capacities and appends old metadata; inspect this path when metadata corruption or OOM-like behavior appears.

### FILE: `sources/multimedia/libcamera/src/android/camera_metadata.h`
- **Purpose:** Type-safe templated metadata API over Android C metadata primitives.
- **Important symbols/config:** templated `addEntry/updateEntry/setEntry`, `hasEntry`, `entryContains`.
- **Dependencies/integration:** Header-only convenience for all HAL metadata writers.
- **Risks/study notes:** Relies on caller-provided type correctness; low-level validation only happens in `.cpp` update path.

### FILE: `sources/multimedia/libcamera/src/android/camera_ops.cpp`
- **Purpose:** C ABI glue from `camera3_device_ops` to `CameraDevice` methods.
- **Important symbols/config:** `hal_dev_ops` table; wrappers for initialize/configure/process/flush/close.
- **Dependencies/integration:** Called by Android framework through `camera3_device_t`.
- **Risks/study notes:** Minimal validation (`dev` null checks only); assumes `dev->priv` is valid `CameraDevice*`.

### FILE: `sources/multimedia/libcamera/src/android/camera_ops.h`
- **Purpose:** Declares `hal_dev_close` and exported `hal_dev_ops`.
- **Dependencies/integration:** Included by `camera_device` and module glue.
- **Risks/study notes:** Thin declaration-only header.

### FILE: `sources/multimedia/libcamera/src/android/camera_request.cpp`
- **Purpose:** Implements request descriptor object that tracks per-request streams, buffers, settings clone, and libcamera request lifetime.
- **Important symbols/config:** `Camera3RequestDescriptor`, nested `StreamBuffer`, `pendingStreamsToProcess_`.
- **Dependencies/integration:** Constructed in `CameraDevice::processCaptureRequest`; consumed through completion/post-processing callbacks.
- **Risks/study notes:** Correct `stream->priv` population is prerequisite; descriptor is central for cross-thread bookkeeping.

### FILE: `sources/multimedia/libcamera/src/android/camera_request.h`
- **Purpose:** Declares request-tracking data model and status enums for per-buffer/per-request outcomes.
- **Important symbols/config:** `StreamBuffer` fields (`frameBuffer`, `fence`, `internalBuffer`, `dstBuffer`), mutex-guarded pending map.
- **Dependencies/integration:** Shared between device and stream/post-processor layers.
- **Risks/study notes:** Move-only semantics avoid accidental copies; pointer members require strict lifetime coordination.

### FILE: `sources/multimedia/libcamera/src/android/camera_stream.cpp`
- **Purpose:** Implements stream adaptation layer (Direct/Internal/Mapped), post-processing worker thread, and internal buffer allocation/reuse.
- **Important symbols/config:** `configure()`, `process()`, `waitFence()`, `getBuffer()/putBuffer()`, `PostProcessorWorker` state machine.
- **Dependencies/integration:** Uses `PostProcessorYuv`/`PostProcessorJpeg`, `PlatformFrameBufferAllocator`, and notifies `CameraDevice::streamProcessingComplete`.
- **Risks:** Fence timeout fixed at 300ms; unsupported formats fail hard; worker flush/stop semantics can drop queued work as error by design.
- **Study notes:** Type semantics (Direct/Internal/Mapped) are fundamental to understanding why some streams need extra buffers or software processing.

### FILE: `sources/multimedia/libcamera/src/android/camera_stream.h`
- **Purpose:** Declares stream mapping model and async post-processing worker infrastructure.
- **Important symbols/config:** `Type` enum with detailed dataflow docs, worker queue/mutex/cv fields.
- **Dependencies/integration:** Instantiated by `CameraDevice::configureStreams`.
- **Risks/study notes:** Stores `CameraConfiguration` by index (not pointer to `StreamConfiguration`) to survive relocation.

### FILE: `sources/multimedia/libcamera/src/android/cros_mojo_token.h`
- **Purpose:** Declares global ChromeOS camera mojo token pointer.
- **Important symbols/config:** `inline cros::CameraMojoChannelManagerToken *gCrosMojoToken`.
- **Dependencies/integration:** Depends on `cros-camera` headers; used by ChromeOS-specific code paths.
- **Risks/study notes:** Global mutable pointer; initialization/lifetime must be coordinated externally.

### FILE: `sources/multimedia/libcamera/src/android/frame_buffer_allocator.h`
- **Purpose:** Platform-abstraction interface for allocating HAL frame buffers.
- **Important symbols/config:** `PlatformFrameBufferAllocator::allocate(halPixelFormat,size,usage)` and macro `PUBLIC_FRAME_BUFFER_ALLOCATOR_IMPLEMENTATION`.
- **Dependencies/integration:** Used by `CameraStream` for internal/intermediate buffers.
- **Risks/study notes:** Contract requires returned buffers destroyed before allocator; hidden private implementation is platform-specific.

### FILE: `sources/multimedia/libcamera/src/android/hal_framebuffer.cpp`
- **Purpose:** Implements `HALFrameBuffer` constructors binding a `buffer_handle_t` to libcamera `FrameBuffer`.
- **Dependencies/integration:** Used when wrapping both Android-provided and internally allocated buffers.
- **Risks/study notes:** Minimal logic; correctness depends on upstream plane metadata.

### FILE: `sources/multimedia/libcamera/src/android/hal_framebuffer.h`
- **Purpose:** Extends `libcamera::FrameBuffer` with Android native handle storage.
- **Important symbols/config:** `handle()` accessor and constructors.
- **Dependencies/integration:** Shared between request descriptor and allocator pathways.
- **Risks/study notes:** Handle is non-owning metadata pointer; ownership remains external.

### FILE: `sources/multimedia/libcamera/src/android/meson.build`
- **Purpose:** Build definition for Android HAL shared library and local camera_metadata static lib.
- **Important symbols/config:** feature gate on `uchar.h/mbrtoc16`; deps `libexif`, `libjpeg`, `libyuv`, `libcamera_private`; subdirs `cros`, `jpeg`, `mm`; target `libcamera-hal`.
- **Dependencies/integration:** Determines which source set is included and whether Android HAL is built at all.
- **Risks/study notes:** Any missing dep disables Android build early (`subdir_done()`), potentially silently if option handling is not monitored.

### FILE: `sources/multimedia/libcamera/src/android/post_processor.h`
- **Purpose:** Defines abstract post-processing interface for non-direct stream generation.
- **Important symbols/config:** `configure()`, `process()`, completion signal `processComplete`.
- **Dependencies/integration:** Implemented by JPEG/YUV processors; orchestrated by `CameraStream::PostProcessorWorker`.
- **Risks/study notes:** Async completion signal is the synchronization contract; implementations must always emit completion to avoid request deadlock.

