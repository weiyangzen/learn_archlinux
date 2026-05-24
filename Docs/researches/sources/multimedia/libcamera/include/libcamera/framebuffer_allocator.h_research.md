# Research: sources/multimedia/libcamera/include/libcamera/framebuffer_allocator.h

Source group: `group-025359-cbbfdcfc6f4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/include/libcamera/camera.h`
- Purpose: Declares the core camera API (`Camera`) plus configuration containers (`CameraConfiguration`, `SensorConfiguration`) used to negotiate streams and run capture.
- Important symbols/configuration: `Camera::acquire/release/configure/start/stop`, request lifecycle (`createRequest`, `queueRequest`), completion signals (`bufferCompleted`, `requestCompleted`, `disconnected`), `CameraConfiguration::validate()` and `validateColorSpaces()`, optional `sensorConfig`, `orientation`.
- Dependencies: `controls.h`, `request.h`, `stream.h`, `geometry.h`, `orientation.h`, base object/signal/flags utilities, and forward-declared pipeline/buffer types.
- Integration role: Central handshake point between applications, pipeline handlers, stream definitions, and control/property metadata.
- Risks: Shared ownership + async callbacks can create ordering/lifetime hazards; configuration validity depends on subclass `validate()` behavior; mutable control patching (`patchControlList`) implies hidden normalization.
- Study notes: Trace how `PipelineHandler` friends call `requestComplete()`/`disconnect()` and how `exportFrameBuffers()` is used by `FrameBufferAllocator` in implementation files.

### `sources/multimedia/libcamera/include/libcamera/camera_manager.h`
- Purpose: Declares process-level camera discovery/registry manager.
- Important symbols/configuration: `start()`, `stop()`, `cameras()`, `get(id)`, static `version()`, signals `cameraAdded`/`cameraRemoved`, singleton-like `self_`.
- Dependencies: Base object/signal layer and `std::shared_ptr<Camera>`.
- Integration role: Entry point apps use before interacting with individual `Camera` objects.
- Risks: Start/stop ordering likely critical; returned shared pointers may outlive manager internals if backend teardown is mishandled.
- Study notes: Confirm thread-safety and event-loop expectations in `.cpp` (not visible here), especially around hotplug signal emission.

### `sources/multimedia/libcamera/include/libcamera/color_space.h`
- Purpose: Defines color-space model and string/format conversion API.
- Important symbols/configuration: enums `Primaries`, `TransferFunction`, `YcbcrEncoding`, `Range`; presets (`Raw`, `Srgb`, `Rec709`, etc.); `toString`, `fromString`, `adjust(PixelFormat)`.
- Dependencies: `PixelFormat` forward declaration, `std::optional`, string utilities.
- Integration role: Used by stream configuration and validation to carry/display color intent across pipelines.
- Risks: `adjust()` can mutate declared space to satisfy format constraints, so requested and effective values may differ.
- Study notes: Check implementation mapping tables for exact accepted strings and per-format coercion rules.

### `sources/multimedia/libcamera/include/libcamera/control_ids.h.in`
- Purpose: Template for auto-generating typed control/property ID headers.
- Important symbols/configuration: per-vendor namespaces, numeric ID enums, enum value tables/maps, `extern const Control<T> ...`, feature macros (`LIBCAMERA_HAS_*`).
- Dependencies: Generation inputs come from YAML control definitions and template engine variables (`mode`, `controls`).
- Integration role: Bridges declarative control specs to compile-time C++ symbols consumed by `ControlList`/`ControlInfoMap`.
- Risks: Generated ABI/API shape depends on YAML and generator; vendor-conditional sections can vary by build pipeline set.
- Study notes: Correlate with `meson.build` custom targets and source YAMLs under `src/libcamera/`.

### `sources/multimedia/libcamera/include/libcamera/controls.h`
- Purpose: Core typed-control framework: values, IDs, metadata ranges, and request/metadata control containers.
- Important symbols/configuration: `ControlType`; `details::control_type` type traits; `ControlValue` typed storage/get/set; `ControlId` and templated `Control<T>`; `ControlInfo`; `ControlInfoMap`; `ControlList` with merge policies and typed accessors.
- Dependencies: Base flags/span, geometry types (`Rectangle`, `Size`, `Point`), STL containers, optional.
- Integration role: Fundamental data path for camera controls, request parameters, metadata outputs, and property exposure.
- Risks: Type checks rely on runtime `assert`; misuse in release builds may go undetected; array/scalar distinction and raw ID access can cause subtle mismatches; validator behavior is external.
- Study notes: Read `ControlValue::set/release` and `ControlList::find/set` implementations to understand allocation strategy and invalid-ID behavior.

