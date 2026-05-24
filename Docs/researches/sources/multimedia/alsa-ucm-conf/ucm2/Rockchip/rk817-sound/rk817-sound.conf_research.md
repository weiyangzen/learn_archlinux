# Research: sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk817-sound/rk817-sound.conf

Source group: `group-023016-32058affcbc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk817-sound/HiFi.conf`

### Purpose
Defines the RK817 “HiFi” UCM device behavior for playback/capture endpoints (`Speaker`, `Headphones`, `Mic`), including mixer routing and jack-driven speaker mute interaction.

### Important symbols / configuration
- `Define.pbk_mux "SPK"`: default playback mux target.
- `If.1` + `Condition { Type ControlExists; Control "name='Internal Speakers Switch'" }`:
  - If control exists, overrides `pbk_mux` to `"HP"` and adds explicit speaker switch on/off sequences.
- `SectionDevice."Speaker"`:
  - `EnableSequence`: `Playback Mux` set to `${var:pbk_mux}`.
  - Uses `Master Playback Volume`, priority `100`, PCM `hw:${CardId}`.
  - Conflicts with `Headphones`.
- `SectionDevice."Headphones"`:
  - Forces `Playback Mux` to `HP`.
  - Priority `200` (preferred over speaker when both available).
  - `JackControl "Headphones Jack"` and `JackHWMute "Speaker"` for hardware jack-based speaker mute.
- `SectionDevice."Mic"`:
  - Capture path via `Mic Capture Gain` + `Master Capture Volume`, priority `100`.

### Dependencies
- ALSA UCM syntax/features (`Define`, `If`, `SectionDevice`, variable expansion).
- Matching ALSA control names must exist in kernel/codec driver:
  - `Internal Speakers Switch`
  - `Playback Mux`
  - `Master Playback Volume`
  - `Mic Capture Gain`
  - `Master Capture Volume`
  - `Headphones Jack`
- Runtime card ID substitution via `${CardId}`.

### Integration role
This is the concrete per-device routing policy used by the RK817 profile’s `HiFi` use case. It maps abstract UCM devices to actual mixer controls and priorities for policy managers (e.g., PulseAudio/PipeWire via ALSA).

### Risks
- Control-name fragility: any driver control rename breaks sequences/routing.
- Conditional `pbk_mux` behavior can vary across hardware revisions (with/without `Internal Speakers Switch`), causing inconsistent speaker route defaults.
- `JackHWMute` depends on reliable jack reporting; bad jack detection may leave wrong endpoint active.

### Study notes
- Priority model suggests headphone-first policy (`200 > 100`).
- Conditional block is a portability shim for codec variants exposing `Internal Speakers Switch`.
- ConflictingDevice declarations enforce mutual exclusivity and are central for correct policy behavior.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk817-sound/rk817-sound.conf`

### Purpose
Top-level UCM profile entry that registers the RK817 `HiFi` use case and points to its implementation file.

### Important symbols / configuration
- `Syntax 4`: requires UCM syntax version 4 parser behavior.
- `SectionUseCase."HiFi"`:
  - `File "/Rockchip/rk817-sound/HiFi.conf"`
  - `Comment "Play HiFi quality music"`

### Dependencies
- ALSA UCM loader supporting syntax v4.
- Referenced file path must exist and be loadable from UCM root.

### Integration role
Acts as the profile index/entrypoint: policy layers discover use case `HiFi` here, then load detailed device behavior from `HiFi.conf`.

### Risks
- Path or syntax mismatch prevents use case loading entirely.
- Only one use case is declared; if additional scenarios are needed (voice call, low-power, etc.), they must be added elsewhere.

### Study notes
- Keep this file minimal and stable; most behavior belongs in the referenced per-use-case file.
- Good anchor point when tracing why a card exposes only specific UCM scenarios.

