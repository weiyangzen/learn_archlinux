# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx708_noir.json

Source group: `group-025417-5b82b71d3962`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx708_noir.json`

**Purpose**
- PiSP IPA tuning profile for the IMX708 **NoIR** camera variant (libcamera Raspberry Pi pipeline).
- Defines per-algorithm constants/LUTs for exposure, denoise, lens shading, color, focus, and HDR behavior.

**Important symbols/config**
- `version: 2.0`, `target: "pisp"`: binds schema + backend.
- Core blocks: `rpi.black_level`, `rpi.lux`, `rpi.noise`, `rpi.geq`, `rpi.denoise`, `rpi.agc`, `rpi.alsc`, `rpi.contrast`, `rpi.ccm`, `rpi.sharpen`, `rpi.af`, `rpi.hdr`.
- AWB is minimal: `rpi.awb { "bayes": 0 }` (no explicit priors/CT curve here).
- AGC has 4 channels (normal, HDR short, HDR long, night) with 15x15 metering weight grids and per-channel shutter/gain ladders.
- ALSC has large `calibrations_Cr/Cb` tables at `ct` 3000 and 5000 plus `luminance_lut`; this is a major optical correction payload.
- CCM list includes many CT points and one extreme outlier entry at `ct: 55792`.
- AF: `check_for_ir: true`, macro range limited (`max: 15.0`), PDAF tuning conservative.
- HDR modes map channels explicitly; `Night` has dedicated tonemap curve.

**Dependencies**
- Consumed by Raspberry Pi IPA modules keyed by `rpi.*` algorithm names.
- Coupled to IMX708 sensor stats layout, HDR cadence/channel semantics, and lens/spectral characteristics of NoIR hardware.

**Integration role**
- Serves as the sensor-specific control-plane data for runtime 3A + image-quality blocks in the PiSP pipeline.
- AGC/HDR channel definitions coordinate exposure control with HDR readout cadence (`[1,2]` and `[3]` night mode).

**Risks**
- Very large LUT/tables are hand-tuned and fragile; minor edits can cause global IQ regressions.
- `ccm` outlier `ct: 55792` is suspicious and worth verifying as intended sentinel vs bad calibration point.
- Repeated/stacked HDR-short constraints can be hard to reason about and easy to mis-edit.
- AWB configuration is sparse for NoIR; behavior depends heavily on upstream defaults and IR scene conditions.

**Study notes**
- Cross-check this file against the standard IMX708 and `imx708_wide.json` to isolate NoIR-specific deltas.
- Validate AGC channel transitions (0↔1↔2↔3) under real HDR/night mode switching.
- Re-validate CCM interpolation behavior around high-CT edge cases.
- If tuning AF, test under IR-heavy scenes because `check_for_ir` is enabled.

---

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx708_wide.json`

**Purpose**
- PiSP IPA tuning profile for the IMX708 **wide-angle** variant.
- Same pipeline role as NoIR, but with lens/spectral/autofocus/chromatic-aberration tuning specific to the wide module.

**Important symbols/config**
- `version: 2.0`, `target: "pisp"`.
- Same baseline blocks as NoIR, plus extra `rpi.nn.awb` and `rpi.cac`.
- AWB is explicit and richer: enabled Bayesian AWB (`bayes: 1`), priors by lux, mode CT ranges, `ct_curve`.
- `rpi.nn.awb` block exists but is disabled (`enabled: false`) even though it contains `enable_nn: 1`.
- AGC/HDR channel architecture mirrors NoIR (4 channels, HDR short/long/night), with near-identical exposure/constraint structures.
- ALSC tables differ materially (`luminance_strength: 0.65` vs NoIR 0.8), reflecting wide-lens shading behavior.
- AF is more aggressive/wider travel: macro up to `32.0`, stronger PDAF gains, `check_for_ir: false`, different focus map.
- `rpi.cac` adds 9x9-ish LUT corrections for R/B chromatic aberration in X/Y.
- HDR adds `power_min: 0.7` in Single/Multi exposure modes.

**Dependencies**
- Depends on the same RPi IPA algorithm modules, plus CAC-capable pipeline stage.
- Strongly tied to wide-lens optics (vignetting + CA) and module-specific AF mechanics.

**Integration role**
- Primary tuning source for wide module IQ; especially critical for AWB, ALSC, CAC, and AF behavior.
- HDR and AGC channel mapping coordinate exposure programs with multi-frame HDR cadence.

**Risks**
- `rpi.nn.awb` mixed flags (`enabled: false` with `enable_nn: 1`) can confuse maintainers and tooling expectations.
- CAC LUT corruption/misalignment would show as edge fringing artifacts quickly.
- AF has higher slew/step; can trade speed for stability/hunting if scene stats are noisy.
- Large calibration arrays create high maintenance cost and are hard to review diff-by-diff.

**Study notes**
- Compare AWB/CCM/ALSC against NoIR to understand spectral and lens-driven divergence.
- Validate CAC visually at frame corners across focus distances and temperatures.
- Confirm NN-AWB flag semantics in IPA code path before enabling it.
- Re-test HDR `power_min` impact on highlight retention vs shadow noise.

