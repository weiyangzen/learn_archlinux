# Research: sources/multimedia/libcamera/include/libcamera/internal/camera_sensor_properties.h

Source group: `group-025361-d441fd38de0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/include/libcamera/internal/bayer_format.h`
- **Purpose:** Defines an internal Bayer pixel descriptor (`order`, `bitDepth`, `packing`) and conversions across media-bus, V4L2, and libcamera pixel formats.
- **Important symbols/configuration:** `BayerFormat::Order` (`BGGR/GBRG/GRBG/RGGB/MONO`), `Packing` (`None/CSI2/IPU3/PISP1/PISP2`), `fromMbusCode()`, `toV4L2PixelFormat()`, `toPixelFormat()`, `transform(Transform)`.
- **Dependencies:** `PixelFormat`, `V4L2PixelFormat`, forward-declared `Transform`.
- **Integration role:** Central RAW format normalization point between sensor/subdevice formats and pipeline/pixel format APIs.
- **Risks:** Invalid state represented by `bitDepth == 0`; conversion tables must stay synchronized with kernel/media-bus definitions.
- **Study notes:** Inspect implementation mapping tables and `transform()` logic to confirm Bayer order rotation/mirroring behavior.

## `sources/multimedia/libcamera/include/libcamera/internal/byte_stream_buffer.h`
- **Purpose:** Read/write cursor wrapper over raw byte memory for binary serialization.
- **Important symbols/configuration:** Move-only `ByteStreamBuffer`, `carveOut()`, `skip()`, templated `read()/write()`, overflow tracking via `overflow_`.
- **Dependencies:** `Span`, `LIBCAMERA_DISABLE_COPY`.
- **Integration role:** Low-level transport buffer for control and IPA serializers.
- **Risks:** Reinterpret-cast based typed reads/writes can expose alignment/endianness pitfalls; callers must pre-size buffers correctly.
- **Study notes:** Verify overflow propagation to `parent_` in `carveOut()` usage patterns.

## `sources/multimedia/libcamera/include/libcamera/internal/camera.h`
- **Purpose:** Private state container for public `Camera`.
- **Important symbols/configuration:** Internal state machine (`Available/Acquired/Configured/Stopping/Running`), request queues (`queuedRequests_`, `waitingRequests_`), `controlInfo_`, `properties_`, `validator_`.
- **Dependencies:** `PipelineHandler`, `CameraControlValidator`, `Stream`, atomics/shared_ptr.
- **Integration role:** Enforces camera lifecycle and request sequencing behind public API.
- **Risks:** Concurrency around state transitions and disconnect paths; access-control helper correctness is critical.
- **Study notes:** Read corresponding `.cpp` for lock/state discipline and request draining semantics.

## `sources/multimedia/libcamera/include/libcamera/internal/camera_controls.h`
- **Purpose:** Camera-specific control ID validator implementation.
- **Important symbols/configuration:** `CameraControlValidator : ControlValidator`, `validate(id)`, `name()`.
- **Dependencies:** `control_validator.h`, `Camera`.
- **Integration role:** Gatekeeper for which controls are accepted in camera contexts (e.g., request controls/metadata operations).
- **Risks:** If validation set is stale, legal controls get rejected or unsupported controls pass through.
- **Study notes:** Check implementation against `Camera::controlInfo_` membership checks.

## `sources/multimedia/libcamera/include/libcamera/internal/camera_lens.h`
- **Purpose:** Wrapper for lens subdevice control (focus positioning and capability exposure).
- **Important symbols/configuration:** `init()`, `setFocusPosition(int32_t)`, `controls()`, `validateLensDriver()`.
- **Dependencies:** `MediaEntity`, `V4L2Subdevice`, controls/logging base.
- **Integration role:** Optional actuator component attached to sensor pipelines.
- **Risks:** Driver validation and control ID assumptions may vary across hardware.
- **Study notes:** Confirm which V4L2 controls are required for focus and how model detection is performed.

## `sources/multimedia/libcamera/include/libcamera/internal/camera_manager.h`
- **Purpose:** Private threaded backend for `CameraManager`.
- **Important symbols/configuration:** `start()`, `run()`, `createPipelineHandlers()`, `addCamera()/removeCamera()`, synchronized `cameras_`, `initialized_`, `status_`, embedded `GlobalConfiguration`.
- **Dependencies:** `Thread`, `Mutex`, `ConditionVariable`, `DeviceEnumerator`, `IPAManager`, pipeline factory.
- **Integration role:** Top-level orchestration of device enumeration, pipeline matching, and camera registry lifecycle.
- **Risks:** Startup synchronization and cleanup race conditions; thread annotations indicate lock-sensitive paths.
- **Study notes:** Trace `init()->run()->cleanup()` call graph in implementation.

