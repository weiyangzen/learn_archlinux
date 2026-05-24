# Research: sources/multimedia/libcamera/src/libcamera/pipeline/rkisp1/rkisp1_path.cpp

Source group: `group-025442-3b88f21ab13a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/rkisp1/meson.build`
- **Purpose**: Registers RKISP1 pipeline sources into `libcamera_internal_sources`.
- **Important symbols/config**: Adds `rkisp1.cpp` and `rkisp1_path.cpp`.
- **Dependencies**: Meson build system; ties into libcamera internal build graph.
- **Integration role**: Build entrypoint for this pipeline handler module.
- **Risks**: Missing/renamed source files here would silently drop RKISP1 support at build time.
- **Study notes**: Low complexity file; mainly useful for mapping module boundaries.

### FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/rkisp1/rkisp1.cpp`
- **Purpose**: Implements full RKISP1 pipeline handler lifecycle: device matching, camera creation, stream configuration, buffer orchestration, IPA integration, request completion.
- **Important symbols/configuration**:
  - `PipelineHandlerRkISP1` (`generateConfiguration`, `configure`, `start`, `stopDevice`, `queueRequestDevice`, `match`).
  - `RkISP1CameraData` (sensor, delayed controls, IPA proxy, per-camera state, dewarper flags).
  - `RkISP1Frames` / `RkISP1FrameInfo` (per-frame request + buffer tracking).
  - Constants: `kRkISP1MaxQueuedRequests=4`, `kRkISP1MinBufferCount=4`, `kDefaultExtParamsBlocks=0xfffff`, preview size `1920x1080`.
  - RAW mbus map `rawFormats` (must align with path helper).
- **Dependencies**:
  - libcamera core internals (`PipelineHandler`, `CameraSensor`, `DelayedControls`, media pipeline/linking, V4L2 devices).
  - RKISP1 IPA interface/proxy (`ipa::rkisp1::IPAProxyRkISP1`) for params/stats/metadata/control exposure.
  - Optional `ConverterDW100Module` dewarper (not always present).
  - Linux media bus + RKISP1 config controls.
- **Integration role**:
  - Binds kernel media graph (`rkisp1_isp`, paths, stats/params) to libcamera camera abstraction.
  - Negotiates sensor + ISP + path formats and crops.
  - Routes controls/metadata through delayed controls + IPA.
  - Completes requests only when buffers + metadata + param dequeue conditions are satisfied.
- **Risks**:
  - `RkISP1Frames::find()` logs `Fatal` on misses; desync between callbacks and frame table is severe.
  - Buffer underrun handling for param/stat queues can drop request setup.
  - Multiple “keep in sync” format maps across files can drift.
  - Dewarper flow has platform assumptions (notably i.MX8MP single-path behavior).
  - Sequence/frame reconciliation in `statBufferReady()` can be fragile under cancellation/reordering.
- **Study notes**:
  - Follow signal flow: IPA callbacks (`paramsComputed`, `metadataReady`) + video `bufferReady` handlers.
  - Verify request completion invariants (`tryCompleteRequest`) when adding new outputs/metadata stages.
  - Cross-check crop/transform logic with dewarper + `ScalerCropMaximum` semantics.

### FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/rkisp1/rkisp1_path.cpp`
- **Purpose**: Encapsulates per-path (main/self) format capability discovery, config validation, media-bus translation, resizer/video node programming, and start/stop.
- **Important symbols/configuration**:
  - `RkISP1Path` core methods: `init`, `populateFormats`, `filterSensorResolution`, `generateConfiguration`, `validate`, `configure`, `start`, `stop`.
  - `formatToMediaBus` map (processed + RAW formats to mbus codes).
  - Hardcoded fallback capability constants (`RKISP1_RSZ_*`) for older kernels.
  - `RkISP1MainPath` and `RkISP1SelfPath` concrete presets.
- **Dependencies**:
  - `CameraSensor` mbus codes/sizes and format probing.
  - `V4L2Subdevice` (resizer pad format/crop), `V4L2VideoDevice` (capture format, buffer import/export, stream state).
  - Media graph link from `rkisp1_isp` source pad to path resizer sink pad.
- **Integration role**:
  - Supplies default stream configs for roles, validates app requests against sensor+ISP constraints, and programs path nodes during pipeline `configure()`.
  - Ensures only known pixel formats are surfaced to avoid downstream map lookups failing.
- **Risks**:
  - If driver exposes unknown pixel formats, they are skipped; capability may be underreported until map is updated.
  - `filterSensorResolution()` caches by sensor pointer; lifetime assumptions must hold.
  - Hardcoded fallback format/resolution list is temporary technical debt (explicit TODO tied to kernel support timeline).
  - Aspect-ratio crop + 2-pixel alignment can introduce subtle size adjustments.
- **Study notes**:
  - Review RAW validation path with `sensorConfig` bit-depth/output-size constraints.
  - Track how `validate()` chooses fallback format (`NV12` or highest-bpp RAW) and status transitions (`Valid` vs `Adjusted` vs `Invalid`).

### FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/rkisp1/rkisp1_path.h`
- **Purpose**: Declares path abstraction for RKISP1 main/self outputs.
- **Important symbols/configuration**:
  - `RkISP1Path` API: enable/link state, config generation/validation, node configuration, buffer export/queue, run control.
  - Stored capability/state: `formats_`, `streamFormats_`, min/max resolution, media link, sensor-size cache.
  - `RkISP1MainPath` / `RkISP1SelfPath` specializations.
- **Dependencies**: libcamera geometry/pixel format/stream types; internal media/v4l2 classes.
- **Integration role**: Stable interface consumed by `PipelineHandlerRkISP1` for per-stream planning and runtime buffer operations.
- **Risks**:
  - `link_` is assumed valid after `init`; callers rely on successful initialization ordering.
  - Sensor-size cache keyed by raw pointer requires consistent sensor object identity.
- **Study notes**:
  - Header cleanly shows ownership boundaries: handler orchestrates globally, path object encapsulates per-output node mechanics.

