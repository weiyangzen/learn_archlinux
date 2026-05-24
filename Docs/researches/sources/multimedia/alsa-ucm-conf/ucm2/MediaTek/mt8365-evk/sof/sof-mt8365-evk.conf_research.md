# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8365-evk/sof/sof-mt8365-evk.conf

Source group: `group-022972-54c6679ab10d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8365-evk/sof/SOF.conf`

### Purpose
Defines UCM2 device profiles for the MT8365 EVK SOF audio use case: playback endpoints (`Speaker`, `Headphones`) and capture endpoints (`Headset`, `Mic1`, `Mic2`), including mixer routing and selection priorities.

### Important symbols / configuration
- `SectionDevice."Speaker"`  
  - Conflicts with `Headphones`.
  - `EnableSequence` opens headphone sources and routes `Line Out Source` to `Playback`.
  - Playback priority `100`, stereo (`PlaybackChannels 2`), PCM `hw:${CardId},${var:PlayDevN}`.
- `SectionDevice."Headphones"`  
  - Conflicts with `Speaker`.
  - `EnableSequence` sets headphone L/R source to `DAC`, opens line out path.
  - Playback priority `200` (preferred over Speaker), stereo, same playback PCM template.
- `SectionDevice."Headset"`  
  - Conflicts with `Mic1`.
  - Routes `PGA L/R Mux` to `AIN1`.
  - Capture priority `300` (preferred capture source), channels/PCM from shared vars.
- `SectionDevice."Mic1"`  
  - Conflicts with `Headset`.
  - Routes `PGA L/R Mux` to `AIN0`.
  - Capture priority `200`.
- `SectionDevice."Mic2"`  
  - Digital mic path with fixed `CapturePCM "hw:${CardId},19"`, priority `100`, stereo.

### Dependencies
- ALSA UCM2 parser and control execution (`cset` commands).
- Mixer control names must exist in kernel/ASoC topology (`Headphone Left Source`, `PGA L Mux`, etc.).
- Variable expansion depends on sibling config (`PlayDevN`, `CapDevN`, `CapChanN`, `CardId`).

### Integration role
This is the per-device behavior layer: it maps logical UCM devices to concrete mixer routes and PCM device numbers used by userspace audio policy (PipeWire/PulseAudio/ALSA UCM consumers).

### Risks
- Control-name drift across firmware/topology/kernel versions will break `EnableSequence`.
- Priority choices can cause unexpected default-device selection (e.g., headphones always preferred over speaker).
- Mixed variable-based PCMs and fixed `hw:${CardId},19` for `Mic2` may become inconsistent if card layout changes.

### Study notes
- Useful to cross-check against SOF topology and `amixer controls` output on target hardware.
- The conflict graph is simple pairwise exclusivity; no explicit disable sequences are shown here.
- Capture routing distinction is analog input pin select (`AIN0` vs `AIN1`), likely board-jack dependent.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8365-evk/sof/sof-mt8365-evk.conf`

### Purpose
Top-level SOF UCM include/parameter file for MT8365 EVK. It sets shared device-number/channel variables and pulls in board init rules.

### Important symbols / configuration
- `Syntax 4`: declares UCM syntax version.
- `Define`:
  - `PlayDevN "16"`: default playback PCM device index.
  - `CapDevN "18"`: default capture PCM device index.
  - `CapChanN "2"`: default capture channel count.
- `Include.init.File "/MediaTek/mt8365-evk/init.conf"`: imports initialization sequence/config from common board path.

### Dependencies
- Depends on `init.conf` existing at the referenced UCM path.
- Consumed by files like `SOF.conf` via `${var:*}` expansion.
- Requires ALSA UCM runtime supporting Syntax 4 features used here.

### Integration role
Acts as the parameter anchor for this SOF profile, centralizing PCM indices/channels so individual `SectionDevice` blocks can stay generic.

### Risks
- If kernel PCM numbering changes, `16/18/19` assumptions across included files may break routing.
- Absolute include path conventions must match package layout; relocation can break initialization load.
- `CapChanN` fixed at `2` may not reflect mono-only capture paths on some hardware variants.

### Study notes
- This file is minimal by design: main value is indirection and reuse.
- For debugging, verify expanded values in resolved UCM runtime view and confirm `init.conf` side effects first.

