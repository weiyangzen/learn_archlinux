## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx283.json`

- **Purpose:** Full PiSP IPA tuning profile for IMX283, including normal, HDR, and night behavior.
- **Important symbols/config:**
  - Global tuning blocks: `rpi.black_level`, `rpi.lux`, `rpi.noise`, `rpi.geq`, `rpi.denoise`, `rpi.awb`, `rpi.agc`, `rpi.alsc`, `rpi.contrast`, `rpi.ccm`, `rpi.sharpen`, `rpi.hdr`, `rpi.cac`.
  - `rpi.agc.channels` defines 4 channels (normal, HDR short, HDR long, night), with per-channel metering/exposure/constraints.
  - `rpi.hdr` cadence/channel mapping ties HDR modes directly to AGC channels (`1/2/3`).
  - Large multi-CT ALSC and CCM tables indicate heavily calibrated color/lens shading behavior.
- **Dependencies/integration role:**
  - Depends on PiSP IPA algorithm keys (`rpi.*`) being recognized by libcamera’s RPi IPA stack.
  - Cross-block coupling is strong: HDR mode selection depends on AGC channel layout; AWB/CCM/ALSC together shape final color.
- **Risks:**
  - Very large numeric tables are high-risk for accidental edit drift.
  - `cloudy` AWB mode shows a trailing comma after `"hi": 6800`; this is invalid in strict JSON parsers.
  - Channel constraints referencing `"channel": 4` should be verified against expected runtime channel indexing semantics.
- **Study notes:**
  - Use this file as the “fully featured” reference for PiSP sensor tuning (multi-channel AGC + HDR + dense ALSC/CCM).

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx290.json`

- **Purpose:** Leaner PiSP IPA tuning for IMX290, focused on single-channel AGC and simpler color tuning.
- **Important symbols/config:**
  - AWB is minimal (`"bayes": 0`) with no detailed priors/ct curve in this file.
  - `rpi.agc` is single-channel style (no `channels[]`), with matrix/center/spot metering and exposure modes.
  - ALSC includes luminance LUT and sigma terms, but no per-CT Cr/Cb calibration tables.
  - CCM has a single entry (`ct: 3900`), suggesting limited CT-adaptive color correction.
- **Dependencies/integration role:**
  - Integrates as a simpler non-HDR-like tuning profile in the same PiSP pipeline format (`version 2.0`, `target: pisp`).
  - Relies more on defaults for blocks that are empty (`rpi.dpc`, `rpi.sharpen`).
- **Risks:**
  - Single CCM point can underperform at warm/cool extremes if interpolation is expected.
  - Sparse AWB/ALSC calibration may trade accuracy for robustness/simplicity.
- **Study notes:**
  - Good comparison baseline versus IMX283/IMX296 to understand what “minimum viable” PiSP tuning looks like.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx296.json`

- **Purpose:** Rich PiSP IPA tuning for IMX296 with multi-channel AGC, HDR modes, and both classic and NN-AWB blocks.
- **Important symbols/config:**
  - Contains both `rpi.awb` (enabled) and `rpi.nn.awb` (block present but `"enabled": false`), with shared mode/curve data.
  - `rpi.agc.channels` has 4 channels (normal, HDR short, HDR long, night), similar architecture to IMX283.
  - `rpi.hdr` maps cadence to channels; includes night tonemap curve.
  - Extensive ALSC Cr/Cb calibration tables for CT points (3000, 5000) plus luminance LUT and sigma values.
- **Dependencies/integration role:**
  - HDR behavior depends on AGC channel definitions and `rpi.hdr.channel_map`.
  - AWB/NN-AWB/CCM/ALSC interaction is central to color consistency across CT and modes.
- **Risks:**
  - `rpi.nn.awb` has `"enabled": false` but also `"enable_nn": 1`; potential ambiguity about which flag is authoritative.
  - In `rpi.hdr` night mode, `channel_map` uses `"short": 3` while AGC comment names channel 3 as night; verify expected key semantics.
  - Very large calibration arrays are fragile for manual edits.
- **Study notes:**
  - This file is useful for studying transition paths between classical AWB and NN-AWB configuration within the same sensor profile.
