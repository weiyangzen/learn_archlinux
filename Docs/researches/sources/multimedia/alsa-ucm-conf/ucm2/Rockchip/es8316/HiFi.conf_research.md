# Research: sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/es8316/HiFi.conf

Source group: `group-023012-2436b0565c46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/es8316/HiFi.conf`

### Purpose
Defines ALSA UCM2 device-level behavior for the Rockchip + ES8316 HiFi use case: speaker playback, headphone playback with jack policy, and internal mic capture routing.

### Important symbols / configuration
- `SectionDevice."Speaker"`
  - `ConflictingDevice ["Headphones"]`: prevents simultaneous logical enable of speaker + headphones.
  - `EnableSequence`: sets `Playback Polarity` to `R Invert`, enables `Speaker Switch`.
  - `DisableSequence`: disables `Speaker Switch`.
  - `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`, mixer/master elements (`Headphone Mixer`, `DAC`).
- `SectionDevice."Mic"`
  - `EnableSequence`: `Differential Mux` set to `lin1-rin1` (internal mic input path).
  - Capture controls: `CapturePriority 100`, PCM `hw:${CardId}`, mixer/master (`ADC PGA Gain`, `ADC`).
- `SectionDevice."Headphones"`
  - `ConflictingDevice ["Speaker"]`.
  - `EnableSequence`: `Playback Polarity` -> `Normal`; disable restores `R Invert`.
  - `PlaybackPriority 200` (higher than speaker), same playback PCM/mixer/master path.
  - Jack integration: `JackControl "Headphones Jack"` and `JackHWMute "Speaker"`.

### Dependencies
- ALSA UCM2 parser (`Syntax 3` declared in parent file).
- Underlying ALSA kcontrols must exist with exact names (`Speaker Switch`, `Playback Polarity`, `Headphones Jack`, etc.).
- Kernel codec/machine driver support for ES8316 controls and jack detect eventing.
- `${CardId}` provided by UCM runtime/card context.

### Integration role
Acts as the concrete HiFi device profile consumed by `es8316.conf` use case. It provides per-device routing/muting semantics while boot-time defaults are handled in parent config.

### Risks
- Control name mismatch across kernel versions/boards can break sequences silently.
- Polarity toggling (`Normal` vs `R Invert`) is board-specific; wrong value can cause phase issues or poor stereo image.
- `JackHWMute "Speaker"` depends on reliable jack detection; flaky GPIO/jack reporting can cause incorrect output muting.
- Shared `PlaybackMixerElem` (`Headphone Mixer`) for speaker path may be non-obvious and hardware-specific.

### Study notes
- Prioritize validating kcontrol presence via `amixer controls`.
- Verify jack behavior and conflict resolution during hotplug tests.
- Compare this board policy against referenced Manjaro scripts/state when debugging path differences.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/es8316/es8316.conf`

### Purpose
Top-level UCM2 card profile for ES8316 on Rockchip: declares syntax, registers the `HiFi` use case, and sets safe/default mixer state at boot.

### Important symbols / configuration
- `Syntax 3`: UCM format version.
- `SectionUseCase."HiFi"`
  - `File "/Rockchip/es8316/HiFi.conf"` links the device definitions.
  - `Comment "Play HiFi quality Music"`.
- `BootSequence` initializes baseline state:
  - Disables speaker output (`Speaker Switch off`) to avoid boot pop/unwanted audio.
  - Playback gain defaults: headphone vol `3`, mixer vol `11`, DAC vol `192` (annotated as 0 dB in comments).
  - Capture defaults: disables `ALC Capture Switch`; sets ADC capture vol `192`; mic amp gain `ADC PGA Gain Volume 7` (+16 dB per comment).
  - Enables DAC-to-headphone mixer switches for L/R channels.

### Dependencies
- Depends on `HiFi.conf` path being valid in installed UCM tree.
- Requires all named kcontrols in codec driver.
- Boot behavior relies on ALSA state initialization order and UCM application timing.

### Integration role
Provides card-level entrypoint that policy managers (PipeWire/WirePlumber/PulseAudio via ALSA UCM) load first, then activates `HiFi.conf` device blocks for runtime endpoint selection.

### Risks
- Hardcoded gain defaults may clip or raise noise floor on variant hardware/revisions.
- If boot sequence partially applies (missing controls), resulting mixed state can be hard to diagnose.
- Comments imply dB mappings; if control TLV differs by driver revision, documented dB equivalence may be inaccurate.

### Study notes
- Confirm boot sequence executes fully with `alsaucm`/logs and inspect resulting `amixer` values.
- Cross-check gain-step to dB mapping from codec driver TLV data instead of relying only on comments.
- Validate path include (`/Rockchip/es8316/HiFi.conf`) in packaged install layout.

