# Research: sources/multimedia/libcamera/src/libcamera/property_ids_draft.yaml

Source group: `group-025433-62c5ac75ca0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/ipc_unixsocket.cpp`
- **Purpose:** Async IPC transport over non-blocking Unix datagram `socketpair`, with payload bytes + passed FDs.
- **Important symbols/config:** `IPCUnixSocket::{create, bind, send, receive}`, `Payload`, `Header`, `sendData()/recvData()`, `readyRead`, `EventNotifier`, `headerReceived_`.
- **Dependencies:** POSIX sockets (`sendmsg/recvmsg`, `SCM_RIGHTS`), `poll`, libcamera `EventNotifier`/signals, `UniqueFD`.
- **Integration role:** Core plumbing for intra-process-component communication (notably IPC-related subsystems).
- **Risks:** Header/payload split has known TODO (no full state machine); ancillary-data truncation/shape is not strongly validated; notifier toggling assumes strict header-then-payload ordering.
- **Study notes:** Trace call flow `send()` → header send → `sendData()`, and `dataNotifier()` → `receive()` for ordering semantics.

## `sources/multimedia/libcamera/src/libcamera/mapped_framebuffer.cpp`
- **Purpose:** CPU-map frame buffer planes (`MappedBuffer` base + `MappedFrameBuffer` for `FrameBuffer`).
- **Important symbols/config:** `MappedBuffer::{planes_, maps_, error_}`, move semantics, destructor `munmap`; `MappedFrameBuffer(buffer, flags)` with `Read/Write` -> `PROT_*`.
- **Dependencies:** `mmap/munmap`, `lseek`, `FrameBuffer::Plane`, libcamera logging.
- **Integration role:** Gives generic CPU-access abstraction over dmabuf-backed camera buffers.
- **Risks:** `lseek(fd, SEEK_END)` error path isn’t explicitly checked (possible bad length propagation); partial-map failures rely on destructor cleanup correctness.
- **Study notes:** Mapping is deduplicated per FD; per-plane views are offsets into shared mapped ranges.

## `sources/multimedia/libcamera/src/libcamera/matrix.cpp`
- **Purpose:** Non-header matrix utilities: inversion backend + YAML-shape validation.
- **Important symbols/config:** `matrixInvert<T>()`, local `MatrixAccessor` with row-swap indirection, explicit instantiations for `float/double`, `matrixValidateYaml()`.
- **Dependencies:** `Span`, STL numeric/algo, `ValueNode`, logging.
- **Integration role:** Numeric core used by matrix template API; validation helper for config parsing.
- **Risks:** Singular test and pivot handling are numeric-sensitive (`maxValue == 0` exact compare); failure returns identity matrix, so callers must check `ok`.
- **Study notes:** Implementation is Gaussian elimination with partial pivoting and augmented matrix `[A|I]`.

## `sources/multimedia/libcamera/src/libcamera/media_device.cpp`
- **Purpose:** Represents/populates Linux Media Controller topology and provides graph operations + link setup.
- **Important symbols/config:** `populate()`, `populateEntities/Pads/Links()`, `setupLink()`, `disableLinks()`, `allocateRequests()`, `supportsRequests_` cache, lock/unlock via `lockf`.
- **Dependencies:** Linux media ioctls (`MEDIA_IOC_*`), `MediaEntity/Pad/Link`, `V4L2Request`, `UniqueFD`.
- **Integration role:** Central topology source for pipeline handlers and graph traversal/configuration.
- **Risks:** In `populateLinks()` data-link type check uses `if (!source || !sink)` after `dynamic_cast` to pads (likely intended `!sourcePad || !sinkPad`); topology version loop reallocates repeatedly until stable.
- **Study notes:** `populate()` intentionally opens device temporarily, builds in-memory graph, then closes FD.

## `sources/multimedia/libcamera/src/libcamera/media_object.cpp`
- **Purpose:** Implements media graph object classes (`MediaObject`, `MediaEntity`, `MediaPad`, `MediaLink`).
- **Important symbols/config:** `MediaLink::setEnabled()`, stream operators, `MediaEntity::{getPadByIndex,getPadById,setDeviceNode,addPad,addAncillaryEntity}`.
- **Dependencies:** Linux media structs/flags, `MediaDevice::setupLink()`, filesystem access checks.
- **Integration role:** Object model consumed by topology parsing and pipeline construction.
- **Risks:** `setDeviceNode()` requires `R_OK|W_OK` which may be stricter than some read-only use-cases; no deduplication checks for pad/link list insertion.
- **Study notes:** Entity type derives from `media_v2_interface` (`V4L2VideoDevice`, `V4L2Subdevice`, etc.).

