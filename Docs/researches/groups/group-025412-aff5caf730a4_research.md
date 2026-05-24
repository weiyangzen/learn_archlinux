## FILE: `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx335.json`

**Purpose**
- Full PiSP IPA tuning profile for the IMX335 sensor module (`vendor: Arducam`, `sku: B0568`), including base IQ, AE/AWB/ALSC/CCM tuning, and multi-channel HDR/night behavior.

**Important symbols/configuration**
- Top-level schema gates: `version: 2.0`, `target: "pisp"`.
- Core IQ blocks: `rpi.black_level` (3200), `rpi.noise`, `rpi.geq`, `rpi.denoise`, `rpi.contrast`, `rpi.ccm`, `rpi.sharpen`, `rpi.cac`.
- `rpi.awb`: Bayesian priors vs lux, mode ranges, `ct_curve`, transverse parameters.
- `rpi.agc`: multi-`channels` design.
- Channel 0: normal AGC.
- Channel 1: HDR short channel, fixed gain behavior, strict lower/upper/low-quantile constraints.
- Channel 2: HDR long channel, `channel_constraints` tying behavior to another channel factor window.
- Channel 3: night channel with `base_ev: 0.33`.
- `rpi.hdr`: explicit modes and cadence routing.
- `Off`, `SingleExposure`, `MultiExposureUnmerged`, `MultiExposure`, `Night`.
- `channel_map` binds HDR pipelines to AGC channels.
- `rpi.alsc`: very large calibrated lens-shading tables (`calibrations_Cr`, `calibrations_Cb`) plus `luminance_lut`, `sigma`, `sigma_Cb`.

**Dependencies**
- Depends on Raspberry Pi IPA PiSP algorithm loaders recognizing each `rpi.*` block and their expected key names/types.
- HDR behavior depends on coordination between `rpi.hdr` mode cadence/channel map and `rpi.agc.channels` indices.

**Integration role**
- Acts as a sensor-specific policy file used by PiSP IPA at runtime to drive exposure, white balance, denoise/sharpen, color correction, lens shading, and HDR pipeline selection.
- Provides per-scene/per-mode tuning continuity (`normal`/`hdr`/`night`) rather than relying only on defaults.

**Risks**
- Heavy coupling by channel index (1/2/3) means mis-indexing in code or config merge can silently break HDR/night behavior.
- Large static calibration tables are fragile to manual edits and difficult to review; accidental numeric drift can cause subtle color shading artifacts.
- Mixed constraints (`LOWER`/`UPPER`, quantile windows) can create unstable AE transitions if scene statistics differ from tuning assumptions.

**Study notes**
- Verify how PiSP maps `rpi.hdr.cadence` to frame scheduling and AGC channel selection.
- Trace `channel_constraints` semantics in AGC implementation (especially `"channel": 4` reference) to confirm cross-channel constraint meaning.
- Compare IMX335 denoise/AGC-night settings with runtime logs in low light to validate intended night bias (`base_ev`, tonemap curve).

---

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx378.json`

**Purpose**
- PiSP IPA tuning profile for IMX378 with standard single-channel pipeline tuning (no explicit HDR mode block), covering AE/AWB/ALSC/CCM and base IQ controls.

**Important symbols/configuration**
- Schema gates: `version: 2.0`, `target: "pisp"`.
- Core blocks: `rpi.black_level` (4096), `rpi.dpc`, `rpi.lux`, `rpi.noise`, `rpi.geq`, `rpi.denoise`, `rpi.awb`, `rpi.agc`, `rpi.alsc`, `rpi.contrast`, `rpi.ccm`, `rpi.sharpen`.
- `rpi.denoise`: identical `normal`/`hdr`/`night` parameter sets (strong SDN strength, same TDN thresholds across modes).
- `rpi.agc`: single channel structure (no `channels` array), with common metering matrices and exposure/constraint modes.
- `rpi.alsc`: two CT calibration points (`2800`, `5500`) for both Cr/Cb, plus luminance LUT and sigma terms.
- `rpi.ccm`: six CT anchor matrices (`2850`…`8000`).
- `rpi.sharpen` is empty object, implying defaults from implementation.

**Dependencies**
- Depends on PiSP IPA parser for `rpi.*` schema and interpolation logic for AWB/CCM/ALSC CT anchors.
- AGC behavior depends on exposure and constraint-mode consumers in RPi IPA control path.

**Integration role**
- Provides sensor-specific tuning for standard capture path: exposure, WB, color, lens shading, and tone/contrast shaping without explicit multi-exposure orchestration.
- Likely intended for simpler operation compared with IMX335’s multi-channel HDR setup.

**Risks**
- Empty/minimal blocks (`rpi.dpc`, `rpi.sharpen`) can hide reliance on code defaults; behavior may shift if defaults change upstream.
- ALSC uses fewer CT calibration anchors than IMX335, increasing interpolation sensitivity at intermediate/extreme CCT.
- Denoise settings being identical across normal/hdr/night reduce mode specialization and may underperform in edge lighting conditions.

**Study notes**
- Confirm default behavior for empty `rpi.sharpen` and empty `rpi.dpc` in current PiSP IPA implementation.
- Validate whether `rpi.denoise.hdr/night` parity is intentional or legacy carryover.
- Compare AWB `ct_curve` and CCM anchor spread against measured illuminants to check interpolation smoothness.
