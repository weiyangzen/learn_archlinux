# Research: sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/delayed_controls.cpp

Source group: `group-025444-deb555c7de91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/delayed_controls.cpp`
- **Purpose:** Implements `RPi::DelayedControls`, a frame-synchronized control scheduler for sensor controls that take effect after N frames (exposure/gain/blanking, etc.).
- **Important symbols/configuration:** `DelayedControls::ControlParams { delay, priorityWrite }`; `maxDelay_`; per-control ring-buffered `values_`; `cookies_`; `applyControls(sequence)` aligns mixed-delay controls to land on same effective frame.
- **Dependencies:** `V4L2Device` (`getControls`, `setControls`, control maps), `ControlList/ControlId/ControlValue`, libcamera logging.
- **Integration role:** Called from pipeline SOF path (`CameraData::frameStarted`) to push due controls right at frame start; used with IPA-originated delayed control pushes.
- **Risks:** Ring buffer is fixed at 16 slots and `get()` warns caller must not read too-old sequence; `push()` returns `false` on unknown/unconfigured control IDs; `applyControls()` may emit “noop” pushes to catch up `writeCount_`, so sequencing assumptions are critical.
- **Study notes:** Priority-write path is specifically to send controls like `VBLANK` before grouped controls (especially `EXPOSURE`) to avoid driver-side validation rejection.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/delayed_controls.h`
- **Purpose:** Declares delayed-control helper and its data model.
- **Important symbols/configuration:** `ControlParams`, `Info : ControlValue { updated }`, `RingBuffer<T>` with modulo indexing, `listSize = 16`, public API `reset/push/get/applyControls`.
- **Dependencies:** libcamera control types and forward-declared `V4L2Device`.
- **Integration role:** Shared utility for RPi pipeline to unify control timing behavior between request time and sensor apply time.
- **Risks:** `listSize` is compile-time fixed; overflow behavior is intentional overwrite via modulo and requires strict sequence discipline by callers.
- **Study notes:** `cookies_` mirrors control history for request-to-frame correlation.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/meson.build`
- **Purpose:** Registers common RPi pipeline sources into `libcamera_internal_sources`.
- **Important symbols/configuration:** Includes `delayed_controls.cpp`, `pipeline_base.cpp`, `rpi_stream.cpp`.
- **Dependencies:** Meson build graph for internal libcamera compilation.
- **Integration role:** Ensures this common layer is linked into RPi pipeline variants.
- **Risks:** Missing/extra file entries here directly affect build/link completeness.
- **Study notes:** Header-only pieces (`*.h`) are consumed transitively and not listed explicitly.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/pipeline_base.cpp`
- **Purpose:** Core RPi pipeline behavior: config validation, stream format negotiation, IPA lifecycle/config, request queueing, delayed/immediate control handling, crop handling, buffer mapping, and runtime state transitions.
- **Important symbols/configuration:**  
  - Format/color helpers: `mbusCodeToPixelFormat`, `isRaw/isYuv/isRgb`, `validateColorSpaces`.  
  - Pipeline entrypoints: `generateConfiguration`, `configure`, `start`, `stopDevice`, `queueRequestDevice`.  
  - CameraData core: `loadPipelineConfiguration` (env `LIBCAMERA_RPI_CONFIG_FILE` + YAML version `1.0`), `loadIPA`, `configureIPA`, `frameStarted`, `handleControlLists`.  
  - Delayed-control hookup: constructs `DelayedControls` with sensor delays for `ANALOGUE_GAIN`, `EXPOSURE`, `HBLANK`, `VBLANK(priority)`.
- **Dependencies:** V4L2/video/media graph objects, CameraSensor/IPA interfaces, YAML parser, control/property ids, stream abstraction (`RPi::Stream`), platform-specific virtual hooks.
- **Integration role:** Acts as common “engine room” shared by concrete RPi pipeline handlers; platform subclasses supply hardware-specific behavior while this file coordinates end-to-end capture/control flow.
- **Risks:**  
  - Timing correctness depends on SOF delivery and delayed-control sequencing.  
  - Control splitting (`isControlDelayed`) must stay aligned with IPA/control semantics or metadata/control-list sequence can drift.  
  - Media graph auto-enumeration supports specific mux/bridge patterns; unsupported topologies are rejected/cleared.  
  - Startup/invalid frame accounting affects request completion status signaling.
- **Study notes:** There are two explicit VBLANK-before-EXPOSURE safeguards: one in delayed-control priority writes and one in `setSensorControls()` for immediate direct writes.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/pipeline_base.h`
- **Purpose:** Declares the abstract common RPi pipeline architecture (`CameraData`, `PipelineHandlerBase`, `RPiCameraConfiguration`).
- **Important symbols/configuration:**  
  - `CameraData` state machine (`Stopped/Idle/Busy/IpaComplete/Error`), request queue, crop params, delayed controls, immediate-control queue, IPA bridge, platform virtual interfaces.  
  - `PipelineHandlerBase` static format helpers and pipeline lifecycle overrides.  
  - `RPiCameraConfiguration` stores computed transform, sensor format, sorted raw/output stream params, shared YUV/RGB colorspace decisions.
