# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/skylake-rt286/skylake-rt286.conf

Source group: `group-022958-1ea0bdd25de1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/skylake-rt286/Hdmi1.conf`

- **Purpose**: Defines one UCM device (`HDMI1`) for HDMI/DP stereo playback on Skylake/KabyLake I2S platforms.
- **Important symbols/config**
  - `SectionDevice."HDMI1"`: logical playback endpoint.
  - `PlaybackPriority 300`: ranking versus other playback devices.
  - `PlaybackPCM "hw:${CardId},4"`: binds to ALSA PCM device index `4`.
  - `If.1` with `Type ControlExists`: probes jack control naming variant.
  - `JackControl` fallback:
    - preferred: `"HDMI/DP,pcm=4 Jack"`
    - fallback: `"HDMI/DP, pcm=4 Jack"` (extra space after comma).
- **Dependencies**
  - ALSA UCM parser (`Syntax 3` defined in top-level file).
  - Kernel/card exposing matching control names and PCM `hw:<card>,4`.
  - `${CardId}` provided by the parent UCM context.
- **Integration role**: Included from `HiFi.conf`; contributes HDMI output as an optional playback device under HiFi use case.
- **Risks**
  - Hardcoded PCM index may mismatch on variant hardware.
  - Only two control-name spellings are handled; other naming drift breaks jack detection.
- **Study notes**: This file is purely device-scoped; no mixer route enable/disable sequence is defined here.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/skylake-rt286/Hdmi2.conf`

- **Purpose**: Defines second HDMI/DP stereo playback device (`HDMI2`) for the same platform family.
- **Important symbols/config**
  - `SectionDevice."HDMI2"`.
  - `PlaybackPriority 400`: higher than HDMI1 (likely preferred if both are valid).
  - `PlaybackPCM "hw:${CardId},5"`: uses PCM index `5`.
  - `If.1` `ControlExists` probe on `"HDMI/DP,pcm=5 Jack"` with fallback `"HDMI/DP, pcm=5 Jack"`.
- **Dependencies**
  - ALSA control interface must expose `pcm=5` jack control.
  - PCM `hw:<card>,5` must exist.
- **Integration role**: Included by `HiFi.conf`; adds another external display audio endpoint.
- **Risks**
  - Same naming/index fragility as HDMI1.
  - Priority ordering (`400`) can affect auto-selection behavior unexpectedly if policy uses max priority.
- **Study notes**: Structure mirrors `Hdmi1.conf`; this pair is a pattern for per-port duplication with only index/priority differences.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/skylake-rt286/HiFi.conf`

- **Purpose**: Main HiFi verb/use-case content for playback (speaker/headphones/HDMI) and capture (headset mic vs DMIC).
- **Important symbols/config**
  - `SectionVerb`:
    - `EnableSequence` sets `media0_out mo dmic01_hifi_in mi Switch` to `1` (default capture route toward DMIC path).
    - `TQ "HiFi"` quality tag.
  - `SectionDevice."Headphones"`:
    - conflicts with `"Speaker"`.
    - enables HPO L/R + headphone jack switch, disables speaker playback switch.
    - `PlaybackPriority 200`, `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`.
  - `SectionDevice."Speaker"`:
    - conflicts with `"Headphones"`.
    - enables speaker path, disables HPO L/R.
    - `PlaybackPriority 100`.
  - `SectionDevice."Headset"` (capture from mic jack):
    - conflicts with `"Mic"`.
    - reroutes to codec input and disables DMIC route.
    - `CapturePriority 200`, `CapturePCM "hw:${CardId},1"`, `JackControl "Mic Jack"`.
  - `SectionDevice."Mic"` (digital stereo mic):
    - conflicts with `"Headset"`.
    - enables DMIC route, disables mic jack path.
    - `CapturePriority 100`, `CapturePCM "hw:${CardId},1"`.
  - Includes:
    - `Include.hdmi1.File ...Hdmi1.conf`
    - `Include.hdmi2.File ...Hdmi2.conf`
- **Dependencies**
  - Mixer controls referenced by many `cset` names (`HPO`, `SPO`, `ADC`, `media0_out ...`).
  - Shared capture PCM `hw:${CardId},1` for both headset and DMIC.
  - Included HDMI device definitions.
- **Integration role**: Implements device-level policy and routing under the `HiFi` use case declared in `skylake-rt286.conf`.
- **Risks**
  - Complex route toggling is order-sensitive; incorrect sequence can leave stale path states.
  - `ConflictingDevice` enforcement is critical to avoid simultaneous contradictory capture routes.
  - Assumes specific RT286 control names; codec/driver differences can break sequences.
- **Study notes**: Capture path management is the core logic here (DMIC vs headset mic), while HDMI is delegated to includes.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/skylake-rt286/skylake-rt286.conf`

- **Purpose**: Top-level UCM profile entry for Skylake/KabyLake RT286 I2S audio; declares syntax, use case mapping, and baseline control defaults.
- **Important symbols/config**
  - `Syntax 3`: selects UCM syntax version.
  - `SectionUseCase."HiFi"` points to `/Intel/skylake-rt286/HiFi.conf`.
  - `SectionDefaults` initializes broad mixer state:
    - output defaults (`Headphone Jack Switch`, `Speaker Switch`, `Speaker Playback Switch`, `DAC0 Playback Volume`, etc.).
    - capture defaults (`Mic Jack Switch`, `ADC 0/1 Mux`, `ADC0 Capture Volume/Switch`, `AMIC Volume`).
    - routing matrix controls (`codec*_out ...`, `media0_out ...` switch set).
- **Dependencies**
  - Requires all referenced controls to exist on target card topology.
  - Depends on `HiFi.conf` for actual use-case devices/sequences.
- **Integration role**: Entry point loaded by ALSA UCM; sets initial safe/expected mixer state before device-specific enable sequences run.
- **Risks**
  - Large hardcoded default set may not be portable across firmware/driver variants.
  - Defaulting both `media0_out mo codec0_in mi Switch` and `... dmic01_hifi_in ...` to `1` can create ambiguous baseline until device sequences refine routing.
- **Study notes**: This file defines policy baseline and composition, not dynamic jack logic; dynamic behavior mostly lives in `HiFi.conf` and HDMI include files.