### `sources/multimedia/libcamera/include/libcamera/fence.h`
- Purpose: Minimal RAII wrapper for synchronization fence FD ownership transfer.
- Important symbols/configuration: `Fence(UniqueFD)`, `isValid()`, `fd()`, `release()`.
- Dependencies: `UniqueFD` and copy/move-disabling macro.
- Integration role: Passed into request/buffer APIs to synchronize producer/consumer timing.
- Risks: Single-owner semantics mean accidental early `release()` can drop sync guarantees.
- Study notes: Follow how `Request::addBuffer(..., fence)` and `FrameBuffer::releaseFence()` coordinate fence lifecycle.

### `sources/multimedia/libcamera/include/libcamera/formats.h.in`
- Purpose: Template generating canonical `PixelFormat` constants from format metadata.
- Important symbols/configuration: helper constexpr `__fourcc`, `__mod`, `kDrmFormatBigEndian`; emitted `formats::<Name>` constants.
- Dependencies: `pixel_format.h`, generator input (`formats.yaml`, DRM fourcc definitions).
- Integration role: Provides stable symbolic pixel format constants used by stream/configuration code.
- Risks: Generated constants depend on external format DB; modifiers/endian flag composition must match kernel/DRM conventions.
- Study notes: Verify produced `formats.h` in build output when debugging format mismatches.

### `sources/multimedia/libcamera/include/libcamera/framebuffer.h`
- Purpose: Declares frame buffer object and per-frame completion metadata.
- Important symbols/configuration: `FrameMetadata` (`status`, `sequence`, `timestamp`, per-plane `bytesused`), `FrameBuffer::Plane` (`SharedFD`, `offset`, `length`), buffer cookie, attached request pointer access, `releaseFence()`.
- Dependencies: shared FD/span utilities, `Fence`, `Request`.
- Integration role: Physical memory descriptor passed through stream requests and completion callbacks.
- Risks: Plane offsets/lengths must be coherent with stream config; metadata mutability is internal/friend-mediated, so timing assumptions matter.
- Study notes: Inspect private implementation for who writes `metadata_` and when `request()` becomes valid/cleared.

### `sources/multimedia/libcamera/include/libcamera/framebuffer_allocator.h`
- Purpose: Convenience allocator bound to a `Camera` for stream buffer provisioning.
- Important symbols/configuration: `allocate(stream)`, `free(stream)`, `allocated()`, `buffers(stream)`, internal map `Stream* -> vector<unique_ptr<FrameBuffer>>`.
- Dependencies: `Camera`, `Stream`, `FrameBuffer`, STL map/vector ownership.
- Integration role: User-facing helper over camera/pipeline buffer export API.
- Risks: Stream-pointer keys require stable stream identity; partial allocation/free error paths can leave mixed state.
- Study notes: Check allocator `.cpp` for ownership transfer rules and interaction with `Camera::exportFrameBuffers()`.

### `sources/multimedia/libcamera/include/libcamera/geometry.h`
- Purpose: Foundational geometry types and operations for camera sizing/cropping/placement.
- Important symbols/configuration: `Point`, `Size`, `SizeRange`, `Rectangle`; alignment/bounding/aspect-ratio helpers; transform-like rectangle mapping APIs.
- Dependencies: STL algorithms/ostream/string only.
- Integration role: Used widely in sensor config, stream config, controls (rectangle/size/point control types), and transform math.
- Risks: Integer arithmetic and truncation in scaling/alignment can create off-by-one or aspect drift; step constraints in `SizeRange` must be respected by callers.
- Study notes: Validate semantic expectations of `<` for `Size` and `transformedBetween()` in implementation when ordering or mapping bugs appear.

### `sources/multimedia/libcamera/include/libcamera/logging.h`
- Purpose: Public logging backend/verbosity control API.
- Important symbols/configuration: `LoggingTarget` enum; `logSetFile`, `logSetStream`, `logSetTarget`, `logSetLevel(category, level)`.
- Dependencies: `<ostream>`.
- Integration role: Runtime diagnostics configuration surface for apps and integrators.
- Risks: Global logger state can be process-wide and order-sensitive; category/level string parsing errors are likely runtime-only.
- Study notes: Confirm accepted level syntax/categories in implementation/docs.

### `sources/multimedia/libcamera/include/libcamera/meson.build`
- Purpose: Build/install definition for public headers and generated headers in `include/libcamera`.
- Important symbols/configuration: `libcamera_public_headers`; control/property YAML map (`controls_map`); custom targets for `control_ids.h`/`property_ids.h`, `formats.h`, `version.h`, umbrella `libcamera.h`; pipeline-conditional vendor inclusion.
- Dependencies: Meson generators (`gen_controls`, `gen_formats`, `gen_header`), YAML files under `src/libcamera`, pipeline list variable.
- Integration role: Determines final exported header set and compile-time feature surface.
- Risks: Conditional vendor header generation can change exposed macros/symbols across builds; duplicate YAML handling and loop variable reuse (`header`) deserve careful review.
- Study notes: Reproduce generation locally to inspect emitted headers for a specific pipeline configuration.

