# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs8300/arduino-monza/arduino-monza.conf

Source group: `group-022999-f80db6cdf5cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs8300/arduino-monza/HiFi.conf`

### Purpose
Defines the `HiFi` UCM verb and device-level routing/power controls for Arduino Monza on Qualcomm `qcs8300`, covering playback endpoints (`Line1`, `Headphones`, `Earpiece`, `HDMI`) and one capture endpoint (`Headset` mic).

### Important symbols / configuration
- `SectionVerb`:
  - `EnableSequence` enables backend mixer links:
    - `LPI_MI2S_RX_0 Audio Mixer MultiMedia1`
    - `LPI_MI2S_RX_4 Audio Mixer MultiMedia2`
    - `MultiMedia4 Mixer LPI_MI2S_TX_0`
  - `Include.e.File "/codecs/max98090/EnableSeq.conf"` adds codec-specific init sequence.
  - `Value.TQ "HiFi"` sets quality tag.
- `SectionDevice."Line1"`:
  - Playback on `hw:${CardId},0`; mixer `default:${CardId}`.
  - Conflicts with `Headphones`, `Earpiece`.
  - Enables receiver path, sets `LINMOD Mux`, receiver mixer volume `2`, explicitly disables `Speaker Switch`.
- `SectionDevice."Headphones"`:
  - Playback on `hw:${CardId},0`.
  - Conflicts with `Line1`, `Earpiece`.
  - Toggles headphone switches.
- `SectionDevice."Earpiece"`:
  - Playback on `hw:${CardId},0`.
  - Conflicts with `Line1`, `Headphones`.
  - Uses speaker switches; forces `Receiver Switch` off.
- `SectionDevice."HDMI"`:
  - Playback on `hw:${CardId},1`, `PlaybackChannels 2`.
- `SectionDevice."Headset"` (capture):
  - Capture on `hw:${CardId},3`, `CapturePriority 200`.
  - Selects analog mic path (`MIC1 Mux IN12`, `DMIC Mux 0`), enables DC blocking and ADC mic switches.

### Dependencies
- ALSA UCM2 parser (`Syntax 4` declared in top-level file).
- Mixer control names must match kernel codec/machine driver exports.
- External include: `/codecs/max98090/EnableSeq.conf`.
- Runtime substitution variable: `${CardId}`.

### Integration role
Primary verb implementation referenced by the card-level `arduino-monza.conf`. It is the actionable routing map for user-space policy managers (ALSA UCM consumers such as PipeWire/PulseAudio integrations via ALSA).

### Risks / gotchas
- Strong dependency on exact control-name strings; any kernel/control rename breaks routing.
- Conflicting-device declarations prevent simultaneous endpoint activation; policy errors can cause unavailable outputs.
- Asymmetric cleanup: some mux/volume settings are not fully reverted in disable sequences (intentional in many UCMs, but can leave stateful side effects).
- `Headset` disable resets `DMIC Mux` to `1`; assumes digital mic path expectation post-disable.

### Study notes
- Verify PCM index mapping (`0` analog playback, `1` HDMI, `3` capture) against card driver docs.
- Compare `Line1` vs `Earpiece` naming with actual hardware topology; labels may reflect board-specific wiring rather than generic semantics.
- Check included `max98090` enable sequence for shared defaults and power sequencing assumptions.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs8300/arduino-monza/arduino-monza.conf`

### Purpose
Top-level UCM profile entry for Arduino Monza card: declares syntax version, registers the `HiFi` use case file, and sets boot-time baseline volumes.

### Important symbols / configuration
- `Syntax 4`: UCM syntax level requirement.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/qcs8300/arduino-monza/HiFi.conf"`
  - Comment: `HiFi quality Music`.
- `BootSequence`:
  - `Headphone Volume` set to `30`
  - `MIC1 Volume` set to `20`

### Dependencies
- Depends on the referenced `HiFi.conf` path existing and loadable.
- Boot control names must exist on this card’s mixer.

### Integration role
Acts as the card entrypoint consumed by ALSA UCM loader; maps the exposed use case (`HiFi`) to its detailed routing file and applies initial gain defaults at card initialization.

### Risks / gotchas
- Boot volume values are fixed constants; may be too high/low depending on hardware gain staging.
- If mixer control names diverge across board revisions, boot sequence may fail silently or partially.

### Study notes
- Confirm whether `BootSequence` runs once at profile load or on each re-init in target audio stack behavior.
- Validate that `MIC1 Volume 20` aligns with noise/performance expectations for headset capture path defined in `HiFi.conf`.

