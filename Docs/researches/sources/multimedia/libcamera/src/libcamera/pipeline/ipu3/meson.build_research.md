# Research: sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/meson.build

Source group: `group-025440-74bd5df914bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/cio2.cpp`
- **Purpose**: Implements IPU3 CIO2 capture-side device orchestration (sensor + CSI-2 subdev + CIO2 video node), format negotiation, internal raw buffer lifecycle, and start/stop/queue flow.
- **Important symbols/config**
  - `mbusCodesToPixelFormat`: hard-coded RAW10 Bayer mbus→`PixelFormat` map (IPU3-specific packed formats).
  - `CIO2Device::init/configure/generateConfiguration/getSensorFormat/start/stop/queueBuffer/tryReturnBuffer`.
  - `kBufferCount` use in internal raw buffering path.
- **Dependencies**
  - Internal: `CameraSensor`, `MediaDevice` graph entities/links, `V4L2Subdevice`, `V4L2VideoDevice`, `FrameBuffer` internals.
  - External constants: Linux media bus format codes.
- **Integration role**: Front-end producer for IPU3 pipeline; feeds raw frames into ImgU input, while optionally exposing RAW stream buffers directly to requests.
- **Risks**
  - Assumes first pad/link topology (`pads[0]`, `links[0]`) and single-sensor connection path.
  - `getSensorFormat()` ratio handling truncates precision (1 decimal), which may bias mode selection.
  - Buffer underrun paths return `nullptr` without full request error handling (noted TODO in caller).
  - Power/open/close lifecycle TODO may impact runtime power behavior.
- **Study notes**
  - Selection criteria prioritize no upscaling, close FoV ratio, then smallest area.
  - Internal-vs-external raw buffer distinction is inferred by pointer identity scan in `tryReturnBuffer()`.

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/cio2.h`
- **Purpose**: Declares `CIO2Device` API and state for sensor/CIO2 control and raw buffer management.
- **Important symbols/config**
  - `kBufferCount = 4`.
  - Public signals passthrough: `bufferReady()`, `frameStart()`, plus `bufferAvailable`.
  - State: `sensor_`, `csi2_`, `output_`, internal `buffers_`, `availableBuffers_`.
- **Dependencies**: V4L2 subdevice/video abstractions, `Signal`, core camera types.
- **Integration role**: Narrow interface consumed by `PipelineHandlerIPU3` and camera data class.
- **Risks**: Public access to internals via signal references and raw pointer queues means strict lifetime/ordering assumptions.
- **Study notes**: API separates format discovery (`formats/sizes`) from runtime (`start/queue/stop`).

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/frames.cpp`
- **Purpose**: Per-request frame tracking helper (`IPU3Frames`) coordinating param/stat/raw/output buffer associations and completion gates.
- **Important symbols/config**
  - `IPU3Frames::Info` lifecycle via `create/find/remove/tryComplete`.
  - Completion requires: no pending request buffers + `metadataProcessed` + `paramDequeued`.
- **Dependencies**: `Request`, `FrameBuffer` internals, pipeline completion model.
- **Integration role**: Central bookkeeping object linking asynchronous CIO2/ImgU/IPA events to a request.
- **Risks**
  - `find()` failures log `Fatal`; unexpected ordering/mismatch can hard-fail pipeline.
  - Uses `request->sequence()` as map key; correctness depends on sequence uniqueness/order semantics.
- **Study notes**: Emits `bufferAvailable` when param/stat buffers recycled, used to unblock pending request queuing.

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/frames.h`
- **Purpose**: Declares frame-tracking structures and APIs.
- **Important symbols/config**
  - `Info` includes `effectiveSensorControls` snapshot for IPA stats processing.
  - Queues for available param/stat buffers.
- **Dependencies**: `ControlList`, `Signal`, standard containers.
- **Integration role**: Shared synchronization contract between pipeline handler callbacks and IPA-driven flow.
- **Risks**: Raw pointers in `Info` require careful ownership discipline by caller.
- **Study notes**: Minimal abstraction; logic-heavy behavior resides in `.cpp`.

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/imgu.cpp`
- **Purpose**: Implements ImgU device graph init, pipe geometry computation (IF/BDS/GDC), link control, format application, and buffer allocation/start-stop.
- **Important symbols/config**
  - Static scaling tables: `bdsScalingFactors` (1..2.5 step 1/32), `gdcScalingFactors` (1..16 step 1/4).
  - `ImgUDevice::Pipe` and `PipeConfig` calculation pipeline (`calculateGDC`, `calculateBDS*`, `calcFOV`).
  - Pads/constants used via subdevice selection/format API.
