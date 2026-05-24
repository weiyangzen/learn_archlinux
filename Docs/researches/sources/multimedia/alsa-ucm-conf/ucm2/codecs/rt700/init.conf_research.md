# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt700/init.conf

Source group: `group-023094-689b24aa603a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt700/init.conf`

### Purpose
Defines RT700 codec initialization controls to be applied at boot via ALSA UCM `BootSequence`, setting baseline playback/capture routing and gain levels.

### Important symbols / configuration
- `BootSequence [ ... ]`: Ordered list of mixer/control writes at init time.
- `cset "name='DAC Front Playback Volume' 87"`: Sets front DAC playback volume to `87`.
- `cset "name='HPO Mux' 'Front'"`: Routes headphone output mux to `Front`.
- `cset "name='ADC 09 Capture Volume' 63"`: Sets ADC capture volume to `63`.
- `cset "name='ADC 22 Mux' 'MIC2'"`: Selects `MIC2` as ADC 22 input source.
- `cset "name='AMIC Volume' 1"`: Sets analog mic gain/volume to `1`.

### Dependencies
- ALSA UCM2 loader/interpreter (`alsaucm` / ALSA userspace stack).
- Kernel codec driver exposing exact control names (`DAC Front Playback Volume`, `HPO Mux`, etc.).
- RT700 hardware topology where these controls are valid.

### Integration role
Part of codec-specific UCM profile (`ucm2/codecs/rt700`) that establishes safe/default audio path state before higher-level device/use-case verbs apply additional routing.

### Risks
- Control-name coupling: any driver/control rename breaks init silently or partially.
- Hardcoded numeric gains may be suboptimal across boards (too loud/quiet, clipping, noise floor issues).
- Fixed input selection (`MIC2`) may mismatch board wiring and disable expected mic path.

### Study notes
- Verify corresponding RT700 UCM verb files to see whether later sequences override these defaults.
- Cross-check with `amixer -c <card> controls` / `contents` on target hardware to confirm control existence and ranges.
- Confirm whether values (`87`, `63`, `1`) are raw steps vs dB-mapped for portability assessment.

