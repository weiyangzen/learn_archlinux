# Research: sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx708_wide_noir.json

Source group: `group-025425-9f4a7e8fd7c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx708_wide_noir.json`
- **Purpose:** Per-sensor IPA tuning for Raspberry Pi VC4 pipeline targeting IMX708 wide-angle noir module (`target: bcm2835`).
- **Important symbols/config:** Full stack enabled (`black_level`, `dpc`, `lux`, `noise`, `geq`, `sdn`, `awb`, `agc`, `alsc`, `contrast`, `ccm`, `sharpen`, `af`, `hdr`). Notable values: `black_level=4096`, AWB `bayes=0`, AF enabled with PDAF/IR checks, HDR `MultiExposureUnmerged` cadence `[1,2]`.
- **Dependencies:** Consumed by RPi IPA controller algorithms keyed by `rpi.*`; depends on sensor modes/exposure capabilities and autofocus actuator behavior.
- **Integration role:** Sensor-specific IQ baseline for auto-exposure/white-balance/lens shading/color correction + AF/HDR behavior in runtime camera stack.
- **Risks:** Heavy calibration tables are brittle; AF/PDAF gains and HDR channel mapping are sensitive to firmware/sensor mode drift; AWB Bayesian disabled may reduce robustness in mixed lighting.
- **Study notes:** Compare against `imx708_wide.json` to isolate noir deltas; verify AGC multi-channel semantics vs HDR pipeline expectations.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/meson.build`
- **Purpose:** Build/install manifest for VC4 IPA JSON tuning files.
- **Important symbols/config:** `conf_files = files([...])` enumerates all sensor profiles; `install_data(... install_dir: ipa_data_dir / 'rpi' / 'vc4', install_tag: 'runtime')`.
- **Dependencies:** Meson build system and runtime packaging layout.
- **Integration role:** Controls which tuning JSONs are shipped and discoverable by IPA at runtime.
- **Risks:** Missing/extra filename here directly causes runtime profile absence or stale installs.
- **Study notes:** Treat this file as authoritative list when auditing supported sensors.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/ov5647.json`
- **Purpose:** Color OV5647 tuning profile for VC4.
- **Important symbols/config:** Includes classic `rpi.awb` plus `rpi.nn.awb` block (`enabled: false`, `enable_nn: 1`), AGC with `channels` array (3 channels, `base_ev` tuning), HDR block present.
- **Dependencies:** AWB/NN-AWB feature flags in IPA build/runtime, OV5647 sensor exposure limits, HDR scheduling support.
- **Integration role:** Legacy Raspberry Pi camera profile with optional NN-AWB path scaffolded but disabled by default.
- **Risks:** Dual AWB config can confuse maintenance; AGC channel tuning and HDR cadence must stay aligned with sensor mode tables.
- **Study notes:** Track whether modern builds consume `rpi.nn.awb`; validate channel selection logic for HDR/non-HDR runs.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/ov5647_noir.json`
- **Purpose:** OV5647 noir profile (no color filter array assumptions for AWB behavior).
- **Important symbols/config:** AWB is minimal (`"bayes": 0` only), no NN-AWB block, single AGC config (no `channels` array), no HDR section, full ALSC/CCM tables still present.
- **Dependencies:** Same IPA controllers, but tuned for monochrome/IR-sensitive optics characteristics.
- **Integration role:** Simplified/noir variant for older sensor stack.
- **Risks:** Reduced AWB modeling may underperform under complex spectra; lack of HDR block means different dynamic-range behavior than color variant.
- **Study notes:** Diff against `ov5647.json` to understand how noir handling was simplified (especially AWB/AGC structure).

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/ov64a40.json`
- **Purpose:** OV64A40 color tuning profile including autofocus.
- **Important symbols/config:** `black_level=4096`, AWB `bayes=1`, AGC without channel array, AF enabled with actuator map `[0.0,0,15.0,1023]`, sharpen block empty (`rpi.sharpen: { }`).
- **Dependencies:** AF actuator driver mapping, OV64A40 mode limits, IPA defaults for empty sharpen parameters.
- **Integration role:** High-resolution sensor baseline with autofocus path explicitly configured.
- **Risks:** Empty sharpen relies on implementation defaults (potential behavior drift across IPA versions); AF map and `pdaf_frames=0` need validation with real hardware.
- **Study notes:** Confirm fallback/default semantics for empty sharpen and AF behavior under low light.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/ov7251_mono.json`
- **Purpose:** Mono OV7251 tuning profile.
- **Important symbols/config:** Minimal set (`black_level`, `lux`, `noise`, `sdn`, `agc`, `alsc`, `contrast`); no AWB/CCM; `ce_enable=0`; ALSC uses `n_iter=0` with luminance/corner-only correction.
- **Dependencies:** Monochrome pipeline path in IPA (no color correction stages).
- **Integration role:** Lightweight monochrome control for exposure and vignetting only.
- **Risks:** Limited controls may expose sensor non-idealities (fixed gamma, no color-domain compensation).
- **Study notes:** Near-template mono profile; compare with `ov9281_mono.json` for reuse opportunities.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/ov9281_mono.json`
- **Purpose:** Mono OV9281 tuning profile.
- **Important symbols/config:** Structurally same as OV7251 mono: no AWB/CCM, AGC center-weighted only, ALSC `n_iter=0`, contrast CE disabled.
- **Dependencies:** Same monochrome IPA path assumptions.
- **Integration role:** Sensor-specific mono exposure/noise/lens-shading constants with otherwise generic control strategy.
- **Risks:** Shared template behavior may not be optimal per-lens/per-module without further calibration.
- **Study notes:** Candidate for parameterized template generation due high similarity with OV7251 mono.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/se327m12.json`
- **Purpose:** Color sensor tuning profile for SE327M12.
- **Important symbols/config:** Standard color stack with AWB `bayes=1`, AGC normal/short/long, ALSC dual-CT calibration set, sharpen enabled.
- **Dependencies:** Requires full color pipeline modules (`awb`, `ccm`, `alsc`) and consistent sensor gain/shutter range.
- **Integration role:** Balanced general-purpose color profile without AF/HDR extras.
- **Risks:** No AF/HDR configuration may limit feature parity; calibration validity depends on lens/module consistency.
- **Study notes:** Good reference for “standard” non-HDR/non-AF color JSON layout.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/uncalibrated.json`
- **Purpose:** Fallback profile for unsupported/uncharacterized sensors.
- **Important symbols/config:** Very small algorithm set; AWB derivatives and Bayes disabled; synthetic single CCM at 4000K; contrast CE disabled.
- **Dependencies:** Used when no sensor-specific JSON exists or calibration unavailable.
- **Integration role:** Safety-net to allow functional capture with minimal IQ assumptions.
- **Risks:** Image quality can be poor/inaccurate (color cast, exposure compromises, low robustness).
- **Study notes:** Treat as bring-up profile only; replace with calibrated sensor JSON for production.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/vd55g1.json`
- **Purpose:** VD55G1 color tuning profile.
- **Important symbols/config:** High noise model (`reference_constant=20`, `slope=6.825`), AWB/AGC/ALSC/CCM present, sharpen empty.
- **Dependencies:** Full color IPA modules; behavior of repeated algorithm blocks depends on parser/controller handling.
- **Integration role:** Sensor-specific IQ and exposure behavior for VD55G1.
- **Risks:** File contains repeated top-level algorithm entries (multiple `rpi.alsc`/`rpi.contrast`/`rpi.ccm` occurrences), which can cause ambiguity if merge/override semantics are not explicit.
- **Study notes:** Verify how IPA handles duplicate algorithm keys in ordered array (first-wins, last-wins, merge, or error).

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/vd55g1_mono.json`
- **Purpose:** VD55G1 monochrome variant.
- **Important symbols/config:** No AWB/CCM/geq; includes AGC + repeated ALSC/contrast blocks; sharpen empty.
- **Dependencies:** Mono processing path plus parser behavior for duplicate algorithm blocks.
- **Integration role:** Mono profile sharing much of luminance/exposure tuning style from color sibling.
- **Risks:** Duplicate `rpi.alsc`/`rpi.contrast` entries introduce maintenance and determinism risk.
- **Study notes:** Confirm whether duplicated sections are intentional variants or accidental copy artifacts.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/vd56g3.json`
- **Purpose:** VD56G3 color tuning profile.
- **Important symbols/config:** Standard color controls + `geq`; AWB `bayes=1`; includes repeated ALSC/contrast blocks and a CCM block near end; sharpen empty.
- **Dependencies:** Full color IPA stack and duplicate-key resolution behavior.
- **Integration role:** Main color calibration for VD56G3 sensor family.
- **Risks:** Large repeated blocks increase chance of silent override errors; high `sigma_Cb` in ALSC section suggests strong chroma shading correction sensitivity.
- **Study notes:** Validate intended effective tuning by tracing algorithm load order at runtime.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/vd56g3_mono.json`
- **Purpose:** VD56G3 monochrome variant profile.
- **Important symbols/config:** Removes AWB/CCM, keeps AGC + repeated ALSC/contrast blocks, sharpen empty.
- **Dependencies:** Mono IPA path and same duplicate-entry parsing semantics.
- **Integration role:** Mono-specific deployment counterpart to `vd56g3.json`.
- **Risks:** Duplicate algorithm entries can produce non-obvious active settings; absence of color stages is correct for mono but limits correction toolbox.
- **Study notes:** Compare effective runtime behavior against color version to ensure only intended color-stage differences remain.

