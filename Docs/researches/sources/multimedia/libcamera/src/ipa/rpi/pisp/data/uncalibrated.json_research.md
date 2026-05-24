# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/uncalibrated.json

Source group: `group-025419-6bfe64805a09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/ov64a40.json`
- **Purpose**: Full per-sensor IPA tuning profile (`version: 2.0`, `target: pisp`) for OV64A40 with full color, HDR, and AF coverage.
- **Important symbols/config**:  
  - Core stages: `rpi.black_level`, `rpi.lux`, `rpi.dpc`, `rpi.noise`, `rpi.geq`, `rpi.denoise`, `rpi.awb`, `rpi.agc`, `rpi.alsc`, `rpi.contrast`, `rpi.ccm`, `rpi.cac`, `rpi.sharpen`, `rpi.hdr`, `rpi.af`.
  - `rpi.agc.channels` has 4 channels: normal (0), HDR short (1), HDR long (2), night (3), with per-channel exposure/constraints.
  - `rpi.hdr` defines multiple runtime modes (`Off`, `SingleExposure`, `MultiExposure`, `Night`) and channel mapping.
  - `rpi.af` contains range/speed/PD-related knobs and DAC map (`[0.0,0,15.0,1023]`).
  - Large `alsc`/`ccm`/`awb` calibration tables indicate a calibrated color pipeline.
- **Dependencies**: Depends on PiSP IPA modules understanding all listed `rpi.*` keys, especially multi-channel AGC + HDR + AF.
- **Integration role**: High-feature reference profile for a color sensor with dynamic mode switching (normal/HDR/night) and autofocus.
- **Risks**:  
  - Large LUT/table maintenance risk (format/length mistakes are easy).  
  - Multi-channel constraints (`channel_constraints`, HDR mapping) can cause subtle AE/HDR regressions if channel semantics drift.
- **Study notes**: Verify parser/validation paths for `rpi.agc.channels`, `rpi.hdr` mode selection, and AF confidence/squelch handling in IPA code.

---

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/ov9281_mono.json`
- **Purpose**: Minimal monochrome tuning profile for OV9281 (`mono`), focused on exposure/noise/contrast without color correction pipeline stages.
- **Important symbols/config**:  
  - Present: `black_level`, `lux`, `noise`, `denoise`, `agc`, `alsc`, `contrast`.  
  - Missing color stages: no `awb`, `ccm`, `hdr`, `af`, `cac`, `sharpen`.
  - `rpi.alsc` uses `n_iter: 0`, `luminance_strength: 1.0`, `corner_strength: 1.5` (no color calibration tables).
  - `rpi.contrast.ce_enable: 0` with standard gamma curve.
- **Dependencies**: Requires IPA path tolerant of absent color/HDR/AF blocks; relies mostly on AE and denoise stages.
- **Integration role**: Lightweight mono sensor profile likely used where color balance/matrix are irrelevant.
- **Risks**:  
  - If shared code assumes AWB/CCM presence, mono path can break.  
  - Aggressive/incorrect reuse of color defaults would be invalid for this profile.
- **Study notes**: Check fallback behavior for missing algorithm blocks and how mono streams skip or bypass color stages.

---

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/se327m12.json`
- **Purpose**: Calibrated color tuning for SE327M12 with single-channel AGC (no explicit HDR mode block).
- **Important symbols/config**:  
  - Stages include `dpc`, `geq`, `awb`, `agc`, detailed `alsc`, `contrast`, `ccm`, `sharpen`.
  - `black_level` is `3840` (not `4096` like most others).
  - `agc` has metering variants (`centre-weighted`, `spot`, `matrix`) and normal/highlight constraints.
  - `alsc` has 2 CT calibrations (`4000`, `5000`) for `Cr`/`Cb` + luminance LUT.
  - `sharpen` is conservative (`strength: 0.5`, `threshold: 2.0`).
- **Dependencies**: Depends on color pipeline modules (AWB/CCM/ALSC) but not on `rpi.hdr`/multi-channel AGC.
- **Integration role**: Standard non-HDR color pipeline profile with extensive lens/color shading calibration.
- **Risks**:  
  - Different black-level baseline may cause lift/crush if sensor mode metadata mismatches.  
  - Dense ALSC matrices are hard to audit manually.
- **Study notes**: Compare `se327m12` AE/noise/sharpen behavior against HDR-capable profiles to understand intended operating envelope.

---

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/uncalibrated.json`
- **Purpose**: Generic fallback/bring-up profile when proper per-sensor calibration is unavailable.
- **Important symbols/config**:  
  - `rpi.awb` explicitly disables advanced behavior (`use_derivatives: 0`, `bayes: 0`).
  - `rpi.agc` is minimal: one metering mode and one exposure mode.
  - `rpi.ccm` is a single synthetic matrix at `ct: 4000`.
  - `rpi.contrast.ce_enable: 0`.
- **Dependencies**: Minimal dependency set; intended to run even with little/no calibration data.
- **Integration role**: Safety net profile for initial sensor enablement and diagnostics, not image-quality target.
- **Risks**:  
  - Poor color fidelity and unstable AWB behavior in real scenes are expected.  
  - Easy to accidentally ship/use this profile as default.
- **Study notes**: Audit sensor-selection logic to ensure this is only chosen as fallback; verify logs/telemetry identify uncalibrated mode clearly.

---

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd55g1.json`
- **Purpose**: Full-feature calibrated profile for VD55G1 with multi-channel AE/HDR and detailed shading/color tables.
- **Important symbols/config**:  
  - Includes HDR stack similar to OV64A40: multi-channel `agc`, `rpi.hdr` modes, `channel_map`, night mode tonemap.
  - `noise` is high (`reference_constant: 20`, `reference_slope: 6.825`) and denoise settings differ by mode (`tdn` stronger in HDR/night).
  - `contrast` uses a custom, shorter gamma control-point list (not the long standard curve in several other files).
  - Has `rpi.cac` and stronger sharpening behavior (`threshold: 0.25`, `limit: 1.0`, `strength: 1.0`).
- **Dependencies**: Needs full PiSP IPA support for multi-exposure control, stitching/tonemap toggles, and large ALSC/CCM tables.
- **Integration role**: Advanced HDR-capable color profile with sensor-specific noise and tonality tuning.
- **Risks**:  
  - HDR channel coordination and per-mode denoise differences can introduce scene-dependent artifacts.  
  - Custom gamma + sharpening can amplify noise/halos if AE/denoise coupling is off.
- **Study notes**: Inspect runtime path that switches `rpi.hdr` modes and applies per-channel constraints; compare with OV64A40 to isolate shared vs sensor-specific HDR policy.

