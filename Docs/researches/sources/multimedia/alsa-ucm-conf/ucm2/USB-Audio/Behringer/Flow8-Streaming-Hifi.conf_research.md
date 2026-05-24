# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/Flow8-Streaming-Hifi.conf

Source group: `group-023031-017a22329c25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/Flow8-Recording-Hifi.conf`
- Purpose: Defines the Flow8 **Recording** device graph with 4 playback HW channels and 10 capture HW channels, exposing multiple logical mono/stereo endpoints.
- Important symbols/config: `SplitPCM` macros `flow8_stereo_out`, `flow8_stereo_in`, `flow8_mono_in`; `SectionDevice` mappings for `Line1/2` (USB out pairs), `Mic1..4`, `Line5..11`; `ConflictingDevice` used to prevent simultaneous overlapping routes (`Line5/6` vs `Line9`, `Line7/8` vs `Line10`).
- Dependencies: `/common/pcm/split.conf` (`Macro.pcm_split.SplitPCMDevice` contract).
- Integration role: Per-use-case payload file loaded by `Flow8-Recording.conf`; provides user-visible ALSA UCM device entries and priorities.
- Risks: Overlapping channel exposure can confuse clients if they ignore UCM conflicts; priority ordering influences auto-selection behavior; any HW channel order mismatch would silently route wrong sources.
- Study notes: Capture channels appear arranged as mono inputs plus stereo buses (56, 78, master/monitor). This file is channel-map-heavy and is the primary correctness point.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/Flow8-Recording.conf`
- Purpose: Declares Flow8 **Recording** use case and direct-mode metadata.
- Important symbols/config: `SectionUseCase."Recording"` -> `Flow8-Recording-Hifi.conf`; `Macro.0.DirectUseCase` with `CardName="Flow8 Recording"`, `PlaybackChannels=4`, `CaptureChannels=10`.
- Dependencies: `/common/directm.conf` for `DirectUseCase`.
- Integration role: Top-level UCM entry selecting the recording topology and enabling direct profile behavior.
- Risks: If channel counts diverge from the referenced Hifi file, direct profile behavior may be inconsistent.
- Study notes: Thin wrapper; all routing details live in the `-Hifi.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/Flow8-Streaming-Hifi.conf`
- Purpose: Defines Flow8 **Streaming** topology: 4-channel playback, 2-channel capture.
- Important symbols/config: `SplitPCM` macros `flow8_stereo_out` (4 HW ch split to 2 stereo logical outs) and `flow8_stereo_in` (2-ch capture); devices `Line1`, `Line2`, `Line3` (`Master/Mon L/R` capture).
- Dependencies: `/common/pcm/split.conf`.
- Integration role: Lower-complexity alternative to recording mode, intended for stereo ingest workflows.
- Risks: Reduced input exposure (only master/monitor stereo) may surprise apps expecting per-input channels.
- Study notes: Same playback split pattern as recording mode, but capture is intentionally collapsed to stereo.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/Flow8-Streaming.conf`
- Purpose: Declares Flow8 **Streaming** use case and direct-mode channel counts.
- Important symbols/config: `SectionUseCase."Streaming"` -> `Flow8-Streaming-Hifi.conf`; `DirectUseCase` with `CardName="Flow8 Streaming"`, `PlaybackChannels=4`, `CaptureChannels=2`.
- Dependencies: `/common/directm.conf`.
- Integration role: Use-case selector for the streaming profile.
- Risks: Misalignment with actual firmware mode would produce wrong exposed capability.
- Study notes: Mirrors recording wrapper structure with smaller capture dimension.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/ULM200D-HiFi.conf`
- Purpose: Maps ULM200D’s 2-channel capture interface into two logical mono mic devices.
- Important symbols/config: `SplitPCM` `ulm200d_mono_in` (`HWChannels=2`, both `MONO`); devices `Mic1` channel 0 and `Mic2` channel 1.
- Dependencies: `/common/pcm/split.conf`.
- Integration role: Provides per-mic logical endpoints for receivers exposing dual capture lanes.
- Risks: No explicit priorities/mixer controls here; behavior depends on defaults and upstream policy.
- Study notes: Minimal, capture-only profile with straightforward channel slicing.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/ULM200D.conf`
- Purpose: Top-level UCM descriptor for ULM200D.
- Important symbols/config: `SectionUseCase."HiFi"` -> `ULM200D-HiFi.conf`; `DirectUseCase` with `PlaybackChannels=0`, `CaptureChannels=2`.
- Dependencies: Direct-use-case macro facility (no explicit `directm.conf` include in this file).
- Integration role: Registers a capture-only card profile.
- Risks: Lack of explicit `CardName` and no playback path may expose edge cases in clients assuming duplex audio.
- Study notes: Small wrapper; confirms device intent as input-only.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/UMC202HD-HiFi.conf`
- Purpose: UMC202HD profile with one stereo playback endpoint and two mono capture endpoints plus mixer-control remapping.
- Important symbols/config: `SplitPCM` `umc202hd_mono_in`; `Define.PCMMixerName` fallback `"PCM"` with conditional override to `"UMC202HD 192k Output"` via `ControlExists`; `CtlRemapMonoVolSw` creates `Input 1/2 Capture` controls from `Mic Capture`; devices `Line1`, `Mic1`, `Mic2`.
- Dependencies: `/common/pcm/split.conf`, `/common/ctl/remap.conf`.
- Integration role: Normalizes mixer element naming across firmware/control variants and exposes stable UCM device controls.
- Risks: Control name probing is string-exact; driver naming changes break remap/volume binding silently.
- Study notes: Good example of defensive UCM against alternate ALSA control namespaces.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/UMC202HD.conf`
- Purpose: Top-level UMC202HD use-case declaration with direct profile.
- Important symbols/config: `HiFi` include; `/common/directm.conf`; `DirectUseCase` (`2x2`); conditional prepend sets direct playback mixer elem to `"UMC202HD 192k Output"` when dvol path exists.
- Dependencies: `directm.conf`, and `If.dvol...` hook semantics from UCM framework.
- Integration role: Bridges generic direct mode to card-specific 192k mixer naming.
- Risks: If `If.dvol` path is absent or changed, direct-volume control may bind to wrong element.
- Study notes: Wrapper complements the `ControlExists` logic in `-HiFi.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/UMC204HD-HiFi.conf`
- Purpose: UMC204HD full profile: two stereo playback buses (A/B), two mono capture inputs, remapped controls.
- Important symbols/config: `SplitPCM` `umc204hd_stereo_out` and `umc204hd_mono_in` with `Format S32_LE`; dynamic `PCMCTLName` (`PCM Playback` vs `UMC204HD 192k Output Playback`); remaps create `Line A/B Playback` and `Input 1/2 Capture`; device sections route channels 0/1 and 2/3 for playback, 0 and 1 for capture.
- Dependencies: `/common/pcm/split.conf`, `/common/ctl/remap.conf`.
- Integration role: Converts multi-channel raw USB interface into stable named line/mic endpoints with card-like mixer UX.
- Risks: Forced `S32_LE` may limit compatibility with clients expecting negotiated default formats; control-name mismatch risk remains.
- Study notes: Pattern closely matches UMC404HD but with fewer capture channels.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/UMC204HD.conf`
- Purpose: Top-level UMC204HD binding for HiFi and direct 4x2 mode.
- Important symbols/config: `DirectUseCase` (`PlaybackChannels=4`, `CaptureChannels=2`); dvol prepend selects `"UMC204HD 192k Output"` mixer elem.
- Dependencies: `/common/directm.conf`.
- Integration role: Exposes card capability to UCM clients and ties direct playback volume to card-specific control.
- Risks: Same direct-volume binding fragility as other UMC wrappers.
- Study notes: Minimal orchestrator file; heavy logic is in `-HiFi.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/UMC404HD-HiFi.conf`
- Purpose: UMC404HD profile with two stereo playback buses and four mono capture inputs plus control remaps.
- Important symbols/config: `SplitPCM` `umc404hd_stereo_out` + `umc404hd_mono_in`, both `S32_LE`; conditional `PCMCTLName` override for 192k control; remaps define `Line A/B Playback` and `Input 1..4 Capture`; device priorities rank Mic1 highest (`400`) to Mic4 lowest (`100`).
- Dependencies: `/common/pcm/split.conf`, `/common/ctl/remap.conf`.
- Integration role: Presents a consistent pro-audio style interface for 4-input hardware with named controls.
- Risks: Priority choices may bias auto-selected capture source; strict control-name dependency can break mappings on driver variation.
- Study notes: Structurally identical to UMC204HD approach, expanded to 4 capture channels.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Behringer/UMC404HD.conf`
- Purpose: Top-level UMC404HD use-case definition and direct profile setup.
- Important symbols/config: `HiFi` include; `DirectUseCase` (`4x4`); dvol prepend assigns `"UMC404HD 192k Output"` to direct playback mixer elem.
- Dependencies: `/common/directm.conf`.
- Integration role: Entry point linking card profile to direct-mode behavior for ALSA UCM consumers.
- Risks: Direct mixer override depends on expected control existence and naming.
- Study notes: Consistent wrapper pattern across UMC family, with channel counts matching hardware class.

