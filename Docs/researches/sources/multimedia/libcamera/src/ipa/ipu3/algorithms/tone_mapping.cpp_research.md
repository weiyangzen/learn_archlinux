# Research: sources/multimedia/libcamera/src/ipa/ipu3/algorithms/tone_mapping.cpp

Source group: `group-025394-26369bae790a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/af.cpp`
- **Purpose**: Implements IPU3 autofocus using AF statistics variance and a two-phase hill-climbing scan (coarse then fine) over VCM focus steps.
- **Important symbols/config**:
  - Grid constants (`kAfMinGridWidth/Height`, block log2 bounds, `kAfDefaultHeightPerSlice`) and default filter config (`afFilterConfigDefault`).
  - Search parameters: `kMaxFocusSteps`, `kCoarseSearchStep=30`, `kFineSearchStep=1`, `kIgnoreFrame=10`, `kFineRange=0.05`, `kMaxChange=0.5`.
  - State fields: `focus_`, `bestFocus_`, `currentVariance_`, `maxStep_`, coarse/fine completion flags.
- **Dependencies**:
  - IPU3 UAPI structs (`ipu3_uapi_params`, AF grid/filter config, stats buffer layout).
  - Shared IPA state/config (`context.configuration.af`, `context.activeState.af`).
  - libcamera geometry/utilities (`Rectangle`, `Size`, `Point`, `utils::alignDown`, logging).
- **Integration role**:
  - `configure()`: sets AF grid centered in BDS output, initializes AF state.
  - `prepare()`: writes AF grid/filter params into per-frame ISP params and enables AF block.
  - `process()`: reads AF raw stats, computes variance (Y1 for coarse, Y2 for fine), updates lens focus, sets stable/out-of-focus behavior.
- **Risks / caveats**:
  - `afIsOutOfFocus()` divides by `activeState.af.maxVariance`; if zero, ratio behavior is unsafe.
  - `afEstimateVariance()` computes `mean = total / y_items.size()` with integer division before assignment to `double` (precision loss).
  - `previousVariance_` is updated but effectively unused in decision logic.
  - Focus-step and threshold values are hardcoded; no runtime tuning/control path yet.
- **Study notes**:
  - Algorithm is explicitly a derivative-sign style hill climb with tolerance (`-10%` drop still treated as non-negative trend).
  - AF ROI/request metadata support is marked TODO; currently fixed centered grid behavior.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/af.h`
- **Purpose**: Declares `Af` algorithm interface and private autofocus helpers/state.
- **Important symbols/config**:
  - Packed `y_table_item_t` (`y1_avg`, `y2_avg`) mirrors AF stats item format.
  - Private scan/reset/variance helpers (`afCoarseScan`, `afFineScan`, `afScan`, `afReset`, etc.).
- **Dependencies**:
  - `linux/intel-ipu3.h` for UAPI types.
  - IPA algorithm base alias via `algorithm.h`.
- **Integration role**:
  - Hooks into IPA pipeline through overridden `configure/prepare/process`.
- **Risks / caveats**:
  - Tight coupling to packed stats layout; any UAPI layout drift would break parsing.
- **Study notes**:
  - Member set reflects a stateful multi-frame controller, not a purely per-frame estimator.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/agc.cpp`
- **Purpose**: Mean/histogram-based AGC/AEC choosing exposure and analogue gain to reach a luminance target.
- **Important symbols/config**:
  - Limits: `kMinAnalogueGain=1.0`, `kMaxExposureTime=60ms`, histogram bins `256`.
  - Uses base-class tuning/control plumbing (`parseTuningData`, `controls`, `setLimits`, `calculateNewEv`).
- **Dependencies**:
  - `AgcMeanLuminance` base from `libipa/agc_mean_luminance.h`.
  - AWB stats buffer (`awb_raw_buffer`) parsed into histogram and RGB triples.
  - AWB gains from `context.activeState.awb.gains`.
