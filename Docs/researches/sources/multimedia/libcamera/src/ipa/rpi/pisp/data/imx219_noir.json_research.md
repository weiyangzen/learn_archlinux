# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx219_noir.json

Source group: `group-025409-d0176f8d3d7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx219.json`

- **Purpose**
  - PiSP IPA tuning profile for the color IMX219 sensor (`version: 2.0`, `target: pisp`).
  - Defines full image pipeline behavior via ordered `algorithms` blocks.

- **Important symbols / configuration**
  - Core baseline: `rpi.black_level`, `rpi.lux`, `rpi.dpc`, `rpi.noise`, `rpi.geq`.
  - Denoise presets (`normal`/`hdr`/`night`) with `sdn`, `cdn`, `tdn` parameters.
  - AWB:
    - Classical `rpi.awb` enabled with priors, CT curve, named modes, Bayesian tuning (`bayes: 1`).
    - `rpi.nn.awb` present but disabled (`enabled: false`), includes optional NN-related `ccm`.
  - AGC:
    - 4 channels: normal (0), HDR short (1), HDR long (2), night (3).
    - Per-channel metering matrices, exposure ladders (`shutter`, `gain`), constraints, and `y_target`.
    - HDR long uses `channel_constraints` referencing another channel index.
  - ALSC/LSC:
    - Large calibration tables for `Cr`/`Cb` at multiple color temperatures, plus `luminance_lut`, `sigma`.
  - Color/tone:
    - `rpi.contrast` gamma curve, `rpi.ccm` CT-indexed matrices, `rpi.sharpen`.
  - HDR policy:
    - Modes `Off`, `MultiExposureUnmerged`, `SingleExposure`, `MultiExposure`, `Night` with cadence/channel mapping, stitch/tonemap controls.

- **Dependencies**
  - Consumed by Raspberry Pi IPA PiSP algorithm modules keyed by `rpi.*`.
  - Interdependent with sensor behavior (exposure/gain limits), HDR scheduling, and CT estimation.
  - Heavy dependence on calibrated table integrity (ALSC + CCM).

- **Integration role**
  - Primary tuning source for IMX219 color camera in libcamera’s RPi PiSP pipeline.
  - Coordinates exposure, white balance, denoise, lens shading, color correction, and HDR transitions.

- **Risks**
  - Very large numeric tables are high-risk for silent copy/edit mistakes.
  - Cross-module coupling (AGC/AWB/CCM/HDR) makes single-parameter edits prone to regressions.
  - Duplicate weight matrices across channels increase maintenance drift risk.

- **Study notes**
  - Good candidate to diff against `imx219_noir.json` for variant-specific strategy.
  - HDR channel design is explicit and readable; ALSC/CCM values are the hardest-to-review regions.

---

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx219_noir.json`

- **Purpose**
  - PiSP IPA tuning profile for IMX219 NoIR variant (same schema: `version: 2.0`, `target: pisp`).
  - Reuses most baseline/hdr/agc/alsc/contrast/sharpen structure from color profile, but adjusts color handling.

- **Important symbols / configuration**
  - Same baseline blocks: `black_level`, `lux`, `dpc`, `noise`, `geq`, `denoise`.
  - AWB is intentionally minimal: `rpi.awb` only sets `bayes: 0` (no full prior/mode curve block; no `rpi.nn.awb` block).
  - AGC mostly mirrors color file; notable simplification in HDR long channel exposure modes (only `normal` present).
  - ALSC tables and contrast/gamma are effectively shared with color profile.
  - `rpi.ccm` differs substantially: different CT points and matrix values (tailored to NoIR spectral response).
  - HDR mode definitions match color profile.

- **Dependencies**
  - Same PiSP IPA module dependency pattern (`rpi.*` keys).
  - Strong dependence on NoIR-specific CCM correctness, since AWB model is reduced.
  - AGC/HDR channel mapping remains aligned with HDR orchestration logic.

- **Integration role**
  - Sensor-variant-specific tuning for IMX219 NoIR while preserving common pipeline behavior.
  - Acts as a near-parallel profile to minimize divergence except where optics/spectral behavior differ.

- **Risks**
  - High duplication with `imx219.json` can cause accidental drift between files.
  - Reduced AWB config (`bayes: 0` only) may shift responsibility to other stages or fixed assumptions.
  - CCM differences are critical; incorrect edits can produce large color/tonal artifacts.

- **Study notes**
  - Key comparative checkpoints vs color profile: `rpi.awb` block shape, `rpi.ccm` table, AGC channel-2 exposure modes.
  - For maintenance, consider generated/shared common blocks to reduce copy-paste surface area.