## `sources/multimedia/libcamera/src/libcamera/media_pipeline.cpp`
- **Purpose:** Builds/configures a concrete path of entities/links from sensor source to named sink.
- **Important symbols/config:** `MediaPipeline::Entity`, `init()` BFS, `routedSourcePads()` (subdev routing API), `initLinks()`, `configure()`.
- **Dependencies:** `MediaDevice/MediaObject`, `V4L2Subdevice`, `CameraSensor`, Linux media flags.
- **Integration role:** Higher-level pipeline path resolver and format propagation helper.
- **Risks:** Frequent subdevice open calls (`todo` notes FD pressure); path search depends on active-route query success and may fallback to broader graph traversal.
- **Study notes:** Parent map reconstructs shortest discovered path; logs pipeline as `[sinkPad|entity|sourcePad]` chain.

## `sources/multimedia/libcamera/src/libcamera/meson.build`
- **Purpose:** Build graph for libcamera core library sources, generated files, and dependencies.
- **Important symbols/config:** `libcamera_public_sources`, `libcamera_internal_sources`, optional deps (`gnutls`/`libcrypto`, `libudev`, `lttng`), generated targets (`control_ids`, `version.cpp`, shader headers).
- **Dependencies:** Meson modules, pkg-config deps (`threads`, `dl`, `yaml`), subdirs (`pipeline`, `ipa`, etc.).
- **Integration role:** Determines compile units/features compiled into shared `libcamera`.
- **Risks:** Feature toggles alter runtime behavior materially (e.g., no crypto => IPA modules isolated); conditional source inclusion affects ABI-adjacent behavior.
- **Study notes:** Build sets `build_rpath: '/'` as runtime installed-vs-build detection signal used elsewhere.

## `sources/multimedia/libcamera/src/libcamera/orientation.cpp`
- **Purpose:** Orientation helper conversion and textual formatting.
- **Important symbols/config:** `orientationFromRotation(int, bool*)`, `operator<<(Orientation)`, EXIF-aligned enum values.
- **Dependencies:** `<array>`, orientation public header.
- **Integration role:** Normalizes camera orientation representation for APIs/logging.
- **Risks:** Stream operator indexes static array by enum value without runtime bounds checking.
- **Study notes:** Non-multiple-of-90 angles return `Rotate0` and `success=false`.

## `sources/multimedia/libcamera/src/libcamera/pipeline_handler.cpp`
- **Purpose:** Core camera pipeline orchestration base class and factory registry.
- **Important symbols/config:** `acquire/release`, request queue path (`queueRequest`, `doQueueRequests`, `completeRequest`, `stop`), camera registration, hotplug/disconnect, `PipelineHandlerFactoryBase`.
- **Dependencies:** `CameraManager`, `MediaDevice`, `Request`, tracepoints, properties (`SystemDevices`), source-path utility.
- **Integration role:** Main control-plane between camera manager, pipelines, request lifecycle, and hotplug handling.
- **Risks:** Correctness depends on documented thread context (camera manager thread); stop/cancel flow is subtle and sequence-sensitive.
- **Study notes:** `disconnect()` intentionally moves `cameras_` out first to survive self-destruction during removal callbacks.

## `sources/multimedia/libcamera/src/libcamera/pixel_format.cpp`
- **Purpose:** Public `PixelFormat` comparison/string conversion/parsing.
- **Important symbols/config:** `operator==`, `operator<`, `toString()`, `fromString()`, `PixelFormatInfo::info(...)`.
- **Dependencies:** public format headers + internal `formats.h`.
- **Integration role:** Shared format identity used across stream configuration/control paths.
- **Risks:** Unknown but non-invalid formats stringify as `<....>` best-effort text only; callers must not infer semantic validity from printable output.
- **Study notes:** Ordering is `(fourcc, modifier)` lexicographic.

