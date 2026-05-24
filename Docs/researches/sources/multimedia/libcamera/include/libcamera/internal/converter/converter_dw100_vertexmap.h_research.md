# Research: sources/multimedia/libcamera/include/libcamera/internal/converter/converter_dw100_vertexmap.h

Source group: `group-025362-894be8a547d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/include/libcamera/internal/converter/converter_dw100.h`

- Purpose: Declares `ConverterDW100Module`, a DW100 dewarp-engine-backed conversion module that wraps a `V4L2M2MConverter` and adds per-stream dewarp/vertex-map control, request lifecycle handling, and metadata/control integration.
- Important symbols/configuration:
  - `createModule(DeviceEnumerator *)`: factory for discovering/creating a DW100-capable module.
  - `init(const ValueNode &params)`: runtime parameter ingestion (exact schema not visible here).
  - `configure(...)`, `isConfigured(...)`, `validateOutput(...)`, `exportBuffers(...)`, `queueBuffers(...)`: core converter pipeline APIs.
  - Control path: `updateControlInfos`, `setControls`, `populateMetadata`, plus private `applyControls(...)`.
  - Geometry/dewarp path: `setSensorCrop`, `setTransform`, `vertexMaps_`, `DewarpParms`, `dewarpParams_`.
  - Request scheduling: `requests_`, `availableRequests_`, `reinitRequest(...)`, `running_`.
  - Signals: `inputBufferReady`, `outputBufferReady`.
- Dependencies:
  - Internal: `converter_dw100_vertexmap.h`, `converter_v4l2_m2m.h`, `device_enumerator.h`.
  - libcamera core types: `StreamConfiguration`, `FrameBuffer`, controls, `Rectangle`, `Transform`, `Matrix`.
  - Media stack object ownership via `std::shared_ptr<MediaDevice>`.
- Integration role:
  - Sits above generic V4L2 M2M conversion to add DW100-specific lens-dewarp behavior and control propagation.
  - Bridges camera pipeline controls/metadata with request-based buffer processing.
- Risks:
  - Request queue correctness risk (`availableRequests_` vs `running_` state) under start/stop/reconfigure transitions.
  - Per-stream state consistency risk (`vertexMaps_`, transform/crop/control updates) if controls change mid-stream.
  - Optional dewarp parameters (`dewarpParams_`) imply fallback/partial behavior that callers must handle.
- Study notes:
  - Read corresponding `.cpp` for `ValueNode` parameter schema and exact control IDs used.
  - Trace how `applyControls` maps to DW100 hardware/V4L2 controls and when `reinitRequest` is invoked.
  - Verify thread/sequence assumptions around signal emission and request reuse.

## FILE: `sources/multimedia/libcamera/include/libcamera/internal/converter/converter_dw100_vertexmap.h`

- Purpose: Defines `Dw100VertexMap`, responsible for generating hardware vertex maps for DW100 dewarp/scaling/rotation/transform workflows.
- Important symbols/configuration:
  - Scale behavior: `ScaleMode { Fill, Crop }`, `setScale`, `setMode`, computed `effectiveScaleX_/Y_`.
  - Geometry inputs: `setInputSize`, `setOutputSize`, `setSensorCrop`, `setScalerCrop`, `setOffset`, `setRotation`, `setTransform`.
  - Dewarp calibration: `setDewarpParams(cm, coeffs)`, `dewarpM_`, `dewarpCoeffs_` (fixed 12 coeffs), `dewarpParamsValid_`.
  - Feature gate: `setLensDewarpEnable`, `lensDewarpEnable`.
  - Output artifact: `getVertexMap()` returns `std::vector<uint32_t>`.
  - Internal point mapping: `dewarpPoint(...)`.
- Dependencies:
  - Math primitives: internal `Matrix` and `Vector`, plus `Transform`, `Size`, `Rectangle`, `Point`.
  - Uses `Span<const double>` for dewarp coefficients input.
- Integration role:
  - Supplies per-stream vertex map data consumed by DW100 module (`ConverterDW100Module::vertexMaps_`) for frame transformation.
  - Encapsulates effective crop/offset/scale calculations and dewarp correction in one component.
- Risks:
  - Numerical stability and bounds risk from floating-point scale/rotation/dewarp math.
  - Calibration mismatch risk if coefficient count/ordering expectations differ from caller/hardware.
  - State validity risk if `applyLimits()`/parameter-setting order is incorrect before `getVertexMap()`.
- Study notes:
  - Inspect implementation for vertex map grid format and packing into `uint32_t`.
  - Confirm expected coefficient length and validation behavior in `setDewarpParams`.
  - Verify transform composition order (crop -> scale -> rotate -> offset -> dewarp or similar).

## FILE: `sources/multimedia/libcamera/include/libcamera/internal/converter/converter_v4l2_m2m.h`

- Purpose: Declares generic V4L2 memory-to-memory converter `V4L2M2MConverter`, including per-stream substreams, buffer queueing, crop control, and optional request API support.
- Important symbols/configuration:
  - Converter interface overrides: `formats`, `sizes`, `strideAndFrameSize`, `adjustInputSize`, `adjustOutputSize`, `configure`, `queueBuffers`, `start/stop`.
  - Crop APIs: `setInputCrop`, `inputCropBounds()`.
  - Control/request APIs: `applyControls`, `allocateRequests`, `supportsRequests`.
  - State: `streams_` map (`Stream*` -> `V4L2M2MStream`), `queue_` (`FrameBuffer*` tracking), shared `media_`.
  - Nested `V4L2M2MStream` owns per-output-stream `V4L2M2MDevice`, has buffer-ready callbacks, selection/crop handling.
- Dependencies:
  - Base converter contract: `libcamera/internal/converter.h`.
  - V4L2 runtime: `V4L2M2MDevice`, `V4L2Request`, frame buffers, controls, rectangles/sizes.
  - Logging/signals via `Loggable` and libcamera base signal/log support.
- Integration role:
  - Core reusable conversion backend used directly by pipelines and by specialized wrappers (like DW100 module).
  - Provides common path for format conversion/scaling and request-aware control application.
- Risks:
  - Multi-stream bookkeeping risk across `streams_`, `queue_`, and asynchronous callbacks.
  - Crop bounds/selection mismatch risk between generic API and driver capabilities.
  - Request support variability (`supportsRequests`) can create divergent runtime paths.
- Study notes:
  - Review implementation for queue ownership/lifetime, especially mapping input buffers to output completion.
  - Check how `adjustSizes` picks ranges when alignment conflicts with driver-supported sizes.
  - Validate behavior when one stream fails configure while others succeed.

## FILE: `sources/multimedia/libcamera/include/libcamera/internal/converter/meson.build`

- Purpose: Build-system registration of internal converter headers.
- Important symbols/configuration:
  - Adds `converter_dw100.h`, `converter_dw100_vertexmap.h`, `converter_v4l2_m2m.h` to `libcamera_internal_headers`.
- Dependencies:
  - Meson variable `libcamera_internal_headers` defined elsewhere in build graph.
- Integration role:
  - Ensures these internal interfaces are exported within libcamera’s internal header set for compilation and internal consumers.
- Risks:
  - Omission/addition errors here can break internal include availability during builds.
- Study notes:
  - Cross-check matching source files and meson targets in converter implementation directories.

