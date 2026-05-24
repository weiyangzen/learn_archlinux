# Research: sources/multimedia/libcamera/utils/tuning/libtuning/modules/lux/__init__.py

Source group: `group-025515-5f03d25b489a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/lux/__init__.py`

**Purpose**
- Package export surface for lux tuning modules.
- Re-exports base `Lux` and platform-specific `LuxRkISP1` for simpler imports by callers.

**Important symbols/configuration**
- `Lux` imported from `.lux`
- `LuxRkISP1` imported from `.rkisp1`
- No runtime config or logic.

**Dependencies**
- Internal package modules only.

**Integration role**
- Acts as the module namespace entrypoint (`libtuning.modules.lux`), likely used by module discovery/registration code elsewhere.

**Risks**
- Minimal; mainly import-time breakage if file paths/classes are renamed.

**Study notes**
- Check how module auto-loading in `libtuning` imports this package to understand why both classes are surfaced here.

---

### FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/lux/lux.py`

**Purpose**
- Defines base lux calibration logic (`Lux`) used in tuning pipelines.
- Computes reference exposure/gain/lux metadata from calibration images, plus luminance estimate (`Y`).

**Important symbols/configuration**
- Class metadata:
  - `type = 'lux'`
  - `hr_name = 'Lux (Base)'`
  - `out_name = 'GenericLux'`
- `__init__(debug: list)`: stores debug flags/list but does not use it in this file.
- `calculate_lux_reference_values(images)`:
  - Filters to images with `macbeth` data.
  - Chooses image with lux closest to `1000`.
  - Warns if selected lux `< 50`.
  - Returns dict:
    - `referenceY`
    - `referenceExposureTime`
    - `referenceAnalogueGain`
    - `referenceDigitalGain` (hardcoded `1.0`)
    - `referenceLux`
- `calculate_y(img)`:
  - Uses Macbeth grey patches (`3::4`) to derive channel averages.
  - Computes WB gains `gr`, `gb` from grey patches.
  - Applies WB gains to image channel means and computes luminance:
    - `Y = 0.299R + 0.587G + 0.114B`
  - Normalizes by `0xffff` (16-bit scale).

**Dependencies**
- Inherits from `Module` (`..module`).
- Uses `numpy` for averaging.
- Uses Python `logging`.
- Assumes `img` objects provide fields:
  - `macbeth`, `lux`, `name`, `exposure`, `againQ8_norm`
  - `patches` (4-channel patch arrays)
  - `channels` (4-channel image arrays)

**Integration role**
- Core reusable lux algorithm; platform-specific modules can call this directly from `process()`.
- Output key names suggest direct serialization into ISP tuning output blobs.

**Risks**
- No guard for empty `imgs` after `macbeth` filtering; will fail on `min()/index()` if none available.
- Potential division by zero in WB gain computation (`ap_r` or `ap_b` could be zero in degenerate data).
- Hardcoded `aperture = 1` is logged but not returned; may hide real optical dependency.
- `referenceDigitalGain` fixed to `1.0` may be inaccurate for pipelines that use digital gain.
- `debug` is accepted but unused, hinting at incomplete/legacy debug behavior.

**Study notes**
- Verify expected image schema and units (`exposure` in µs, `againQ8_norm` scale).
- Compare with other ISP-specific lux modules to see whether these constants/fields are overridden.
- Confirm whether upstream pipeline guarantees at least one Macbeth image.

---

### FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/lux/rkisp1.py`

**Purpose**
- RkISP1-specific lux module wrapper around base `Lux` logic.

**Important symbols/configuration**
- `LuxRkISP1(Lux)` overrides metadata:
  - `hr_name = 'Lux (RkISP1)'`
  - `out_name = 'Lux'`
- `validate_config()` always returns `True` (no config required).
- `process(config, images, outputs)` ignores config/outputs and returns base lux reference dict.

**Dependencies**
- Depends solely on local `.lux.Lux`.

**Integration role**
- Adapter class for module selection in rkisp1 tuning flows.
- Normalizes output naming (`out_name = 'Lux'`) to match rkisp1 expectations.

**Risks**
- Accepting all configs (`validate_config=True`) can mask misconfiguration.
- `process()` ignores `outputs`; if pipeline expects cross-module coupling, this module does not participate.
- Behavior fully tied to base class assumptions and its failure modes.

**Study notes**
- Check rkisp1 tuning pipeline contracts for required output key naming and whether ignoring config is intentional.
- Confirm whether future rkisp1 lux needs (sensor-specific corrections) should live here vs. base class.