- **Dependencies**
  - Media graph and V4L2 selection/format behavior.
  - NV12 output assumption for output/viewfinder.
- **Integration role**: Processing stage between raw CIO2 and user-facing YUV streams; also hosts param/stat nodes for IPA.
- **Risks**
  - Global `pipeConfigs` static vector is shared mutable state.
  - Multiple TODOs document driver/spec mismatch (GDC/input semantics), possible broken width-first search path, and unresolved constraints.
  - Starts/imports nodes even when inactive due to driver requirements; increases coupling and resource use.
- **Study notes**
  - Config search maximizes FoV among valid IF/BDS/GDC combos.
  - Link enable is currently coarse-grained (all links), not per-active-stream selective.

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/imgu.h`
- **Purpose**: Declares ImgU hardware limits/constants, pipe config structs, and device control API.
- **Important symbols/config**
  - Alignment/crop/scaling constants (`kIF*`, `kBDS*`, `kOutput*`, `kBDSSf*`).
  - Public nodes: `imgu_`, `input_`, `param_`, `output_`, `viewfinder_`, `stat_`.
  - `configureOutput/configureViewfinder` wrappers over generic `configureVideoDevice`.
- **Dependencies**: V4L2 abstractions, `Size`, `StreamConfiguration`.
- **Integration role**: Configuration and runtime control surface used directly by pipeline handler/camera data.
- **Risks**: Exposes device members publicly, reducing encapsulation and increasing cross-class coupling.
- **Study notes**: `kOutputMaxSize` height (`34004`) looks unusual and worth validating against hardware/docs.

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/ipu3.cpp`
- **Purpose**: Full IPU3 pipeline handler: camera discovery/registration, stream config validation, device configure/start/stop, request scheduling, IPA integration, and callback-driven completion.
- **Important symbols/config**
  - Core classes: `IPU3CameraData`, `IPU3CameraConfiguration`, `PipelineHandlerIPU3`.
  - Control definitions: `IPU3Controls` with draft `PipelineDepth`; runtime merge with IPA/sensor controls.
  - `V4L2_CID_IPU3_PIPE_MODE` set to `Video` unconditionally.
  - Dual ImgU instance handling (`imgu0_`, `imgu1_`), up to 2 cameras registered.
- **Dependencies**
  - Libcamera pipeline internals (`PipelineHandler`, `CameraSensor`, `DelayedControls`, metadata/control APIs).
  - IPA proxy (`IPAProxyIPU3`) with buffer mapping and async signals (`paramsComputed`, `metadataReady`, etc.).
  - Linux IPU3 UAPI struct sizing (`ipu3_uapi_params`).
- **Integration role**: Orchestrator connecting CIO2 capture, ImgU processing, IPA algorithms, and request/buffer state machine.
- **Risks**
  - Known link-management limitation: configure-time global link disable/enable with cross-pipe interference.
  - Raw-only stream intentionally rejected in validation (despite partial configure comments), limiting feature coverage.
  - Several TODOs around synchronization/timestamps/scaler crop application/error completion path.
  - Heavy dependence on callback order; fatal lookups in frame tracking can terminate on inconsistencies.
- **Study notes**
  - Request flow: pending queue → frame info allocation → CIO2 queue → IPA compute params → queue ImgU nodes → IPA stats/metadata → completion gate.
  - Delayed sensor controls applied on `frameStart`; test-pattern handled as immediate per-request control.

## `sources/multimedia/libcamera/src/libcamera/pipeline/ipu3/meson.build`
- **Purpose**: Registers IPU3 pipeline source files into `libcamera_internal_sources`.
- **Important symbols/config**: Includes `cio2.cpp`, `frames.cpp`, `imgu.cpp`, `ipu3.cpp`.
- **Dependencies**: Meson build aggregation for internal libcamera compilation unit.
- **Integration role**: Build-system entry tying all IPU3 pipeline components together.
- **Risks**: No conditional guards here; assumes platform gating happens elsewhere.
- **Study notes**: Header-only files are not listed, as expected.

