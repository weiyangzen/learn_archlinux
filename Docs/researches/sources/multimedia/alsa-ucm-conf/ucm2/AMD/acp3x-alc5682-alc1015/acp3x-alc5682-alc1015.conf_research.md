# Research: sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-alc5682-alc1015/acp3x-alc5682-alc1015.conf

Source group: `group-022919-7f6face17c78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-alc5682-alc1015/HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM verb behavior for an AMD ACP3x + ALC5682/ALC1015 audio setup.
- Establishes baseline mixer state (`SectionVerb.EnableSequence`) and per-device routing/power control for playback and capture endpoints.

**Important symbols / configuration**
- `SectionVerb.EnableSequence`: initializes codec paths and disables conflicting outputs by default.
  - Headphone path defaults off: `Headphone Jack Switch`, `HPOL/HPOR Playback Switch`.
  - Speaker path defaults off: `Left/Right Spk Switch`.
  - ADC/capture chain setup: `STO1 ADC Capture Switch`, `Stereo1 ADC * Mux`, `Stereo1 ADC MIX*` switches, `CBJ Boost Volume`.
  - Channel mapping controls: `Left Mono LR Select Left`, `Right Mono LR Select Right`.
- `SectionDevice."Speaker"`
  - `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId},1"`.
  - Enable/disable toggles `Left/Right Spk Switch`.
- `SectionDevice."Headphones"`
  - `PlaybackPriority 200` (preferred over speakers), `PlaybackPCM "hw:${CardId},0"`.
  - `PlaybackMixerElem "DAC1"`, `JackControl "Headset Jack"`.
  - Controls jack + HPO L/R playback switches.
- `SectionDevice."Mic"`
  - `CapturePriority 100`, `CapturePCM "hw:${CardId},2"`.
  - Selects `Dmic Mux` to `Front Mic` (internal mic path).
- `SectionDevice."Headset"`
  - `CapturePriority 200` (preferred over internal mic), `CapturePCM "hw:${CardId},0"`.
  - `CaptureMixerElem "Headset Mic"`, `JackControl "Headset Jack"`.
  - Toggles `Headset Mic Switch`.

**Dependencies**
- ALSA UCM2 parser and control interface (`cset` mixer control names must exist in kernel codec driver exposure).
- Hardware-specific control naming for ALC5682/ALC1015 and ACP3x topology.
- Jack detection support via `Headset Jack`.

**Integration role**
- Acts as the concrete use-case implementation loaded by the card-level `.conf`.
- Provides policy: priority-based endpoint selection and deterministic enable/disable sequences for speaker/headphone/mic/headset scenarios.

**Risks**
- Fragile against kernel/driver control-name changes; any renamed `cset` breaks routing.
- Priority choices may cause unexpected default device selection on some desktop stacks.
- Shared `Headset Jack` for playback/capture means jack-detect issues can affect both directions.
- Fixed mux/boost values may not suit all board variants using similar codec IDs.

**Study notes**
- Verify runtime controls with `amixer controls` and compare exact names.
- Trace PCM mapping (`0/1/2`) against actual ALSA card nodes on target hardware.
- Check jack event behavior to confirm automatic handoff between speaker/headphones and mic/headset.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-alc5682-alc1015/acp3x-alc5682-alc1015.conf`

**Purpose**
- Entry-point UCM profile for this card; declares syntax version and available use case(s).

**Important symbols / configuration**
- `Syntax 6`: requires UCM syntax level 6 support.
- `SectionUseCase."HiFi"`:
  - `File "HiFi.conf"` links to the detailed verb/device definitions.
  - `Comment "Default"` marks it as the default user-facing use case.

**Dependencies**
- Depends directly on sibling `HiFi.conf`.
- Requires ALSA userspace with UCM syntax 6 parsing.

**Integration role**
- Minimal dispatcher file that binds card identification to the `HiFi` scenario.
- Used by higher-level audio policy (PulseAudio/PipeWire via ALSA UCM) to discover the card’s usable profile.

**Risks**
- If `HiFi.conf` path or filename changes, profile loading fails.
- Syntax-version mismatch with old userspace can prevent parsing.

**Study notes**
- This file is intentionally thin; most behavior lives in `HiFi.conf`.
- When debugging profile load failures, validate syntax level and file resolution first.

