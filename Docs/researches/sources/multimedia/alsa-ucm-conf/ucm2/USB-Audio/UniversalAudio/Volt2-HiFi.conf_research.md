# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/UniversalAudio/Volt2-HiFi.conf

Source group: `group-023055-51fe66207233`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/UniversalAudio/Volt2-HiFi.conf`

### Purpose
Defines the **HiFi device-level topology** for Universal Audio Volt 2 in ALSA UCM2: one playback endpoint and two mono capture endpoints derived from a 2-channel hardware capture stream.

### Important symbols / configuration
- `Include.pcm_split.File "/common/pcm/split.conf"`
  - Imports split-PCM macros used to expose mono logical capture devices from stereo hardware channels.
- `Macro -> SplitPCM { Name "volt2_mono_in" ... }`
  - Declares a reusable split capture PCM template:
    - `Direction Capture`
    - Logical `Channels 1`
    - Hardware `HWChannels 2`
    - Both `HWChannelPos*` set `MONO` (logical mono semantics).
- `SectionDevice."Line1"`
  - Comment: `"Monitor Out"`
  - `PlaybackPriority 200`
  - `PlaybackPCM "hw:${CardId}"` (direct hardware playback device).
- `SectionDevice."Mic1"`
  - Comment: `"Mono Input 1"`
  - `CapturePriority 200`
  - `Macro.pcm_split.SplitPCMDevice` maps `Channel0 0` from stereo capture into mono endpoint.
- `SectionDevice."Mic2"`
  - Comment: `"Mono Input 2"`
  - `CapturePriority 100`
  - Split maps `Channel0 1` into mono endpoint.

### Dependencies
- Hard dependency on shared UCM include: `/common/pcm/split.conf`.
- Uses UCM runtime variable `${CardId}`.
- Assumes Volt 2 capture hardware presents **2 channels** consistently.

### Integration role
- Serves as the **HiFi use-case payload** referenced by `Volt2.conf`.
- Provides user-facing logical devices (`Line1`, `Mic1`, `Mic2`) for policy layers (PipeWire/Pulse/ALSA clients) with priorities for selection/order.

### Risks / caveats
- If hardware channel ordering differs, `Mic1`/`Mic2` may be swapped.
- Using raw `hw:${CardId}` for playback bypasses potential plug/dmix convenience layers.
- Mono split behavior depends on correct macro behavior in shared `split.conf`; regressions there impact both mics.
- Priority asymmetry (`Mic1` 200 vs `Mic2` 100) may bias auto-selection unexpectedly.

### Study notes
- Confirm how `SplitPCM` + `SplitPCMDevice` in `split.conf` generate final PCM node names and route graph.
- Verify whether `HWChannelPos0/1 MONO` has practical effect beyond metadata in this macro path.
- Compare with other dual-input USB interfaces to validate priority and channel-map conventions.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/UniversalAudio/Volt2.conf`

### Purpose
Top-level UCM card definition for Universal Audio Volt 2: declares card identity, binds the default `HiFi` use case, and enables a direct-use profile.

### Important symbols / configuration
- `Comment "Universal Audio Volt 2"`: human-readable card description.
- `SectionUseCase."HiFi"`:
  - `Comment "Default"`
  - `File "/USB-Audio/UniversalAudio/Volt2-HiFi.conf"` links to device-level config.
- `Include.dhw.File "/common/directm.conf"`
  - Imports direct-mode macro definitions.
- `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=2 CaptureChannels=2 }`
  - Adds a direct use case with explicit 2x2 channel counts.

### Dependencies
- Depends on `/USB-Audio/UniversalAudio/Volt2-HiFi.conf`.
- Depends on shared `/common/directm.conf` macro library.

### Integration role
- Acts as the **entry point** UCM profile for the Volt 2 card.
- Connects ALSA UCM use-case selection to specific device mappings in `Volt2-HiFi.conf`.
- Exposes both standard `HiFi` and imported/generated `Direct` mode to higher audio policy stacks.

### Risks / caveats
- Fixed `PlaybackChannels=2` / `CaptureChannels=2` assumes stable 2x2 interface; firmware/altsetting changes could mismatch.
- Any path or include break (`directm.conf`, HiFi file) disables use-case availability.
- If `Direct` semantics conflict with distro policy expectations, users may see confusing profile choices.

### Study notes
- Inspect `directm.conf` to understand exact controls and naming added by `DirectUseCase`.
- Validate how session managers prioritize `HiFi` vs `Direct` in real deployments.