## `sources/multimedia/libcamera/include/libcamera/internal/camera_sensor.h`
- **Purpose:** Abstract sensor interface plus pluggable factory mechanism.
- **Important symbols/configuration:** Virtual API for format negotiation, stream selection, controls, transforms, test patterns, delays; `CameraSensorFactoryBase` and `REGISTER_CAMERA_SENSOR`.
- **Dependencies:** `V4L2Subdevice`, `BayerFormat`, geometry/transform/orientation, control types, `CameraLens`.
- **Integration role:** Pipeline handlers depend on this abstraction to unify heterogeneous sensor drivers/backends.
- **Risks:** Contract complexity is high; mis-implemented `setFormat/applyConfiguration/computeTransform` causes pipeline mismatch.
- **Study notes:** Compare concrete sensor subclasses’ `match()` priorities and fallback behavior.

## `sources/multimedia/libcamera/include/libcamera/internal/camera_sensor_properties.h`
- **Purpose:** Static database schema for per-sensor known properties/delays.
- **Important symbols/configuration:** `CameraSensorProperties::get(sensor)`, `unitCellSize`, `testPatternModes` map, `SensorDelays`.
- **Dependencies:** control draft test-pattern enums, `Size`.
- **Integration role:** Provides missing or normalized sensor metadata when drivers lack full information.
- **Risks:** Database drift vs actual sensor behavior can skew exposure/gain timing assumptions.
- **Study notes:** Locate population source and check coverage for target sensors.

## `sources/multimedia/libcamera/include/libcamera/internal/clock_recovery.h`
- **Purpose:** Linear-model clock recovery/smoothing between input and output timestamps.
- **Important symbols/configuration:** `configure(numSamples,maxJitter,minSamples,errorThreshold)`, `addSample()`, `getOutput()`, running averages and `slope_/offset_`.
- **Dependencies:** std integer/floating math only.
- **Integration role:** Timestamp stabilization for pipelines with jitter or clock discontinuities.
- **Risks:** Parameter tuning is workload-dependent; false wallclock reset detection if `errorThreshold_` is off.
- **Study notes:** Review implementation for outlier rejection and startup behavior before `minSamples_`.

## `sources/multimedia/libcamera/include/libcamera/internal/control_serializer.h`
- **Purpose:** Binary serializer/deserializer for `ControlInfoMap` and `ControlList` with caching handles.
- **Important symbols/configuration:** `Role { Proxy, Worker }`, `binarySize()`, `serialize()`, templated `deserialize<T>()`, handle caches (`serial_`, `infoMapHandles_`).
- **Dependencies:** controls API, `ByteStreamBuffer`, IPA control entry structs (in implementation).
- **Integration role:** IPC boundary format for controls between proxy/worker or process domains.
- **Risks:** ABI/schema mismatch between peers; cache invalidation bugs can deserialize against wrong control maps.
- **Study notes:** Verify role-specific serial seed logic and wire-format compatibility guarantees.

## `sources/multimedia/libcamera/include/libcamera/internal/control_validator.h`
- **Purpose:** Minimal polymorphic interface for control ID validation.
- **Important symbols/configuration:** pure virtual `name()` and `validate(id)`.
- **Dependencies:** none beyond std string and forward-declared `ControlId`.
- **Integration role:** Allows component-specific control allowlists.
- **Risks:** Interface is coarse (ID-only); cannot encode value-range/context validation.
- **Study notes:** Track all implementations to understand effective policy surface.

## `sources/multimedia/libcamera/include/libcamera/internal/converter.h`
- **Purpose:** Generic conversion/scaler interface plus factory registration for media-device-backed converters.
- **Important symbols/configuration:** feature flags (`InputCrop`), size alignment modes, configure/start/queue/export APIs, readiness signals, `REGISTER_CONVERTER`.
- **Dependencies:** `MediaDevice`, `PixelFormat`, `FrameBuffer`, `StreamConfiguration`, `V4L2Request`, flags/signal utilities.
- **Integration role:** Abstracts hardware/software conversion blocks for pipeline outputs.
- **Risks:** Multi-stream configure/queue contracts are strict; crop bounds and format validation inconsistencies can break pipelines.
- **Study notes:** Examine concrete converter implementations for per-device constraints and buffer ownership model.

