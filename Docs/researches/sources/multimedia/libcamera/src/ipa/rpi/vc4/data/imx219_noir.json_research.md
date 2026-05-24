# Research: sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx219_noir.json

Source group: `group-025423-5a2745ab546f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx219.json`
- **Purpose:** Full Raspberry Pi VC4 IPA tuning profile for color IMX219 on `bcm2835`, including AWB, AGC, ALSC, CCM, sharpening, and HDR.
- **Important symbols/configuration:** `rpi.black_level=4096`; `rpi.awb` enabled with Bayesian priors/modes and detailed `ct_curve`; `rpi.nn.awb` present but disabled; `rpi.agc.channels` has 3 EV channels (`base_ev` 0/0.125/1.5); `rpi.hdr.MultiExposureUnmerged` enabled with cadence `[1,2]`.
- **Dependencies:** Consumed by RPi IPA algorithm modules (`rpi.*`) and selected by sensor/tuning loader; assumes VC4 statistics layout and exposure pipeline semantics.
- **Integration role:** Baseline “feature-complete” IMX219 tuning, including lens shading tables, CCM interpolation, and exposure constraints for normal/highlight/shadows.
- **Risks:** Large static calibration tables are fragile to lens/module variation; disabled NN-AWB config may drift from classic AWB if toggled later without retuning.
- **Study notes:** Good reference file for all major knobs (AWB priors, multi-channel AGC, ALSC grids, HDR mapping).

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx219_noir.json`
- **Purpose:** NoIR variant of IMX219 tuning (different spectral response due to missing IR-cut filter).
- **Important symbols/configuration:** `rpi.awb` reduced to `bayes: 0`; no `rpi.nn.awb`; AGC/ALSC/gamma/HDR blocks mostly match IMX219; CCM list is materially different and denser at low-mid CCT.
- **Dependencies:** Same IPA modules as IMX219; relies on module-specific selection so NoIR hardware gets this profile, not the color-filtered one.
- **Integration role:** Keeps exposure/lens shading behavior similar to IMX219 while adjusting color correction behavior for NoIR response.
- **Risks:** Minimal AWB logic (`bayes: 0`) may reduce robustness under mixed lighting; using wrong profile on non-NoIR modules will cause color errors.
- **Study notes:** Compare side-by-side with IMX219 to isolate NoIR-specific color pipeline deltas (AWB/CCM more than AGC).

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx283.json`
- **Purpose:** Tuning for IMX283 with conventional color pipeline and simpler AGC structure.
- **Important symbols/configuration:** `black_level=3200`; AWB enabled with many `ct_curve` points; AGC uses single block (no `channels` array), `normal/short` exposure modes; ALSC gains are near 1.0 (mild shading correction); `rpi.sharpen` empty.
- **Dependencies:** Standard VC4 IPA modules; assumes sensor driver/exposure controls align with provided shutter/gain ladders.
- **Integration role:** Conservative, relatively low-correction profile for larger-sensor/lower-shading behavior.
- **Risks:** No HDR block; sparse AGC mode set may limit special-scene handling; empty sharpen means default/internal behavior must be understood.
- **Study notes:** Useful contrast against IMX219/IMX296: flatter ALSC and simpler AGC indicate different optical/electrical behavior assumptions.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx290.json`
- **Purpose:** Tuning for IMX290 with fast AE response and minimal AWB/CCM complexity.
- **Important symbols/configuration:** `rpi.awb` only `bayes: 0`; `rpi.agc.speed=0.2`; very short minimum shutter (`10`) in normal/short modes; `constraint_modes.normal` empty; single-point CCM (`ct=3900`); ALSC has luminance LUT only.
- **Dependencies:** Depends on defaults/fallbacks in AWB and CCM interpolation logic when data is sparse.
- **Integration role:** Practical profile optimized for exposure behavior rather than extensive color model richness.
- **Risks:** Single CCM point and AWB minimal config can hurt color fidelity across wide CCT range; empty normal AE constraint may change highlight/shadow balance.
- **Study notes:** Acts like a “lean” tuning template; also appears reused by IMX327 (with explicit interim warning there).

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx296.json`
- **Purpose:** Full-color IMX296 tuning with both classic AWB config and disabled NN-AWB section.
- **Important symbols/configuration:** AWB enabled with priors/modes/`ct_curve`; `rpi.nn.awb` present but disabled and includes fallback CCM; AGC allows gain up to `16.0`; ALSC uses high chroma shading gains (Cr/Cb tables at 4000/6000K); sharpen explicitly strong (`threshold 0.1`, `limit 0.18`).
- **Dependencies:** Requires consistent lens/sensor combination for aggressive ALSC tables; depends on AGC handling of high-gain regimes.
- **Integration role:** High-correction industrial-style tuning where lens shading and sharpening are explicitly controlled.
- **Risks:** Strong sharpening + high gain can amplify noise/artifacts; NN-AWB block being disabled but present can cause confusion during future toggles.
- **Study notes:** Good file to study interaction between high-gain AGC policy and explicit sharpening limits.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx296_mono.json`
- **Purpose:** Monochrome IMX296 tuning (no color reconstruction intent).
- **Important symbols/configuration:** No AWB/CCM/GEQ blocks; AGC and noise are present; ALSC has `n_iter: 0` and all-ones Cr/Cb tables (neutral chroma correction), but keeps luminance LUT; sharpen is explicit (`threshold 0.1`, `limit 0.18`).
- **Dependencies:** Depends on pipeline correctly bypassing/ignoring color-only algorithms for mono data paths.
- **Integration role:** Provides exposure/noise/luma shading behavior while neutralizing color math.
- **Risks:** If color algorithms are accidentally enabled upstream, missing AWB/CCM would yield undefined or poor behavior; all-ones chroma tables assume mono-only handling.
- **Study notes:** Clear example of how RPi tuning files disable color semantics without removing core AE/noise controls.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx327.json`
- **Purpose:** Interim tuning for IMX327 (explicitly marked non-final).
- **Important symbols/configuration:** Contains `description` warning; config is effectively IMX290-like: `awb bayes=0`, `agc.speed=0.2`, minimal constraints, single CCM at 3900K, luminance-only ALSC, empty sharpen.
- **Dependencies:** Same as IMX290, plus operational dependency on downstream users understanding this is provisional.
- **Integration role:** Stopgap profile to make sensor usable before formal module-specific retuning.
- **Risks:** Vendor explicitly warns quality may be suboptimal; color/exposure edge cases likely under-tuned.
- **Study notes:** Treat as temporary baseline; prioritize replacement with full AWB/CCM/ALSC characterization.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx335.json`
- **Purpose:** Arducam B0568-specific IMX335 tuning.
- **Important symbols/configuration:** `vendor`/`sku` keyed; `black_level=3200`; rich AWB and ALSC datasets; CCM includes a strong outlier-like 4100K matrix; AGC is standard two-mode (`normal/short`) with capped high-end gain behavior.
- **Dependencies:** Correct module matching (`vendor`/`sku`) is important to avoid cross-module color mismatch.
- **Integration role:** Module-calibrated profile for third-party hardware where optics/spectral response differ from reference designs.
- **Risks:** Dense calibration set increases maintenance burden; abrupt CCM behavior around specific CCT points can cause hue jumps if interpolation is not smooth.
- **Study notes:** Compare with `imx415_b0569.json` for Arducam tuning style (SKU tagging + dense calibration tables).

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx378.json`
- **Purpose:** IMX378 tuning with strong lens-shading compensation and conventional full color pipeline.
- **Important symbols/configuration:** `black_level=4096`; `reference_gain=1.95`; AWB with compact 5-point `ct_curve`; AGC includes long mode; ALSC Cr/Cb gains are large (notably high chroma shading correction); sharpen empty.
- **Dependencies:** Relies on accurate per-lens calibration due to high shading gain magnitudes.
- **Integration role:** Balances exposure/color with heavy vignette/chroma correction likely required by module optics.
- **Risks:** Over-correction risk if applied to mismatched lens stack; empty sharpen delegates detail rendering to defaults.
- **Study notes:** Strong example of tuning where ALSC dominates optical correction burden.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx415.json`
- **Purpose:** Base IMX415 tuning for `bcm2835`.
- **Important symbols/configuration:** Nonzero `rpi.noise.reference_constant=17`; AWB with 5-point `ct_curve`; ALSC moderate 3000/5000K tables; CCM has unusual coefficients in low-CCT entries; **`rpi.contrast` appears twice** (duplicate algorithm block).
- **Dependencies:** Parser/IPA behavior for duplicate algorithm entries matters; assumes IMX415 module close to this reference optical model.
- **Integration role:** Default IMX415 path with relatively conservative AGC and moderate correction strength.
- **Risks:** Duplicate `rpi.contrast` may be harmless (applied twice/last-one-wins) or confusing for maintenance; unusual CCM rows warrant visual validation.
- **Study notes:** Check loader behavior for repeated algorithm keys in `algorithms[]` and verify no unintended double-application.

## FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx415_b0569.json`
- **Purpose:** Arducam B0569-specific IMX415 tuning.
- **Important symbols/configuration:** `vendor`/`sku` specified; `black_level=3200`; AWB/ALSC/CCM are heavily customized versus base IMX415; duplicate `rpi.contrast` block also present; CCM entries are stronger/more extreme than base file.
- **Dependencies:** Requires correct module identification to select this SKU profile; depends on interpolation stability across dense ALSC/CCM points.
- **Integration role:** Hardware-specific replacement for base IMX415 tuning to match Arducam optics/sensor calibration.
- **Risks:** Wrong-profile loading will produce major color and exposure bias; duplicated contrast block repeats the same maintainability concern as base IMX415.
- **Study notes:** Best studied as a “module override” case: same sensor family, materially different tuning due to vendor lens stack and characterization.

