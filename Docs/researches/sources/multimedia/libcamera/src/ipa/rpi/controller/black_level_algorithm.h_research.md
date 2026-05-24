# Research: sources/multimedia/libcamera/src/ipa/rpi/controller/black_level_algorithm.h

Source group: `group-025406-071ff56c5ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/af_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/af_algorithm.h)
- **Purpose:** Abstract AF interface for RPi controller algorithms.
- **Key symbols/config:** `AfRange`, `AfSpeed`, `AfMode`, `AfPause`; required methods like `setMode()`, `setLensPosition()`, `triggerScan()`, `pause()`.
- **Dependencies:** `Algorithm` base, `libcamera::Span`, `libcamera::Rectangle`, `std::optional`.
- **Integration role:** Concrete AF implementation is retrieved via `Controller::getAlgorithm()` and drives lens control + AF metadata behavior.
- **Risks:** Control ordering is critical (`setMode()` must happen before other AF controls in mixed control lists). Misusing `setLensPosition()` return path can desync lens hardware writes.
- **Study notes:** AF API distinguishes static lens limits/defaults vs current lens position; that separation matters for ControlInfoMap vs runtime state.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/af_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/af_status.h)
- **Purpose:** Defines AF status payload placed in image metadata (`"af.status"`).
- **Key symbols/config:** `AfState`, `AfPauseState`, `AfStatus{state,pauseState,lensSetting}`.
- **Dependencies:** `std::optional`.
- **Integration role:** Bridge between AF process logic and downstream lens driver decisions.
- **Risks:** `lensSetting` is optional; consumers must gate hardware writes on presence.
- **Study notes:** Clear separation of report state and actionable lens command is intentional.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/agc_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/agc_algorithm.h)
- **Purpose:** AGC/AEC algorithm contract.
- **Key symbols/config:** Exposure/gain control API, flicker period, mode selection (`metering`, `exposure`, `constraint`), AE/AG enable flags, channel management.
- **Dependencies:** `Algorithm`, `libcamera::utils::Duration`, STL vector/string.
- **Integration role:** Central exposure/gain policy module coordinating sensor timings and metadata outputs.
- **Risks:** String-based mode selection can fail silently if mode names mismatch tuning.
- **Study notes:** Multi-channel methods indicate HDR/multi-exposure integration path.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/agc_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/agc_status.h)
- **Purpose:** AGC status structures for process (`"agc.status"`) and prepare (`"agc.prepare_status"`).
- **Key symbols/config:** `AgcStatus` fields for exposure/gain targets, selected modes, EV/flicker/fixed settings, `channel`, embedded `HdrStatus`.
- **Dependencies:** `libcamera::utils::Duration`, `std::string`, `hdr_status.h`.
- **Integration role:** Carries both commanded and diagnostic exposure state across pipeline stages.
- **Risks:** Comment notes `totalExposureValue` can be zero until stats become valid; consumers must treat early frames specially.
- **Study notes:** `AgcPrepareStatus.locked` is likely used for frame-level lock signaling in control handoff.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/algorithm.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/algorithm.cpp)
- **Purpose:** Default no-op base behavior + algorithm registration map implementation.
- **Key symbols/config:** `algorithms()` static map, `RegisterAlgorithm` constructor inserts factory, `getAlgorithms()` accessor.
- **Dependencies:** `std::map`, base class declarations.
- **Integration role:** Enables plugin-like algorithm discovery/instantiation by name from tuning files.
- **Risks:** Global static registry is process-wide; duplicate names overwrite prior factory.
- **Study notes:** Default virtual methods returning no-op reduce required overrides but can hide missing behavior if not validated.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/algorithm.h)
- **Purpose:** Core abstract interface shared by all controller algorithms.
- **Key symbols/config:** Lifecycle hooks: `read`, `initialise`, `switchMode`, `prepare`, `process`; helper accessors for global metadata, target, hardware config.
- **Dependencies:** `controller.h`, `ValueNode`, STL map/string/memory.
- **Integration role:** Standardizes algorithm lifecycle and context injection via `Controller *`.
- **Risks:** `controller_` must remain valid for algorithm lifetime; no null checks in accessors.
- **Study notes:** Registration ABI is simple C-style factory function pointer (`AlgoCreateFunc`).

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/alsc_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/alsc_status.h)
- **Purpose:** ALSC output metadata structure.
- **Key symbols/config:** Per-channel gain tables `r/g/b` with `rows/cols`.
- **Dependencies:** STL `vector`.
- **Integration role:** Supplies lens shading correction grids to later ISP programming.
- **Risks:** No shape validation in struct; mismatched vector lengths vs `rows*cols` must be checked by producers/consumers.
- **Study notes:** Uses doubles, likely for precision pre-quantization.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/awb_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/awb_algorithm.h)
- **Purpose:** AWB algorithm interface.
- **Key symbols/config:** Convergence frames, initial gains, mode selection, manual gains, CCT target, auto enable/disable.
- **Dependencies:** `Algorithm`.
- **Integration role:** Governs white-balance control trajectory and manual override behavior.
- **Risks:** Mode name string API is fragile against tuning naming errors.
- **Study notes:** `initialValues` suggests startup priming before first stats-driven solve.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/awb_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/awb_status.h)
- **Purpose:** AWB result metadata (`"awb.status"`).
- **Key symbols/config:** `mode[32]`, `temperatureK`, `gainR/G/B`.
- **Dependencies:** Plain struct.
- **Integration role:** Shared in image and global metadata per comment.
- **Risks:** Fixed-size C string field can truncate/overflow if not carefully written.
- **Study notes:** Includes `gainG`, unlike some APIs that normalize green to 1.0.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/black_level_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/black_level_algorithm.h)
- **Purpose:** Interface for black-level initialization logic.
- **Key symbols/config:** `initialValues(uint16_t&,uint16_t&,uint16_t&)`.
- **Dependencies:** `Algorithm`.
- **Integration role:** Supplies baseline channel offsets early in pipeline setup.
- **Risks:** Only exposes initial values; dynamic black-level adaptation would require extra mechanism.
- **Study notes:** 2023 copyright suggests newer integration than legacy status struct.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/black_level_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/black_level_status.h)
- **Purpose:** Stores black-level values for use by processing pipeline.
- **Key symbols/config:** `blackLevelR/G/B` (16-bit scale).
- **Dependencies:** Plain struct.
- **Integration role:** Metadata carrier for per-channel black offsets.
- **Risks:** No declared normalization/scaling rules beyond comment.
- **Study notes:** Tightly paired conceptually with `black_level_algorithm.h`.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/cac_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/cac_status.h)
- **Purpose:** CAC LUT status payload.
- **Key symbols/config:** `lutRx/lutRy/lutBx/lutBy`.
- **Dependencies:** Uses `std::vector<double>` but header itself does not include `<vector>`.
- **Integration role:** Provides chromatic aberration correction maps.
- **Risks:** Missing direct include can create brittle transitive-include dependency.
- **Study notes:** Separate R/B LUTs imply channel-specific geometric correction.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/camera_mode.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/camera_mode.h)
- **Purpose:** Describes sensor operating mode for algorithm adaptation.
- **Key symbols/config:** Bit depth, geometry/crop/binning/scale, timing bounds, transform, exposure/gain limits, sensitivity/pixel rate.
- **Dependencies:** `libcamera::Transform`, `libcamera::utils::Duration`.
- **Integration role:** Input to `Algorithm::switchMode()` so each algorithm can retune behavior.
- **Risks:** Rich struct with many coupled fields; inconsistent population can destabilize control logic.
- **Study notes:** Includes both frame-duration and line-length constraints, key for AGC timing math.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/ccm_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/ccm_algorithm.h)
- **Purpose:** CCM control interface.
- **Key symbols/config:** `enableAuto()`, `setSaturation()`, `setCcm()`, `Matrix3x3` alias.
- **Dependencies:** internal matrix type + `Algorithm`.
- **Integration role:** Color correction stage consuming AWB/scene info.
- **Risks:** Manual CCM injection must match expected color space ordering.
- **Study notes:** Saturation handled alongside matrix, suggesting CCM algorithm owns both.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/ccm_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/ccm_status.h)
- **Purpose:** CCM output status.
- **Key symbols/config:** Flat `matrix[9]`, `saturation`.
- **Dependencies:** Plain struct.
- **Integration role:** Compact transport format for ISP programming.
- **Risks:** No explicit row/column-major contract here; consumers must share convention.
- **Study notes:** Array form avoids template/type dependencies in metadata.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/contrast_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/contrast_algorithm.h)
- **Purpose:** Interface for gamma/contrast control.
- **Key symbols/config:** Brightness/contrast setters, CE (contrast enhancement) enable/restore.
- **Dependencies:** `Algorithm`.
- **Integration role:** Converts user/app tone preferences + auto adjustments into gamma behavior.
- **Risks:** `restoreCe()` implies stateful toggle; misuse can leave CE stuck.
- **Study notes:** API separates user scalar controls from CE policy control.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/contrast_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/contrast_status.h)
- **Purpose:** Contrast algorithm output metadata.
- **Key symbols/config:** `gammaCurve` (`libcamera::ipa::Pwl`), `brightness`, `contrast`.
- **Dependencies:** `libipa/pwl.h`.
- **Integration role:** Delivered to ISP for gamma LUT programming.
- **Risks:** PWL resolution/quantization constraints are external; this struct does not encode bounds.
- **Study notes:** Comment mentions optional histogram-based stretching (AGC coupling).

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/controller.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/controller.cpp)
- **Purpose:** Concrete controller orchestration: load tuning, instantiate algorithms, run lifecycle.
- **Key symbols/config:** `hardwareConfigMap()` for `bcm2835` vs `pisp`; tuning versions `<2`, `<3`; duplicate algorithm type guard using last `.` token.
- **Dependencies:** file I/O, YAML parser, registry from `algorithm.*`, logging/assertions.
- **Integration role:** Runtime hub connecting tuning data, hardware target config, and per-frame algorithm execution.
- **Risks:** Rejects tuning version `>=3.0`; misconfigured `target` can trigger assert later. Duplicate-type detection can block intended multi-instance variants.
- **Study notes:** `switchMode()` must be called before `prepare/process` (asserted). Unknown algorithm names are warnings, not fatal.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/controller.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/controller.h)
- **Purpose:** Public interface and shared state for controller orchestration.
- **Key symbols/config:** `HardwareConfig` (stats grid sizes, histogram bins, pipeline width, timing/buffer flags), lifecycle methods, `getAlgorithm()`.
- **Dependencies:** `CameraMode`, `Metadata`, `Statistics`, `DeviceStatus`, `ValueNode`.
- **Integration role:** Cross-algorithm container and metadata exchange boundary.
- **Risks:** Mutable `globalMetadata_` shared across algorithms; ordering/thread assumptions matter outside this header.
- **Study notes:** `createAlgorithm` is `protected`, emphasizing subclass/custom controller extension possibility.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/decompand_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/decompand_algorithm.h)
- **Purpose:** Decompanding algorithm interface.
- **Key symbols/config:** `initialValues(Pwl&)`.
- **Dependencies:** `libipa::Pwl`, `Algorithm`.
- **Integration role:** Supplies decompand curve configuration at startup.
- **Risks:** Constructor default `Controller *controller = NULL` is unusual vs other algorithms and could allow null base pointer misuse.
- **Study notes:** Newer (2025) component likely tied to newer ISP path.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/decompand_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/decompand_status.h)
- **Purpose:** Decompand metadata payload.
- **Key symbols/config:** `bitdepth`, `decompandCurve`.
- **Dependencies:** `libipa/pwl.h`.
- **Integration role:** Carries mode-specific decompand settings to pipeline blocks.
- **Risks:** No direct validation of bitdepth/curve consistency.
- **Study notes:** Minimal struct indicates producer owns all interpretation rules.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/denoise_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/denoise_algorithm.h)
- **Purpose:** Denoise control interface.
- **Key symbols/config:** `DenoiseMode` enum; required `setMode`; optional `setConfig(name)` default no-op.
- **Dependencies:** `Algorithm`, STL string.
- **Integration role:** Abstracts platform-specific denoise capability with portability fallback.
- **Risks:** Default no-op `setConfig` can hide unsupported configs without feedback.
- **Study notes:** Mode values imply separate color-denoise quality tiers.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/denoise_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/denoise_status.h)
- **Purpose:** Denoise-related status structs for different blocks.
- **Key symbols/config:** `DenoiseStatus`, `SdnStatus`, `CdnStatus`, `TdnStatus`.
- **Dependencies:** Plain structs.
- **Integration role:** Provides per-block parameters (spatial/chroma/temporal variants).
- **Risks:** Multiple similarly named fields across structs can cause wiring confusion.
- **Study notes:** Indicates architecture supports distinct denoise stages with separate models.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/device_status.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/device_status.cpp)
- **Purpose:** Stream formatter for `DeviceStatus`.
- **Key symbols/config:** `operator<<` prints mandatory and optional sensor fields.
- **Dependencies:** `device_status.h`, Duration stream overload from libcamera namespace.
- **Integration role:** Diagnostic/logging visibility for sensor control state.
- **Risks:** Logging may expose stale optionals if producer lifecycle is inconsistent.
- **Study notes:** Optional fields are printed conditionally, helpful for heterogeneous hardware.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/device_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/device_status.h)
- **Purpose:** Standard device metadata shared across algorithms.
- **Key symbols/config:** Exposure, frame/line timing, gain, optional lens/aperture/flash/temp.
- **Dependencies:** `libcamera::utils::Duration`, `std::optional`.
- **Integration role:** Downstream algorithms consume it for context-aware decisions.
- **Risks:** Mixed units (duration, lines, reciprocal distance/aperture conventions) require careful interpretation.
- **Study notes:** Constructor zero-initializes key fields for safe default object creation.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/dpc_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/dpc_status.h)
- **Purpose:** DPC strength status.
- **Key symbols/config:** `strength` with semantic levels 0/1/2.
- **Dependencies:** Plain struct.
- **Integration role:** Simple control value for defective pixel correction block.
- **Risks:** Magic numeric mapping; no enum type safety.
- **Study notes:** Tiny payload likely frequently updated with scene noise changes.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/geq_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/geq_status.h)
- **Purpose:** GEQ threshold parameters.
- **Key symbols/config:** `offset`, `slope`.
- **Dependencies:** Plain struct.
- **Integration role:** Drives green equalisation correction behavior.
- **Risks:** No documented value ranges in struct; consumers rely on algorithm sanity.
- **Study notes:** Compact linear model hints at low-cost ISP parameterization.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/hdr_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/hdr_algorithm.h)
- **Purpose:** HDR algorithm interface.
- **Key symbols/config:** `setMode(modeName)` returning status int; `getChannels()`.
- **Dependencies:** `Algorithm`, STL vector/string.
- **Integration role:** Chooses HDR operating mode and active channels for multi-exposure pipeline.
- **Risks:** String mode selection + int error code requires consistent caller handling.
- **Study notes:** Channel list API links HDR to AGC multi-channel methods.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/hdr_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/hdr_status.h)
- **Purpose:** HDR process metadata (`"hdr.status"`).
- **Key symbols/config:** `mode`, `channel` strings.
- **Dependencies:** `std::string`.
- **Integration role:** Communicates active HDR state/frame channel assignment.
- **Risks:** Free-form strings need stable naming conventions across components.
- **Study notes:** Pairs with `AgcStatus.hdr` field for combined exposure+HDR observability.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/histogram.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/histogram.cpp)
- **Purpose:** Implements histogram utilities (CDF interpolation, quantiles, interval means).
- **Key symbols/config:** `cumulativeFreq`, `quantile` (binary search), `interBinMean`, `interQuantileMean`.
- **Dependencies:** `<cmath>`, assertions, cumulative representation from header.
- **Integration role:** Shared numeric primitive used by exposure/lux and other stats-driven algorithms.
- **Risks:** Relies on assertions for bounds; release builds may not guard misuse. Integer truncation in `items = q * total()` affects extreme quantile precision.
- **Study notes:** Fractional-bin interpolation is used throughout, not just integer bin indexing.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/histogram.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/histogram.h)
- **Purpose:** Histogram container API optimized for quantile/mean queries.
- **Key symbols/config:** Cumulative storage vector, templated constructor from raw bin array, query methods.
- **Dependencies:** STL vector, assertions, fixed-width ints.
- **Integration role:** Generic statistics utility reused across controller algorithms.
- **Risks:** Constructor assumes `num>0`; caller responsibility enforced by assert only.
- **Study notes:** Cumulative representation makes quantile queries efficient (`O(log n)`).

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/lux_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/lux_status.h)
- **Purpose:** Lux estimation output.
- **Key symbols/config:** `lux`, `aperture`.
- **Dependencies:** Plain struct.
- **Integration role:** Exposes scene illuminance estimate for diagnostics/adaptation.
- **Risks:** Comment highlights aperture uncertainty if hardware/aperture state isn’t tracked.
- **Study notes:** Algorithm relies on reference-scene ratio method rather than absolute photometry model.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/meson.build)
- **Purpose:** Build definition for static `rpi_ipa_controller` library.
- **Key symbols/config:** Source list (core + `rpi/*.cpp` implementations), deps (`libcamera_private`), optional `tensorflow-lite` for `awb_nn.cpp`.
- **Dependencies:** Meson option `rpi-awb-nn`.
- **Integration role:** Controls compilation units and optional NN AWB feature inclusion.
- **Risks:** Feature gating on external `tensorflow-lite` availability can create build/runtime behavior differences across environments.
- **Study notes:** Static library packaging implies linkage into higher IPA components.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/metadata.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/metadata.h)
- **Purpose:** Thread-safe key/value metadata store using `std::any`.
- **Key symbols/config:** `set/get`, `merge/mergeCopy`, `erase`, lockable interface (`lock/try_lock/unlock`), `getLocked/setLocked`.
- **Dependencies:** STL `any/map/mutex`, libcamera thread-annotation macros.
- **Integration role:** Central exchange mechanism for per-image and global algorithm communication.
- **Risks:** `std::any_cast` type mismatch throws; callers must keep tag/type contracts consistent. In-place locked access requires strict lock discipline.
- **Study notes:** `merge` moves from `other` (`std::map::merge` semantics), while `mergeCopy` preserves source and only inserts unique keys.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/noise_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/noise_status.h)
- **Purpose:** Base noise profile metadata.
- **Key symbols/config:** `noiseConstant`, `noiseSlope`.
- **Dependencies:** Plain struct.
- **Integration role:** Upstream estimate consumed by denoise/sharpen/tonemap style algorithms.
- **Risks:** No explicit sensor domain (raw vs processed) noted in struct; interpretation must be consistent externally.
- **Study notes:** Minimal linear noise model design.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/pdaf_data.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/pdaf_data.h)
- **Purpose:** PDAF per-region data definitions.
- **Key symbols/config:** `PdafData{conf, phase}` where `phase` is s16 Q4; alias `PdafRegions = RegionStats<PdafData>`.
- **Dependencies:** `region_stats.h`, fixed-width ints.
- **Integration role:** AF algorithms consume regionized phase/confidence measurements.
- **Risks:** Fixed-point format requires correct scaling/sign handling in consumers.
- **Study notes:** Confidence is “arbitrary units,” so thresholds are algorithm/hardware tuned.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/region_stats.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/region_stats.h)
- **Purpose:** Generic container for grid + floating-region statistics.
- **Key symbols/config:** `Region{val,counted,uncounted}`, `init(size,numFloating)`, indexed/point accessors, floating region APIs.
- **Dependencies:** `libcamera::Size/Point`, STL vector.
- **Integration role:** Shared structure behind AGC/AWB/focus/PDAF region stats.
- **Risks:** Out-of-range `get` returns shared default object silently; can hide indexing bugs.
- **Study notes:** Separate floating regions support adaptive windows in addition to fixed grids.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/saturation_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/saturation_status.h)
- **Purpose:** Saturation tuning output.
- **Key symbols/config:** Per-channel shifts `shiftR/G/B` (`uint8_t`).
- **Dependencies:** Plain struct.
- **Integration role:** Compact color adjustment control payload.
- **Risks:** Unsigned 8-bit shifts imply limited dynamic range and likely fixed quantization.
- **Study notes:** Channel-specific shifts suggest balance-preserving saturation implementation detail.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/sharpen_algorithm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/sharpen_algorithm.h)
- **Purpose:** Sharpen control interface.
- **Key symbols/config:** single `setStrength(double)`.
- **Dependencies:** `Algorithm`.
- **Integration role:** User/application sharpness intent entry point.
- **Risks:** One-dimensional API may mask richer internal parameter dependencies.
- **Study notes:** Final hardware parameters are exposed through `SharpenStatus`.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/sharpen_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/sharpen_status.h)
- **Purpose:** Sharpen parameter metadata.
- **Key symbols/config:** `threshold`, `strength`, `limit`, `userStrength`.
- **Dependencies:** Plain struct.
- **Integration role:** Encodes derived sharpening curve behavior and requested input.
- **Risks:** Aggressive values can amplify noise/artifacts; no embedded clamping metadata.
- **Study notes:** Distinguishes requested vs effective strength for transparency/debugging.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/statistics.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/statistics.h)
- **Purpose:** Top-level per-frame statistics container.
- **Key symbols/config:** `RgbySums`, aliases for region types, `Statistics` with histogram set, row sums, AGC/AWB/focus regions, pipeline-position enums.
- **Dependencies:** `histogram.h`, `region_stats.h`, STL memory/vector.
- **Integration role:** Primary input object for algorithm `process()` calls.
- **Risks:** Some histogram members may be unpopulated per comment; algorithms must not assume all are valid each frame.
- **Study notes:** Immutable `agcStatsPos/colourStatsPos` in constructor gives pipeline semantics to every stats object.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/stitch_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/stitch_status.h)
- **Purpose:** Stitch block parameter status.
- **Key symbols/config:** `thresholdLo`, `diffPower`, `motionThreshold`.
- **Dependencies:** Plain struct.
- **Integration role:** Likely used in HDR/frame-stitch blending configuration.
- **Risks:** Limited inline documentation; parameter meaning/range must be sourced from block-specific implementation.
- **Study notes:** Presence indicates explicit control-plane support for motion-aware stitching.

### FILE: [sources/multimedia/libcamera/src/ipa/rpi/controller/tonemap_status.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/controller/tonemap_status.h)
- **Purpose:** Tonemap control metadata.
- **Key symbols/config:** `detailConstant`, `detailSlope`, `iirStrength`, `strength`, `tonemap` curve (`Pwl`).
- **Dependencies:** `libipa/pwl.h`.
- **Integration role:** Supplies parametric + curve data for tone-mapping stage.
- **Risks:** Temporal smoothing (`iirStrength`) and strength interplay can cause lag/overshoot if poorly tuned.
- **Study notes:** Combines scalar shaping terms with explicit LUT/PWL representation for flexible tone response.

