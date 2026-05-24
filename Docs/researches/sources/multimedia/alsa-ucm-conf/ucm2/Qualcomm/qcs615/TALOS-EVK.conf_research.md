# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs615/TALOS-EVK.conf

Source group: `group-022995-2b44eed17f83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs615/HiFi.conf`

### Purpose
Defines the `HiFi` UCM verb and two audio devices (`Headphones`, `Headset`) for Qualcomm `qcs615`, including mixer routing and codec-specific enable/disable sequences.

### Important symbols / configuration
- `SectionVerb`:
  - `TQ "HiFi"`: user-facing verb label.
  - `EnableSequence`:
    - Enables playback path: `PRIMARY_MI2S_RX Audio Mixer MultiMedia1` = `1`
    - Enables capture path: `MultiMedia2 Mixer PRIMARY_MI2S_TX` = `1`
- `SectionDevice."Headphones"`:
  - Playback settings:
    - `PlaybackChannels 2`
    - `PlaybackPriority 100`
    - `PlaybackPCM "hw:${CardId},0"`
    - `PlaybackMixer "default:${CardId}"`
    - `PlaybackMixerElem "HP Digital"`
  - Includes codec control sequences:
    - `/codecs/da7213/HeadphoneEnableSeq.conf`
    - `/codecs/da7213/HeadphoneDisableSeq.conf`
- `SectionDevice."Headset"`:
  - Capture settings:
    - `CapturePriority 100`
    - `CapturePCM "hw:${CardId},1"`
    - `JackHWMute "Mic"`
  - Includes mic path sequences:
    - `/codecs/da7213/HeadphoneMic2EnableSeq.conf`
    - `/codecs/da7213/HeadphoneMic2DisableSeq.conf`

### Dependencies
- DA7213 codec UCM snippets under `/codecs/da7213/...`
- ALSA control names must match kernel/SoC audio driver control exports.
- `${CardId}` substitution depends on correct card identification at runtime.

### Integration role
Acts as the main use-case payload referenced by board-level UCM (`TALOS-EVK.conf`), binding:
- SoC backend routing (`cset` mixer controls),
- Endpoint definitions (headphones/headset),
- Codec bring-up/tear-down sequences.

### Risks
- Hardcoded mixer control names are fragile across kernel/driver changes.
- PCM device indices (`0` for playback, `1` for capture) may drift if card topology changes.
- Missing/incorrect include files will break device enable/disable behavior.
- `PlaybackPriority`/`CapturePriority` collisions with other devices could affect auto-selection.

### Study notes
- Verify actual ALSA controls via `amixer -c <card> controls` against `cset` strings.
- Trace DA7213 include files to understand gain/power sequencing and pop-noise mitigation.
- Confirm whether `JackHWMute "Mic"` is used by policy daemons for jack-based muting.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs615/TALOS-EVK.conf`

### Purpose
Board-level UCM entry for `TALOS-EVK` on `qcs615`; declares syntax, exposes the `HiFi` use case, and pulls shared init/remap/codec init includes.

### Important symbols / configuration
- `Syntax 4`: declares UCM syntax version compatibility.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/qcs615/HiFi.conf"`
  - `Comment "HiFi quality Music"`
- Global includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/da7213/init.conf`

### Dependencies
- Relies on `HiFi.conf` for actual device/verb definitions.
- Depends on shared library snippets under `/lib` and codec init under `/codecs/da7213`.
- Requires UCM parser/runtime supporting syntax version 4.

### Integration role
Top-level composition file for this board:
- Registers use cases visible to ALSA UCM clients.
- Applies common card initialization and control remapping.
- Ensures codec init is loaded before/with use-case operations.

### Risks
- If included shared files change semantics, board behavior may change without local diffs.
- Incorrect include ordering could affect control defaults/remapping outcomes.
- Syntax/version mismatch can cause parse failures on older userspace stacks.

### Study notes
- Inspect included `/lib/*.conf` to map baseline card setup and any remapped control names.
- Compare with other Qualcomm board UCMs to identify TALOS-EVK-specific deltas.
- Validate final merged behavior with `alsaucm` verb/device transitions and mixer state diffs.

