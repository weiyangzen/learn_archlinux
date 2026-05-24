# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx708_wide_noir.json

Source group: `group-025418-c4775f727412`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx708_wide_noir.json`
- **Purpose:** Full PiSP IPA tuning profile for the `imx708_wide_noir` sensor variant (`version: 2.0`, `target: pisp`).
- **Important symbols/configuration:** Defines many `rpi.*` algorithm blocks: black level (`4096`), lux/noise/geq models, denoise presets (`normal/hdr/night`), AWB with `bayes: 0`, 4-channel AGC (normal, HDR short, HDR long, night), ALSC calibration tables (large `Cr/Cb` grids at CT 3000/5000 + luminance LUT), CCM table (multiple CT points), sharpening, AF tuning (`ranges`, `speeds`, PDAF parameters, `check_for_ir: true`), and HDR mode orchestration (`cadence`, `channel_map`, tonemap/stitch controls).
- **Dependencies/integration role:** Consumed by Raspberry Pi IPA modules in libcamera’s PiSP pipeline; AGC channel IDs are coupled to HDR `channel_map`/`cadence`; AF block assumes autofocus/PDAF-capable hardware path.
- **Risks:** Very large hand-maintained numeric tables are error-prone; AGC/HDR channel coupling can silently break if channel numbering changes; tuning drift is likely when copied across related sensor variants.
- **Study notes:** This file is a “maximal” profile (includes AF + rich HDR controls + extensive ALSC/CCM data), useful as a reference when comparing simpler profiles.

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/meson.build`
- **Purpose:** Build/install manifest for PiSP camera tuning JSON files.
- **Important symbols/configuration:** `conf_files = files([...])` enumerates sensor tuning files, including `imx708_wide_noir.json`, `ov5647.json`, and `ov5647_noir.json`; `install_data(conf_files, install_dir : ipa_data_dir / 'rpi' / 'pisp')`.
- **Dependencies/integration role:** Connects source tuning files to runtime installation location so IPA can load them by sensor name/variant.
- **Risks:** Manual list maintenance can cause missing installs when new tuning files are added but not listed.
- **Study notes:** This file is the authoritative inclusion gate for these JSON tunings in packaged builds.

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/ov5647.json`
- **Purpose:** PiSP IPA tuning profile for color `ov5647`.
- **Important symbols/configuration:** Standard algorithm set (black level `1024`, lux/noise/geq, denoise, AGC 4 channels, ALSC, contrast, CCM, HDR). AWB is fully parameterized (`enabled: true`, priors, modes, `ct_curve`, sensitivities) and also includes an `rpi.nn.awb` block (`enabled: false`, `enable_nn: 1`) with fallback/experimental NN-related params.
- **Dependencies/integration role:** Used by PiSP IPA for exposure/white-balance/color/lens-shading/HDR decisions on OV5647 streams.
- **Risks:** Coexistence of classic AWB and NN-AWB config increases ambiguity during future refactors; large calibration matrices/luts are hard to audit and easy to regress.
- **Study notes:** Compared with noir variant, this file carries richer conventional AWB priors/mode constraints tailored for color behavior.

### `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/ov5647_noir.json`
- **Purpose:** PiSP IPA tuning profile for `ov5647_noir` (no-IR-cut variant naming).
- **Important symbols/configuration:** Most pipeline blocks mirror `ov5647` (same black level/lux/noise/geq/denoise, AGC structure, ALSC layout, contrast, HDR structure), but AWB is simplified to `{"bayes": 0}` and CCM set differs (more CT entries, different matrices, higher CT coverage).
- **Dependencies/integration role:** Alternate runtime tuning selected for noir hardware while keeping the same PiSP algorithm framework.
- **Risks:** Near-duplicate file with selective differences invites copy/paste divergence; simplified AWB plus distinct CCM makes color/illumination behavior highly sensitive to matrix correctness.
- **Study notes:** Practical diff focus should be AWB + CCM blocks first; most other sections appear intentionally shared with the color OV5647 profile.

