# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/NativeInstruments/Traktor-Kontrol-Z1-Mixer.conf

Source group: `group-023043-494b3e5e9a1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/NativeInstruments/Traktor-Kontrol-Z1-Mixer.conf`

**Purpose**
- Defines the `Mixer` UCM2 device mapping for Traktor Kontrol Z1 playback outputs.
- Splits a 4-channel hardware playback stream into two logical stereo endpoints: line out and headphones.

**Important symbols / configuration**
- `Include.pcm_split.File "/common/pcm/split.conf"`: imports split-PCM helper macros.
- `Macro -> SplitPCM` with `Name "z1_stereo_out"`:
  - `Direction Playback`
  - `Channels 2` logical stereo
  - `HWChannels 4` physical device channels
  - `HWChannelPos0..3` duplicates FL/FR labels across both stereo pairs.
- `SectionDevice."Line"`:
  - `PlaybackPriority 200` (preferred/default playback target)
  - `Macro.pcm_split.SplitPCMDevice` maps logical stereo to hardware channels `0,1`.
- `SectionDevice."Headphones"`:
  - `PlaybackPriority 100`
  - `SplitPCMDevice` maps logical stereo to hardware channels `2,3`.

**Dependencies**
- Hard dependency on `/common/pcm/split.conf` for `SplitPCM` and `SplitPCMDevice` macro definitions.
- Assumes ALSA UCM2 parser/macro support and a 4-channel-capable Z1 hardware endpoint.

**Integration role**
- Acts as the concrete use-case file loaded by the parent Z1 UCM profile.
- Exposes two user-facing playback devices from one shared underlying PCM split object.

**Risks / edge cases**
- Channel mapping correctness is hardware-specific; wrong ordering would swap/misroute outputs.
- `HWChannelPos` duplicates FL/FR tags for all 4 channels, which is intentional here but may confuse tools expecting unique surround positions.
- Priority ordering could cause apps to pick `Line` when user expected `Headphones`.

**Study notes**
- Key pattern: one shared `SplitPCM` producer + multiple `SplitPCMDevice` consumers with different channel indices.
- Useful reference for other USB DJ/mixer devices that provide multiple stereo outs on one interface.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/NativeInstruments/Traktor-Kontrol-Z1.conf`

**Purpose**
- Top-level UCM profile for Traktor Kontrol Z1.
- Registers available use cases and a direct mode macro.

**Important symbols / configuration**
- `Comment "Traktor Kontrol Z1"`: profile identifier.
- `SectionUseCase."Mixer"`:
  - `Comment "Default"`
  - `File "/USB-Audio/NativeInstruments/Traktor-Kontrol-Z1-Mixer.conf"` links to mixer mapping file.
- `Include.dhw.File "/common/directm.conf"`: imports direct-use-case macro support.
- `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=2 }`: defines a direct playback use case with stereo playback channel count.

**Dependencies**
- Depends on referenced mixer file path being valid.
- Depends on `/common/directm.conf` to provide `DirectUseCase` macro implementation.

**Integration role**
- Entry point file tying device identity to concrete UCM use cases.
- Bridges generic common direct-mode logic with device-specific mixer routing file.

**Risks / edge cases**
- If included common files move or change macro signatures, profile loading can fail.
- `PlaybackChannels=2` in direct use case may not expose full 4-channel hardware behavior expected for advanced routing.

**Study notes**
- Structure shows common UCM layering pattern: thin device root file + dedicated per-use-case file.
- `Mixer` is the declared default path; direct macro is additive capability from shared config.

