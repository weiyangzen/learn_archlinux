# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd56g3_mono.json

Source group: `group-025421-942941cffa56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/vd56g3_mono.json`

**Purpose**
- IPA tuning profile (`version: 2.0`, `target: "pisp"`) for the VD56G3 mono camera path in Raspberry Pi/libcamera.
- Defines end-to-end ISP behavior via ordered `algorithms` blocks: black level, lux/noise modeling, denoise, AGC/exposure, ALSC, contrast/gamma, sharpening, and HDR mode behavior.

**Important symbols/configuration**
- `rpi.black_level.black_level: 4096`: sensor black offset baseline.
- `rpi.lux` + `rpi.noise`: reference points for scene-lux estimation and noise model slope (`2.732`).
- `rpi.denoise`: per-scene profiles (`normal`, `hdr`, `night`) with `sdn/cdn/tdn` parameters.
- `rpi.agc.channels` (4 channels):
  - Channel 0: normal AGC.
  - Channel 1: HDR short.
  - Channel 2: HDR long, includes `channel_constraints` ties to channel 4 with factors 8/2.
  - Channel 3: night (`base_ev: 0.33`).
  - Each channel has metering matrices (`centre-weighted`, `spot`, `matrix`), exposure ladders, constraints, and `y_target`.
- `rpi.alsc`: heavy calibration payload (`calibrations_Cr`, `calibrations_Cb`, multi-CT tables, `luminance_lut`, `sigma`).
- `rpi.contrast`: `ce_enable: 1` and explicit `gamma_curve` LUT from 0..65535.
- `rpi.sharpen`: `threshold 0.25`, `limit 1.0`, `strength 1.0`.
- `rpi.hdr`: defines operational modes and channel routing:
  - `Off`, `MultiExposureUnmerged`, `SingleExposure`, `MultiExposure`, `Night`.
  - HDR/night enable stitching/tonemap and per-mode cadence/channel maps.

**Dependencies**
- Consumed by Raspberry Pi IPA algorithm handlers keyed by names like `rpi.agc`, `rpi.alsc`, `rpi.hdr`.
- Depends on pisp pipeline semantics (channel IDs, cadence scheduling, tonemap/stitch flags).
- Inter-parameter coupling is strong: AGC channel definitions must align with HDR `channel_map` and cadence.

**Integration role**
- Central sensor tuning contract between sensor characteristics and runtime IPA control logic.
- Bridges capture strategy (exposure/HDR cadence) with image-quality tuning (denoise, gamma, sharpen, lens shading).

**Risks**
- Large hand-authored numeric tables (AGC weights + ALSC grids) are high risk for silent regression from small edits.
- Channel coupling risk: mismatched HDR `channel_map`/AGC channel behavior can break exposure fusion quality.
- Constraint tuning risk: aggressive lower/upper bounds can cause clipping, unstable exposure, or poor shadow/highlight behavior.
- File is mono-labeled but includes chroma-related ALSC structures (`Cr/Cb`), so assumptions about “mono means no chroma tuning” can be wrong.

**Study notes**
- For debugging exposure/HDR issues, inspect `rpi.hdr` mode selection first, then mapped AGC channel’s `exposure_modes` and `constraint_modes`.
- For color/lens-shading artifacts or gain field anomalies, examine ALSC CT table selection/interpolation and `luminance_lut`.
- Treat this file as calibration data, not code: validate changes with scene-based IQ tests across normal/HDR/night paths.