## `sources/multimedia/libcamera/include/libcamera/internal/debug_controls.h`
- **Purpose:** Optional debug metadata accumulator with parent forwarding.
- **Important symbols/configuration:** `enableByControl()`, `enable()`, `setParent()`, templated `set()`, `moveEntries()`.
- **Dependencies:** `ControlList`, control IDs.
- **Integration role:** Injects debug-only metadata into result control lists without polluting normal flow.
- **Risks:** If enable gating is wrong, metadata may leak unexpectedly or be silently missing.
- **Study notes:** Inspect which control toggles enable this path and when `moveEntries()` is called.

## `sources/multimedia/libcamera/include/libcamera/internal/delayed_controls.h`
- **Purpose:** Handles sensor/device controls with frame-delay semantics using ring buffers.
- **Important symbols/configuration:** per-control `ControlParams { delay, priorityWrite }`, `push()`, `get(sequence)`, `applyControls(sequence)`, fixed `listSize = 16`.
- **Dependencies:** `Object`, `ControlList`, `V4L2Device`.
- **Integration role:** Aligns queued request controls with hardware activation delays.
- **Risks:** Fixed ring size can be insufficient for high delay/deep queue cases; index-by-`ControlId*` assumes stable IDs.
- **Study notes:** Validate `maxDelay_` computation and overflow behavior when sequences outrun `listSize`.

## `sources/multimedia/libcamera/include/libcamera/internal/device_enumerator.h`
- **Purpose:** Base API for media-device discovery and matching.
- **Important symbols/configuration:** `DeviceMatch` driver/entity matcher (string or regex), `DeviceEnumerator::create()`, `search()`, `devicesAdded` signal.
- **Dependencies:** `MediaDevice`, regex/signal utilities.
- **Integration role:** Feeds `CameraManager` and pipeline handlers with discovered media graphs.
- **Risks:** Matching criteria may be brittle across kernel naming differences.
- **Study notes:** Compare backend-specific create/init/enumerate behavior (`udev` vs `sysfs`).

## `sources/multimedia/libcamera/include/libcamera/internal/device_enumerator_sysfs.h`
- **Purpose:** Sysfs polling backend for device enumeration.
- **Important symbols/configuration:** overrides `init()`/`enumerate()`, `populateMediaDevice()`, `lookupDeviceNode(major,minor)`.
- **Dependencies:** `DeviceEnumerator`.
- **Integration role:** Fallback/platform backend when udev integration is unavailable or undesired.
- **Risks:** Hotplug responsiveness and dependency resolution can be weaker than udev.
- **Study notes:** Check scan roots and error handling for partially populated media devices.

## `sources/multimedia/libcamera/include/libcamera/internal/device_enumerator_udev.h`
- **Purpose:** Event-driven udev backend with dependency tracking.
- **Important symbols/configuration:** monitor/notifier wiring, orphan/pending device structures, `DependencyMap`, `addV4L2Device()`, `udevNotify()`.
- **Dependencies:** libudev structs, `EventNotifier`, `MediaDevice/MediaEntity`.
- **Integration role:** Primary dynamic discovery path for hotplug-capable systems.
- **Risks:** Complex dependency bookkeeping (`pending_`, `devMap_`, `orphans_`) can leak or misorder devices on churn.
- **Study notes:** Review add/remove symmetry and comparator semantics in `MediaDeviceDeps`.

## `sources/multimedia/libcamera/include/libcamera/internal/dma_buf_allocator.h`
- **Purpose:** DMA-BUF allocation helper and sync RAII utility.
- **Important symbols/configuration:** allocator flags (`CmaHeap/SystemHeap/UDmaBuf`), `alloc()`, `exportBuffers()`, `DmaSyncer` with `SyncType`.
- **Dependencies:** `UniqueFD`, `SharedFD`, `FrameBuffer`, flags support.
- **Integration role:** Supplies shareable buffer memory to video pipelines/converters.
- **Risks:** Provider selection fallback and heap availability differ across kernels; sync misuse can cause cache coherency bugs.
- **Study notes:** Confirm ioctl/mechanism used for each provider type and `DmaSyncer` begin/end flags mapping.

