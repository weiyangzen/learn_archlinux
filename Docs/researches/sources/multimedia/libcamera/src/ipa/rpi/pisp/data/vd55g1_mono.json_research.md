# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd55g1_mono.json

Source group: `group-025420-6e93fa450a56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd55g1_mono.json](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd55g1_mono.json)
- **Purpose:** PiSP IPA tuning profile (`version: 2.0`, `target: pisp`) for a **mono** VD55G1 sensor path, defining exposure/noise/HDR/lens-shading/contrast/sharpen behavior.
- **Important symbols/configuration:**  
  - `rpi.black_level.black_level: 4096` and `rpi.lux` reference tuple (shutter/gain/lux/Y) anchor exposure calibration.  
  - `rpi.noise` (`reference_constant: 20`, `reference_slope: 6.825`) sets noise model baseline.  
  - `rpi.denoise` has per-scene `normal/hdr/night` SDN/CDN/TDN thresholds; HDR/night use stronger TDN thresholds than normal.  
  - `rpi.agc.channels` defines 4 channels: normal (0), HDR short (1), HDR long (2), night (3), with shared 15x15 metering grids and per-channel exposure/constraint modes; night channel has `base_ev: 0.33`.  
  - `rpi.alsc` includes large `calibrations_Cr/Cb` LUTs (CT nodes 3000/4100/6500), `luminance_lut`, and sigma terms.  
  - `rpi.hdr` modes: `Off`, `MultiExposureUnmerged`, `SingleExposure`, `MultiExposure`, `Night` (with dedicated night tonemap curve).
- **Dependencies:** Consumed by libcamera Raspberry Pi PiSP IPA algorithm modules named in keys (`rpi.agc`, `rpi.denoise`, `rpi.alsc`, `rpi.hdr`, etc.); tightly coupled to sensor stats behavior and HDR capture cadence.
- **Integration role:** Sensor-specific policy file loaded by PiSP pipeline to parameterize runtime ISP/3A decisions; AGC channel mapping aligns directly with HDR mode channel maps.
- **Risks:**  
  - Large LUT arrays are error-prone for manual edits (index/order/length corruption).  
  - Cross-channel HDR constraints are subtle; changing one channel can destabilize merged HDR behavior.  
  - Mono profile still carries chroma-oriented blocks (`Cr/Cb` ALCS data), so misuse/porting without code-path awareness can create dead or misleading tuning data.
- **Study notes:**  
  - Verify AGC/ALS C parser expectations (grid dimensions, LUT lengths, CT ordering) before edits.  
  - When tuning exposure/HDR, validate end-to-end with all HDR modes, not only channel 0 normal mode.  
  - Compare diffs against color sibling tunings to isolate intentional mono-specific deltas.

## FILE: [sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd56g3.json](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd56g3.json)
- **Purpose:** PiSP IPA tuning profile (`version: 2.0`, `target: pisp`) for VD56G3 **color** sensor, covering full 3A + color pipeline configuration.
- **Important symbols/configuration:**  
  - Base calibration: `rpi.black_level: 4096`, `rpi.lux` refs (`reference_shutter_speed: 5971`, `reference_lux: 950`), `rpi.noise` (`constant: 0`, `slope: 2.732`), plus `rpi.geq` (`offset`, `slope`).  
  - Color controls present: `rpi.awb` (lux priors, mode CT ranges, Bayes enabled, CT curve), `rpi.ccm` (matrices at 2400/3000/5000/6500K), `rpi.cac` (enabled by empty object).  
  - `rpi.agc` structure mirrors 4-channel HDR/night setup from mono profile with same metering grids and channel mapping patterns.  
  - `rpi.alsc` has extensive Cr/Cb calibration tables across CT nodes (2400/3000/5000/6500), luminance LUT, and sigma parameters.  
  - `rpi.contrast` gamma curve and `rpi.sharpen` match the common Raspberry Pi tuning shape; `rpi.hdr` mode block matches channel strategy used by AGC.
- **Dependencies:** Requires color-capable IPA stages (`awb`, `ccm`, `cac`) in addition to AGC/denoise/ALSC/HDR; depends on sensor statistics and color-temperature estimation path.
- **Integration role:** Primary sensor tuning contract between PiSP runtime and algorithm modules; exposes both exposure/HDR policy and color correction policy in one file.
- **Risks:**  
  - AWB priors + CCM + ALSC interactions can create color casts if tuned independently.  
  - Large matrix/LUT payloads increase chance of silent formatting mistakes that only surface at runtime quality regressions.  
  - Reusing this file for another sensor without re-fitting lux/noise/geq references can break AE/denoise behavior even if format is valid.
- **Study notes:**  
  - For color issues, debug in order: AWB priors/CT estimate -> CCM selection -> ALSC residuals.  
  - For HDR issues, inspect AGC channel constraints together with `rpi.hdr.channel_map/cadence`.  
  - Keep numeric edits traceable (small, staged diffs) due to high parameter coupling across modules.

