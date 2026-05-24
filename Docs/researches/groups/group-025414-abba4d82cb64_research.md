## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx462.json`

- **Purpose:** Sensor tuning profile for the Raspberry Pi `pisp` IPA pipeline, specific to Innomaker `CAM-MIPI462RAW` (IMX462), defining per-algorithm parameters for exposure, color, denoise, lens shading, sharpening, and HDR behavior.
- **Key identifiers:** `version: 2.0`, `target: "pisp"`, `vendor: "Innomaker"`, `sku: "CAM-MIPI462RAW"`.
- **Core calibration blocks:** `rpi.black_level` (3840), `rpi.lux` reference tuple, `rpi.noise` slope (3.849), `rpi.geq` (`offset` 194), `rpi.contrast.gamma_curve`, `rpi.ccm` (many CT-keyed matrices), `rpi.alsc` (large Cr/Cb + luminance LUT tables).
- **AWB model:** Bayesian AWB enabled via `bayes: 1`, CT priors over lux, mode-specific CT limits, CT curve samples from ~2820K to ~6737K, and `sensitivity_r/b: 1.05`; tuned to warmer lower bound (`auto.lo` 2800).
- **AGC architecture:** 4 channels are defined: normal (0), HDR short (1), HDR long (2), and night (3); each has metering maps (`centre-weighted`, `spot`, `matrix`), exposure mode ladders, constraint modes, and `y_target`.
- **HDR coupling:** `rpi.hdr` maps cadence states to AGC channels; multi-exposure modes use channels 1/2, and night mode uses channel 3 with explicit tonemap points.
- **Channel interaction constraints:** HDR long channel includes `channel_constraints` bound to channel `4` (`factor` 2..8), implying dependency on an additional exposure/control channel outside this file’s explicit channel list.
- **Denoise policy:** Same SDN/CDN/TDN tuple repeated for `normal`, `hdr`, and `night`, favoring consistent temporal/spatial behavior across modes.
- **Dependencies:** Consumed by libcamera RPi IPA modules implementing `rpi.*` algorithm namespaces; depends on sensor mode timing/dynamic range assumptions and pisp pipeline support for multi-channel AGC/HDR.
- **Integration role:** Acts as the sensor-specific parameter source for runtime AE/AWB/ALSC/CCM/HDR decisions; wrong values will not usually crash parsing, but will directly degrade image quality and exposure stability.
- **Risks:** Large hand-tuned tables (ALSC/CCM/gamma) are high-regression surfaces; duplicated near-identical AGC weight grids across channels can drift if edited inconsistently; channel-4 constraints are non-obvious and fragile if upstream channel mapping changes.
- **Study notes:** Validate black level and lux anchors against RAW histograms first, then verify AGC channel transitions under HDR cadence, then evaluate ALSC/CCM residual color cast by CT bins, and finally tune denoise/sharpen tradeoffs per mode.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx477.json`

- **Purpose:** Sensor tuning profile for IMX477 on `pisp`, covering the same IPA algorithm stack with IMX477-specific calibration and HDR/AGC behavior.
- **Key identifiers:** `version: 2.0`, `target: "pisp"`; no vendor/SKU fields in this file.
- **Core calibration blocks:** `rpi.black_level` (4096), `rpi.lux` reference tuple, `rpi.noise` slope (3.9), `rpi.geq` (`offset` 204), `rpi.alsc` (very large Cr/Cb/luminance tables), `rpi.ccm`, `rpi.contrast.gamma_curve`, `rpi.sharpen`, `rpi.hdr`.
- **AWB stack:** Classical `rpi.awb` is enabled (`enabled: true`) and a parallel `rpi.nn.awb` block exists but is disabled (`enabled: false`), with `enable_nn: 1` and embedded fallback CCM-like matrix; indicates optional NN-AWB path not active by default.
- **AWB coverage:** Includes `cloudy` mode and broader `auto` CT window (`2500..7700`) than IMX462-style warm limit; CT curve has fewer points (6 anchors).
- **AGC architecture:** Same 4-channel scheme (0 normal, 1 HDR short, 2 HDR long, 3 night) with shared metering grids and channel-specific exposure/constraint tuning.
- **Exposure headroom:** Channel 0 allows higher analog gain ceilings (up to 16x in normal/short/long ladders), suggesting low-light prioritization on this sensor profile.
- **HDR behavior:** `rpi.hdr` cadence maps to channels 1/2 and night cadence to channel 3; tonemap for night mode matches the common shape used in the other file.
- **Notable constraint complexity:** HDR short channel (`channel 1`) has multiple stacked lower/upper constraints in `normal`, including very low `y_target` floors (0.02/0.01/0.005), which is powerful but easy to overtune.
- **Dependencies:** Requires runtime support for both classic AWB and optional NN-AWB schema, multi-channel AGC/HDR scheduling, and CT-indexed ALSC/CCM interpolation.
- **Integration role:** Primary per-sensor policy for exposure and color in libcamera’s RPi IPA on pisp; this file is the operational source of truth for IMX477 image character.
- **Risks:** Dual AWB definitions can cause confusion during maintenance; dense AGC constraints can produce mode-dependent exposure jumps; ALSC table scale is large and difficult to validate without systematic flat-field tests.
- **Study notes:** Check which AWB path is actually compiled/enabled at runtime, validate channel-1 HDR short constraints under high-contrast scenes, and regression-test gain ladder behavior (especially 16x region) for noise/tonemap artifacts.