## `sources/multimedia/libcamera/include/libcamera/internal/egl.h`
- **Purpose:** EGL/GLES helper wrappers for DMA-BUF-backed texture handling and shader program lifecycle.
- **Important symbols/configuration:** `EGL_NO_X11` workaround macro, `eGLImage` resource holder, `eGL` context/shader/DMABUF texture methods.
- **Dependencies:** EGL/GLES headers, libcamera logging/span/utils.
- **Integration role:** Enables GPU paths (zero-copy texture input/output) in converter/software ISP contexts.
- **Risks:** Thread affinity (`tid_`), explicit GL object management, extension function pointer loading failures.
- **Study notes:** Validate current-context guarantees and synchronization semantics in `syncOutput()`.

## `sources/multimedia/libcamera/include/libcamera/internal/formats.h`
- **Purpose:** Canonical format metadata and size/stride/frame-size calculations.
- **Important symbols/configuration:** `PixelFormatInfo`, color encodings, per-plane layout (`bytesPerGroup`, subsampling), `info()` lookup overloads.
- **Dependencies:** `PixelFormat`, `V4L2PixelFormat`, `Size`.
- **Integration role:** Shared sizing logic across V4L2 devices, converters, and buffer allocators.
- **Risks:** Wrong format descriptors propagate to wrong buffer sizes/overruns.
- **Study notes:** Cross-check packed vs planar and multi-plane mappings for commonly used formats.

## `sources/multimedia/libcamera/include/libcamera/internal/framebuffer.h`
- **Purpose:** Internal private extension for `FrameBuffer` lifecycle, metadata, fence, and request association.
- **Important symbols/configuration:** `FrameBuffer::Private`, `setRequest()`, `isContiguous()`, `setFence()`, `cancel()`, mutable `metadata()`.
- **Dependencies:** public framebuffer/fence/request types, span utilities.
- **Integration role:** Bridges kernel buffer objects with request completion and synchronization.
- **Risks:** Fence ownership and cancellation ordering can race with completion.
- **Study notes:** Inspect constructor logic for contiguity detection and metadata initialization defaults.

## `sources/multimedia/libcamera/include/libcamera/internal/global_configuration.h`
- **Purpose:** Loads and queries process-wide configuration tree.
- **Important symbols/configuration:** `version()`, `configuration()`, path-based templated `option()`, `listOption()`, `loadFile()`.
- **Dependencies:** `ValueNode`, filesystem, optional/string utilities.
- **Integration role:** Central config source for camera manager, IPA manager, and potentially pipeline selection behavior.
- **Risks:** Silent missing-path behavior (`std::nullopt`) can hide misconfiguration.
- **Study notes:** Find actual file search order and schema version enforcement in implementation.

## `sources/multimedia/libcamera/include/libcamera/internal/ipa_data_serializer.h`
- **Purpose:** Template serialization framework for IPA IPC payload types and ancillary FDs.
- **Important symbols/configuration:** primary template plus specializations for `std::vector`, `std::map`, `Flags`, enums; helper POD read/write functions.
- **Dependencies:** controls/framebuffer/geometry/flags/logging, `ControlSerializer`, `SharedFD`.
- **Integration role:** Type-level transport layer used by generated/manual IPA proxy-worker message code.
- **Risks:** Bounds rely on assertions; malformed data may still cause logic errors in non-assert builds if checks are limited.
- **Study notes:** Verify all IPA message types have explicit specializations where needed and FD counts match payload metadata.

## `sources/multimedia/libcamera/include/libcamera/internal/ipa_manager.h`
- **Purpose:** Discovers IPA modules and creates proxy instances based on compatibility and signature policy.
- **Important symbols/configuration:** templated `createIPA<T>()` selecting `Threaded` vs `Isolated`, module scanning helpers, optional public-key validation (`HAVE_IPA_PUBKEY`).
- **Dependencies:** `CameraManager`, `PipelineHandler`, `IPAModule`, `PubKey`, IPA interface headers.
- **Integration role:** Security and loading control point for algorithm modules.
- **Risks:** Signature policy fallback to isolated mode must be correct; version bounds matching errors can load incompatible IPAs.
- **Study notes:** Review directory parse depth rules and global-config knobs (e.g., force isolation if present).

## `sources/multimedia/libcamera/include/libcamera/internal/ipa_module.h`
- **Purpose:** Runtime representation of one IPA shared object.
- **Important symbols/configuration:** `loadIPAModuleInfo()`, `load()`, `createInterface()`, `match(pipe,min,max)`, stored signature and `dlHandle_`.
- **Dependencies:** dynamic loading, IPA module info/interface, `PipelineHandler`.
- **Integration role:** Unit of discovery/validation consumed by `IPAManager`.
- **Risks:** dlopen/dlsym and symbol/version mismatches; incomplete unload safety.
- **Study notes:** Check exact ABI checks inside `match()` and module-info extraction path.

