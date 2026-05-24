# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_max98373/Google-Atlas-1.0.conf

Source group: `group-023139-efc3a072ff85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_max98373/Google-Atlas-1.0.conf`

### Purpose
Defines an ALSA UCM2 card profile entry point for `Google-Atlas-1.0` on `avs_max98373`, with:
- one `HiFi` use case that delegates to another file
- a `BootSequence` that programs many mixer/control defaults at init time

### Important symbols and configuration
- `Syntax 6`: requires UCM syntax v6 parsing behavior.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/avs/avs_max98373/Google-Atlas-1.0-HiFi.conf"`
  - `Comment "Play HiFi quality Music"`
- `BootSequence [ ... ]` uses `cset` controls, mostly mirrored `Left`/`Right`:
  - DAI routing: `Left/Right DAI Sel Mux`
  - gain staging: `Output Voltage`, `Speaker Volume`, `Digital Volume`
  - DHT block tuning: min/rot-point/attack/release parameters
  - BDE multi-level protection/tuning: `LVL1..LVL4` thresholds, clip reduction, clip/limiter thresholds, mute/hold switches
  - global BDE dynamics: hold time, hysteresis, attack/release rates
  - volume source select: `Digital Vol Sel Switch`
  - startup speaker state: `Left/Right Spk Switch off`

### Dependencies
- ALSA UCM2 loader and syntax v6 support.
- Referenced include file at `/Intel/avs/avs_max98373/Google-Atlas-1.0-HiFi.conf`.
- Kernel/firmware topology must expose all named controls exactly; otherwise `cset` operations fail or partially apply.

### Integration role
Acts as board/profile bootstrap config: it sets safe/expected amplifier and protection defaults before active playback paths are enabled by the delegated `HiFi` use-case file.

### Risks
- Control-name drift across kernel/topology versions can break init.
- Large hardcoded parameter set is hardware-specific; reuse on other boards is risky.
- Left/right duplication increases chance of asymmetric typo bugs.
- Speakers are explicitly off at boot; if later enable sequence is missing, output can remain muted.
- Protection/gain constants (DHT/BDE) are opaque without vendor docs; wrong values can impact loudness, distortion, or speaker safety.

### Study notes
- Next file to inspect: `Google-Atlas-1.0-HiFi.conf` (actual playback routing/enable logic).
- Cross-check these control names against `amixer controls` on target hardware.
- Compare with other `avs_max98373` board configs to identify invariant vs board-tuned values.
- Validate init behavior with `alsaucm` logs to see which `cset` lines succeed/fail at runtime.

