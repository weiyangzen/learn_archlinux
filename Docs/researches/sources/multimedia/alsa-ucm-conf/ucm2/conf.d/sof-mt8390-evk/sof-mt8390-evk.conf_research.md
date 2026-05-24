# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-mt8390-evk/sof-mt8390-evk.conf

Source group: `group-023199-bf37e544443e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-mt8390-evk/sof-mt8390-evk.conf`

### Purpose
Top-level UCM2 profile stub for the `sof-mt8390-evk` machine. It sets a few device/channel constants and delegates most initialization logic to a shared MediaTek init include.

### Important symbols / configuration
- `Syntax 4`: Declares UCM syntax version expected by ALSA UCM parser.
- `Define` block:
  - `PlayDevN "16"`: Playback PCM/control device index used by downstream profile logic.
  - `CapDevN "18"`: Capture PCM/control device index.
  - `CapChanN "2"`: Capture channel count (stereo).
- `Include.init.File "/MediaTek/mt8390-evk/init.conf"`:
  - Pulls in platform-specific initialization content from another UCM file.
  - Implies this file is intentionally minimal and parameter-driven.

### Dependencies
- ALSA UCM2 runtime/parser supporting syntax v4.
- Included file path must exist in the UCM search tree:
  - `/MediaTek/mt8390-evk/init.conf`
- Downstream configs likely consume `PlayDevN`, `CapDevN`, `CapChanN` variables.

### Integration role
Acts as an entry-point config for this board/machine profile, providing board-specific numeric device mappings while centralizing behavioral setup in the shared include. This pattern supports reuse across related MediaTek profiles.

### Risks
- Hard-coded device numbers (`16`, `18`) can break if kernel/driver card routing changes.
- Include path coupling: missing/renamed include file will fail profile load.
- `CapChanN` fixed at `2` may mismatch hardware variants or alternate routing modes.

### Study notes
- Next file to inspect for real behavior: `MediaTek/mt8390-evk/init.conf`.
- Validate where `PlayDevN/CapDevN/CapChanN` are referenced to understand actual ALSA verb/device wiring.
- Confirm expected card/device numbering from runtime (`aplay -l`, `arecord -l`) when diagnosing deployment issues.

