# Research: sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43-spk+cs35l56.conf

Source group: `group-023210-30fb62042a2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/Hdmi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/Hdmi.conf)
- Purpose: Adds HDMI playback device macros for sof-soundwire profile.
- Important symbols/configuration: `Include.hdmi.File "/codecs/hda/hdmi.conf"` and three `If.hdmi*` blocks defining `HDMI` macro args (`Number`, `Device`, `Priority`) for PCM devices 5/6/7.
- Dependencies: Relies on shared codec HDMI macro definitions from `/codecs/hda/hdmi.conf`.
- Integration role: Included by `HiFi.conf`, contributing HDMI endpoints to the final use case.
- Risks: `If.hdmi3` calls `True.Macro.hdmi2.HDMI` (name mismatch) which looks like a typo and may confuse debug/readability.
- Study notes: Priority ordering (500/600/700) implies deterministic sink preference ordering.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/HiFi.conf)
- Purpose: Defines the `HiFi` verb and conditionally assembles codec-specific device fragments.
- Important symbols/configuration: `SectionVerb` with `disdevall`; conditional includes keyed by `MultiCodec1`, `SpeakerCodec1`, `MicCodec1`, `HeadsetCodec1`; hard include of `<sof-soundwire/Hdmi.conf>`.
- Dependencies: Depends on variables initialized in `sof-soundwire.conf`; pulls per-codec files in this directory.
- Integration role: Main composition file for active runtime endpoints under the HiFi use case.
- Risks: Empty/misparsed codec variables silently skip includes, yielding missing devices.
- Study notes: Include order matters: multicodec first, then individual codec fragments, then HDMI.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/acp-dmic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/acp-dmic.conf)
- Purpose: Declares a digital mic capture device for ACP LED-controlled path.
- Important symbols/configuration: `SectionDevice."Mic"` with `CapturePCM "hw:${CardId},4"` and mixer/switch controls `Mic ACP LED`.
- Dependencies: Requires corresponding ALSA controls to exist on target card.
- Integration role: Optional mic fragment when `MicCodec1` resolves to ACP DMIC flavor.
- Risks: Hardcoded control names are brittle across kernel/control naming changes.
- Study notes: No enable/disable sequences; relies on control semantics at capture time.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs35l56+cs42l43-spk.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs35l56+cs42l43-spk.conf)
- Purpose: Speaker path config for combined cs35l56 + cs42l43 speaker topology.
- Important symbols/configuration: Routes `cs42l43 Speaker L/R Input 1` from `DP6RX1/2`; conditional `ConflictingDevice "Headphones"` when headset codec is cs42l43; conditional mixer element selection based on `@OutMix>0dB`.
- Dependencies: Needs cs42l43 controls and variable `HeadsetCodec1`; optional `@OutMix>0dB` variable from upstream.
- Integration role: Speaker fragment chosen by codec regex logic in parent config.
- Risks: Missing `PlaybackMixer` in `False.Value` path may depend on implicit defaults.
- Study notes: Very similar to `cs42l43-spk*.conf`; likely intentional reuse with slight topology variants.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs35l56-bridge.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs35l56-bridge.conf)
- Purpose: Bridge topology mapping cs42l43 path to L/R cs35l56 amps with control remap.
- Important symbols/configuration: `LibraryConfig.remap.Config` maps logical `Speaker Playback Switch/Volume` to `AMPL/AMPR` controls; long `EnableSequence`/`DisableSequence` programs ASP/DP routes.
- Dependencies: Requires specific control names for cs42l43 and both amps.
- Integration role: Provides unified `Speaker` device for bridge hardware while exposing generic mixer knobs.
- Risks: Sequence order is strict; partial failures can leave stale routes.
- Study notes: Uses `PlaybackPCM "hw:${CardId},0"` unlike many speaker files using device 2.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs35l56.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs35l56.conf)
- Purpose: Minimal cs35l56 speaker declaration.
- Important symbols/configuration: `PlaybackPCM "hw:${CardId},2"`, mixer `cs35l56 Speaker`.
- Dependencies: Requires `cs35l56 Speaker` mixer element availability.
- Integration role: Simple speaker fragment for single-codec systems.
- Risks: No enable/disable routing may be insufficient for boards needing explicit path programming.
- Study notes: Baseline template compared to more complex bridge/multicodec variants.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43-dmic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43-dmic.conf)
- Purpose: Mic-array capture config for cs42l43 with hardware variant handling.
- Important symbols/configuration: Base disable resets `DP1TX1/2`; `ControlExists` on `Decimator 5 Switch` selects CS42L43B path (`Decimator 5/6` plus `3/4`) vs legacy path (`Decimator 3/4`); optional conflict with `Headset`.
- Dependencies: Requires cs42l43 decimator/DP controls and `HeadsetCodec1`.
- Integration role: Provides `Mic` device at PCM 4 for onboard mics.
- Risks: Variant detection hinges on single control existence; renamed controls break branch selection.
- Study notes: Capture mixer is `cs42l43 Microphone`, unlike headset mic path in `cs42l43.conf`.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43-spk+cs35l56.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43-spk+cs35l56.conf)
- Purpose: Speaker config for cs42l43-spk plus cs35l56 compatibility naming.
- Important symbols/configuration: Same route setup pattern as cs42l43 speaker files (`DP6RX1/2`, optional mixer elem switching).
- Dependencies: cs42l43 speaker controls; optional `@OutMix>0dB`.
- Integration role: Used by old dual-`spk:` compatibility rewrite in top-level config.
- Risks: Duplicated logic across similar files increases drift risk.
- Study notes: File content is effectively identical to `cs42l43-spk.conf` in this snapshot.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43-spk.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43-spk.conf)
- Purpose: Primary cs42l43 speaker definition.
- Important symbols/configuration: L/R speaker input routing from `DP6RX1/2`; optional `ConflictingDevice "Headphones"` when same codec handles headset; dual mixer-element selection path.
- Dependencies: cs42l43 controls and `HeadsetCodec1`.
- Integration role: Standard speaker fragment for cs42l43 speaker-only endpoint.
- Risks: Same `False.Value` mixer-default ambiguity as sibling files.
- Study notes: Compare against `cs35l56+cs42l43-spk.conf` for maintenance consistency.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l43.conf)
- Purpose: Headphone + headset-jack capture endpoints for cs42l43 codec.
- Important symbols/configuration: Headphone route via `DP5RX1/2`; headset mic uses `ADC1 IN1` and `DP2TX1/2` with decimator mode guard for non-B variant.
- Dependencies: Jack controls (`Headphone Jack`, `Headset Mic Jack`) and cs42l43 ADC/DP controls.
- Integration role: Supplies user-facing wired I/O devices (priority 200) distinct from onboard mic/speaker fragments.
- Risks: Variant logic (`CS42L43B`) must match hardware; wrong branch can degrade mic path.
- Study notes: Uses `CapturePCM "hw:${CardId},1"` for headset mic, consistent across many headset codecs.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l45-dmic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l45-dmic.conf)
- Purpose: cs42l45 onboard mic-array device.
- Important symbols/configuration: `ConflictingDevice "Headset"` and capture mixer `cs42l45 Microphone` on PCM 4.
- Dependencies: cs42l45 mic mixer element/control naming.
- Integration role: Prevents simultaneous headset + array mic selection in policy.
- Risks: Conflict rule may be too strict if hardware can support parallel capture.
- Study notes: No route sequences; assumes default routing already valid.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l45.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs42l45.conf)
- Purpose: Headphones and jack mic endpoints for cs42l45.
- Important symbols/configuration: Playback mixer `cs42l45 Headphone`; capture mixer `cs42l45 Jack Microphone`; explicit jack controls with codec-specific names.
- Dependencies: Control names include numbered terminals (`OT 43`, `IT 31`).
- Integration role: Wired headset I/O profile for cs42l45 systems.
- Risks: Highly specific jack control strings are version-sensitive.
- Study notes: No explicit enable/disable sequences; control layer handles activation.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs47l47-dmic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs47l47-dmic.conf)
- Purpose: cs47l47 mic-array capture fragment.
- Important symbols/configuration: `ConflictingDevice "Headset"`; capture mixer `cs47l47 Microphone` at PCM 4.
- Dependencies: cs47l47 controls/mixer element.
- Integration role: Onboard mic option in mixed wired/wireless configurations.
- Risks: Same potential over-constraining conflict behavior as cs42l45-dmic.
- Study notes: Structurally mirrors cs42l45-dmic for consistency.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs47l47.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/cs47l47.conf)
- Purpose: Headphone + jack mic profile for cs47l47.
- Important symbols/configuration: Playback mixer `cs47l47 Headphone`; capture mixer `cs47l47 Jack Microphone`; codec-specific jack control labels.
- Dependencies: cs47l47 control naming.
- Integration role: Standard wired headset device set for this codec.
- Risks: No explicit route programming; dependent on kernel defaults.
- Study notes: Template-equivalent to cs42l45 with only control-name differences.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/dmic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/dmic.conf)
- Purpose: Generic PCH/DMIC array capture definition.
- Important symbols/configuration: Dynamic PCM selection via `find-device` regex on `DMIC `; conditional `CaptureChannels 4` when `Mics1` matches `[34]`; mic info from `dmics-nhlt.json`.
- Dependencies: Requires `find-device` helper expansion support and `Mics1` variable from top-level parser.
- Integration role: Fallback/standard digital mic block when specific codec DMIC fragment isn’t used.
- Risks: `find-device` failure or unexpected naming yields invalid PCM reference.
- Study notes: Strong coupling with boot-time `-nhlt-dmic-info` generation in `sof-soundwire.conf`.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1308.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1308.conf)
- Purpose: Realtek rt1308 speaker amplifier routing with macro-based amp-count handling.
- Important symbols/configuration: `DefineMacro.rt1308spk` gated by `SpeakerAmps`; per-amp channel select and DAC L/R switches; `Speaker Switch` global gate.
- Dependencies: `SpeakerAmps` variable and rt1308 control namespace (`rt1308-<n>`).
- Integration role: Adapts one-amp vs two-amp boards without duplicate full device sections.
- Risks: Regex matching on `SpeakerAmps` must stay aligned with parser values (`1`/`2`).
- Study notes: Channel mappings use `LR`, `LL`, `RR` patterns, indicating mono-per-amp split for dual-amp.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1316.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1316.conf)
- Purpose: rt1316 speaker setup with runtime control-shape detection.
- Important symbols/configuration: Macro sets RX channel select; `If.lrswitch` checks if separate `DAC L/R Switch` exist else uses single `DAC Switch`.
- Dependencies: ControlExists support and rt1316 control naming.
- Integration role: Maintains compatibility across rt1316 driver/control variants.
- Risks: Wrong detection branch breaks power-up or mute handling.
- Study notes: Good example of defensive UCM for ABI differences.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1318.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1318.conf)
- Purpose: rt1318 speaker amplifier config with selectable channel routing.
- Important symbols/configuration: Macro sets `RX Channel Select` and toggles `DAC Switch`; `PlaybackMixerElem` delegated to `${var:SpeakerMixerElem}`.
- Dependencies: Requires upstream variable provisioning for `SpeakerMixerElem`.
- Integration role: More parameterized speaker block than rt1308/rt1316.
- Risks: Missing `SpeakerMixerElem` variable would leave mixer references invalid.
- Study notes: Keeps global `Speaker Switch` gating in addition to per-amp DAC switch.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1320.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt1320.conf)
- Purpose: Combined rt1320 speaker and optional rt1320 DMIC support.
- Important symbols/configuration: `rt1320spk` macro drives RX select + OT23 L/R switches; speaker value includes mixer/switch indirection via variables; `rt1320dmic` macro enabled when `MultiMicShadow` contains `rt1320`.
- Dependencies: Variables `SpeakerAmps`, `Mics`, `MultiMicShadow`, `MicMixerElem`, `SpeakerMixerElem`.
- Integration role: Unified fragment for boards using rt1320 as amp and/or mic codec.
- Risks: Large variable surface increases misconfiguration chance; regex gating must match parser output.
- Study notes: Mic device is conditionally defined inline, unlike many files with single-purpose role.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt5682.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt5682.conf)
- Purpose: rt5682 headset codec routes for headphone playback and headset mic capture.
- Important symbols/configuration: Explicit switch chains for HP and ADC/RECMIX/ADC MIX controls; jack controls for both endpoints.
- Dependencies: Exact rt5682 mixer control names.
- Integration role: Wired headset fragment with explicit path programming rather than mixer-only metadata.
- Risks: Sequence complexity can fail on control-name drift.
- Study notes: `PlaybackPCM "hw:${CardId}"` omits subdevice index (defaults to 0).

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt700.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt700.conf)
- Purpose: rt700 profile providing mutually exclusive speaker/headphone and headset mic.
- Important symbols/configuration: Cross `ConflictingDevice` between `Headphones` and `Speaker`; simple switch toggles; headset uses `ADC 09 Capture Switch`.
- Dependencies: rt700 control namespace and jack controls.
- Integration role: Handles devices where speaker and headphone cannot be active together.
- Risks: Manual conflict declarations must align with real hardware constraints.
- Study notes: Capture path lacks explicit mixer/volume metadata.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt711-sdca.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt711-sdca.conf)
- Purpose: SDCA variant of rt711 headset profile.
- Important symbols/configuration: Headphone switch; headset capture via `rt711 FU0F` controls with switch/volume/mixer metadata.
- Dependencies: SDCA control naming (`FU0F` style).
- Integration role: Separate file avoids conditional name mapping inside non-SDCA profile.
- Risks: Divergence risk with `rt711.conf` if behavior updates only one side.
- Study notes: Good example of split-by-control-schema strategy.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt711.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt711.conf)
- Purpose: Non-SDCA rt711 headset profile.
- Important symbols/configuration: Headphone switch; capture via `rt711 ADC 08` controls.
- Dependencies: Legacy/non-SDCA control naming.
- Integration role: Parallel to rt711-sdca with equivalent functional endpoints.
- Risks: Same functional path but different control IDs requires exact codec matching upstream.
- Study notes: Minimal file, no speaker or array mic sections.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt712+rt1320.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt712+rt1320.conf)
- Purpose: Composite profile: rt712 codec plus rt1320 speaker amps.
- Important symbols/configuration: `rt1320spk` macro; `rt1320AmpNum` uses `ControlExists` to detect second amp and assign stereo mapping.
- Dependencies: rt1320 control names and `Speaker Switch`.
- Integration role: Dedicated combo file for known dual-codec board topology.
- Risks: Amp auto-detection by single control name may fail on renamed controls.
- Study notes: No headphone/headset definitions here; expected from other included codec fragments.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt712-dmic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt712-dmic.conf)
- Purpose: rt712 digital mic-array endpoint.
- Important symbols/configuration: `rt712-dmic FU1E` switch/volume/mixer on PCM 4.
- Dependencies: rt712-dmic control namespace.
- Integration role: Separate mic-only fragment for boards exposing dedicated dmic codec function.
- Risks: Hardcoded control IDs.
- Study notes: Mirrors pattern used by `rt713-dmic.conf`.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt712.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt712.conf)
- Purpose: Multi-role rt712 profile with conditional speaker/mic sections plus headset I/O.
- Important symbols/configuration: `If.codecspk` and `If.codecmic` gated by `MultiSpeakerShadow`/`MultiMicShadow`; speaker branch adapts `OT23 L/R` vs `FU06`; headset capture priority 300 via `FU0F`; optional array mic via `FU1E`.
- Dependencies: Top-level multicodec shadow variables and control existence tests.
- Integration role: Central dynamic file for rt712 in mixed topologies.
- Risks: Multiple conditionals can result in missing sections if shadow vars not set correctly.
- Study notes: Headset priority 300 intentionally outranks many other capture devices.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt713-dmic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt713-dmic.conf)
- Purpose: rt713 mic-array-only definition.
- Important symbols/configuration: `rt713-dmic FU1E` controls, capture PCM 4.
- Dependencies: rt713-dmic control naming.
- Integration role: Standalone mic fragment for dedicated DMIC function.
- Risks: Same control-name fragility as other dmic-specific files.
- Study notes: Structurally identical to rt712-dmic with codec name substitution.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt713.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt713.conf)
- Purpose: rt713 headset/headphone profile with optional array mic section.
- Important symbols/configuration: Headphone switch; headset capture via `FU0F`; conditional `Mic` section when `MultiMicShadow` equals `rt713`.
- Dependencies: `MultiMicShadow` semantics and rt713 control namespace.
- Integration role: Wired I/O base profile, optionally extending to onboard mic array.
- Risks: `If.codecmic` uses `Type String` equality; strict match may miss variant names.
- Study notes: Less regex-flexible than rt712/rt721/rt722 files.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt715-sdca.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt715-sdca.conf)
- Purpose: SDCA mic-array profile for rt715 family.
- Important symbols/configuration: Uses `rt714 FU02` control names for switch/volume/mixer; includes `CaptureMicInfoFile`.
- Dependencies: Assumes rt714-labeled controls are exposed on this rt715-sdca path.
- Integration role: Provides mic endpoint and metadata for beamforming/array info userspace.
- Risks: rt715 filename vs rt714 control names is non-obvious and easy to misread as mismatch.
- Study notes: Validate with hardware control dump before refactoring names.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt715.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt715.conf)
- Purpose: Non-SDCA rt715 mic-array profile with runtime control alias selection.
- Important symbols/configuration: `If.hwctl` chooses `rt715 Capture` vs `PGA5.0 5 Master Capture`; chosen alias reused for switch/volume/mixer keys.
- Dependencies: Presence of candidate controls and `LibDir` for mic info JSON.
- Integration role: Backward-compatible mic config across kernel/control naming generations.
- Risks: Wrong alias selection can point to non-functional controls.
- Study notes: Pairs with top-level `If.mic_init_rt715` LED detach workaround.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt721+rt1320.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt721+rt1320.conf)
- Purpose: Composite rt721 + rt1320 speaker configuration.
- Important symbols/configuration: Same amp macro/detection pattern as `rt712+rt1320.conf`.
- Dependencies: rt1320 controls and generic `Speaker Switch`.
- Integration role: Board-specific speaker path fragment for this codec pairing.
- Risks: Duplicate logic across combo files can drift if updated inconsistently.
- Study notes: Keeps only speaker section; other endpoints expected elsewhere.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt721.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt721.conf)
- Purpose: rt721 full profile with optional mic/speaker and mandatory headset/headphone endpoints.
- Important symbols/configuration: Regex-gated `If.codecmic`/`If.codecspk`; mic via `FU1E`; speaker via `Speaker Switch`; headset via `FU0F`.
- Dependencies: Multicodec shadow variables and rt721 controls.
- Integration role: Flexible rt721 integration for both single and mixed codec topologies.
- Risks: Conditional section gating may hide endpoints if shadow vars are not maintained.
- Study notes: Similar structure to rt722 but with simpler speaker mixer metadata.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt722.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/rt722.conf)
- Purpose: rt722 profile with conditional onboard mic/speaker and headset endpoints.
- Important symbols/configuration: Speaker uses `FU06` playback mixer/switch/volume metadata; headset has optional extra `Headset Mic Switch` guarded by `ControlExists`.
- Dependencies: `MultiMicShadow`/`MultiSpeakerShadow`, rt722 controls, optional generic headset switch control.
- Integration role: Richer rt72x profile with explicit mixer endpoints for speaker control.
- Risks: Extra optional switch can create asymmetry in enable/disable behavior across platforms.
- Study notes: Good example of additive control toggling under capability check.

## [sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/sof-soundwire.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/sof-soundwire/sof-soundwire.conf)
- Purpose: Top-level UCM profile orchestrator for sof-soundwire cards (syntax, parsing, init includes, HDMI, DSP boot macros).
- Important symbols/configuration: `Define` defaults for codec/mic vars; `DefineRegex` extracts codec topology from `CardComponents`; compatibility rewrite `If.old_multi_spk`; multicodec shadow/init flow; codec-specific init includes; boot-time PGA and DMIC info setup; HDMI IEC61937 save macro; DSP processing boot macros (`SofDrcBootSetup`, `SofEqBootSetup`, `SofBeamformerBootSetup`).
- Dependencies: External includes `/common/ctl/led.conf`, `/lib/card-init.conf`, `/lib/ctl-remap.conf`, `/common/pcm/hdmi.conf`, `/Intel/sof-hda-dsp/dsp.conf`, and codec init files under `/codecs/*/init.conf`.
- Integration role: Central dispatcher that normalizes hardware differences into variables consumed by `HiFi.conf` and per-codec fragments.
- Risks: High coupling to `CardComponents` string format and control names; regex/parser changes can silently alter chosen includes; many conditional branches increase test matrix.
- Study notes: Start debugging from this file when endpoints are missing; verify extracted variables (`SpeakerCodec1`, `HeadsetCodec1`, `MicCodec1`, `MultiCodec1`, `Mics1`, `Iec61937Pcms1`) before checking leaf fragments.

