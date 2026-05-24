# Research: sources/multimedia/libcamera/src/ipa/simple/algorithms/meson.build

Source group: `group-025427-8bd493870dba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/adjust.cpp`
- **Purpose:** Implements user-facing image adjustments (`Gamma`, `Contrast`, optional `Saturation`) for the simple software IPA pipeline, wiring controls into per-frame debayer parameters and metadata.
- **Important symbols/config:** `kDefaultGamma` (from header), `kDefaultContrast=1.0`, `kDefaultSaturation=1.0`; `init()` populates `context.ctrlMap`; `prepare()` sets `params->gamma = 1/gamma` and contrast shaping via `tan(clamp(contrast * π/4,...))`; `applySaturation()` applies BT.601 RGB↔YCbCr matrix math to `combinedMatrix`.
- **Dependencies:** `controls::*` IDs, `ControlInfo`, `Matrix<float,3,3>`, `IPAContext` active state fields (`knobs`, `combinedMatrix`, `ccmEnabled`), `DebayerParams`.
- **Integration role:** Sits between control request ingestion (`queueRequest`) and render path (`prepare`), then reports effective values in `process()` metadata.
- **Risks:** Saturation updates mutate `combinedMatrix` in place; correctness depends on pipeline resetting/rebuilding `combinedMatrix` each frame elsewhere. Contrast transfer function near `π/2` uses small epsilon to avoid singularity but still highly nonlinear near max.
- **Study notes:** Trace full per-frame matrix lifecycle to confirm no unintended accumulation across AWB/CCM/Adjust ordering.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/adjust.h`
- **Purpose:** Declares `Adjust` algorithm interface and default gamma constant.
- **Important symbols/config:** `constexpr float kDefaultGamma = 2.2f`; overrides `init/configure/queueRequest/prepare/process`; private `applySaturation()`.
- **Dependencies:** `Algorithm` base alias, `Matrix` type, module-defined IPA context/frame/debayer types.
- **Integration role:** Contract for registration-driven algorithm instantiation (`REGISTER_IPA_ALGORITHM` in `.cpp`).
- **Risks:** Header comment says “Color correction matrix” (likely stale/mismatched description).
- **Study notes:** Verify call order among algorithms to understand when `prepare()` can safely edit color matrix.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/agc.cpp`
- **Purpose:** Implements automatic exposure + analogue gain control from luminance histogram statistics.
- **Important symbols/config:** `kExposureBinsCount=5`, `kExposureOptimal=2.5`, hysteresis `kExposureSatisfactory=0.2`, proportional gain `kExpProportionalGain=0.04`, bounded per-frame step `kExpMaxStep=0.15`; `updateExposure()` prioritizes exposure before gain when dark, inverse when bright.
- **Dependencies:** `SwIspStats::yHistogram`, black level state (`context.activeState.blc.level`), AGC config limits (`exposureMin/Max`, `againMin/Max`, `again10`, `againMinStep`, `lineDuration`), control metadata IDs (`ExposureTime`, `AnalogueGain`).
- **Integration role:** Uses stats to update sensor settings in frame context and persist last valid AGC state for stat-invalid frames.
- **Risks:** Bin index math (`yHistValsPerBinMod`) is non-obvious and sensitive to histogram size divisibility; bright-path exposure decrement uses `std::min(next, exposure - 1)` which can jump by at least one each iteration; behavior depends on integer truncation.
- **Study notes:** Validate convergence and stability under flicker/step-light scenes; inspect sensor write-back stage to ensure updated frameContext values are actually applied to hardware timing.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/agc.h`
- **Purpose:** Declares AGC algorithm with processing-only public API and internal exposure update helper.
- **Important symbols/config:** `process()` override and private `updateExposure(...)`.
- **Dependencies:** `Algorithm` base and IPA context/frame/stat/control abstractions.
- **Integration role:** AGC is computed in `process()` phase (post-stats), not `prepare()`.
- **Risks:** No explicit `init/configure` override in class; relies on context defaults being valid before first `process()`.
- **Study notes:** Cross-check where AGC config values are populated to avoid uninitialized bounds/steps.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/algorithm.h`
- **Purpose:** Defines local alias `ipa::soft::Algorithm` to template specialization `libcamera::ipa::Algorithm<Module>`.
- **Important symbols/config:** `using Algorithm = libcamera::ipa::Algorithm<Module>;`
- **Dependencies:** `libipa/algorithm.h`, local `module.h`.
- **Integration role:** Unifies algorithm class signatures across all simple IPA algorithms.
- **Risks:** Any `Module` interface change cascades to all algorithm overrides.
- **Study notes:** Inspect `module.h` for exact `Context`, `FrameContext`, and stage-callback semantics.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/awb.cpp`
- **Purpose:** Implements auto white balance using channel sums and black-level-compensated statistics; publishes gains and estimated color temperature.
- **Important symbols/config:** `configure()` initializes gains to unity; `prepare()` left-multiplies `combinedMatrix` by gain matrix and sets debayer gains; `process()` computes corrected `sum` with `offset = blackLevel * nPixels`, clamps max red/blue gain to `4.0`, estimates CCT with `estimateCCT`.
- **Dependencies:** `SwIspStats` (`yHistogram`, `sum_`, `valid`), black-level state, `RGB` utility type, `libipa/colours.h`, control metadata (`ColourGains`, `ColourTemperature`).
- **Integration role:** Provides AWB gains used by matrix pipeline and CCT consumed by CCM interpolation.
- **Risks:** Uses luminance histogram total pixel count to derive offset for RGB sums; assumption is only valid if stats domains are aligned. Gain hard clamp may stall correction in extreme illuminants.
- **Study notes:** Confirm `sum_` semantics and scaling relative to `blackLevel`; check algorithm ordering so AWB temperature is ready before CCM `prepare()`.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/awb.h`
- **Purpose:** Declares AWB algorithm with `configure/prepare/process` stages.
- **Important symbols/config:** No private members; stateless aside from shared context state.
- **Dependencies:** `Algorithm` base.
- **Integration role:** AWB state lives in `context.activeState.awb`, not class fields.
- **Risks:** Stateless class means all persistence correctness depends on context lifecycle/thread safety.
- **Study notes:** Review `IPAContext` AWB struct for defaults and numeric types.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/blc.cpp`
- **Purpose:** Handles black level: tuning-file initialization, debayer parameter latching, metadata reporting, and optional auto-estimation from histogram low-end occupancy.
- **Important symbols/config:** Reads `tuningData["blackLevel"]` (16-bit) and shifts to 8-bit; default fallback `16`; auto mode ignores lowest `2%` (`ignoredPercentage`) to locate black threshold under current level.
- **Dependencies:** `ValueNode`, `SwIspStats::yHistogram`, AGC-related frame sensor values for recompute gating, `controls::SensorBlackLevels`.
- **Integration role:** Provides black level used by AWB and AGC histogram indexing; also writes per-frame debayer black-level parameter.
- **Risks:** Auto-update only when exposure/gain changed; may miss drift at constant exposure. Histogram-based heuristic is simple and may be noisy in low-light or clipped scenes.
- **Study notes:** Check when `context.configuration.black.level` is set externally to understand when auto mode is bypassed.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/blc.h`
- **Purpose:** Declares `BlackLevel` algorithm and optional tuned level cache.
- **Important symbols/config:** `std::optional<uint8_t> definedLevel_`; overrides `init/configure/prepare/process`.
- **Dependencies:** `algorithm.h`, `<optional>`, fixed-width integer types.
- **Integration role:** Bridge between static tuning, runtime stats, and shared active/configuration state.
- **Risks:** 16-bit to 8-bit shift assumes tuning input scale exactly matches expectation.
- **Study notes:** Verify tuning schema docs for `blackLevel` units/bit-depth.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/ccm.cpp`
- **Purpose:** Applies color correction matrix selected by interpolating against color temperature.
- **Important symbols/config:** `kTemperatureThreshold=100` K for CCM update hysteresis; `init()` parses `ccms` table (`ct` key, `ccm` value) and sets `context.ccmEnabled=true`; `prepare()` updates `currentCcm_` only on threshold crossings.
- **Dependencies:** `Interpolator<Matrix<float,3,3>>`, AWB temperature (`context.activeState.awb.temperatureK`), control metadata (`ColourCorrectionMatrix`), shared `combinedMatrix`.
- **Integration role:** Color pipeline stage after AWB temperature estimation; emits CCM metadata and contributes to final combined transform.
- **Risks:** `lastCt_` has no constructor initialization but is guarded by `!currentCcm_` before diff check. If YAML parse fails, CCM disabled path must be handled by downstream code.
- **Study notes:** Validate algorithm execution order and how `combinedMatrix` is reset each frame to avoid transform accumulation artifacts.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/ccm.h`
- **Purpose:** Declares CCM algorithm and interpolation state.
- **Important symbols/config:** `lastCt_`, `Interpolator<Matrix<float,3,3>> ccm_`, `std::optional<Matrix<float,3,3>> currentCcm_`.
- **Dependencies:** matrix/interpolator utilities and base algorithm interface.
- **Integration role:** Maintains lightweight temporal state for CCM update throttling.
- **Risks:** State is temperature-driven only; no scene-content confidence gating.
- **Study notes:** Inspect interpolator behavior at CT range boundaries and extrapolation policy.

## `sources/multimedia/libcamera/src/ipa/simple/algorithms/meson.build`
- **Purpose:** Build manifest listing compiled simple IPA algorithm sources.
- **Important symbols/config:** `soft_simple_ipa_algorithms` includes `adjust.cpp`, `awb.cpp`, `agc.cpp`, `blc.cpp`, `ccm.cpp`.
- **Dependencies:** Meson build integration in parent `src/ipa/simple` targets.
- **Integration role:** Defines algorithm translation units linked into the simple IPA module.
- **Risks:** Header-only/interface files are not listed (expected), but adding new algorithm `.cpp` requires updating this list.
- **Study notes:** Check parent Meson files for registration discovery and link-time inclusion assumptions.