## `sources/multimedia/libcamera/include/libcamera/internal/ipa_proxy.h`
- **Purpose:** Base proxy-side wrapper for IPA interface instances.
- **Important symbols/configuration:** `ProxyState`, validity flag, config file resolution (`configurationFile`, `resolvePath`), config/exec path lists.
- **Dependencies:** `IPAInterface`, `CameraManager`, `IPAModule`.
- **Integration role:** Common path and lifecycle support shared by threaded/isolated proxy implementations.
- **Risks:** Path resolution precedence can inadvertently pick wrong config executable assets.
- **Study notes:** Compare with derived proxies to see state transitions and stop semantics.

## `sources/multimedia/libcamera/include/libcamera/internal/ipc_pipe.h`
- **Purpose:** Abstract IPC message/transport API for IPA communication.
- **Important symbols/configuration:** `IPCMessage` (`Header {cmd,cookie}`, data, `SharedFD`s), `IPCPipe` sync/async send and `recv` signal.
- **Dependencies:** `IPCUnixSocket::Payload`, signal, `SharedFD`.
- **Integration role:** Common wire abstraction between proxy and worker process endpoints.
- **Risks:** Message cookie/cmd matching must be strict to avoid response misrouting.
- **Study notes:** Verify serialization/deserialization symmetry with `IPCUnixSocket::Payload`.

## `sources/multimedia/libcamera/include/libcamera/internal/ipc_pipe_unixsocket.h`
- **Purpose:** Unix-socket implementation of `IPCPipe`, including worker process management.
- **Important symbols/configuration:** `sendSync/sendAsync`, `readyRead()`, call-tracking map `callData_`, embedded `Process` and `IPCUnixSocket`.
- **Dependencies:** `IPCUnixSocket`, `Process`, std map/memory.
- **Integration role:** Default concrete transport for isolated IPA workers.
- **Risks:** Concurrent sync calls depend on sequence/callData bookkeeping correctness.
- **Study notes:** Inspect timeout/blocking behavior of `call()` and cleanup on worker death.

## `sources/multimedia/libcamera/include/libcamera/internal/ipc_unixsocket.h`
- **Purpose:** Low-level Unix domain socket payload transfer with fd passing.
- **Important symbols/configuration:** `Payload {data,fds}`, framed `Header {data,fds}`, `create/bind/send/receive`, `readyRead` notifier.
- **Dependencies:** `UniqueFD`, `EventNotifier`, syscalls.
- **Integration role:** Transport primitive used by IPC pipe layers.
- **Risks:** Header/data receive state (`headerReceived_`) and fd count limits must be robust against partial reads.
- **Study notes:** Validate SCM_RIGHTS send/recv implementation and short-write handling.

## `sources/multimedia/libcamera/include/libcamera/internal/mapped_framebuffer.h`
- **Purpose:** RAII mapping of framebuffer planes into CPU-accessible spans.
- **Important symbols/configuration:** `MappedBuffer` move-only container with `planes_` and `error_`; `MappedFrameBuffer` map flags (`Read/Write`).
- **Dependencies:** `FrameBuffer`, `Span`, flags utilities.
- **Integration role:** Convenient safe-ish access layer for software processing paths/tests/tools.
- **Risks:** Caller must respect cache sync constraints when mapping DMA-backed buffers.
- **Study notes:** Check destructor/unmap behavior and per-plane offset/length handling in implementation.

## `sources/multimedia/libcamera/include/libcamera/internal/matrix.h`
- **Purpose:** Fixed-size matrix math type with inversion and YAML conversion hooks.
- **Important symbols/configuration:** `Matrix<T,Rows,Cols>`, arithmetic operators, `identity()`, `inverse()`, `matrixInvert()` helper, `ValueNode::Accessor` specialization.
- **Dependencies:** `Span`, `ValueNode`, logging.
- **Integration role:** Shared math utility for color transforms/calibration/config parsing.
- **Risks:** Inversion numerical stability and type precision issues for integer matrices.
- **Study notes:** Inspect `matrixInvert` implementation details (pivoting, singular detection).