- **Integration role**:
  - `init()`: parses tuning data and merges exposed controls.
  - `configure()`: imports sensor/session constraints and seeds default exposure/gain.
  - `process()`: computes effective EV from applied sensor settings, requests new EV split, updates active AGC state, writes metadata (`AnalogueGain`, `ExposureTime`, `FrameDuration`).
- **Risks / caveats**:
  - Possible channel mapping issue in `process()`: `gGain_` assigned from AWB blue gain and `bGain_` from AWB green gain (needs verification).
  - Frame-duration logic uses fixed default vblank TODO, not per-frame dynamic timing.
  - Luminance saturation model is acknowledged as rough approximation.
- **Study notes**:
  - Pipeline uses current-frame stats + previously applied sensor settings (frame-lag-aware control style).

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/agc.h`
- **Purpose**: Declares IPU3 AGC class, extending generic mean-luminance AGC.
- **Important symbols/config**:
  - Overrides `estimateLuminance()` and defines `parseStatistics()`.
  - Stores exposure/gain limits, grid stride, cached AWB gains, BDS grid, RGB sample cache.
- **Dependencies**:
  - `libipa/agc_mean_luminance.h`, `libipa/histogram.h`.
- **Integration role**:
  - Bridges IPU3 stats format and session config into shared AGC logic.
- **Risks / caveats**:
  - Correctness depends on consistent interpretation of RGB tuple channel ordering across parse/luminance paths.
- **Study notes**:
  - Design splits generic control math (base class) from hardware-specific stats extraction (this class).

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/algorithm.h`
- **Purpose**: Local alias tying IPU3 algorithms to `libcamera::ipa::Algorithm<Module>`.
- **Important symbols/config**:
  - `using Algorithm = libcamera::ipa::Algorithm<Module>;`
- **Dependencies**:
  - `libipa/algorithm.h`, local `module.h`.
- **Integration role**:
  - Standardizes base type for all IPU3 algorithm classes.
- **Risks / caveats**:
  - Thin wrapper; risk mainly from upstream template/base changes.
- **Study notes**:
  - Keeps per-algorithm headers concise and consistent.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/awb.cpp`
- **Purpose**: Grey-world AWB using IPU3 AWB grid stats, plus programming related ISP blocks (AWB thresholds, BNR WB gains, CCM identity).
- **Important symbols/config**:
  - Zone validity gates: `kMinGreenLevelInZone=16`, `kMaxCellSaturationRatio=0.8`, `kMinCellsPerZoneRatio=90%`.
  - Hardware defaults: `imguCssBnrDefaults`, `imguCssCcmDefault`.
  - Fixed zone grid logic (`kAwbStatsSizeX/Y` from header).
- **Dependencies**:
  - IPU3 AWB cell stats (`ipu3_uapi_awb_set_item`), BDS grid config/stride.
  - `libipa/colours.h` for `RGB<>` and `estimateCCT`.
  - Shared active state + metadata controls.
- **Integration role**:
  - `configure()`: computes cells-per-zone and minimum valid cells threshold.
  - `prepare()`: sets AWB saturation thresholds, BNR optical center/gains, CCM, enables AWB/BNR/CCM blocks.
  - `process()`: computes WB gains from stats and publishes gains/temperature metadata.
- **Risks / caveats**:
  - Uses `std::round` for cells-per-zone; if grid dimensions are not well matched, edge-cell discard behavior may vary.
  - Requires `zones_.size() > 10`; low-texture/low-light scenes may freeze on cached gains.
  - `awbGreyWorld()` sorts `zones_` in-place through a reference; acceptable here but mutates shared vector order.
- **Study notes**:
  - Robustness strategy is explicit: ignore highly saturated cells, then ignore underpopulated/dark zones before gain estimation.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/awb.h`
- **Purpose**: Declares AWB data model and processing stages.
- **Important symbols/config**:
  - Fixed coarse zone grid constants: `kAwbStatsSizeX=16`, `kAwbStatsSizeY=12`.
  - `Accumulator` for per-zone RGB sums + count.
  - `AwbStatus` cache for async/sticky AWB outputs.
