## FILE: `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx415.json`

- **Purpose**: Baseline PiSP tuning profile for the IMX415 sensor (`version: 2.0`, `target: "pisp"`), defining per-algorithm parameters for exposure, white balance, denoise, lens shading, color, contrast, sharpening, and HDR behavior.
- **Important symbols/configuration**:
  - Core blocks: `rpi.black_level`, `rpi.lux`, `rpi.noise`, `rpi.geq`, `rpi.denoise`, `rpi.awb`, `rpi.agc`, `rpi.alsc`, `rpi.contrast`, `rpi.ccm`, `rpi.sharpen`, `rpi.hdr`.
  - `rpi.agc.channels` uses 4 channels:
    - `0`: normal AGC
    - `1`: HDR short
    - `2`: HDR long
    - `3`: night mode (`base_ev: 0.33`)
  - HDR presets map cadence/channel usage (`Off`, `SingleExposure`, `MultiExposure(Unmerged)`, `Night`) and enable stitch/tonemap as needed.
  - `rpi.alsc` and `rpi.ccm` are heavily CT-dependent, with large calibration tables and per-CT color matrices.
- **Dependencies & assumptions**:
  - Depends on IPA components implementing the named `rpi.*` algorithms and expecting this JSON schema/layout.
  - Assumes AGC metering grid dimensions match the provided weight arrays.
  - Assumes channel mapping conventions (including `channel_constraints` references) remain stable in pipeline code.
- **Integration role**: Acts as the canonical sensor tuning file for IMX415 on PiSP when no vendor/SKU-specific override is selected.
- **Risks**:
  - Large numeric LUTs are brittle to manual edits and hard to diff-review.
  - Mismatch between real module optics/sensor black level and this profile can cause color cast, clipping, or unstable AE/AWB.
  - Empty `rpi.cac` means no explicit CA tuning here (may be intentional, but worth confirming).
- **Study notes**:
  - AGC constraints and HDR cadence are key to understanding runtime behavior under dynamic range stress.
  - AWB `ct_curve`/`priors` plus CCM/ALSC tables should be studied together as a color pipeline set, not independently.

---

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx415_b0569.json`

- **Purpose**: Vendor-specific PiSP tuning for IMX415 module `vendor: "Arducam"`, `sku: "B0569"`; same algorithm structure as baseline but retuned for this hardware variant.
- **Important symbols/configuration**:
  - Identification keys (`vendor`, `sku`) indicate selective matching over generic IMX415 tuning.
  - Major retunes vs baseline include:
    - `black_level`: `3200` (vs `3840`)
    - `lux` reference points changed (`reference_shutter_speed`, `reference_lux`, `reference_Y`)
    - `noise/geq/denoise` significantly altered (notably higher SDN deviation, different TDN behavior in HDR/night)
    - AWB `ct_curve` anchored at different CT points (includes `2300`, `4100`, `6500`) and wider transverse terms
    - Contrast curve shape differs (fewer points, different toe/rolloff behavior)
    - CCM set expanded/retuned with stronger transforms at some CTs
    - Sharpening is more aggressive in limit/threshold (`threshold: 0.25`, `limit: 1.0`)
  - AGC/HDR channel structure and cadence mapping remain aligned with baseline (normal/HDR short/HDR long/night).
- **Dependencies & assumptions**:
  - Same parser/algorithm dependencies as baseline, plus module selection logic must correctly match `vendor+sku`.
  - Assumes Arducam B0569 optics/shading/noise behavior matches these ALSC/CCM/LUT calibrations.
- **Integration role**: Hardware-specific override profile to improve image quality and control stability for Arducam B0569 compared with generic IMX415 tuning.
- **Risks**:
  - If selection falls back to generic file, module-specific gains (color/shading/noise) are lost.
  - Aggressive sharpening/denoise balance may create halos or texture loss depending on scene and ISP mode.
  - Very large ALSC tables remain high-risk for silent numeric corruption during edits.
- **Study notes**:
  - Best comparative read path: `black_level` → `noise/denoise` → `AWB/CCM` → `ALSC` → `contrast/sharpen`.
  - This file appears intentionally close in structure to `imx415.json`, making diff-based auditing practical for future tuning updates.