## `sources/multimedia/libcamera/src/libcamera/process.cpp`
- **Purpose:** Spawn/manage child processes with pidfd-based exit monitoring.
- **Important symbols/config:** `Process::start()`, `onPidfdNotify()`, `kill()`, `closeAllFdsExcept()`, `clone3` flags (`CLONE_PIDFD|CLONE_NEWUSER|CLONE_NEWNET`).
- **Dependencies:** Linux syscalls (`clone3`, `pidfd_send_signal`, `waitid` with `P_PIDFD`), `EventNotifier`, `/proc/self/fd`.
- **Integration role:** Infrastructure for isolated helper processes (e.g., worker/proxy-style subprocesses).
- **Risks:** Destructor TODO notes no wait/reap guarantee; namespace-creating clone flags can fail under environment/policy restrictions.
- **Study notes:** Child sanitizes stdio via `/dev/null` and unsets `LIBCAMERA_LOG_FILE` (except `syslog`) before `execv`.

## `sources/multimedia/libcamera/src/libcamera/property_ids_core.yaml`
- **Purpose:** Declarative definition of core libcamera camera properties and metadata schema.
- **Important symbols/config:** Vendor `libcamera`; properties like `Location`, `Rotation`, `Model`, `PixelArray*`, `ScalerCropMaximum`, `SensorSensitivity`, `SystemDevices`, `PipelineHandler`.
- **Dependencies:** Control/property code-generation pipeline (`gen_controls` in Meson).
- **Integration role:** Source-of-truth schema for generated property IDs/types/docs exposed by API.
- **Risks:** Spec complexity is high (especially rotation/pixel-array semantics), increasing implementation misinterpretation risk.
- **Study notes:** Rich narrative docs encode coordinate systems and transformation expectations; treat as normative behavior reference.

## `sources/multimedia/libcamera/src/libcamera/property_ids_draft.yaml`
- **Purpose:** Draft/vendor-scoped property definitions not yet in stable core set.
- **Important symbols/config:** Vendor `draft`; `ColorFilterArrangement` enum (`RGGB`, `GRBG`, `GBRG`, `BGGR`, `RGB`, `MONO`).
- **Dependencies:** Same property/control generation tooling as core schema.
- **Integration role:** Experimental extension point for camera metadata evolution.
- **Risks:** Draft namespace implies API instability across releases.
- **Study notes:** Semantics align with common sensor CFA descriptors (Android-like mapping).

## `sources/multimedia/libcamera/src/libcamera/pub_key.cpp`
- **Purpose:** Public-key signature verification wrapper for module authenticity checks.
- **Important symbols/config:** `PubKey` ctor from DER bytes, `verify(data,sig)`, compile-time backends `HAVE_CRYPTO` (OpenSSL) or `HAVE_GNUTLS`.
- **Dependencies:** OpenSSL EVP/RSA/SHA256 or GnuTLS pubkey APIs.
- **Integration role:** Verifies signed artifacts (notably IPA-related signing flow).
- **Risks:** Algorithm fixed to RSA+SHA256 only; no backend means always invalid/verification false.
- **Study notes:** OpenSSL path hashes payload manually then verifies signature over digest.

## `sources/multimedia/libcamera/src/libcamera/request.cpp`
- **Purpose:** Capture request object lifecycle, buffer association, fence-based preparation, completion/cancellation.
- **Important symbols/config:** `Request::Private`, `pending_`, `notifiers_`, `prepare(timeout)`, `addBuffer(...)`, `reuse(...)`, `completeBuffer()/complete()`.
- **Dependencies:** `Camera`, `FrameBuffer`, `Fence`, `EventNotifier`, `Timer`, controls/metadata maps, tracepoints.
- **Integration role:** Fundamental per-frame unit queued through `PipelineHandler`.
- **Risks:** Fence timeout cancels whole request; stale fences explicitly rejected on add; completion ordering correctness depends on pipeline handler discipline.
- **Study notes:** Prepared-signal path supports synchronous (no fences) and asynchronous (fence/timer) readiness.

## `sources/multimedia/libcamera/src/libcamera/shared_mem_object.cpp`
- **Purpose:** Shared-memory allocation helpers via memfd, with object wrapper for placement in shared pages.
- **Important symbols/config:** `SharedMem(name,size)`, `fd()`, `mem()`, move ops, `SharedMemObject<T>` API contract.
- **Dependencies:** `MemFd::create`, `mmap/munmap`, `SharedFD/UniqueFD`, `Span`.
- **Integration role:** IPC-friendly shared buffers/objects without filesystem-backed files.
- **Risks:** Move-assignment overwrites existing mapping without explicit pre-unmap in shown implementation (potential leak risk if used on initialized lhs).
- **Study notes:** Documentation warns pointer/reference-containing `T` is generally unsafe cross-process.