- **Dependencies**:
  - IPU3 UAPI types, internal `RGB` vector type.
- **Integration role**:
  - Exposes `configure/prepare/process` overrides and internal pipeline helpers.
- **Risks / caveats**:
  - Fixed zone grid can limit portability/adaptation to unusual sensor/grid setups.
- **Study notes**:
  - Header reflects two-stage model: stats reduction (`generateAwbStats/generateZones`) then estimator (`awbGreyWorld`).

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/blc.cpp`
- **Purpose**: Enables black-level correction with static channel offsets.
- **Important symbols/config**:
  - Hardcoded offsets `gr/r/b/gb = 64`.
  - Enables `obgrid` and `obgrid_param`.
- **Dependencies**:
  - Only IPA context/frame hooks + IPU3 params structure.
- **Integration role**:
  - `prepare()` injects per-frame BLC parameters into ISP config.
- **Risks / caveats**:
  - Static offsets are a rough approximation; sensor/tuning-specific calibration TODO is unresolved.
- **Study notes**:
  - Minimal implementation intended as baseline until per-sensor tuning path exists.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/blc.h`
- **Purpose**: Declares `BlackLevelCorrection` algorithm class.
- **Important symbols/config**:
  - Only constructor + `prepare()` override.
- **Dependencies**:
  - Shared IPU3 algorithm base alias.
- **Integration role**:
  - Plug-in algorithm node for ISP param programming stage.
- **Risks / caveats**:
  - No runtime controls/configuration surface exposed in class API.
- **Study notes**:
  - Intentionally lightweight; behavior fully defined in implementation.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/meson.build`
- **Purpose**: Build manifest for IPU3 IPA algorithms compilation unit list.
- **Important symbols/config**:
  - `ipu3_ipa_algorithms` includes `af`, `agc`, `awb`, `blc`, `tone_mapping`.
- **Dependencies**:
  - Meson build system.
- **Integration role**:
  - Governs which algorithm sources are built/linked into IPU3 IPA module.
- **Risks / caveats**:
  - Missing file entries here silently exclude algorithm code from build.
- **Study notes**:
  - Useful quick inventory of active algorithms in this IPA variant.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/tone_mapping.cpp`
- **Purpose**: Generates and applies gamma-based tone-mapping LUT for IPU3 gamma block.
- **Important symbols/config**:
  - Internal `gamma_` defaulted to `1.0`, runtime hardcoded to `1.1` in `process()`.
  - LUT generation: inverse power curve, scaled to 13-bit (`0..8191`).
- **Dependencies**:
  - IPU3 gamma LUT/control params in `ipu3_uapi_params`.
  - Shared active state `toneMapping.gamma` + `gammaCorrection.lut`.
- **Integration role**:
  - `configure()`: initializes active gamma state.
  - `process()`: recomputes LUT when gamma changes.
  - `prepare()`: copies LUT to params and enables gamma block.
- **Risks / caveats**:
  - Gamma is hardcoded; no control API exposure yet (explicit TODO).
  - Uses `memcpy` into hardware param buffer; relies on exact LUT size/layout compatibility.
- **Study notes**:
  - Update guard (`if active gamma unchanged`) avoids redundant LUT recalculation.

### `sources/multimedia/libcamera/src/ipa/ipu3/algorithms/tone_mapping.h`
- **Purpose**: Declares tone-mapping algorithm interface/state.
- **Important symbols/config**:
  - `gamma_` as sole private parameter.
  - Overrides `configure/prepare/process`.
- **Dependencies**:
  - Shared algorithm base and IPU3 IPA context/types.
- **Integration role**:
  - Registerable IPA algorithm that contributes per-frame gamma config.
- **Risks / caveats**:
  - Single-parameter design currently limits future tunable curve shapes without API extension.
- **Study notes**:
  - Clean separation: LUT synthesis in `process`, parameter emission in `prepare`.