## `sources/multimedia/libcamera/include/libcamera/internal/media_device.h`
- **Purpose:** Represents one Linux media controller device and its topology/links.
- **Important symbols/configuration:** acquire/lock lifecycle, `populate()`, entity lookup, link setup/disable, request allocation/support checks.
- **Dependencies:** Linux `media.h`, media object classes, signals, `V4L2Request`.
- **Integration role:** Core graph object used by enumerators and pipeline handlers for topology control.
- **Risks:** Link enable/disable and object lifetime correctness are critical; stale topology handling on hotplug disconnect.
- **Study notes:** Follow `populate*()` helpers and `supportsRequests()` probing path.

## `sources/multimedia/libcamera/include/libcamera/internal/media_object.h`
- **Purpose:** Topology node types: `MediaEntity`, `MediaPad`, `MediaLink`.
- **Important symbols/configuration:** entity type classification, pad/link associations, ancillary entities, `setEnabled()` on links.
- **Dependencies:** Linux `media.h`, base class macros.
- **Integration role:** In-memory media graph model consumed by routing/configuration code.
- **Risks:** Graph consistency depends on `MediaDevice` population correctness; link flag interpretation must match kernel.
- **Study notes:** Check `toString()` outputs for diagnostics and how ancillary entities are discovered.

## `sources/multimedia/libcamera/include/libcamera/internal/media_pipeline.h`
- **Purpose:** Represents and configures a path of linked media entities from source to sink.
- **Important symbols/configuration:** `Entity` struct (`supportsRouting`, sink/source pads, sourceLink), `init()`, `initLinks()`, `configure()`.
- **Dependencies:** media object classes, `CameraSensor`, `V4L2SubdeviceFormat`.
- **Integration role:** Helper for pipeline handlers to apply coherent link/routing/format config across chains.
- **Risks:** Mixed routed/non-routed entities increase configuration complexity.
- **Study notes:** Review path discovery algorithm and failure modes when sink names are ambiguous.

## `sources/multimedia/libcamera/include/libcamera/internal/meson.build`
- **Purpose:** Build-system manifest for internal headers and tracepoint header generation.
- **Important symbols/configuration:** `libcamera_internal_headers` list, `tracepoints_h` `custom_target`, subdirs `converter` and `software_isp`.
- **Dependencies:** Meson variables (`gen_tracepoints`, `tracepoint_files`, `include_build_dir`).
- **Integration role:** Controls installation/visibility of private headers and generated tracing interface.
- **Risks:** Header list drift can break consumers or missing installs.
- **Study notes:** Ensure newly added internal headers are kept in this list.

## `sources/multimedia/libcamera/include/libcamera/internal/pipeline_handler.h`
- **Purpose:** Base class for hardware pipeline implementations and camera request orchestration.
- **Important symbols/configuration:** virtual match/configure/start/queue/stop APIs, media-device acquisition, request completion helpers, IPA creation helper, registration macro `REGISTER_PIPELINE_HANDLER`.
- **Dependencies:** `CameraManager`, `IPAManager`, `MediaDevice`, request/stream/control types.
- **Integration role:** Main extension point where platform-specific pipelines plug into core camera API.
- **Risks:** Queueing/completion ordering bugs directly affect frame correctness and deadlock potential.
- **Study notes:** Inspect `doQueueRequests()` and `stop()` implementation for backlog handling and cancellation semantics.

## `sources/multimedia/libcamera/include/libcamera/internal/process.h`
- **Purpose:** Small process lifecycle helper with pidfd-based completion signaling.
- **Important symbols/configuration:** `start(path,args,fds)`, `kill()`, `ExitStatus`, `finished` signal.
- **Dependencies:** `EventNotifier`, `UniqueFD`, spans/strings.
- **Integration role:** Used by isolated IPA workers and other subprocess-based helpers.
- **Risks:** Correct fd inheritance and cleanup are security/stability critical.
- **Study notes:** Check `start()` fork/exec error path and pidfd availability fallback behavior.

## `sources/multimedia/libcamera/include/libcamera/internal/pub_key.h`
- **Purpose:** Public key wrapper for signature verification (OpenSSL or GnuTLS backend).
- **Important symbols/configuration:** ctor from key bytes, `verify(data,sig)`, backend-conditional key handle.
- **Dependencies:** compile-time crypto backend macros, `Span`.
- **Integration role:** IPA module signature trust verification.
- **Risks:** Backend divergence and parsing errors can silently disable trust if not surfaced properly.
- **Study notes:** Confirm algorithm and digest expectations match IPA signing tooling.

