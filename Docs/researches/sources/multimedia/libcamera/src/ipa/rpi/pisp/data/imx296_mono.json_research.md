# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx296_mono.json

Source group: `group-025411-ec94a63a0021`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx296_16mm.json`

- **Purpose**
  - PiSP IPA tuning profile for IMX296 with a **16mm lens** variant.
  - Declares per-algorithm constants/tables used by exposure, color, denoise, lens shading, HDR, and post-processing stages.

- **Important symbols/config**
  - Top-level contract: `version: 2.0`, `target: "pisp"`, ordered `algorithms` list.
  - Core image pipeline blocks: `rpi.black_level`, `rpi.lux`, `rpi.dpc`, `rpi.noise`, `rpi.geq`, `rpi.denoise`.
  - Color pipeline enabled:
    - `rpi.awb` enabled with priors, CT curve, mode limits.
    - `rpi.nn.awb` present but `enabled: false` (fallback/classic AWB active).
    - `rpi.ccm` provides CT-indexed CCMs.
    - `rpi.alsc` has large Cr/Cb calibration grids and luminance LUT.
    - `rpi.cac` has lens-specific `lut_rx/ry/bx/by`.
  - Exposure pipeline:
    - `rpi.agc` defines 4 channels (normal/HDR short/HDR long/night), metering weight maps, exposure mode ladders, constraint modes, and channel coupling constraints.
  - Tone/sharpness/HDR:
    - `rpi.contrast` with fixed gamma curve.
    - `rpi.sharpen` fixed threshold/strength/limit.
    - `rpi.hdr` modes (`Off`, `SingleExposure`, `MultiExposure(Unmerged)`, `Night`) with cadence and channel mapping.

- **Dependencies & integration role**
  - Depends on PiSP IPA modules that recognize each `rpi.*` block and schema.
  - Tightly coupled to IMX296 + module optics (notably CAC and ALSC tables).
  - AGC/HDR channel mapping must match sensor/HDR sequencing expected by runtime.

- **Risks**
  - Very large numeric tables are difficult to review; accidental edits are hard to detect.
  - `rpi.nn.awb` is configured but disabled: potential config drift if NN AWB is later enabled.
  - AGC `channel_constraints` referencing another channel index are brittle if channel semantics change.

- **Study notes**
  - This file appears to be the baseline color tuning for IMX296; use it as reference when comparing lens variants.
  - Most behavior is table-driven; practical verification should include HDR cadence/channel tests and lens-edge chromatic checks (CAC/ALSC effects).

---

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx296_6mm.json`

- **Purpose**
  - PiSP IPA tuning profile for IMX296 with a **6mm lens** variant.

- **Important symbols/config**
  - Same structural contract as 16mm profile: `version/target/algorithms`.
  - Same major algorithm set and exposure/HDR architecture (`rpi.agc`, `rpi.hdr`, denoise, contrast, sharpen, CCM/AWB/ALSC present).
  - **Key lens-variant delta is `rpi.cac` LUTs** (`lut_rx/ry/bx/by`) with noticeably different correction values from 16mm.
  - AWB/CCM/ALSC/AGC blocks are effectively aligned with the 16mm profile in this snapshot.

- **Dependencies & integration role**
  - Same PiSP IPA parser/algorithm dependencies.
  - Selected by module identity where IMX296 uses 6mm optics; correction LUTs tailor edge color behavior for that lens geometry.

- **Risks**
  - High duplication with 16mm invites maintenance drift (fixes may be applied to one file and missed in the other).
  - If wrong profile is selected at runtime (6mm vs 16mm), CAC behavior can be visibly incorrect at edges.
  - Large copied sections reduce signal-to-noise in review.

- **Study notes**
  - For future maintenance, diff against `imx296_16mm.json` and treat non-CAC differences as high-scrutiny changes.
  - Consider schema/tooling checks to enforce shared blocks equality where intentional.

---

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx296_mono.json`

- **Purpose**
  - PiSP IPA tuning profile for **monochrome IMX296** variant.

- **Important symbols/config**
  - Keeps common sensor/exposure blocks: `black_level`, `lux`, `dpc`, `noise`, `geq`, `denoise`, `agc`, `contrast`, `sharpen`, `hdr`.
  - **Color-specific blocks are removed** vs color profiles:
    - No `rpi.awb`, `rpi.nn.awb`, `rpi.ccm`, `rpi.cac`.
  - `rpi.alsc` retained but Cr/Cb calibration tables are unity (`1`), indicating neutral/no chroma lens-shading correction.
  - HDR differs subtly:
    - `SingleExposure` and `MultiExposure` use a **piecewise `spatial_gain` array** instead of scalar `2.0`.
  - AGC multi-channel design (normal/HDR short/HDR long/night) remains, so mono still supports the same exposure/HDR control structure.

- **Dependencies & integration role**
  - Depends on PiSP IPA handling optional algorithm blocks correctly (color stages absent).
  - Integrates as sensor-specific monochrome tuning while reusing shared AGC/HDR framework.

- **Risks**
  - Retaining chroma-related placeholders (e.g., `cdn` in denoise, ALSC Cr/Cb unity tables) may confuse maintainers about what is active for mono.
  - Mono HDR `spatial_gain` shape differs from color profiles; behavior mismatch risk if code assumes scalar form.
  - Same large-table maintainability risk for AGC/luminance LUT data.

- **Study notes**
  - Use this file to identify the minimal required algorithm set for mono pipelines.
  - When debugging mono output, prioritize AGC/HDR/denoise/contrast paths; color-balance and CCM issues should be out-of-scope by design.