### `sources/multimedia/libcamera/include/libcamera/orientation.h`
- Purpose: Defines EXIF-style image orientation enum and conversion helpers.
- Important symbols/configuration: `enum class Orientation` values 1..8 (matching EXIF tag 274 ordering), `orientationFromRotation(int, bool*)`, stream output operator.
- Dependencies: iostream.
- Integration role: Carries sensor/output orientation through configuration and transform interop.
- Risks: Rotation-to-orientation conversion may reject unsupported angles; callers must check optional success flag.
- Study notes: Cross-check with `transform.h` orientation/transform operators for consistency.

### `sources/multimedia/libcamera/include/libcamera/pixel_format.h`
- Purpose: Encapsulates pixel format identity (`fourcc` + modifier) with comparisons and text conversion.
- Important symbols/configuration: constructors, `isValid()`, ordering/equality, `toString()`, `fromString()`.
- Dependencies: STL string/ostream, integer types.
- Integration role: Primary key for stream format negotiation and static format constants.
- Risks: `operator uint32_t()` drops modifier context; string parsing/serialization must stay in sync with generated `formats.h`.
- Study notes: Check comparator semantics in implementation because map ordering (`StreamFormats`) depends on `operator<`.

### `sources/multimedia/libcamera/include/libcamera/request.h`
- Purpose: Defines capture request object combining controls, buffers, and completion status.
- Important symbols/configuration: `Status` and `ReuseFlag`; `BufferMap` (`Stream* -> FrameBuffer*`); `controls()`, `metadata()`, `addBuffer(..., fence)`, `findBuffer`, `sequence`, `cookie`, `hasPendingBuffers`, `reuse()`.
- Dependencies: `controls.h`, `fence.h`, base signal/class support, camera/buffer/stream forward declarations.
- Integration role: Unit of work queued to `Camera`, then completed with metadata/results.
- Risks: Raw `FrameBuffer*` references require external lifetime discipline; reuse semantics can accidentally carry stale state if misunderstood.
- Study notes: Inspect implementation for when metadata becomes readable and how cancellation updates `status_`.

### `sources/multimedia/libcamera/include/libcamera/stream.h`
- Purpose: Declares stream capabilities (`StreamFormats`), negotiated stream settings (`StreamConfiguration`), and stream roles/object.
- Important symbols/configuration: format-to-size-range map, `sizes()`/`range()`, `StreamConfiguration` fields (`pixelFormat`, `size`, `stride`, `frameSize`, `bufferCount`, optional `colorSpace`), `StreamRole` enum.
- Dependencies: `color_space.h`, `framebuffer.h`, `geometry.h`, `pixel_format.h`.
- Integration role: Core type exchanged between app and camera configuration pipeline.
- Risks: `StreamConfiguration::stream_` back-pointer can be null/stale if misused; negotiated values may be adjusted by camera validation.
- Study notes: Compare requested vs post-`Camera::configure()` configurations to understand adjustment behavior.

### `sources/multimedia/libcamera/include/libcamera/transform.h`
- Purpose: Defines 2D transform bitfield algebra and orientation-transform conversions.
- Important symbols/configuration: `Transform` enum bit encoding (`HFlip`, `VFlip`, `Transpose` combos), bitwise operators, composition/inversion (`operator*`, unary `-`, `~`), `transformFromRotation`, `orientation` interop operators, `transformToString`.
- Dependencies: forward-declared `Orientation`.
- Integration role: Shared math layer for rotation/mirroring handling across camera orientation and output mapping.
- Risks: Non-commutative transform composition can be misapplied; bitwise ops expose low-level representation directly.
- Study notes: Validate multiplication/division semantics with concrete orientation test cases from implementation/tests.

### `sources/multimedia/libcamera/include/libcamera/version.h.in`
- Purpose: Template for compile-time libcamera version macros.
- Important symbols/configuration: `LIBCAMERA_VERSION_MAJOR/MINOR/PATCH`.
- Dependencies: Meson `configure_file` substitution from `libcamera_version`.
- Integration role: Lightweight version reporting for compile-time guards and diagnostics.
- Risks: Macro-only API has no ABI guarantees by itself; consumers must avoid assuming semantic compatibility from patch value alone.
- Study notes: Generated header is installed with other public headers; runtime version can also be queried via `CameraManager::version()`.