- **Dependencies:** Internal camera/pipeline/media/V4L2 abstractions, IPA proxy/interface headers, delayed controls and stream classes.
- **Integration role:** Defines extension points used by platform implementations while preserving common behavior contract.
- **Risks:** Thread-safety is intentionally single-thread assumption; platform subclasses must respect sequencing expectations and fill all virtual hooks correctly.
- **Study notes:** `ImmediateControlsEntry` queue is key to aligning non-delayed controls with delayed sensor controls.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/rpi_stream.cpp`
- **Purpose:** Implements `RPi::Stream` buffer lifecycle abstraction for internal/external/import/recurrent stream modes.
- **Important symbols/configuration:** `setFlags/clearFlags`; buffer ID map (`bufferMap_`); `availableBuffers_` and ordered `requestBuffers_`; `queueBuffer`, `returnBuffer`, `queueAllBuffers`, `acquireBuffer`, `queueToDevice`.
- **Dependencies:** `V4L2VideoDevice` queue/export/import APIs, `FrameBuffer`, logging.
- **Integration role:** Decouples request-level buffer intent from immediate device queueability, preserving request order and supporting fallback to internal buffers for external streams.
- **Risks:**  
  - Queue ordering is subtle (`requestBuffers_` backpressure + `nullptr` placeholders).  
  - `ImportOnly` streams intentionally don’t expose IDs (`getBufferId` returns 0).  
  - Mis-set flags can violate invariants (asserts guard `RequiresMmap`, `External` + `ImportOnly` combinations).
- **Study notes:** `returnBuffer()` drives deferred queue flushes, which is central when external buffers arrive unevenly.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/common/rpi_stream.h`
- **Purpose:** Declares stream/buffer abstractions and typed device-stream container.
- **Important symbols/configuration:**  
  - `BufferMask` ID bit partitions (`MaskStats`, `MaskEmbeddedData`, `MaskBayerData`).  
  - `BufferObject` optionally owns `MappedFrameBuffer` for mmap-required streams.  
  - `StreamFlag` capability/behavior bits (`ImportOnly`, `External`, `Recurrent`, conversion/unpack flags, etc.).  
  - `Device<E, N>` enum-indexed stream array helper.
- **Dependencies:** libcamera flags/utils/stream + internal mapped framebuffer/V4L2 video device.
- **Integration role:** Shared contract used by pipeline base and platform-specific code for consistent buffer ownership and stream behavior.
- **Risks:** Flag combinations drive behavior branches; incorrect flagging can break buffer ownership, mapping, or queue path assumptions.
- **Study notes:** `LIBCAMERA_FLAGS_ENABLE_OPERATORS` enables bitwise ops on `StreamFlag`, so callers rely heavily on composable flags.

