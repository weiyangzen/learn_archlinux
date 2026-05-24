# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Realtek/ALC1220-VB-Desktop-HiFi.conf

Source group: `group-023048-bb12a2c0a8ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Realtek/ALC1220-VB-Desktop-HiFi.conf`
- **Purpose**: Defines the HiFi UCM device map for Realtek ALC1220-VB USB desktop codecs (speaker/headphone/SPDIF playback + line/mic capture).
- **Important symbols/config**:
  - `Define.LineDev/Mic1Dev/Mic2Dev` set default capture PCM device indices.
  - `If.trx4-aorus-wifi-rev-1-2` remaps capture indices when `CardComponents` contains `USB0414:a00d`.
  - `SectionDevice` blocks: `Speaker`, `Headphones`, `SPDIF`, `Line`, `Mic1`, `Mic2` with priorities and mixer/jack bindings.
- **Dependencies**:
  - ALSA UCM runtime vars: `${CardId}`, `${CardComponents}`, `${var:*}`.
  - Kernel/control naming consistency for `JackControl` and mixer elements.
- **Integration role**: Concrete per-device profile consumed by the wrapper use-case file (`ALC1220-VB-Desktop.conf`).
- **Risks**:
  - Hardcoded mixer/jack names can break if driver control names differ.
  - Board-specific remap handles one known USB ID; unlisted variants may get wrong mic/line routing.
- **Study notes**:
  - Priorities imply preferred routing (`Headphones` > `Speaker`; `Mic2` > `Mic1` > `Line`).
  - Capture PCM indices are the primary board-compatibility knob here.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Realtek/ALC1220-VB-Desktop.conf`
- **Purpose**: Minimal use-case entrypoint for ALC1220-VB desktop USB audio.
- **Important symbols/config**:
  - `SectionUseCase."HiFi"` references `/USB-Audio/Realtek/ALC1220-VB-Desktop-HiFi.conf`.
- **Dependencies**:
  - Depends entirely on included HiFi profile file existing and being valid.
- **Integration role**: Registry/selector layer so UCM can expose the default “HiFi” profile.
- **Risks**:
  - Any path/name drift in referenced file breaks profile loading.
- **Study notes**:
  - Pattern matches UCM split design: thin wrapper + detailed `*-HiFi.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Realtek/ALC4080-HiFi.conf`
- **Purpose**: Feature-rich, board-adaptive HiFi profile for Realtek ALC4080 USB audio with dynamic device exposure.
- **Important symbols/config**:
  - Central `Define` block parameterizes device names, mixer names, indexes, jacks, and PCM numbers.
  - Capability checks: `If.*_ctl` with `Type ControlExists` swap mixer element names/indexes.
  - Board quirks: multiple `RegexMatch` checks on `CardComponents` (ASUS/Gigabyte/ASRock/MSI variants) alter mic/line/headphone/SPDIF mapping.
  - `If.spdif_dev2` + nested `find-device` logic handles SPDIF PCM index variability or hides SPDIF.
  - `SectionVerb` runs `disdevall` and sets `Value.TQ "HiFi"`.
  - `SectionDevice` blocks use `EnableSequence/DisableSequence` `cset` toggles and optional creation via empty-name guards (`If.headphones`, `If.mic2`, etc.).
  - Speaker variants: `HiFi 5+1` => 6ch, `HiFi 7+1` => 8ch.
- **Dependencies**:
  - ALSA UCM condition engine (`ControlExists`, `RegexMatch`, `find-device`), `cset`, and control naming from driver.
  - Accurate USB VID:PID signatures in `CardComponents`.
- **Integration role**: Main logic engine for ALC4080 family; supports many OEM motherboard wiring differences in one profile.
- **Risks**:
  - Regex/device-ID maintenance burden as new boards appear.
  - Control-name drift can silently misroute or disable endpoints.
  - `find-device` subname match (`Audio #3`) is fragile to naming changes.
- **Study notes**:
  - Design strategy is “template + conditional specialization,” with optional devices enabled by non-empty `*Name`.
  - Capture priority ordering suggests intended default input preference: `Headset` > `Mic2` > `Mic1` > `Line1`.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Realtek/ALC4080.conf`
- **Purpose**: Use-case wrapper for ALC4080, exposing channel-count variants.
- **Important symbols/config**:
  - `SectionUseCase."HiFi"` includes `/USB-Audio/Realtek/ALC4080-HiFi.conf`.
  - Declares variants: `"HiFi"`, `"HiFi 5+1"`, `"HiFi 7+1"` (comments document 2.0/5.1/7.1 intent).
- **Dependencies**:
  - Variant behavior depends on `Variant` handlers in included HiFi file (speaker channel overrides).
- **Integration role**: User-visible profile selection surface; delegates implementation to shared HiFi logic.
- **Risks**:
  - If variant labels and underlying channel config diverge, UX confusion follows.
- **Study notes**:
  - Clear separation: wrapper defines available modes; HiFi file enforces mode-specific settings.

