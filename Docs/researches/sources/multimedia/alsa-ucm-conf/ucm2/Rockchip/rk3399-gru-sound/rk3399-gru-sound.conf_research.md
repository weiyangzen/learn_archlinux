# Research: sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk3399-gru-sound/rk3399-gru-sound.conf

Source group: `group-023014-ec5aebe9b089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk3399-gru-sound/HiFi.conf`

### Purpose
Defines the **HiFi UCM verb and device routes** for the RK3399 Gru sound card: baseline codec/mixer state, plus per-endpoint enable/disable behavior for speaker, internal mic, headphones, and headset mic.

### Important symbols / configuration
- `SectionVerb`:
  - `MinBufferLevel "512"`: global buffering hint for this use case.
  - `EnableSequence`: initializes codec routing and safe defaults using ALSA controls (`cset`), including:
    - DMIC capture path (`Stereo1 DMIC Mux`, `Sto1 ADC MIX* DMIC Switch`)
    - DAC/headphone playback path (`Mixer Out Filter*`, `Playback Digital Switch`, `Headphone Switch`)
    - ADC/mic capture gains and mux (`Out DAI* Mux`, `ADC1 Capture Volume`, `Mic Volume`)
    - Disables endpoint toggles (`Speakers/Int Mic/Headphones/Headset Mic Switch` off) to start from neutral state.
- `SectionDevice."Speaker"`:
  - Playback on `hw:${CardId}`, mixer elem `Speakers`, priority `100`.
  - Conflicts with `Headphones`.
- `SectionDevice."Mic"` (internal mic):
  - Capture on `hw:${CardId},1`, mixer elem `ADC1`, priority `100`.
  - Conflicts with `Headset`.
- `SectionDevice."Headphones"`:
  - Playback on `hw:${CardId},2`, mixer elem `Headphone`, priority `200`.
  - `JackControl "Headphones Jack"` enables jack-aware policy.
  - Uses `DAC Soft Mute Switch` sequencing to reduce pop/noise during transitions.
  - Conflicts with `Speaker`.
- `SectionDevice."Headset"` (external mic):
  - Capture on `hw:${CardId},2`, mixer elem `Mic`, priority `200`.
  - `JackControl "Headset Mic Jack"`.
  - Conflicts with `Mic`.

### Dependencies
- ALSA UCM2 parser/runtime (`alsa-lib` use case manager).
- Kernel ASoC driver exposing **exact control names** referenced by `cset`.
- PCM subdevice numbering (`hw:${CardId}`, `,1`, `,2`) must match platform driver topology.
- User-space audio policy (PulseAudio/PipeWire via ALSA) that consumes UCM device priorities/jack controls.

### Integration role
This is the core behavior file for the card’s `HiFi` use case: it translates high-level endpoint selection into concrete mixer/register control changes and conflict arbitration.

### Risks
- **Control-name fragility**: any driver/control rename breaks sequences silently or partially.
- **PCM index assumptions**: wrong subdevice mappings cause route failures.
- **Fixed gain values** (`ADC1 Capture Volume 51`, `Mic Volume 6`, `Mixin Volume 11`) may clip or be too quiet on variant hardware.
- **Conflict definitions** must stay aligned with real hardware muxing to avoid simultaneous unsafe routes.

### Study notes
- Verify control list with `amixer -c <card> scontrols` on target hardware.
- Validate jack events (`Headphones Jack`, `Headset Mic Jack`) with `alsactl monitor`/session logs.
- Cross-check pop-suppression behavior around `DAC Soft Mute Switch` during plug/unplug.
- Treat this file as board-specific tuning, not universally portable across RK3399 devices.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk3399-gru-sound/rk3399-gru-sound.conf`

### Purpose
Top-level UCM card descriptor that declares syntax and registers the single `HiFi` use case for this Rockchip Gru card.

### Important symbols / configuration
- `Syntax 2`: requires UCM v2 format.
- `Comment "Rockchip Gru card"`: human-readable descriptor.
- `SectionUseCase."HiFi"`:
  - `File "/Rockchip/rk3399-gru-sound/HiFi.conf"` links to the detailed routing/config.
  - `Comment "Default"` marks it as the default use case label.

### Dependencies
- Depends directly on existence and correctness of `HiFi.conf` at the referenced absolute UCM path.
- Loaded by ALSA UCM discovery for the matching card name/profile.

### Integration role
Acts as the **entry point** for this card’s UCM profile: minimal dispatcher that points ALSA/policy daemons to the real device/verb logic in `HiFi.conf`.

### Risks
- Path mismatch or packaging layout changes can make the use case undiscoverable.
- If additional use cases are needed later (voice call, low-power, etc.), this file currently exposes only one mode.

### Study notes
- Confirm installed UCM directory mirrors this path exactly.
- Compare with other Rockchip card descriptors to understand naming and multi-usecase patterns.

