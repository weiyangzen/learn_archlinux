# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt722/init.conf

Source group: `group-023104-b87633d4e090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt722/init.conf`

### Purpose
Initial UCM boot-time setup for the `rt722` SDCA codec: it sets default mux routes and gain levels, then conditionally binds speaker/mic LED behavior to codec controls when the active codec variables match `rt722`.

### Important symbols / configuration
- `BootSequence [...]`
  - Routes ADC muxes:
    - `rt722 ADC 24 Mux` → `DMIC1`
    - `rt722 ADC 25 Mux` → `DMIC2`
    - `rt722 ADC 22 Mux` → `MIC2`
  - Sets volume defaults:
    - `rt722 FU1E Capture Volume` = `63`
    - `rt722 FU06 Playback Volume` = `60`
    - `rt722 FU05 Playback Volume` = `87`
    - `rt722 FU0F Capture Volume` = `63`
- `If.spk_init_rt722`
  - Condition: `${var:SpeakerCodec1}` contains `rt722`
  - Action: `SetLED` attach `speaker` LED to control `rt722 FU06 Playback Switch`
- `If.mic_init_rt722`
  - Condition: `${var:MicCodec1}` contains `rt722`
  - Action: `SetLED` attach `mic` LED to control `rt722 FU1E Capture Switch`

### Dependencies
- ALSA UCM config parser and `cset` mixer control support.
- Existence of the named RT722 controls (`ADC * Mux`, `FU* Volume`, `FU* Switch`) in kernel/driver-exposed ALSA controls.
- UCM variables `${var:SpeakerCodec1}` and `${var:MicCodec1}` supplied by higher-level profile/topology.
- `SetLED` macro support in the UCM environment.

### Integration role
Codec-specific initialization fragment under `ucm2/codecs/rt722`, likely included by a machine/card profile. It standardizes capture/playback defaults and wires user-visible LED state to codec switch controls only when RT722 is the selected speaker/mic codec.

### Risks
- Hardcoded numeric gains may be too aggressive or too low on some hardware variants, affecting distortion/noise/headroom.
- Control-name coupling is strict; driver renames or topology changes will break initialization silently or at load.
- String-contains matching (`Needle "rt722"`) can misfire if codec naming is inconsistent or unexpectedly composed.
- LED attach depends on switch controls; missing switches break indicator behavior even if audio works.

### Study notes
- FU IDs (`FU1E`, `FU06`, etc.) map to specific function units in codec topology; tracing these in driver/topology docs clarifies why these exact controls are chosen.
- Verify whether `cset` failures are fatal or ignored in this UCM path to assess robustness.
- Cross-compare with other codec `init.conf` files to infer default gain conventions and LED-binding patterns.