## `sources/multimedia/libcamera/include/libcamera/internal/request.h`
- **Purpose:** Private `Request` runtime state and completion/preparation mechanics.
- **Important symbols/configuration:** pending buffer set, per-buffer `EventNotifier`, timeout `Timer`, `prepare(timeout)`, `complete/cancel/reset`.
- **Dependencies:** `Camera`, `FrameBuffer`, base timer/notifier/signal.
- **Integration role:** Tracks one capture request through queue, buffer readiness, and metadata finalization.
- **Risks:** Cancellation vs notifier callbacks is race-prone; timeout behavior must not leak request state.
- **Study notes:** Inspect `doCancelRequest()` and `timeout()` for idempotency guarantees.

## `sources/multimedia/libcamera/include/libcamera/internal/shared_mem_object.h`
- **Purpose:** Shared memory allocation wrapper plus typed placement-new object helper.
- **Important symbols/configuration:** `SharedMem` (`fd()`, `mem()`), move semantics; `SharedMemObject<T>` standard-layout constrained, destructor calls placement object dtor.
- **Dependencies:** `SharedFD`, `Span`, mmap-related headers.
- **Integration role:** Efficient cross-process/shared-state transport for structured data.
- **Risks:** Lifetime correctness is manual; type must be trivially compatible with shared-memory semantics.
- **Study notes:** Verify allocation naming strategy and cleanup (`shm_unlink` behavior) in implementation.

## `sources/multimedia/libcamera/include/libcamera/internal/source_paths.h`
- **Purpose:** Utility accessors for libcamera source/build root paths.
- **Important symbols/configuration:** `utils::libcameraBuildPath()`, `utils::libcameraSourcePath()`.
- **Dependencies:** std string only.
- **Integration role:** Used for locating resources/configs relative to build/source trees.
- **Risks:** Behavior varies between installed vs in-tree execution if not guarded.
- **Study notes:** Check fallback order and environment variable influences in `.cpp`.

## `sources/multimedia/libcamera/include/libcamera/internal/sysfs.h`
- **Purpose:** Small sysfs path helper functions.
- **Important symbols/configuration:** `charDevPath(deviceNode)`, `firmwareNodePath(device)`.
- **Dependencies:** std string.
- **Integration role:** Backend utility for enumerators/device metadata lookup.
- **Risks:** Sysfs layout assumptions can break across kernel versions/container environments.
- **Study notes:** Verify path canonicalization and error behavior for missing entries.

## `sources/multimedia/libcamera/include/libcamera/internal/tracepoints.h.in`
- **Purpose:** Template for generated internal tracepoint header with tracing/no-tracing fallbacks.
- **Important symbols/configuration:** `LIBCAMERA_TRACEPOINT*` macros, `TRACEPOINT_PROVIDER` setup, placeholder substitutions `{{path}}`/`{{source}}`.
- **Dependencies:** LTTng headers when `HAVE_TRACING`.
- **Integration role:** Unifies instrumentation callsites and compiles out tracing when disabled.
- **Risks:** Macro/API mismatch between template and generated tracepoint definitions breaks builds.
- **Study notes:** Check generation script and `tracepoint_files` inputs for schema consistency.

## `sources/multimedia/libcamera/include/libcamera/internal/v4l2_device.h`
- **Purpose:** Common base for V4L2 subdevice and video device control/event operations.
- **Important symbols/configuration:** open/close/ioctl wrappers, control enumeration/update/get/set, frame-start event support.
- **Dependencies:** Linux V4L2 headers, controls/color-space utilities, `UniqueFD`, `EventNotifier`.
- **Integration role:** Shared kernel interaction layer reducing duplication between subdevice/video classes.
- **Risks:** Control type mapping and event parsing errors affect all V4L2 wrappers.
- **Study notes:** Validate `v4l2CtrlType/v4l2ControlInfo` mappings and request-aware control ops.

## `sources/multimedia/libcamera/include/libcamera/internal/v4l2_pixelformat.h`
- **Purpose:** Type-safe wrapper around V4L2 fourcc with conversion helpers.
- **Important symbols/configuration:** `fourcc()`, `toPixelFormat()`, `fromPixelFormat()`, `description()`, hash specialization.
- **Dependencies:** V4L2 + libcamera pixel format headers.
- **Integration role:** Bridges kernel pixel format codes with libcamera internal/public format abstractions.
- **Risks:** Multi-mapping ambiguity from one PixelFormat to multiple fourcc variants.
- **Study notes:** Review warning behavior in `toPixelFormat(warn=true)` for unsupported formats.

