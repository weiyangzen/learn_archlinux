# Research: sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/compress.cpp

Source group: `group-025401-4b59af5560ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/agc.cpp`
- **Purpose:** Mean-luminance AGC/AEC core: parses AE tuning, handles auto/manual exposure+gain controls, configures AE/histogram blocks, computes next EV via `AgcMeanLuminance`, emits metadata.
- **Important symbols/config:** `parseMeteringModes()`, `computeHistogramPredivider()`, `queueRequest()/prepare()/process()`, `estimateLuminance()`, `processFrameDuration()`, `meteringModes_`, `expMeans_`, `weights_`.
- **Dependencies:** `AgcMeanLuminance` base, rkisp1 stats/params structs, `libipa::Histogram`, control IDs, shared `IPAContext` (sensor limits, WDR constraint, compress support).
- **Integration role:** Central exposure loop; consumes AE+hist stats, applies WDR constraints, coordinates with compress quantization gain, publishes AGC state/controls used by other blocks.
- **Risks:** Histogram mode tradeoff (RGB combined vs Y mode accuracy), rough luminance saturation model, metadata/manual transitions rely on frame timing assumptions, TODOs around weights/AWB gain in luminance estimate.
- **Study notes:** Read with `AgcMeanLuminance` implementation to understand `setLimits()/calculateNewEv()` and constraint semantics.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/agc.h`
- **Purpose:** AGC class contract for rkisp1 IPA.
- **Important symbols/config:** Inherits `Algorithm` + `AgcMeanLuminance`; declares per-frame lifecycle methods and private helpers (`fillMetadata`, `computeHistogramPredivider`).
- **Dependencies:** `rkisp1-config.h`, geometry/span/utils, shared IPA types.
- **Integration role:** Connects generic AGC math (`AgcMeanLuminance`) to rkisp1 hardware programming and controls.
- **Risks:** State spans (`expMeans_`, `weights_`) must match live stats buffer lifetime in `process()`.
- **Study notes:** Track control flow with `.cpp` to map what lives in active state vs frame context.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/algorithm.h`
- **Purpose:** Minimal rkisp1 algorithm base wrapper.
- **Important symbols/config:** `disabled_`, `supportsRaw_` flags.
- **Dependencies:** `libipa::Algorithm<Module>`.
- **Integration role:** Common base toggles algorithm enablement/raw compatibility in module orchestration.
- **Risks:** Flags are plain public members; misuse possible without stricter API.
- **Study notes:** Find where module manager reads these flags to understand runtime selection.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/awb.cpp`
- **Purpose:** AWB pipeline with auto/manual controls, selectable AWB backend (`grey`/`bayes`), and rkisp1 AWB stats interpretation.
- **Important symbols/config:** `RkISP1AwbStats`, `calculateRgbMeans()`, `kMeanMinThreshold`, controls (`AwbEnable`, `ColourGains`, `ColourTemperature`), smoothing factor `speed=0.2`.
- **Dependencies:** `AwbAlgorithm` interface (`AwbGrey`, `AwbBayes`), CCM state (inverse matrix), lux input, rkisp1 AWB block/stat formats.
- **Integration role:** Produces gains/temperature for AWB gain block; upstream for CCM/LSC temperature-driven interpolation.
- **Risks:** Manual `ColourGains` path leaves temperature metadata approximate (noted TODO); YCbCr->RGB conversion relies on hardware model and clamping.
- **Study notes:** Compare behaviour between `rgbMode_` false/true and backend algorithm tuning expectations.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/awb.h`
- **Purpose:** AWB class interface and private RGB-mean extraction helper.
- **Important symbols/config:** `awbAlgo_` strategy pointer, `rgbMode_`.
- **Dependencies:** `libipa/awb.h`, interpolator/vector internals.
- **Integration role:** Encapsulates AWB control/state plumbing around pluggable AWB algorithm.
- **Risks:** `rgbMode_` default false with no shown control to toggle.
- **Study notes:** Check tuning keys consumed by backend algorithms to see runtime variability.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/blc.cpp`
- **Purpose:** Black level setup and metadata publication.
- **Important symbols/config:** Reads tuning `R/Gr/Gb/B`, prefers `camHelper->blackLevel()`, programs `CompandBls` or legacy `Bls`, sets `SensorBlackLevels`.
- **Dependencies:** Sensor helper, param format capability, compand presence.
- **Integration role:** One-time pipeline black offset config; supports raw metadata path via `supportsRaw_`.
- **Risks:** Deprecated tuning override may hide helper values; bit-shift scaling assumes expected source bit depth.
- **Study notes:** Verify per-sensor helper black-level units versus BLS/Compand register expectations.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/blc.h`
- **Purpose:** BLC algorithm declaration and stored per-channel levels.
- **Important symbols/config:** `supported_`, 4x `int16_t` channel levels.
- **Dependencies:** Base `Algorithm`.
- **Integration role:** Holds persistent one-time hardware config data.
- **Risks:** `supported_` must be initialized via `configure()` before first `prepare()`.
- **Study notes:** Confirm module lifecycle guarantees `configure()` precedes `prepare()`.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/ccm.cpp`
- **Purpose:** Color correction matrix selection/programming (auto by CT or manual control).
- **Important symbols/config:** Interpolators `ccm_`, `offsets_`; `setParameters()` quantizes with `Q<4,7>`; control `ColourCorrectionMatrix`.
- **Dependencies:** AWB temperature, interpolator YAML parsing, rkisp1 CTK block.
- **Integration role:** Writes CTK matrix each frame as needed; feeds CCM into frame context for AWB raw-mean back-calculation.
- **Risks:** Missing YAML gracefully falls back to identity/zero offsets (safe but color quality degraded).
- **Study notes:** Check tuning `ccms` table density versus interpolation quality across CT range.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/ccm.h`
- **Purpose:** CCM class API/state.
- **Important symbols/config:** `ct_` cache, matrix/offset interpolators.
- **Dependencies:** rkisp1 config struct, matrix/interpolator types.
- **Integration role:** Encapsulates temperature-driven CCM state and hardware mapping.
- **Risks:** Declares `parseYaml()` but no implementation/use in shown code (stale declaration).
- **Study notes:** Cleanup candidate: remove unused declaration or implement.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/compress.cpp`
- **Purpose:** Programs compand compression curve for quantization gain compensation.
- **Important symbols/config:** `kRkISP1CompressInBits=20`, `OutBits=12`, per-point curve generation from `frameContext.compress.gain`.
- **Dependencies:** Extensible params format + compand HW capability; driven by other algorithms (AGC).
- **Integration role:** Passive block: enabled/configured externally each frame.
- **Risks:** Assumes static log-step model; no explicit guard for pathological gain values.
- **Study notes:** Inspect interaction with HDR plans (comment notes future separation of reported/applied gains).

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/compress.h`
- **Purpose:** Compression algorithm declaration.
- **Important symbols/config:** Overrides only `configure()` and `prepare()`.
- **Dependencies:** Base `Algorithm`.
- **Integration role:** Hardware capability gate + curve emission.
- **Risks:** No `process()` metadata path; observability relies on other controls/logging.
- **Study notes:** Consider adding debug metadata if runtime tuning needed.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/cproc.cpp`
- **Purpose:** User-driven color processing controls (brightness/contrast/hue/saturation).
- **Important symbols/config:** fixed-point wrappers (`BrightnessQ`, etc.), `kHueScale=-90`, update-on-change model.
- **Dependencies:** rkisp1 CPROC block, control IDs.
- **Integration role:** Straight mapping from request controls to hardware params + metadata reflection.
- **Risks:** Hue sign/scale inversion is hardware-specific; incorrect assumptions elsewhere can invert UX expectation.
- **Study notes:** Verify control range semantics against application/UI expectations.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/cproc.h`
- **Purpose:** CPROC algorithm interface.
- **Important symbols/config:** lifecycle methods only.
- **Dependencies:** base types.
- **Integration role:** Lightweight stateless adapter over active/frame state.
- **Risks:** None obvious beyond `.cpp` logic.
- **Study notes:** N/A.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/dpcc.cpp`
- **Purpose:** Parses tuning and programs defect-pixel cluster correction methods.
- **Important symbols/config:** `config_` population from YAML `sets` and method-specific fields (`pg-factor`, `ro-limits`, `rg-factor`, `rnd-*`, `line-*`).
- **Dependencies:** rkisp1 DPCC macros/bitfields, tuning schema.
- **Integration role:** One-time ISP defect correction setup at frame 0.
- **Risks:** Heavy bitfield composition is error-prone; limited validation of numeric ranges beyond type width.
- **Study notes:** Cross-check tuning schema docs with macro packing expectations.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/dpcc.h`
- **Purpose:** DPCC declaration with stored hardware config blob.
- **Important symbols/config:** `rkisp1_cif_isp_dpcc_config config_`.
- **Dependencies:** base algorithm infra.
- **Integration role:** Persistent precomputed config for `prepare()`.
- **Risks:** If tuning omits fields, defaults can silently enable suboptimal behaviour.
- **Study notes:** Useful to trace default zero-init impact per submethod bit.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/dpf.cpp`
- **Purpose:** Denoise pre-filter setup and runtime enable/disable via noise-reduction control.
- **Important symbols/config:** Domain/range filter parsing (`DomainFilter`, `NoiseLevelFunction`, `FilterStrength`), `dpf.denoise` state, AWB/LSC gain-usage mode selection.
- **Dependencies:** rkisp1 DPF/DPFStrength blocks, draft noise-reduction control, AWB/LSC enable states.
- **Integration role:** Bridges static tuning and runtime denoise mode; configures gain source coupling.
- **Risks:** Control mapping collapses multiple modes to same boolean enable; no quality-level differentiation.
- **Study notes:** Compare with `filter.cpp` denoise path to understand overlapping denoise controls.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/dpf.h`
- **Purpose:** DPF declaration with cached config structs.
- **Important symbols/config:** `config_`, `strengthConfig_`.
- **Dependencies:** rkisp1 types.
- **Integration role:** Holds parsed tuning for quick frame-time programming.
- **Risks:** None beyond tuning validation in `.cpp`.
- **Study notes:** N/A.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/filter.cpp`
- **Purpose:** Demosaic-stage denoise/sharpness filter control from user controls.
- **Important symbols/config:** Sharpness control [0..10], denoise mapping from draft noise mode, lookup tables for many FLT coefficients.
- **Dependencies:** rkisp1 FLT block, draft noise-reduction control.
- **Integration role:** Programs edge/noise filters when controls change.
- **Risks:** Apparent dead/unreachable branches (`denoise == 9/10`, `denoise > 7`) given current denoise mapping to 0/1/3; likely legacy logic mismatch.
- **Study notes:** Validate intended denoise scale; this is a high-priority cleanup/bug-check area.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/filter.h`
- **Purpose:** Filter algorithm interface.
- **Important symbols/config:** init/queueRequest/prepare only.
- **Dependencies:** base algorithm.
- **Integration role:** lightweight control-to-hardware mapper.
- **Risks:** none additional.
- **Study notes:** N/A.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/goc.cpp`
- **Purpose:** Gamma-out curve generation (user control + default tuning gamma).
- **Important symbols/config:** `defaultGamma_`, log-segment layout, per-knot `pow(x, 1/gamma)` mapping, `controls::Gamma`.
- **Dependencies:** rkisp1 GOC V10 sample count assumption, hardware gamma block.
- **Integration role:** Updates output tone curve on demand; metadata echoes gamma.
- **Risks:** Explicitly unsupported for V12 path; hard fail in `init()`.
- **Study notes:** If V12 support needed, this file is a clear extension point.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/goc.h`
- **Purpose:** Gamma out algorithm declaration.
- **Important symbols/config:** `defaultGamma_`.
- **Dependencies:** base algorithm.
- **Integration role:** minimal state holder for control default/current value.
- **Risks:** none beyond version gating in `.cpp`.
- **Study notes:** N/A.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/gsl.cpp`
- **Purpose:** Sensor de-gamma/linearization via tuned piecewise curves.
- **Important symbols/config:** parses `x-intervals` and `y.{red,green,blue}`, packs `gammaDx_`, programs `Sdg` block on frame 0.
- **Dependencies:** rkisp1 SDG block and curve size constants, tuning schema.
- **Integration role:** Early pipeline calibration for sensor nonlinearity correction.
- **Risks:** Tight expected array sizes; malformed tuning fails hard.
- **Study notes:** Confirm tuning values respect documented delta constraints between Y points.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/gsl.h`
- **Purpose:** GSL declaration with packed x-intervals and per-channel curves.
- **Important symbols/config:** `gammaDx_[2]`, curve vectors.
- **Dependencies:** base algorithm.
- **Integration role:** stores parsed calibration for one-shot programming.
- **Risks:** None beyond parsing assumptions.
- **Study notes:** N/A.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/lsc.cpp`
- **Purpose:** Lens shading correction with CT interpolation, optional polynomial/table tuning formats, crop-aware resampling.
- **Important symbols/config:** `ShadingDescriptor` hierarchy, loaders (`LscTableLoader`, `LscPolynomialLoader`), `parseSizes()`, `quantize()`, CT hysteresis (`lastAppliedCt_`, quantized step).
- **Dependencies:** AWB temperature, sensor/crop geometry, rkisp1 LSC table format, `Interpolator`.
- **Integration role:** Produces per-channel gain tables tied to CT and sensor crop; enables/disables via control.
- **Risks:** Size-sum constraints and rounding are delicate; table path cannot truly resample crop; interpolation quality depends on tuning CT coverage.
- **Study notes:** This is structurally complex; focus on init/configure/prepare phases and descriptor abstraction.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/lsc.h`
- **Purpose:** LSC class contract and component/descriptor types.
- **Important symbols/config:** `Components` (r/gr/gb/b tables), `ShadingDescriptorMap`, cached x/y gradient and sector sizes.
- **Dependencies:** rkisp1 LSC constants, interpolator.
- **Integration role:** Defines extensibility point for multiple LSC data representations.
- **Risks:** Memory footprint can grow with many CT sets.
- **Study notes:** Good reference for tuning schema expectations (per-channel tables at each CT).

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/lux.cpp`
- **Purpose:** Estimates scene lux from exposure/gain/histogram and shares it with other algorithms.
- **Important symbols/config:** `lux_.parseTuningData()`, metadata publishes previous-frame-used lux, histogram-built estimate in `process()`.
- **Dependencies:** `libipa::Lux`, histogram stats, sensor timing/gain.
- **Integration role:** Side-channel metric used by AGC/AWB-like algorithms for scene adaptation.
- **Risks:** Duplicated histogram derivation noted (potential drift/perf overhead if AGC path changes).
- **Study notes:** Review `libipa/lux.h` model to interpret sensitivity to histogram shape and calibration.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/lux.h`
- **Purpose:** Lux algorithm declaration with embedded `ipa::Lux` model.
- **Important symbols/config:** `ipa::Lux lux_`.
- **Dependencies:** libipa lux helper.
- **Integration role:** Wrapper around shared lux estimator.
- **Risks:** none obvious.
- **Study notes:** N/A.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/meson.build`
- **Purpose:** Registers rkisp1 IPA algorithm source list for build.
- **Important symbols/config:** `rkisp1_ipa_algorithms = files([...])`.
- **Dependencies:** Meson target wiring elsewhere.
- **Integration role:** Inclusion gate; missing file here means algorithm never built/registered.
- **Risks:** Manual list maintenance required when adding/removing algorithms.
- **Study notes:** Check corresponding module registration if introducing new algorithm files.

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/wdr.cpp`
- **Purpose:** Global tone-mapping WDR controller with multiple curve strategies and AGC exposure constraint coupling.
- **Important symbols/config:** controls (`WdrMode`, `WdrStrength`, `WdrMaxBrightPixels`), strategies (`applyCompensationLinear/Power/Exponential/HistogramEqualization`), constraint defaults (`MaxBrightPixels=0.02`, `yTarget=0.95`), tone curve packing.
- **Dependencies:** rkisp1 WDR block, histogram stats, AGC active target, `AgcConstraint` structure.
- **Integration role:** Adds highlight-protection constraint into AGC loop and compensates with tone curve gain; updates active WDR gain from histogram.
- **Risks:** Numerical stability/edge handling in exponential solver; quantization/clamping of `ym` may distort intended curve; behaviour strongly stats-dependent.
- **Study notes:** Key cross-module coupling point with AGC (`activeState.wdr.constraint` and `activeState.wdr.gain`).

### `sources/multimedia/libcamera/src/ipa/rkisp1/algorithms/wdr.h`
- **Purpose:** WDR interface/state for mode handling and curve generation.
- **Important symbols/config:** exposure-constraint params, histogram cache, interval/x/y tone-curve arrays.
- **Dependencies:** control IDs, rkisp1 config, base algorithm.
- **Integration role:** Holds persistent WDR model state across frames.
- **Risks:** Internal state coherence (hist cache + gain + mode) depends on regular stats availability.
- **Study notes:** Map each private curve method to corresponding control mode for debugging.

