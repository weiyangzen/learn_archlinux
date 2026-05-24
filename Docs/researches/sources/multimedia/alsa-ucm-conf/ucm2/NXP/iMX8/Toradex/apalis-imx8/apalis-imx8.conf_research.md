# Research: sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Toradex/apalis-imx8/apalis-imx8.conf

Source group: `group-022985-cde4e8c48a57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Toradex/apalis-imx8/HiFi.conf`

### Purpose
Defines the `HiFi` device-level behavior for Toradex Apalis iMX8 headphone output in ALSA UCM2, including how to enable/disable headphone routing and which mixer controls map to playback features.

### Important symbols / configuration
- `SectionDevice."Headphones"`: Declares a logical playback device named `Headphones`.
- `EnableSequence` / `DisableSequence`:
  - Uses `cset` on mixer control `Headphone Playback Switch` to turn route on/off.
- `Value` block:
  - `PlaybackPCM "hw:${CardId}"`: Binds playback stream to current ALSA card ID.
  - `PlaybackVolume "Headphone Volume"`: Volume control name UCM exposes.
  - `PlaybackSwitch "Headphone Switch"`: Switch control name UCM exposes to clients.

### Dependencies
- ALSA UCM2 parser (`Syntax 4` expected by parent file).
- `alsaucm`/`amixer` control interface (`cset` commands).
- Kernel/codec driver must export mixer controls with exact names:
  - `Headphone Playback Switch`
  - `Headphone Volume`
  - `Headphone Switch` (as referenced in `Value`)

### Integration role
This file is included by the board-level `apalis-imx8.conf` as the `HiFi` use case payload. It provides the concrete device behavior that policy managers (PipeWire/WirePlumber/PulseAudio via ALSA) can activate.

### Risks
- Control-name mismatch risk: sequences use `Headphone Playback Switch`, while `Value.PlaybackSwitch` references `Headphone Switch`; if only one exists, UCM behavior may be inconsistent.
- Hardcoded control names are brittle across codec/driver revisions.
- No capture/mic paths defined here; scope is playback-only.

### Study notes
- Verify actual control list with `amixer -c <card> scontrols`.
- Check how policy daemon consumes `PlaybackSwitch` vs `EnableSequence` to ensure no duplicate or conflicting toggles.
- Compare with sibling board UCM profiles to confirm naming conventions for headphone controls.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Toradex/apalis-imx8/apalis-imx8.conf`

### Purpose
Top-level UCM profile for Apalis iMX8: selects `HiFi` use case and defines boot-time default mixer state for headphone and lineout outputs.

### Important symbols / configuration
- `Syntax 4`: UCM file format/version requirement.
- `SectionUseCase."HiFi"`:
  - `File "/Toradex/apalis-imx8/HiFi.conf"` links to device definitions.
  - `Comment "Default"` marks primary use case.
- `BootSequence`:
  - Enables `Headphone Playback Switch`, sets `Headphone Playback Volume` to `50%`.
  - Enables `Lineout Playback Switch`, sets `Lineout Playback Volume` to `50%`.

### Dependencies
- Depends on included `HiFi.conf`.
- Requires mixer controls to exist exactly as named:
  - `Headphone Playback Switch/Volume`
  - `Lineout Playback Switch/Volume`
- Executed by ALSA UCM-capable stack at card initialization/use-case activation.

### Integration role
Acts as the entry profile for the card. It wires the default use case and establishes safe initial output routing/volume so higher audio layers start from predictable mixer state.

### Risks
- Boot-time forced `50%` may be too loud/quiet for certain hardware revisions or user expectations.
- Enabling both headphone and lineout by default can cause unintended simultaneous output.
- Missing controls cause BootSequence failures or partial init on some driver variants.

### Study notes
- Confirm BootSequence execution timing (boot vs first UCM activation) in target distro stack.
- Validate whether lineout should be conditionally enabled instead of always on.
- Test behavior when one output path is physically absent to ensure no noisy errors in logs.

