# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx477_6mm.json

Source group: `group-025415-dbe2ff01f62a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx477_16mm.json`

- **Purpose**
  - PiSP tuning profile (`version: 2.0`, `target: "pisp"`) for IMX477 with the 16 mm lens variant, defining the full IPA algorithm stack from black level through HDR behavior.

- **Important symbols / configuration**
  - Top-level `algorithms[]` entries: `rpi.black_level`, `rpi.lux`, `rpi.dpc`, `rpi.noise`, `rpi.geq`, `rpi.denoise`, `rpi.awb`, `rpi.nn.awb`, `rpi.agc`, `rpi.alsc`, `rpi.contrast`, `rpi.ccm`, `rpi.sharpen`, `rpi.cac`, `rpi.hdr`.
  - `rpi.agc.channels` defines 4 exposure channels:
    - `0`: normal AGC
    - `1`: HDR short
    - `2`: HDR long (with `channel_constraints` tied to channel `4`)
    - `3`: night (`base_ev: 0.33`)
  - AWB/CCM are CT-driven (`ct_curve`, per-CT `ccms`).
  - `rpi.nn.awb` is present but disabled (`enabled: false`), while `enable_nn: 1` remains set.
  - Lens-specific tuning appears mainly in `rpi.cac` LUTs and HDR tuning.
  - HDR `SingleExposure`/`MultiExposure` use **piecewise `spatial_gain` arrays** plus `tonemap_enable`.

- **Dependencies**
  - Depends on IPA RPi PiSP JSON schema and parser support for each algorithm block.
  - Depends on AGC/HDR runtime logic consuming channel IDs, cadence, constraints, and tone mapping.
  - ALSC/CCM/AWB calibrations depend on CT interpolation behavior in the IPA implementation.

- **Integration role**
  - Sensor+lens-specific policy file loaded by the Raspberry Pi IPA path for PiSP; it controls exposure, color, denoise, lens shading, chromatic aberration correction, sharpening, and HDR mode orchestration.

- **Risks**
  - Very large numeric LUT/table payloads (ALSC/CAC/gamma) are error-prone for manual edits.
  - Mixed semantics in `rpi.nn.awb` (`enabled: false` vs `enable_nn: 1`) can confuse maintainers.
  - Complex AGC/HDR channel constraints can cause regressions if channel indexing or cadence handling changes.
  - If lens identity is misdetected, wrong CAC/HDR behavior may be applied.

- **Study notes**
  - Validate parser support for `spatial_gain` as an array (not just scalar).
  - Cross-check channel `4` references in `channel_constraints` against runtime channel model.
  - Treat this as a near-template shared with other IMX477 lens profiles; prioritize diff-based review on CAC/HDR sections.

---

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx477_6mm.json`

- **Purpose**
  - PiSP tuning profile (`version: 2.0`, `target: "pisp"`) for IMX477 with the 6 mm lens variant.

- **Important symbols / configuration**
  - Same algorithm coverage and ordering as the 16 mm file: black level, lux/noise, denoise, AWB/CCM, AGC (4 channels), ALSC, contrast, sharpen, CAC, HDR.
  - AGC channel definitions and most exposure/constraint curves match the 16 mm profile.
  - `rpi.cac` LUTs differ materially from 16 mm (expected lens-dependent aberration correction).
  - HDR `SingleExposure`/`MultiExposure` use **scalar `spatial_gain: 2.0`** (instead of the 16 mm piecewise array).
  - `rpi.nn.awb` is also disabled with `enable_nn: 1` still present.

- **Dependencies**
  - Same IPA PiSP schema/runtime dependencies as above, including robust handling of AGC/HDR channel maps and large interpolation tables.

- **Integration role**
  - Alternate lens-specific tuning target for the same sensor family; selected profile determines lens correction and HDR behavior while keeping most core ISP tuning consistent.

- **Risks**
  - Schema/loader inconsistency risk: this file uses scalar HDR `spatial_gain`, while the 16 mm profile uses array form.
  - Copy-paste drift risk across near-identical profiles (many shared blocks, few critical deltas).
  - CAC LUT correctness is high impact for edge color fringing; wrong profile selection will be visible.

- **Study notes**
  - Compare against `imx477_16mm.json` via structured diff to isolate true lens/HDR deltas.
  - Confirm IPA accepts both scalar and array `spatial_gain` forms in current codepath.
  - Focus maintenance review on CAC + HDR blocks first; most other sections are effectively shared baselines.

