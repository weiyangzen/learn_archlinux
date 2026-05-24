# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/IN1-InternalMic.conf

Source group: `group-023077-ccbca487c3d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/EnableSeq.conf`

- **Purpose**: Baseline codec bring-up sequence for ES8316 UCM profile; resets routing/state and sets known default gains before per-device sections toggle paths.
- **Important symbols/config**:
  - Hard mutes: `Speaker Switch`, `Headphone Switch`, `Headset Mic Switch`, `Internal Mic Switch` set `off`.
  - Playback gain defaults: `Headphone Playback Volume=3`, `Headphone Mixer Volume=11`, `DAC Playback Volume=192` (commented as 0 dB points).
  - Capture defaults: `ALC Capture Switch=off`, `ADC Capture Volume=192`, `ADC PGA Gain Volume=7` (+16 dB per comment).
  - Route enables: left/right HP mixer DAC switches `on`.
  - Cleanup of mono-speaker leftovers: `Playback Polarity=0`, `DAC Mono Mix Switch=off`.
- **Dependencies**: ALSA control names must exist exactly on target ES8316 card; depends on UCM variable `${CardId}` elsewhere for PCM binding.
- **Integration role**: Shared initialization guardrail to prevent stale mixer state from previous use/shutdown affecting device-specific profiles.
- **Risks**: Fixed gain assumptions may clip/noise on board variants; if control names differ by kernel/driver version, sequence partially fails; explicit ALC disable may hurt low-level mic capture in noisy environments.
- **Study notes**: This file encodes board-agnostic “safe defaults” plus explicit rollback from `MonoSpeaker` mode, which is key to avoiding inverted/mono headphone audio regressions.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/HeadPhones.conf`

- **Purpose**: Defines playback device profile for headphone output.
- **Important symbols/config**:
  - `SectionDevice."Headphones"`, `ConflictingDevice ["Speaker"]`.
  - Enable/disable toggles `Headphone Switch`.
  - `PlaybackPriority 200` (preferred over speaker), `PlaybackPCM "hw:${CardId}"`.
  - Mixer/master linkage: `PlaybackMixerElem "Headphone Mixer"`, `PlaybackMasterElem "DAC"`.
  - Jack integration: `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`.
- **Dependencies**: Requires jack-detect controls and speaker profile named `Speaker` for conflict/hw-mute interactions.
- **Integration role**: High-priority playback endpoint with automatic speaker muting on jack insertion.
- **Risks**: If `JackControl` unsupported, auto-routing behavior may degrade; conflict naming must match other UCM files exactly.
- **Study notes**: Priority + `JackHWMute` indicates intended laptop-style policy: headphones override speakers without manual profile switching.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/IN1-HeadsetMic.conf`

- **Purpose**: Capture profile for headset microphone wired to codec input pair IN1.
- **Important symbols/config**:
  - `SectionDevice."Headset"` conflicts with `Mic`.
  - Sets `Differential Mux` to `lin1-rin1`.
  - Toggles `Headset Mic Switch`.
  - Capture controls: `CapturePriority 200`, `CaptureMixerElem "ADC PGA Gain"`, `CaptureMasterElem "ADC"`.
  - Jack detection: `JackControl "Headset Mic Jack"`.
- **Dependencies**: Hardware routing must actually map headset mic to IN1; requires shared `Mic` profile name for conflict arbitration.
- **Integration role**: Preferred external mic path when headset jack is present.
- **Risks**: Wrong mux selection on a board variant causes silent/incorrect capture; no explicit revert of `Differential Mux` on disable (state persists until another profile sets it).
- **Study notes**: This is one of two mutually exclusive wiring variants (IN1 vs IN2) and should be selected by board-specific top-level UCM include logic.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/IN1-InternalMic.conf`

- **Purpose**: Capture profile for internal microphone on IN1.
- **Important symbols/config**:
  - `SectionDevice."Mic"` conflicts with `Headset`.
  - Sets `Differential Mux` to `lin1-rin1`.
  - Toggles `Internal Mic Switch`.
  - `CapturePriority 100` (lower than headset), `CapturePCM "hw:${CardId}"`.
  - Uses `ADC PGA Gain`/`ADC` elements; no jack control.
- **Dependencies**: Internal mic must be physically tied to IN1; profile-name coupling with headset file required.
- **Integration role**: Fallback/default built-in mic path when headset mic is unavailable.
- **Risks**: Persistent mux state caveat same as other capture sections; lower priority assumes policy engine honors UCM priorities.
- **Study notes**: Priority asymmetry (`Headset` 200 vs `Mic` 100) encodes expected preference for external mic.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/IN2-HeadsetMic.conf`

