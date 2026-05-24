# Research: sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/black_level.cpp

Source group: `group-025407-152e8d42b9b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/af.cpp`
- **Purpose:** Full hybrid AF engine (PDAF-first with CDAF fallback), including scan state machine, lens target smoothing, windowed metering, IR detection, and metadata output.
- **Important symbols/config:** `CfgParams` (`ranges`, `speeds`, `conf*`, `skipFrames`, `checkForIR`, `map`), `ScanState`, `doPDAF()`, `doScan()`, `doAF()`, `startAF()`, `startProgrammedScan()`, `updateLensPosition()`.
- **Dependencies/integration:** Consumes `pdaf.regions`, `focusRegions`, `awbRegions`; publishes `af.status`; uses tuning `map` (dioptres→driver units) and camera mode geometry for AF window weights.
- **Risks/study notes:** Complex mixed timing between `prepare()` and `process()` is latency-sensitive; many heuristics are sensor/lens-specific; duplicated `Coarse1` branch in `doScan()` looks suspicious and worth code-history review.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/af.h`
- **Purpose:** Public/class contract for AF algorithm and full internal state/config model.
- **Important symbols/config:** `RangeDependentParams`, `SpeedDependentParams`, `CfgParams`, `ScanRecord`, `RegionWeights`; control API (`setMode`, `pause`, `setWindows`, `setLensPosition`, etc.).
- **Dependencies/integration:** Inherits `AfAlgorithm`; binds to controller lifecycle (`read/initialise/switchMode/prepare/process`).
- **Risks/study notes:** State volume is high; behavior depends on careful interaction of counters (`skipCount_`, `stepCount_`, `dropCount_`) and state transitions.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/agc.cpp`
- **Purpose:** Multi-channel AGC orchestrator around per-channel `AgcChannel`.
- **Important symbols/config:** `channelData_`, `activeChannels_`, round-robin `index_`, `channelTotalExposures_`, channel validation and activation APIs.
- **Dependencies/integration:** Reads tuning in single-channel or `channels` list mode; consumes `agc.delayed_status`/`device.status`; updates `agc.status`.
- **Risks/study notes:** Correctness depends on delayed metadata channel tracking; startup/new-channel paths intentionally run with partial cache.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/agc.h`
- **Purpose:** AGC multi-channel wrapper interface and state.
- **Important symbols/config:** `AgcChannelData` cache (`channel`, optional `DeviceStatus`, cached stats), active channel controls.
- **Dependencies/integration:** Implements `AgcAlgorithm` controls; delegates almost all exposure logic to `AgcChannel`.
- **Risks/study notes:** External callers must pass valid channel indices; shared enable/disable semantics apply to all channels.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/agc_channel.cpp`
- **Purpose:** Core AGC/AEC computation for one channel: metering, constraints, filtering, flicker handling, exposure split, digital gain.
- **Important symbols/config:** `AgcConfig` readers, `computeGain()`, `computeTargetExposure()`, `filterExposure()`, `applyChannelConstraints()`, `applyDigitalGain()`, `divideUpExposure()`.
- **Dependencies/integration:** Consumes `Statistics` (regions/hist), `LuxStatus`, `AwbStatus`, `DeviceStatus`; emits `agc.status`.
- **Risks/study notes:** Many tuning knobs interact nonlinearly; exposure/gain limiting and desaturation heuristics should be regression-tested across HDR/multi-channel setups.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/agc_channel.h`
- **Purpose:** Data model and API for per-channel AGC.
- **Important symbols/config:** Mode structs (`AgcMeteringMode`, `AgcExposureMode`, `AgcConstraint`, `AgcChannelConstraint`), runtime exposure triplets (`current_/target_/filtered_`).
- **Dependencies/integration:** Receives cross-channel total exposures for inter-channel constraints.
- **Risks/study notes:** Header includes unused/legacy config fields (`maxChange`, `minChange`, `speedUpThreshold`) not used in shown cpp; worth tracing for dead config drift.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/alsc.cpp`
- **Purpose:** ALSC table generation with asynchronous worker thread and iterative spatial solver.
- **Important symbols/config:** LUT generation/read, CT-based calibration interpolation, `runMatrixIterations()`, async control (`asyncStart_/asyncFinished_`), `syncResults_/prevSyncResults_/asyncResults_`.
- **Dependencies/integration:** Uses AWB color temperature (`awb.status`) and AWB stats; writes `alsc.status` to frame + global metadata.
- **Risks/study notes:** Threading/state handoff is subtle; functions `normalise()`/`reaverage()` use `std::for_each` lambdas that return values without assignment (likely no-op bug).

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/alsc.h`
- **Purpose:** ALSC interfaces plus reusable `Array2D`/`SparseArray` containers and algorithm state.
- **Important symbols/config:** `AlscConfig`, `AlscCalibration`, async thread primitives, temporary buffers (`tmpC_`, `tmpM_`).
- **Dependencies/integration:** Implements standard algorithm lifecycle with async compute split between `process()` trigger and `prepare()` publish.
- **Risks/study notes:** Any mismatch between table dimensions and stats grids will break assumptions; concurrency invariants are central.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/awb.cpp`
- **Purpose:** AWB base class orchestration: config parsing, auto/manual mode handling, async scheduling, stat preparation helpers, grey-world fallback.
- **Important symbols/config:** `AwbConfig` (`ct_curve`, modes, transverse limits, sensitivities), `setManualGains()`, `setColourTemperature()`, `generateStats()`, `computeDelta2Sum()`, `awbGrey()`.
- **Dependencies/integration:** Uses `lux.status`, AWB regions, optional `alsc.status` compensation; publishes `awb.status`.
- **Risks/study notes:** File is base/orchestration only; actual solver is in derived classes (`AwbBayes`, `AwbNN`). Thread lifecycle and manual/auto transitions are key test areas.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/awb.h`
- **Purpose:** Abstract AWB framework and shared utilities for implementations.
- **Important symbols/config:** `AwbMode`, `AwbConfig`, virtual hooks `doAwb()`/`prepareStats()`, async machinery, manual gain controls.
- **Dependencies/integration:** Designed for plug-in AWB strategies while keeping common prepare/process and metadata behavior.
- **Risks/study notes:** `isAutoEnabled` semantics (`manualR_==0 || manualB_==0`) means partial manual inputs force auto behavior.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/awb_bayes.cpp`
- **Purpose:** Bayesian AWB implementation using CT priors and coarse/fine search around CT curve.
- **Important symbols/config:** `AwbBayesConfig` (`priors`, `minRegions`, `coarseStep`, whitepoint/bias params), `interpolatePrior()`, `coarseSearch()`, `fineSearch()`, `awbBayes()`.
- **Dependencies/integration:** Extends base AWB; depends on calibrated CT curves and lux-indexed priors.
- **Risks/study notes:** Falls back to grey-world when misconfigured; tuning quality depends heavily on prior tables and data coverage.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/awb_nn.cpp`
- **Purpose:** Neural-network AWB implementation (TFLite inference + transverse refinement).
- **Important symbols/config:** `AwbNNConfig` (`model`, temp bounds, `ccm`, `enable_nn`), model load/validation, `processZone()`, `awbNN()`.
- **Dependencies/integration:** Uses TensorFlow Lite runtime; expects precise tensor shapes derived from AWB region grid; fallback to grey-world on load/validation failure.
- **Risks/study notes:** Runtime dependency and model path logic are deployment-sensitive; strict shape/type checks guard against silent mis-inference.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/black_level.cpp`
- **Purpose:** Static black-level publisher.
- **Important symbols/config:** `black_level` plus per-channel overrides (`black_level_r/g/b`), `initialValues()`, `prepare()`.
- **Dependencies/integration:** Emits `black_level.status`.
- **Risks/study notes:** Simple/stable; type mismatch between header fields (`double`) and parsed type (`uint16_t`) should be cleaned for clarity.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/black_level.h`
- **Purpose:** Interface/state for black-level algorithm.
- **Important symbols/config:** Per-channel black level members and lifecycle methods.
- **Dependencies/integration:** Inherits `BlackLevelAlgorithm`.
- **Risks/study notes:** Member type likely should be integral to match status and parse behavior.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/cac.cpp`
- **Purpose:** Chromatic aberration correction LUT loader/scaler and metadata publisher.
- **Important symbols/config:** `arrayToSet()`, `setStrength()`, LUTs `lut_rx/ry/bx/by`, global `strength`.
- **Dependencies/integration:** Requires hardware `cacRegions`; writes `cac.status`.
- **Risks/study notes:** Strict LUT size requirement (`(w+1)*(h+1)`); disabled silently if LUT keys absent.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/cac.h`
- **Purpose:** CAC config/state container and algorithm interface.
- **Important symbols/config:** `CacConfig` with enable flag and four LUT vectors.
- **Dependencies/integration:** Basic `read()` + `prepare()` pattern.
- **Risks/study notes:** No runtime adaptation; purely tuned/static output.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/ccm.cpp`
- **Purpose:** Select/interpolate CCM by AWB CT; apply saturation scaling (manual + lux curve).
- **Important symbols/config:** `calculateCcm()`, `applySaturation()`, `enableAuto_`, `manualCcm_`, configurable saturation PWL.
- **Dependencies/integration:** Consumes `awb.status` and `lux.status`; emits `ccm.status`.
- **Risks/study notes:** Saturation multiplies both user and lux-driven factors; matrix output clipped to ISP limits [-8, 7.9999].

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/ccm.h`
- **Purpose:** CCM types and control interface.
- **Important symbols/config:** `CtCcm`, `CcmConfig`, auto/manual controls (`enableAuto`, `setCcm`, `setSaturation`).
- **Dependencies/integration:** Inherits `CcmAlgorithm`.
- **Risks/study notes:** Requires sorted CT matrix table; missing/unsorted tuning fails read.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/contrast.cpp`
- **Purpose:** Builds output gamma/contrast curve from histogram-based CE plus manual brightness/contrast.
- **Important symbols/config:** `computeStretchCurve()`, `applyManualContrast()`, config quantiles/limits and `gamma_curve`.
- **Dependencies/integration:** Consumes Y histogram; publishes `contrast.status`.
- **Risks/study notes:** CE can shift tonal mapping aggressively with poor tuning; ordering is CE first, manual adjustment second.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/contrast.h`
- **Purpose:** Contrast algorithm interface/config.
- **Important symbols/config:** CE knobs (`lo/hi_histogram`, levels, max moves), manual brightness/contrast controls.
- **Dependencies/integration:** Standard prepare/process lifecycle.
- **Risks/study notes:** `ceEnable_` typed as `double` though used as boolean in cpp; likely minor type hygiene issue.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/decompand.cpp`
- **Purpose:** Conditionally applies static decompanding curve depending on sensor bit depth.
- **Important symbols/config:** `bitdepth`, `decompand_curve`, `initialValues()`, `prepare()`.
- **Dependencies/integration:** Uses `CameraMode.bitdepth`; emits `decompand.status` only when applicable.
- **Risks/study notes:** Silent no-op when bit depth mismatches and config bitdepth is non-zero.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/decompand.h`
- **Purpose:** Decompand config/state and interface.
- **Important symbols/config:** `DecompandConfig`, stored `mode_`.
- **Dependencies/integration:** Inherits `DecompandAlgorithm`.
- **Risks/study notes:** Behavior is intentionally static; no frame-adaptive logic.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/denoise.cpp`
- **Purpose:** Unified denoise controller for SDN/CDN/TDN with named configs and ramp behavior.
- **Important symbols/config:** `DenoiseConfig::read()`, per-block enable flags and deviations/strengths, temporal backoff (`sdnTdnBackoff`).
- **Dependencies/integration:** Consumes `noise.status`; emits `sdn.status`, `tdn.status`, `cdn.status` depending on config/mode.
- **Risks/study notes:** Transition behavior across mode switch relies on retained `current*` members; tuning may differ significantly between TDN enabled/disabled paths.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/denoise.h`
- **Purpose:** Denoise algorithm public config/state.
- **Important symbols/config:** Config map by name, runtime selected `currentConfig_`, mode enum handling.
- **Dependencies/integration:** Inherits `DenoiseAlgorithm`.
- **Risks/study notes:** Invalid `setConfig` names are non-fatal; can hide misconfiguration.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/dpc.cpp`
- **Purpose:** Defective pixel correction strength publisher.
- **Important symbols/config:** single `strength` (0..2) validation.
- **Dependencies/integration:** Emits `dpc.status`.
- **Risks/study notes:** Currently static and not lux/gain adaptive despite comment suggesting possible future behavior.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/dpc.h`
- **Purpose:** Minimal DPC config/interface.
- **Important symbols/config:** `DpcConfig.strength`.
- **Dependencies/integration:** Simple `read` + `prepare`.
- **Risks/study notes:** No complexity; low risk.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/focus.h`
- **Purpose:** Declares legacy/simple focus metric algorithm (non-autofocus).
- **Important symbols/config:** `process()` only; comment states it logs focus contrast measure.
- **Dependencies/integration:** Uses stats/metadata but no actuation.
- **Risks/study notes:** Intended as diagnostic helper, separate from AF system in `af.*`.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/geq.cpp`
- **Purpose:** Computes green equalization parameters, optionally lux-shaped and gain-scaled.
- **Important symbols/config:** `offset`, `slope`, optional `strength` PWL; clamps output ranges.
- **Dependencies/integration:** Consumes `lux.status` and `device.status`; emits `geq.status`.
- **Risks/study notes:** Strength multiplied by analogue gain can amplify correction in high ISO; tuning stability matters.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/geq.h`
- **Purpose:** GEQ config and algorithm interface.
- **Important symbols/config:** `GeqConfig` with scalar params plus optional strength curve.
- **Dependencies/integration:** Simple prepare-stage producer.
- **Risks/study notes:** No temporal smoothing; frame-to-frame jumps can occur if lux metadata jumps.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/hdr.cpp`
- **Purpose:** HDR mode coordinator: channel mapping/cadence, ALSC spatial gain adaptation, optional adaptive tonemap generation, stitch metadata.
- **Important symbols/config:** `HdrConfig::read()`, `updateAgcStatus()`, `updateGains()`, `updateTonemap()`, `prepare()/process()` delayed-status logic.
- **Dependencies/integration:** Tightly coupled to AGC (`agc.status`/`agc.delayed_status`), ALSC, histogram stats, tonemap/stitch metadata.
- **Risks/study notes:** Complex delayed-channel semantics; `averageGains()` includes hardcoded column index (`31`) which is width-assumption risk on non-32-wide grids.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/hdr.h`
- **Purpose:** HDR configuration schema and runtime state container.
- **Important symbols/config:** per-mode cadence/channel map, spatial gain controls, tonemap controls, stitch controls.
- **Dependencies/integration:** Inherits `HdrAlgorithm`; exposes `setMode()` and `getChannels()` to upstream control logic.
- **Risks/study notes:** Many optional knobs; invalid tuning is handled with fatal logs in several paths.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/lux.cpp`
- **Purpose:** Estimates scene lux from reference calibration + current exposure/gain/aperture and AGC full-image stats.
- **Important symbols/config:** references (`reference_*`), `sensitivity_` compensation, `setCurrentAperture()`.
- **Dependencies/integration:** Consumes `device.status` and `agcRegions.getFloating(0)`; outputs `lux.status`.
- **Risks/study notes:** Accuracy depends on reference calibration validity and stable stats region definition.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/lux.h`
- **Purpose:** Lux algorithm interface and calibration/state fields.
- **Important symbols/config:** reference exposure/gain/aperture/Y/lux, mutex-protected `status_`.
- **Dependencies/integration:** Standard lifecycle with mode sensitivity input.
- **Risks/study notes:** Thread safety is local to status updates/reads; estimation model is intentionally simple.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/noise.cpp`
- **Purpose:** Derives per-frame noise profile from gain and mode noise factor.
- **Important symbols/config:** `reference_constant`, `reference_slope`, `modeFactor_`.
- **Dependencies/integration:** Consumes `device.status`; emits `noise.status`.
- **Risks/study notes:** Uses square-root gain scaling assumption; may need sensor-specific refinement.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/noise.h`
- **Purpose:** Noise algorithm contract/state.
- **Important symbols/config:** reference noise params and mode factor.
- **Dependencies/integration:** Upstream provider for denoise algorithms.
- **Risks/study notes:** Small module, but errors propagate into multiple denoise blocks.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/saturation.cpp`
- **Purpose:** Publishes static channel saturation shifts.
- **Important symbols/config:** `shift_r/g/b` and `saturation.status`.
- **Dependencies/integration:** Simple prepare-only metadata producer.
- **Risks/study notes:** No dynamic adaptation; tuning-only behavior.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/saturation.h`
- **Purpose:** Saturation config/algorithm declarations.
- **Important symbols/config:** `SaturationConfig` with three shift bytes.
- **Dependencies/integration:** Inherits base `Algorithm`.
- **Risks/study notes:** Minimal complexity.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/sdn.cpp`
- **Purpose:** Legacy/simple SDN controller driven by `noise.status`.
- **Important symbols/config:** `deviation`, `strength`, `mode_`.
- **Dependencies/integration:** Emits unified `denoise.status` (older path) rather than separate SDN/CDN/TDN statuses.
- **Risks/study notes:** Coexists with newer `denoise.*`; integration must avoid conflicting algorithm selection.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/sdn.h`
- **Purpose:** SDN algorithm interface.
- **Important symbols/config:** minimal state (`deviation_`, `strength_`, mode).
- **Dependencies/integration:** Inherits `DenoiseAlgorithm`.
- **Risks/study notes:** Legacy compatibility module.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/sharpen.cpp`
- **Purpose:** Computes sharpening parameters with user strength and mode noise-factor compensation.
- **Important symbols/config:** `threshold_`, `strength_`, `limit_`, `userStrength_`, `modeFactor_`.
- **Dependencies/integration:** Emits `sharpen.status`.
- **Risks/study notes:** Nonlinear scaling (`sqrt(userStrength_)`) is heuristic; expect perceptual sensitivity near low strengths.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/sharpen.h`
- **Purpose:** Sharpen algorithm interface/state.
- **Important symbols/config:** setters for user strength and tuning read path.
- **Dependencies/integration:** Inherits `SharpenAlgorithm`.
- **Risks/study notes:** Needs consistent interpretation by downstream ISP block.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/tonemap.cpp`
- **Purpose:** Static tonemap metadata publisher.
- **Important symbols/config:** `detail_constant`, `detail_slope`, `iir_strength`, `strength`, `tone_curve`.
- **Dependencies/integration:** Emits `tonemap.status`.
- **Risks/study notes:** No adaptive logic here; adaptive tonemap is in HDR module.

## `sources/multimedia/libcamera/src/ipa/rpi/controller/rpi/tonemap.h`
- **Purpose:** Tonemap config/algorithm declaration.
- **Important symbols/config:** `TonemapConfig` structure and prepare-only interface.
- **Dependencies/integration:** Base `Algorithm` implementation.
- **Risks/study notes:** Straightforward/static behavior; correctness mostly in tuning values.