## `sources/multimedia/libcamera/include/libcamera/internal/v4l2_request.h`
- **Purpose:** Wrapper for Linux V4L2 request FD lifecycle and completion notification.
- **Important symbols/configuration:** `reinit()`, `queue()`, `requestDone` signal, embedded `EventNotifier`.
- **Dependencies:** V4L2 headers, logging, unique fd/event notifier.
- **Integration role:** Enables per-request control/buffer submission workflows in request API pipelines.
- **Risks:** Request state transitions must align with kernel expectations to avoid EBUSY/EINVAL loops.
- **Study notes:** Inspect `requestReady()` handling and notifier edge-trigger behavior.

## `sources/multimedia/libcamera/include/libcamera/internal/v4l2_subdevice.h`
- **Purpose:** V4L2 subdevice abstraction for formats, selections, routing, and capability probing.
- **Important symbols/configuration:** `MediaBusFormatInfo`, `V4L2SubdeviceFormat`, stream/route/routing types, `get/setFormat`, `get/setRouting`, `caps().hasStreams()`.
- **Dependencies:** `V4L2Device`, media objects, color-space, geometry, regex.
- **Integration role:** Core API for configuring sensors and intermediate media-graph subdevices.
- **Risks:** Legacy vs streams-aware routing paths can diverge; color-space conversion fidelity.
- **Study notes:** Compare `getRoutingLegacy/setRoutingLegacy` with stream-capable ioctl path.

## `sources/multimedia/libcamera/include/libcamera/internal/v4l2_videodevice.h`
- **Purpose:** High-level V4L2 video-node wrapper (capture/output/meta), buffer management, streaming, and format handling.
- **Important symbols/configuration:** `V4L2Capability`, `V4L2DeviceFormat`, buffer allocate/import/export/queue APIs, watchdog timeout, `V4L2BufferCache`, `V4L2M2MDevice`.
- **Dependencies:** `V4L2Device`, `FrameBuffer`, `PixelFormatInfo`, `V4L2Request`, timers/signals.
- **Integration role:** Workhorse class for queue/dequeue operations in pipeline handlers and converters.
- **Risks:** State machine (`Streaming/Stopping/Stopped`) and queued-buffer bookkeeping are high-risk for deadlocks/frame loss.
- **Study notes:** Inspect buffer cache hit/miss behavior and timeout watchdog interactions during stream-off.

## `sources/multimedia/libcamera/include/libcamera/internal/value_node.h`
- **Purpose:** Generic tree container for scalar/list/dictionary values with typed accessor framework.
- **Important symbols/configuration:** dynamic `Type`, iterator adapters for list/dict, templated `get/set`, path-based `operator[]`, `add/erase` on key paths.
- **Dependencies:** std containers/optional/type traits, base class macro.
- **Integration role:** Core config/YAML in-memory representation used by global config and math/vector accessors.
- **Risks:** Type-erasure via string-backed scalar storage can cause conversion ambiguity; non-copyable semantics require careful ownership.
- **Study notes:** Review `Accessor<>` specializations to understand supported scalar and custom types.

## `sources/multimedia/libcamera/include/libcamera/internal/vector.h`
- **Purpose:** Fixed-size arithmetic vector utility with operators, norms, dot product, matrix multiply, and YAML accessors.
- **Important symbols/configuration:** `Vector<T,Rows>`, rich operator overloads, channel aliases (`x/y/z`, `r/g/b`), `RGB<T>`, `ValueNode::Accessor` specialization.
- **Dependencies:** `matrix.h`, `value_node.h`, span/log/math algorithms.
- **Integration role:** Shared numeric primitive for color/science calculations and configuration parsing.
- **Risks:** Integer arithmetic (division/shift) semantics can surprise; no bounds-check in release except `ASSERT`.
- **Study notes:** Validate use-sites for implicit type promotion in mixed-type ops.

## `sources/multimedia/libcamera/include/libcamera/internal/yaml_parser.h`
- **Purpose:** Entry-point parser converting a `File` into a `ValueNode` tree.
- **Important symbols/configuration:** static `YamlParser::parse(File&)`.
- **Dependencies:** `ValueNode`, forward-declared `File`.
- **Integration role:** Source of structured configuration consumed by `GlobalConfiguration` and other config loaders.
- **Risks:** Parse errors and schema mismatches only visible via returned null/partial trees depending on implementation.
- **Study notes:** Inspect parser error reporting strategy and YAML feature subset supported.