- **Purpose**: Alternate headset mic profile for boards wired to IN2.
- **Important symbols/config**:
  - Same structure as IN1 headset profile, but `Differential Mux` is `lin2-rin2`.
  - `Headset Mic Switch` toggle and `JackControl "Headset Mic Jack"`.
  - `CapturePriority 200`, `CaptureMixerElem "ADC PGA Gain"`, `CaptureMasterElem "ADC"`.
- **Dependencies**: Correct only for IN2-routed designs; depends on same cross-file `Mic` conflict name.
- **Integration role**: Board-specific replacement for IN1 headset profile.
- **Risks**: Deploying both IN1 and IN2 variants simultaneously without higher-level selection can create ambiguous/duplicate device definitions.
- **Study notes**: Nearly identical to IN1 variant; mux target is the only functional differentiator.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/IN2-InternalMic.conf`

- **Purpose**: Alternate internal mic profile for boards wired to IN2.
- **Important symbols/config**:
  - `SectionDevice."Mic"` conflicting with `Headset`.
  - `Differential Mux` set to `lin2-rin2`.
  - `Internal Mic Switch` on/off sequencing.
  - `CapturePriority 100`, `CapturePCM "hw:${CardId}"`, `ADC PGA Gain` + `ADC`.
- **Dependencies**: Assumes internal mic routing to IN2; depends on counterpart headset profile for conflict handling.
- **Integration role**: Built-in mic path for IN2 board topology.
- **Risks**: Same persistent mux-state and profile-selection risks as other IN* files.
- **Study notes**: IN1/IN2 internal mic files are routing variants; policy and gain model are intentionally consistent.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/MonoSpeaker.conf`

- **Purpose**: Specialized speaker profile for single-speaker BYT/CHT designs that bridge LOUT/ROUT and need pseudo-differential mono drive.
- **Important symbols/config**:
  - `SectionDevice."Speaker"` conflicts with `Headphones`.
  - Mono emulation: `DAC Mono Mix Switch on` + `Playback Polarity 1` (R invert), reverted on disable.
  - Power path toggle: `Speaker Switch` on/off.
  - `PlaybackPriority 100`, PCM `hw:${CardId}`, mixer/master are `Headphone Mixer`/`DAC`.
- **Dependencies**: Relies on ES8316 controls supporting mono mix and polarity inversion; assumes board wiring described in comments.
- **Integration role**: Hardware-specific speaker strategy that repurposes headphone amps for louder mono speaker output.
- **Risks**: If teardown/reset is skipped, headphones can inherit inverted/mono behavior; comments indicate hardware assumptions that may not hold on all ES8316 devices.
- **Study notes**: Tight coupling with `EnableSeq.conf` rollback lines (`Playback Polarity 0`, `DAC Mono Mix off`) is a key cross-file safety mechanism.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/es8316/Speaker.conf`

- **Purpose**: Standard (non-mono-emulation) speaker playback profile.
- **Important symbols/config**:
  - `SectionDevice."Speaker"` conflicts with `Headphones`.
  - Simple switch control: `Speaker Switch` on/off.
  - `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`.
  - Uses `Headphone Mixer` and `DAC` because ES8316 speaker path is muxed from HP amp (per comments).
- **Dependencies**: Requires same control naming and shared conflict device names across playback profiles.
- **Integration role**: Default speaker endpoint for designs not needing MonoSpeaker differential emulation.
- **Risks**: Mutually exclusive with `Headphones`; if higher-level profile chooses wrong speaker variant (`Speaker.conf` vs `MonoSpeaker.conf`), output loudness/phase behavior may be suboptimal.
- **Study notes**: Minimal file by design; most complex playback state management is intentionally centralized in `EnableSeq.conf` or `MonoSpeaker.conf`.

