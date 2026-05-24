# Research: sources/multimedia/libcamera/src/ipa/rpi/common/ipa_base.cpp

Source group: `group-025405-265597db1836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/common/ipa_base.cpp`

- **Purpose**: Implements `ipa::RPi::IpaBase`, the shared Raspberry Pi IPA control core that bridges libcamera controls, sensor/lens V4L2 controls, metadata flow, and controller algorithm lifecycle (`prepare`/`process`).
- **Important symbols/configuration**:
  - Control declarations: `ipaControls`, `ipaColourControls`, `ipaAfControls`, `platformControls` (notably `"pisp"` adds `rpi::ScalerCrops`).
  - Startup defaults: `defaultAnalogueGain`, `defaultExposureTime`, min/max frame durations, `FrameLengthsQueueSize`.
  - Lifecycle methods: `init()`, `configure()`, `start()`, `prepareIsp()`, `processStats()`.
  - Core state/logic: `frameCount_`, `invalidCount_`, `mistrustCount_`, `processPending_`, `lastRunTimestamp_`, `controllerMinFrameDuration_`, `flickerState_`, `awbEnabled_`.
  - Control translation tables: AE/AWB/AF/HDR enum-to-controller mappings.
- **Dependencies**:
  - libcamera core/control/property APIs (`ControlList`, `ControlInfoMap`, control IDs, metadata).
  - RPi controller algorithms (`agc`, `awb`, `af`, `ccm`, `contrast`, `denoise`, `hdr`, `sharpen`) via dynamic lookup/casts.
  - `CamHelper` for sensor-model-specific conversions (gain/exposure/blanking/embedded parsing).
  - Platform hooks (`platformPrepareIsp`, `platformProcessStats`, etc.) implemented by derived IPA classes.
- **Integration role**:
  - Publishes effective IPA control capabilities based on sensor/lens/platform.
  - Converts app controls into algorithm state changes and delayed sensor/lens control writes.
  - Manages context-indexed metadata (`rpiMetadata_`) to align delayed stats/control timing.
  - Produces outbound libcamera metadata (`metadataReady.emit`) including AE/AWB/AF/HDR/FoM/black-level info.
  - Enforces frame-rate-based controller throttling and camera timeout signaling.
- **Risks / edge cases**:
  - Heavy reliance on algorithm presence via `dynamic_cast`; missing algorithms degrade behavior with warnings.
  - Timing-sensitive skip path in `prepareIsp()` (rate-limiting + delayed-controls conditions) can be regression-prone.
  - Manual/auto interaction complexity (AWB/CCM, AE mode wrappers, AF mode-specific controls).
  - Sensor capability assumptions (e.g., HBLANK min==max implies read-only) are heuristic.
  - Multiple places depend on delayed metadata coherence (`ipaContext`, `delayContext`) and startup frame hiding/mistrust counters.
- **Study notes**:
  - Trace end-to-end frame flow: `prepareIsp()` -> optional inline `processStats()` -> `platformPrepare*` -> `processStats()` -> `reportMetadata()`.
  - Focus on `applyAGC()` and `applyFrameDurations()` for exposure/gain/frame-time clamping rules.
  - Review `setMode()` ISP throughput guard (`minPixelProcessingTime`) for sensor driver compatibility diagnostics.
  - Check where `handleControls()` is specialized in derived platform classes for extra control handling.

## `sources/multimedia/libcamera/src/ipa/rpi/common/ipa_base.h`

- **Purpose**: Declares the abstract shared IPA base class for RPi pipelines, defining common control/metadata/state machinery plus platform-specific extension points.
- **Important symbols/configuration**:
  - Class: `IpaBase : public IPARPiInterface`.
  - Pure virtual hooks: `platformInit`, `platformStart`, `platformConfigure`, `platformPrepareIsp`, `platformPrepareAgc`, `platformProcessStats`, `handleControls`.
  - Shared members: `helper_`, `controller_`, `sensorCtrls_`, `lensCtrls_`, `mode_`, metadata ring `rpiMetadata_` (size `numMetadataContexts = 16`), frame/timeout/flicker/AWB state.
- **Dependencies**:
  - IPA interface types from `raspberrypi_ipa_interface.h`.
  - Internal mapped buffer support (`MappedFrameBuffer`).
  - RPi controller types (`Controller`, `Metadata`, `CameraMode`, status structs).
- **Integration role**:
  - Serves as contract between common IPA behavior and platform backends (e.g., different ISP blocks).
  - Centralizes mutable runtime state used across init/configure/start/frame processing.
- **Risks / edge cases**:
  - Shared mutable state is broad; derived classes must respect lifecycle ordering to avoid stale metadata/control state.
  - Fixed metadata context count (`16`) assumes pipeline context reuse behavior remains within bounds.
- **Study notes**:
  - Read alongside derived implementations to understand which responsibilities stay common vs platform-specific.
  - Use this header as the map of critical state variables when debugging frame-timing/control issues.

## `sources/multimedia/libcamera/src/ipa/rpi/common/meson.build`

- **Purpose**: Builds the common RPi IPA base code into a static library.
- **Important symbols/configuration**:
  - `rpi_ipa_common_sources`: includes `ipa_base.cpp`.
  - `rpi_ipa_common_includes`: parent include dir `..`.
  - `rpi_ipa_common_deps`: `libcamera_private`.
  - Target: `static_library('rpi_ipa_common', ...)`.
- **Dependencies**:
  - Meson build system, libcamera private dependency set.
- **Integration role**:
  - Provides reusable common object code for RPi IPA variants to link against.
- **Risks / edge cases**:
  - Minimal file; main risk is build graph drift if additional common sources are added but not listed.
- **Study notes**:
  - Track where `rpi_ipa_common_lib` is consumed to understand final IPA binary composition.

