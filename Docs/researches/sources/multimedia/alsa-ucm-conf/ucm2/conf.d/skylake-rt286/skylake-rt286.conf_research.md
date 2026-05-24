# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/skylake-rt286/skylake-rt286.conf

Source group: `group-023186-541e621690f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/skylake-rt286/skylake-rt286.conf`

### Purpose
Top-level ALSA UCM2 profile for Intel Skylake/Kaby Lake + RT286 in I2S mode. It defines the `HiFi` use case entry point and baseline mixer/control defaults applied for this machine profile.

### Important symbols and configuration
- `Syntax 3`: uses UCM syntax v3 semantics.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/skylake-rt286/HiFi.conf"`
  - Comment indicates music playback/record scenario.
- `SectionDefaults [...]`: bulk `cset` initialization of ALSA kcontrols, including:
  - Output path toggles: `Headphone Jack Switch`, `Speaker Switch`, `Speaker Playback Switch`, `Front DAC Switch`, `SPO Switch`.
  - Capture path toggles/mux: `Mic Jack Switch`, `ADC 0/1 Mux`, `ADC0 Capture Volume/Switch`, `AMIC Volume`, `Front RECMIX Switch`, `RECMIX * Switch`.
  - Pin/mux routing: `HPO *`, `Pin 5/6/7 Mux`, `SPK Mux`.
  - DSP/topology route switches such as:
    - `codec0_out mo media0_in mi Switch`
    - `media0_out mo codec0_in mi Switch`
    - `media0_out mo dmic01_hifi_in mi Switch`
    - related `codec1_*` combinations.

### Dependencies
- ALSA UCM2 loader and parser support for syntax v3.
- Included use-case file at `/Intel/skylake-rt286/HiFi.conf`.
- Kernel/ASoC driver exposing exactly these kcontrol names (RT286 + Skylake audio topology).

### Integration role
This file is the profile anchor for the `skylake-rt286` target: it wires the user-visible `HiFi` verb to deeper config and sets a known initial audio routing/mixer state before scenario-specific transitions.

### Risks
- Highly brittle to control-name drift across kernel/topology updates.
- Mixed enable/mute defaults (e.g., speaker-related switches) can cause “device present but silent” behavior if downstream expectations differ.
- Route-switch defaults can accidentally enable/disable unintended paths if topology graph changes.

### Study notes
- Next read should be `HiFi.conf` to understand device sections/modifiers and runtime transitions.
- Validate each `cset` against actual `amixer controls` output on target hardware.
- Group these controls by playback, capture, and DSP interconnect when documenting/debugging to reduce routing confusion.