## `sources/multimedia/libcamera/src/libcamera/source_paths.cpp`
- **Purpose:** Runtime detection of build/source roots when running uninstalled libcamera.
- **Important symbols/config:** `isLibcameraInstalled()`, `utils::libcameraBuildPath()`, `utils::libcameraSourcePath()`, `_DYNAMIC` scan for `DT_RUNPATH/DT_RPATH`.
- **Dependencies:** ELF dynamic table, `dladdr`, `realpath`, `stat`.
- **Integration role:** Enables dev-mode resource lookup (configs/modules) without installation.
- **Risks:** Heuristic depends on linker/packaging behavior around RUNPATH stripping.
- **Study notes:** Meson’s `build_rpath` trick in `meson.build` is a paired design with this file.

## `sources/multimedia/libcamera/src/libcamera/stream.cpp`
- **Purpose:** Stream format capability container and stream configuration helpers.
- **Important symbols/config:** `StreamFormats::{pixelformats,sizes,range}`, fixed `rangeDiscreteSizes` table, `StreamConfiguration`, `StreamRole` printer.
- **Dependencies:** `PixelFormat`, `Size/SizeRange`, `ColorSpace`, STL containers/sort.
- **Integration role:** Public-facing advisory capability discovery and stream config representation.
- **Risks:** Range->discrete conversion is heuristic/common-size based, not exhaustive; multi-range non-discrete case flagged ambiguous.
- **Study notes:** `validate()` is still authoritative; advertised sizes/ranges are advisory only.

## `sources/multimedia/libcamera/src/libcamera/sysfs.cpp`
- **Purpose:** Sysfs helper utilities for device discovery metadata.
- **Important symbols/config:** `sysfs::charDevPath()`, `sysfs::firmwareNodePath()` with DT (`of_node`) and ACPI (`firmware_node/path`) handling.
- **Dependencies:** `stat`, `realpath`, file I/O, major/minor macros.
- **Integration role:** Bridges device-node identity to persistent firmware-level identifiers.
- **Risks:** Relies on expected sysfs layout and node availability; returns empty on any lookup failure.
- **Study notes:** DT path strips `/sys/firmware/devicetree` prefix for normalized firmware node path output.

## `sources/multimedia/libcamera/src/libcamera/tracepoints.cpp`
- **Purpose:** LTTng tracepoint probe instantiation unit.
- **Important symbols/config:** `TRACEPOINT_CREATE_PROBES`, `TRACEPOINT_DEFINE`, include of internal tracepoint definitions.
- **Dependencies:** Built only when tracing enabled (Meson conditional with `liblttng`).
- **Integration role:** Compile-time anchor that materializes tracing instrumentation.
- **Risks:** None in logic; behavior entirely build-configuration dependent.
- **Study notes:** Keep as single-purpose TU to avoid duplicate probe definitions.

## `sources/multimedia/libcamera/src/libcamera/transform.cpp`
- **Purpose:** 2D transform algebra (dihedral group of square), orientation interop, and stringification.
- **Important symbols/config:** `operator*(Transform,Transform)` composition, `operator-(Transform)` inverse, `transformFromRotation`, `Orientation` conversion operators (`/` and `*`), `transformToString`.
- **Dependencies:** Public `transform.h`, `orientation.h`.
- **Integration role:** Shared math for rotation/mirroring consistency between pipeline, metadata, and app APIs.
- **Risks:** Relies on complete enum coverage assumptions in switch mappings.
- **Study notes:** Composition is non-commutative; implementation encodes flips+transpose bit semantics explicitly.

## `sources/multimedia/libcamera/src/libcamera/v4l2_device.cpp`
- **Purpose:** Common V4L2 base for video/subdevice classes: open/FD ownership, control I/O, event handling, color-space conversion.
- **Important symbols/config:** `open/setFd/close`, `getControls/setControls`, control enumeration (`listControls`), event subscription (`setFrameStartEnabled`), `toColorSpace/fromColorSpace` templates.
- **Dependencies:** Linux V4L2 ioctls/types, sysfs helpers, `EventNotifier`, libcamera controls framework (`ControlId/Info/List`), `ColorSpace`.
- **Integration role:** Core kernel-interface abstraction used by higher-level V4L2 device/subdevice implementations.
- **Risks:** Dynamic control changes can challenge cached metadata assumptions; unsupported/ambiguous control types are skipped; update paths must be called explicitly when control info changes.
- **Study notes:** Color-space mapping supports both canonical presets and field-wise fallback mapping with warnings on unrepresentable values.

