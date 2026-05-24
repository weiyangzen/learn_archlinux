# Research: sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX6/Toradex/apalis-imx6/apalis-imx6.conf

Source group: `group-022980-2bc9506f4ebe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX6/Toradex/apalis-imx6/HiFi.conf`

**Purpose**
Defines the `HiFi` device-level UCM behavior for Toradex Apalis iMX6: one playback endpoint (`Headphones`) and one capture endpoint (`Mic`).

**Important symbols / configuration**
- `SectionDevice."Headphones"`
- `EnableSequence` / `DisableSequence` toggling:
  - `Headphone Playback Switch` (`on`/`off`)
- `Value` keys:
  - `PlaybackPCM "hw:${CardId}"`
  - `PlaybackSwitch "Headphone Playback Switch"`
  - `PlaybackVolume "Headphone Playback Volume"`
- `SectionDevice."Mic"`
- `EnableSequence` / `DisableSequence` toggling:
  - `Capture Switch` (`on`/`off`)
- `Value` keys:
  - `CapturePCM "hw:${CardId}"`
  - `CaptureVolume "Capture Volume"`
  - `CaptureSwitch "Capture Switch"`

**Dependencies**
- ALSA UCM2 parser and syntax for `SectionDevice`, sequences, and `Value`.
- Mixer control names must exist exactly on the target ALSA card (`Headphone Playback Switch`, `Capture Switch`, etc.).
- `${CardId}` expansion supplied by UCM runtime.

**Integration role**
Acts as the concrete `HiFi` use-case payload referenced by the top-level card config (`apalis-imx6.conf`). User-space policy (PulseAudio/PipeWire via ALSA UCM) relies on these device definitions to expose and control audio routes.

**Risks**
- Hard-coded control names are fragile across codec/driver naming changes.
- Only simple switch toggles are done in per-device sequences; no explicit routing/mux controls may be insufficient on some board variants.
- If `${CardId}` resolves unexpectedly, PCM path binding can fail.

**Study notes**
- Verify control existence with `amixer scontrols`/`amixer contents` on real hardware.
- Compare with other i.MX6 UCM profiles to see whether extra mux/path controls are typically required.
- Confirm whether `Mic` maps to the intended physical input (on-board vs external jack).

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX6/Toradex/apalis-imx6/apalis-imx6.conf`

**Purpose**
Top-level UCM card profile for Apalis iMX6. Declares syntax version, registers one use case (`HiFi`), and sets boot-time default mixer state.

**Important symbols / configuration**
- `Syntax 4`
- `SectionUseCase."HiFi"`
  - `File "/NXP/iMX6/Toradex/apalis-imx6/HiFi.conf"`
  - `Comment "Default"`
- `BootSequence` initializes mixer state:
  - `Headphone Playback Switch` = `on`
  - `Headphone Playback Volume` = `114`
  - `PCM Playback Volume` = `144`
  - `Capture Switch` = `on`
  - `Capture Volume` = `12`

**Dependencies**
- Requires UCM2 `Syntax 4` support.
- Depends on presence and correctness of referenced `HiFi.conf` path.
- Depends on ALSA mixer controls with exact names and valid numeric ranges for volume writes.

**Integration role**
Entry point loaded for the sound card; selects default use case and establishes baseline audio state before runtime policy switches/streams are activated.

**Risks**
- Boot-time forced `on` for playback/capture may be undesirable for privacy/power in some deployments.
- Numeric volume constants are hardware-specific and may cause clipping, low gain, or inconsistent UX if control ranges differ.
- Single use case (`HiFi`) limits scenario granularity (no separate low-power/voice-call/headset-specific modes).

**Study notes**
- Validate volume values against actual min/max (`amixer get ...`) on target board.
- Check whether boot defaults conflict with higher-layer session managers (PipeWire/WirePlumber restoring state).
- Assess whether additional use cases are needed for product requirements beyond default multimedia I/O.

