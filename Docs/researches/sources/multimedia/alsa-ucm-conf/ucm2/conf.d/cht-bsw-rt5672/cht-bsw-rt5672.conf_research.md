# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/cht-bsw-rt5672/cht-bsw-rt5672.conf

Source group: `group-023153-a9550289a67e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/cht-bsw-rt5672/cht-bsw-rt5672.conf`

### Purpose
Defines the top-level ALSA UCM profile entry for the `cht-bsw-rt5672` platform (Cherry Trail/Braswell + RT5672), wiring a `HiFi` use case and common LED control behavior.

### Important symbols / configuration
- `Syntax 6`
  - Declares UCM syntax version expectations.
- `SectionUseCase."HiFi"`
  - `File "/Intel/cht-bsw-rt5672/HiFi.conf"`: delegates main HiFi routing/mixer behavior to that file.
  - `Comment "Play HiFi quality Music"`: descriptive label for the use case.
- `Include.led.File "/common/ctl/led.conf"`
  - Imports shared LED control helpers/macros.
- `Macro [...]`
  - `SetLED` for `LED="speaker"` attached to mixer control `DAC1 Playback Switch`.
  - `SetLED` for `LED="mic"` attached to mixer control `ADC Capture Switch`.

### Dependencies
- External UCM file: `/Intel/cht-bsw-rt5672/HiFi.conf`.
- Shared control include: `/common/ctl/led.conf`.
- ALSA control names must exist exactly:
  - `DAC1 Playback Switch`
  - `ADC Capture Switch`

### Integration role
Acts as the entrypoint config for this machine codec profile:
- exposes the `HiFi` use case to UCM consumers (e.g., PipeWire/PulseAudio/ALSA tools),
- reuses common LED logic,
- binds hardware control state to speaker/mic LED indicators.

### Risks / fragility
- Hardcoded control IDs are brittle; driver/control-name changes will break LED attachment.
- Missing or moved included files (`HiFi.conf`, `led.conf`) will prevent full profile behavior.
- `Syntax 6` compatibility depends on runtime UCM parser support.

### Study notes
- Next file to inspect for actual audio path behavior is `HiFi.conf` (this file is mostly orchestration).
- Verify control IDs on target hardware with `amixer controls` when debugging LED non-response.


