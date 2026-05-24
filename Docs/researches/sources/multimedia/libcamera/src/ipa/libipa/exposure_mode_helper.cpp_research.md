# Research: sources/multimedia/libcamera/src/ipa/libipa/exposure_mode_helper.cpp

Source group: `group-025396-12bc9505bab3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/agc_mean_luminance.cpp`
- **Purpose:** Implements a reusable mean-luminance AEGC core: parse tuning, estimate gain, clamp by histogram constraints, smooth EV changes, split EV into exposure time/analog/digital gains.
- **Important symbols/config:** `kNumStartupFrames`, `kDefaultRelativeLuminanceTarget`, `kMaxRelativeLuminanceTarget`, `kDefaultLuxLevel`; tuning keys `relativeLuminanceTarget`, `AeConstraintMode`, `AeExposureMode`.
- **Dependencies:** `Pwl`, `Histogram`, `ExposureModeHelper`, `ValueNode`, libcamera controls/maps (`AeConstraintModeNameValueMap`, `AeExposureModeNameValueMap`), logging.
- **Integration role:** Base class for IPA-specific AGC implementations (must override `estimateLuminance()`, call `parseTuningData()` in init, `setLimits()/resetFrameCount()` in configure, and `calculateNewEv()` in process).
- **Risks/study notes:** Missing/invalid mode IDs can silently yield empty constraint vectors (`constraintModes_[id]` access pattern); lux-dependent target warns late and falls back to default; `effectiveExposureValue == 0` is treated as bug path with emergency `10ms` split.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/agc_mean_luminance.h`
- **Purpose:** Declares `AgcMeanLuminance` API/state for platform AGC reuse.
- **Important symbols/config:** `AgcConstraint` (`Lower`/`Upper`, `qLo/qHi`, `Pwl yTarget`), control map getters, `setExposureCompensation()`, `setLux()`, `setLimits()`, `calculateNewEv()`.
- **Dependencies:** `ExposureModeHelper`, `Histogram`, `Pwl`, `ValueNode`, `ControlInfoMap`.
- **Integration role:** Contract layer between generic AGC logic and hardware-specific luminance estimation.
- **Risks/study notes:** `estimateLuminance()` is pure virtual and correctness-critical; internal state (`filteredExposure_`, `frameCount_`, `lux_`) drives convergence behavior.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/algorithm.cpp`
- **Purpose:** Documentation unit for generic IPA algorithm interface and registration flow.
- **Important symbols/config:** Doc for `Algorithm`, `AlgorithmFactory`, `REGISTER_IPA_ALGORITHM`.
- **Dependencies:** Header-only runtime behavior lives in `algorithm.h`.
- **Integration role:** Explains lifecycle expectations (`init/configure/queueRequest/prepare/process`), including async guidance for heavy processing.
- **Risks/study notes:** No executable logic here; semantic constraints are in docs.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/algorithm.h`
- **Purpose:** Templated base interface and factory mechanism for IPA algorithms.
- **Important symbols/config:** `Algorithm<_Module>` virtual hooks; `AlgorithmFactoryBase` auto-registers via `_Module::registerAlgorithm`; macro `REGISTER_IPA_ALGORITHM`.
- **Dependencies:** module-specific `Context/Config/FrameContext/Params/Stats`, `ControlList`, `ValueNode`.
- **Integration role:** Core plugin-like mechanism allowing module-level dynamic creation by name.
- **Risks/study notes:** Registration occurs via static initialization; ordering and linkage of translation units matter for discoverability.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/awb.cpp`
- **Purpose:** Implements common AWB mode parsing in `AwbAlgorithm::parseModeConfigs()`.
- **Important symbols/config:** Tuning key `AwbMode` with per-mode `lo`/`hi`; validates against `controls::AwbModeNameValueMap`; populates `controls_[AwbMode]`.
- **Dependencies:** `ValueNode`, control IDs/maps, logging.
- **Integration role:** Shared parser used by concrete AWB algorithms (`AwbBayes`, potentially others).
- **Risks/study notes:** Hard-fails if no valid modes; optional default mode (`def`) must exist in parsed map or returns `-EINVAL`.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/awb.h`
- **Purpose:** Defines AWB abstraction types and interface.
- **Important symbols/config:** `AwbResult` (gains + CCT), `AwbStats` abstract provider, `AwbAlgorithm` abstract methods + mode/config storage.
- **Dependencies:** `ControlInfoMap`, `ControlList`, `ValueNode`, `RGB`.
- **Integration role:** Boundary between hardware stats extraction and algorithm logic.
- **Risks/study notes:** `AwbStats` implementations must normalize errors consistently across hardware for comparable behavior.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/awb_bayes.cpp`
- **Purpose:** Bayesian AWB implementation with CT curve search + lux priors.
- **Important symbols/config:** `kSearchStep`, `readPriors()` (`priors` with `lux`, `ct[]`, `probability[]`), `transversePos/Neg`, mode control handling, coarse/fine likelihood search.
- **Dependencies:** `AwbAlgorithm`, `Pwl`, `Interpolator`, `AwbStats`, colour helpers, `AwbMode` control.
- **Integration role:** Advanced AWB engine combining scene statistics (`computeColourError`) and environment priors (`lux`).
- **Risks/study notes:** Prior probabilities must be > `1e-6` (log domain); malformed priors hard-fail init; search quality depends heavily on tuning and `AwbStats::computeColourError()` shape.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/awb_bayes.h`
- **Purpose:** Declares `AwbBayes` algorithm and internal search helpers.
- **Important symbols/config:** `Interpolator<Pwl> priors_`, `Interpolator<Vector<double,2>> colourGainCurve_`, CT mapping pwls (`ctR_`, `ctB_`), `currentMode_`.
- **Dependencies:** `awb.h`, `interpolator.h`, `pwl.h`.
- **Integration role:** Concrete AWB strategy selectable by IPA module.
- **Risks/study notes:** `currentMode_` points into `modes_`; valid after successful mode parsing only.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/awb_grey.cpp`
- **Purpose:** Simple grey-world AWB implementation.
- **Important symbols/config:** Optional `colourGains` curve for manual CCT conversion; runtime AWB gains from `rgbMeans()` ratios.
- **Dependencies:** `AwbStats`, `Interpolator`, `estimateCCT()`.
- **Integration role:** Lightweight fallback/portable AWB algorithm.
- **Risks/study notes:** Ignores lux; if `colourGains` parsing fails, auto AWB still runs but manual CCT path returns `nullopt`.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/awb_grey.h`
- **Purpose:** Declares `AwbGrey` and optional color gain curve storage.
- **Important symbols/config:** `std::optional<Interpolator<Vector<double,2>>> colourGainCurve_`.
- **Dependencies:** `awb.h`, `interpolator.h`.
- **Integration role:** Minimal AWB provider conforming to shared interface.
- **Risks/study notes:** Manual-color-temperature support is conditional on tuning data presence.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/camera_sensor_helper.cpp`
- **Purpose:** Implements sensor-specific gain/black-level helpers and factory registry with many built-in sensor specializations.
- **Important symbols/config:** Generic gain models (`AnalogueGainLinear`, `AnalogueGainExp`), `gainCode()`, `gain()`, `quantizeGain()`, registry create/register/factories.
- **Dependencies:** `<variant>`, math/log, static factory pattern.
- **Integration role:** Shared translation layer between physical gain and sensor control codes; used by exposure splitting/quantization paths.
- **Risks/study notes:** Several models are empirical/todo-validated; duplicate factory names are not actively prevented; factory lookup is linear scan.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/camera_sensor_helper.h`
- **Purpose:** Declares helper API and registration macros/classes.
- **Important symbols/config:** `blackLevel()`, virtual `gainCode()/gain()`, `quantizeGain()`, `REGISTER_CAMERA_SENSOR_HELPER`.
- **Dependencies:** optional/variant/factory machinery.
- **Integration role:** Extensibility point for new sensors.
- **Risks/study notes:** Correctness of derived gain model directly impacts AGC and lux estimation quality.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/colours.cpp`
- **Purpose:** Shared color math helpers.
- **Important symbols/config:** `rec601LuminanceFromRGB()`, `estimateCCT()` polynomial approximation from transformed XYZ/xy.
- **Dependencies:** internal vector/matrix math.
- **Integration role:** Used by AWB/AGC-adjacent modules for luminance/CCT estimation.
- **Risks/study notes:** `estimateCCT()` normalizes by `xyz.sum()` with no explicit zero guard.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/colours.h`
- **Purpose:** Declares cross-IPA color helper APIs.
- **Important symbols/config:** function declarations only.
- **Dependencies:** `RGB` vector type.
- **Integration role:** Shared utility header.
- **Risks/study notes:** Numeric conventions (input scaling) are implicit and should be kept consistent across users.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/exposure_mode_helper.cpp`
- **Purpose:** Splits target exposure into exposure time, analog gain, quantization gain, and digital gain with staged policy.
- **Important symbols/config:** stage vectors (`exposureTimes_`, `gains_`), runtime limits (`setLimits`), quantization via `CameraSensorHelper`.
- **Dependencies:** duration math, sensor helper quantization.
- **Integration role:** Core helper used by AGC algorithms (`AgcMeanLuminance`) to implement `AeExposureMode`.
- **Risks/study notes:** Requires `setLimits()` before use (`ASSERT`s enforce); quantization math depends on line duration and sensor helper validity.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/exposure_mode_helper.h`
- **Purpose:** Declares staged exposure-splitting helper interface.
- **Important symbols/config:** `splitExposure()` return tuple semantics, min/max getters.
- **Dependencies:** `Span`, `Duration`, `CameraSensorHelper`.
- **Integration role:** Reusable AEGC policy component.
- **Risks/study notes:** `sensorHelper_` is raw pointer; caller must maintain lifetime until reconfigure.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/fc_queue.cpp`
- **Purpose:** Documentation unit for frame-context queue behavior.
- **Important symbols/config:** Describes underrun/overflow semantics and lifecycle.
- **Dependencies:** Implementation is templated in header.
- **Integration role:** Guidance for IPA per-frame state management.
- **Risks/study notes:** No runtime code here.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/fc_queue.h`
- **Purpose:** Implements fixed-size circular frame-context queue template.
- **Important symbols/config:** `alloc()`, `get()`, `clear()`, internal `init()`, base `FrameContext` fields (`frame`, `initialised`).
- **Dependencies:** logging and `std::vector`.
- **Integration role:** Central per-frame state carrier across request/prepare/process stages.
- **Risks/study notes:** Overflow is fatal (`LOG(Fatal)`); underruns auto-initialize and warn, potentially dropping intended per-frame controls.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/fixedpoint.cpp`
- **Purpose:** Documentation unit for fixed-point traits/type aliases.
- **Important symbols/config:** Explains `FixedPointQTraits`, `Q`, `UQ`.
- **Dependencies:** behavior implemented in header.
- **Integration role:** API docs for quantized numeric types.
- **Risks/study notes:** No executable logic here.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/fixedpoint.h`
- **Purpose:** Implements fixed-point quantization traits and aliases over `Quantized`.
- **Important symbols/config:** compile-time limits (`bits <= 24`), `fromFloat()/toFloat()`, sign-extension logic, `details::qtype()`, aliases `Q<I,F>`/`UQ<I,F>`.
- **Dependencies:** `quantized.h`, type traits, clamp/round math.
- **Integration role:** Type-safe representation for hardware fixed-point registers.
- **Risks/study notes:** Precision guard intentionally blocks >24-bit formats; clamping/rounding behavior is policy-defining for all users.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/histogram.cpp`
- **Purpose:** Implements cumulative histogram + quantile/inter-quantile mean operations.
- **Important symbols/config:** constructors from raw bins, `cumulativeFrequency()`, `quantile()`, `interQuantileMean()`.
- **Dependencies:** `Span`, `utils::enumerate`, math/asserts.
- **Integration role:** Foundational stat primitive used by AGC and lux estimation.
- **Risks/study notes:** Assumes non-empty/valid totals; edge cases with empty data or zero cumulative mass can destabilize downstream divisions.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/histogram.h`
- **Purpose:** Declares histogram container and transform constructor.
- **Important symbols/config:** template transform constructor, accessors (`bins/data/total`), quantile APIs.
- **Dependencies:** base span/utils headers.
- **Integration role:** Shared stats abstraction across IPA algorithms.
- **Risks/study notes:** Type of `Transform` must be invocable on `uint32_t`; no explicit runtime guard for pathological transformed totals.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/interpolator.cpp`
- **Purpose:** Documentation unit for generic keyed interpolation helper.
- **Important symbols/config:** docs for YAML ingestion and interpolation semantics.
- **Dependencies:** executable template code in header.
- **Integration role:** Shared mechanism for CT/lux-dependent table interpolation.
- **Risks/study notes:** No runtime logic here.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/interpolator.h`
- **Purpose:** Implements map-based interpolation with lightweight cache.
- **Important symbols/config:** `readYaml()`, `setData()`, `getInterpolated()`, overridable `interpolate()` default linear blend.
- **Dependencies:** `ValueNode`, logging, map/optional.
- **Integration role:** Used in AWB priors, colour-gain curves, and other tuning-driven interpolation.
- **Risks/study notes:** `readYaml()` parses key via `std::stoul` from string; malformed key formats can throw before graceful error handling.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/lsc_polynomial.cpp`
- **Purpose:** Documentation unit for lens-shading even radial polynomial helper.
- **Important symbols/config:** DNG-style 5-coefficient model and reference-image normalization.
- **Dependencies:** implementation lives in header.
- **Integration role:** Shared LSC math utility.
- **Risks/study notes:** No runtime code here.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/lsc_polynomial.h`
- **Purpose:** Implements radial polynomial sampling and YAML accessor.
- **Important symbols/config:** coefficients `k0..k4`, center `cx/cy`, `setReferenceImageSize()`, `sampleAtNormalizedPixelPos()`, `getM()`.
- **Dependencies:** geometry `Size`, `ValueNode` accessor specialization, math.
- **Integration role:** Enables tuning-driven vignette/lens shading models.
- **Risks/study notes:** `ValueNode::Accessor<ipa::LscPolynomial>` logs missing params but still dereferences optionals unconditionally (`*cx`, etc.), which is a potential crash bug.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/lux.cpp`
- **Purpose:** Implements lux estimation from exposure/gain and luminance histogram against a calibrated reference.
- **Important symbols/config:** required tuning keys `referenceExposureTime`, `referenceAnalogueGain`, `referenceDigitalGain`, `referenceY`, `referenceLux`.
- **Dependencies:** `Histogram::interQuantileMean`, duration math, logging.
- **Integration role:** Shared lux provider feeding AGC target adaptation and Bayesian AWB priors.
- **Risks/study notes:** No explicit guards for zero runtime exposure/gains/reference values in `estimateLux()`, so tuning/runtime validity is important.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/lux.h`
- **Purpose:** Declares `Lux` helper API and reference calibration fields.
- **Important symbols/config:** `parseTuningData()`, `estimateLux()`.
- **Dependencies:** `ValueNode`, `Histogram`, `Duration`.
- **Integration role:** Reusable helper wrapped by platform-specific Lux algorithms.
- **Risks/study notes:** Reference fields must be initialized via tuning before use.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/meson.build`
- **Purpose:** Build manifest for `libipa` static library and dependency export.
- **Important symbols/config:** `libipa_headers`, `libipa_sources`, `libipa` static target, `libipa_dep`.
- **Dependencies:** `libcamera_private`, include path `..`.
- **Integration role:** Aggregates reusable IPA helper layer for modules.
- **Risks/study notes:** File list must stay synchronized with new helpers to avoid missing symbols at link time.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/module.cpp`
- **Purpose:** Documentation unit for module-level algorithm orchestration.
- **Important symbols/config:** explains `Module` template role and algorithm creation flow.
- **Dependencies:** runtime template code in header.
- **Integration role:** Conceptual anchor for libipa module architecture.
- **Risks/study notes:** No executable logic here.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/module.h`
- **Purpose:** Implements templated IPA module base with algorithm registry/instantiation.
- **Important symbols/config:** `createAlgorithms()`, per-entry `createAlgorithm()`, `registerAlgorithm()`, static factory vector.
- **Dependencies:** `Algorithm` factory API, `ValueNode`, logging/utils.
- **Integration role:** Central dispatcher that reads tuning algorithm list and builds active pipeline.
- **Risks/study notes:** Expects each algorithm YAML node to be a dictionary with one top-level key; unknown names or init failure aborts and clears all instantiated algorithms.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/pwl.cpp`
- **Purpose:** Implements piecewise-linear function math (eval/inverse/compose/combine/map) and YAML conversion.
- **Important symbols/config:** span-tracked `eval()`, `inverse()`, `compose()`, `combine()`, `ValueNode::Accessor<Pwl>`.
- **Dependencies:** vector math, functional utilities, `ValueNode`.
- **Integration role:** Core interpolation primitive reused broadly (AGC targets, AWB priors, constraints).
- **Risks/study notes:** Many methods assume non-empty point sets (`domain/range/eval` access first/last points); callers must avoid empty pwls.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/pwl.h`
- **Purpose:** Declares `Pwl` API and interval helper.
- **Important symbols/config:** `Point`, `Interval`, mutation (`append/clear`), transforms (`inverse/compose/combine/map`), string dump.
- **Dependencies:** internal vector type + STL.
- **Integration role:** Common mathematical type across IPA helpers.
- **Risks/study notes:** Ordering constraints on appended points are enforced by insertion logic (with epsilon), affecting tuning parse validity.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/quantized.cpp`
- **Purpose:** Documentation unit for `Quantized<Traits>` wrapper semantics.
- **Important symbols/config:** dual stored representations and conversion-policy design.
- **Dependencies:** runtime template code in header.
- **Integration role:** Shared abstraction for quantized register/value handling.
- **Risks/study notes:** No executable logic here.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/quantized.h`
- **Purpose:** Implements lightweight quantized-value wrapper templated by conversion traits.
- **Important symbols/config:** constructors/assignments from float or quantized form, `value()`, `quantized()`, equality, stream formatting.
- **Dependencies:** `Traits::fromFloat/toFloat`, `utils::hex`.
- **Integration role:** Plumbing layer for fixed-point and potentially other quantization schemes.
- **Risks/study notes:** Equality compares quantized representation (not raw float), which is correct for register semantics but may surprise numeric callers.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/v4l2_params.cpp`
- **Purpose:** Implements V4L2 ISP parameter-buffer block allocator/cache (`V4L2ParamsBase`).
- **Important symbols/config:** buffer header initialization (`version`, `data_size`), `block()` allocation with header fill (`type`, `size`), block cache by logical ID.
- **Dependencies:** Linux `v4l2-isp` structs/layout, logging, spans/maps.
- **Integration role:** Generic userspace serializer for ISP block configs used by IPA drivers implementing generic V4L2-ISP ABI.
- **Risks/study notes:** Out-of-space path logs fatal and returns empty span; misuse after that can still crash if callers dereference blindly.

### FILE: `sources/multimedia/libcamera/src/ipa/libipa/v4l2_params.h`
- **Purpose:** Declares typed block wrappers and templated `V4L2Params<Traits>` facade.
- **Important symbols/config:** `V4L2ParamsBlock<T>` (`setEnabled`, pointer-like access), `V4L2ParamsBase::bytesused()`, `V4L2Params::block<Id>()`.
- **Dependencies:** Linux V4L2 ISP header, `Span`, type traits, utils enum conversion.
- **Integration role:** Type-safe API for module-specific ISP block population over common buffer format.
- **Risks/study notes:** Traits contract is strict (`id_type` underlying must be `uint16_t`, per-ID `type` and `blockType` mappings must be correct) or ABI corruption occurs.

