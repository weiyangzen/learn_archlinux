# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98373/Google-Atlas-1.0-HiFi.conf

Source group: `group-022936-607b0f8efe19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98373/Google-Atlas-1.0-HiFi.conf`

**Purpose**
Defines the `Speaker` UCM device behavior for the HiFi use case: which PCM path to use and which mixer controls to toggle when speakers are enabled/disabled.

**Important symbols / configuration**
- `SectionDevice."Speaker"`: speaker endpoint definition.
- `Value`:
  - `PlaybackPCM "hw:${CardId},1"`: binds playback to ALSA hw device node 1 for the current card.
  - `PlaybackMixerElem "DSP"`: routes playback control through DSP mixer element.
- `EnableSequence`:
  - Sets output voltage to `5` (L/R).
  - Enables processing/protection/sensing switches: `DHT`, `BDE`, `VI Sense`.
  - Finally enables `Left Spk Switch` / `Right Spk Switch`.
- `DisableSequence`:
  - Powers down in reverse-safe style: speaker off first, then sensing/processing paths off.

**Dependencies**
- Depends on ALSA UCM runtime expansion of `${CardId}`.
- Depends on kernel codec controls exposing exact `cset` control names (`Left/Right ...`).
- Consumed via use-case include from `Google-Atlas-1.0.conf`.

**Integration role**
Acts as the per-device activation profile for speaker playback under HiFi; it is not standalone and is selected by the parent use case file.

**Risks**
- Hard dependency on exact mixer control names; any driver/control rename breaks bring-up.
- Voltage/processing settings are board-tuned; wrong values can cause distortion, low volume, or protection behavior.
- Sequencing matters; changing order may produce pops/clicks or unstable startup.

**Study notes**
- Compare enable (`voltage=5`) vs boot defaults (`voltage=4`) to understand runtime gain headroom intent.
- Acronyms (`DHT`, `BDE`, `VI Sense`) are not defined here; trace codec docs for semantics before retuning.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98373/Google-Atlas-1.0.conf`

**Purpose**
Top-level UCM profile for Google Atlas + AVS + MAX98373 speaker path. Declares HiFi use case and applies extensive boot-time amplifier/DSP tuning.

**Important symbols / configuration**
- `Syntax 6`: UCM syntax version requirement.
- `SectionUseCase."HiFi"`:
  - Includes `.../Google-Atlas-1.0-HiFi.conf`.
  - Comment indicates music playback use.
- `BootSequence` key groups:
  - Channel routing: `Left/Right DAI Sel Mux`.
  - Base gain staging: output/speaker/digital volume controls.
  - DHT tuning: min/rot point/attack/release volumes and rates (L/R mirrored).
  - BDE multi-level thresholds/clip/limiter parameters (`LVL1..LVL4`) plus hold/hysteresis/attack/release.
  - Digital volume selector switches enabled.
  - Final state keeps `Left/Right Spk Switch` `off` at boot (safe default).

**Dependencies**
- Requires matching ALSA controls for all listed `cset` names on this hardware/driver stack.
- Depends on included HiFi file for runtime device enable/disable behavior.
- Assumes stereo symmetry; almost every control is paired L/R with same value.

**Integration role**
Provides platform initialization baseline; then the included HiFi device file performs per-session speaker activation. This split separates boot tuning from runtime power/control transitions.

**Risks**
- Large static parameter surface: easy to regress audio quality/protection if a single threshold/rate is changed.
- Control-name fragility across kernel/firmware revisions.
- Boot leaves speakers off by design; missing later enable step yields “no sound” symptoms despite valid routing.
- Mirrored L/R values assume balanced hardware; channel-specific hardware variance is not handled here.

**Study notes**
- Treat this as board-calibration data rather than generic defaults.
- For troubleshooting, verify BootSequence application first, then check HiFi `EnableSequence` runs and flips `Spk Switch` on.
- If retuning, change one parameter family at a time (gain staging, DHT, then BDE) and validate protection/audio artifacts incrementally.

