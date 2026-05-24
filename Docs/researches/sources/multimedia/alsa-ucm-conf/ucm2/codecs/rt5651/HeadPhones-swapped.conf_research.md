# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5651/HeadPhones-swapped.conf

Source group: `group-023091-c9112b7b8a17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `DigitalMic.conf`
- **Purpose:** Defines UCM `Mic` capture path for an internal **digital mic** (DMIC) on RT5651.
- **Important symbols/config:** Enables `Stereo1 ADC MIX[L/R] ADC2 Switch`, `DMIC ASRC Switch`, and `Internal Mic Switch`; sets `CapturePriority 100`, `CapturePCM "hw:${CardId}"`.
- **Dependencies:** Assumes mixer controls exist in kernel codec driver; depends on base mux/volume defaults from `EnableSeq.conf` (notably ADC2 mapped to DMIC).
- **Integration role:** Optional device profile selected by machine UCM to activate DMIC route.
- **Risks:** If ADC2/DMIC controls are absent or renamed, this path fails; simultaneous analog mic routes could conflict if not mutually managed by higher-level UCM.
- **Study notes:** Compare with analog `IN*` mic files to see ADC1 (analog) vs ADC2 (DMIC) routing split.

## `EnableSeq.conf`
- **Purpose:** Global startup/default sequence for RT5651 card state.
- **Important symbols/config:** Initializes playback/capture switches, sets DAC/ADC routing defaults, sets gains (`OUT`, `HP`, `DAC1`, `IN`, `ADC`, `ADC Boost`, `IN1/2/3 Boost`), maps `Stereo1 ADC L1/R1 -> ADC` and `L2/R2 -> DMIC`, disables endpoint switches by default.
- **Dependencies:** Requires complete RT5651 mixer control set; designed to be combined with per-device `EnableSequence` blocks.
- **Integration role:** Baseline state that prevents stale routing and establishes known gain/mux defaults before endpoints (`Speaker`, `Headphones`, `Mic`, `Headset`) are toggled.
- **Risks:** Fixed gain choices can over/under-amplify on some hardware variants; comments note intentional noise tradeoffs.
- **Study notes:** This file is the main “policy” layer; device files mostly do minimal delta routing from this baseline.

## `HeadPhones-swapped.conf`
- **Purpose:** Headphone playback profile with L/R channel swap workaround.
- **Important symbols/config:** Swaps DAC mixer assignments (`MIXL<-R1`, `MIXR<-L1`), enables headphone path, disables speaker path after HP enable; `PlaybackPriority 200`, `JackControl "Headphone Jack"`, conflicts with `Speaker`.
- **Dependencies:** Depends on standard HP and speaker controls plus default unswapped state from baseline.
- **Integration role:** Variant profile for boards with reversed headphone wiring.
- **Risks:** Using this on normal wiring causes incorrect stereo image; disable sequence only unswaps and relies on speaker path logic for some power-state handling.
- **Study notes:** Pair this with board-specific quirks; do not treat as generic RT5651 default.

## `HeadPhones.conf`
- **Purpose:** Standard headphone playback profile.
- **Important symbols/config:** Enables `Headphone Switch` and HPO L/R playback; disables speaker/LOUT after HP enable; `PlaybackPriority 200`, jack-detect via `Headphone Jack`, conflicts with `Speaker`.
- **Dependencies:** Relies on speaker profile for complementary disable behavior to avoid clock/bias dropouts.
- **Integration role:** Main non-swapped headphone endpoint.
- **Risks:** Missing explicit `DisableSequence` means behavior depends on speaker enable path during transitions.
- **Study notes:** Comments document an anti-pop/stream-continuity strategy: avoid temporary full path-off during HP/SPK switching.

## `IN1-InternalMic.conf`
- **Purpose:** Internal analog mic capture path using **IN1**.
- **Important symbols/config:** Enables `Internal Mic Switch`, `RECMIX[L/R] BST1`, `Stereo1 ADC MIX[L/R] ADC1`; capture priority 100.
- **Dependencies:** Requires ADC1 analog chain and BST1 input path configured in codec driver.
- **Integration role:** Board option when internal mic is wired to IN1.
- **Risks:** Wrong board wiring selection gives silence/poor capture; potential overlap with headset mic unless conflict policy handled elsewhere.
- **Study notes:** Analog mic routes consistently use ADC1 mix switches plus specific BST input.

## `IN12-InternalMic.conf`
- **Purpose:** Internal mic capture profile combining **IN1 + IN2** boost paths.
- **Important symbols/config:** Enables BST1 and BST2 on both channels, then ADC1 stereo1 mix; capture priority 100.
- **Dependencies:** Requires both input pins populated/usable and recmix controls present.
- **Integration role:** For dual-mic internal configurations (or combined feed) routed through analog ADC1 path.
- **Risks:** Summing two inputs can raise noise or phase issues depending on physical mic arrangement.
- **Study notes:** This is a hardware-specific tuning profile, not a universal “better” mic mode.

## `IN2-HeadsetMic.conf`
- **Purpose:** Headset microphone capture path on **IN2**.
- **Important symbols/config:** Device name `Headset`; conflicts with `Mic`; enables `Headset Mic Switch`, BST2, ADC1 mix; `CapturePriority 200`, `JackControl "Headset Mic Jack"`.
- **Dependencies:** Requires headset jack detection/control and IN2 electrical routing.
- **Integration role:** External mic endpoint with higher priority than internal mic profiles.
- **Risks:** If jack control is unreliable, routing arbitration between internal and headset mics can be wrong.
- **Study notes:** Priority 200 vs internal 100 is a deliberate policy to prefer plugged headset mic.

## `IN2-InternalMic.conf`
- **Purpose:** Internal analog mic path on **IN2**.
- **Important symbols/config:** Enables `Internal Mic Switch`, BST2, ADC1 mix L/R; capture priority 100.
- **Dependencies:** Same analog ADC1 dependency; specifically IN2-based board routing.
- **Integration role:** Internal mic variant for boards wired to IN2 instead of IN1.
- **Risks:** Mis-selection versus `IN1`/`IN12` profiles causes bad capture behavior.
- **Study notes:** Essentially IN1 profile with BST index changed from 1 to 2.

## `IN3-HeadsetMic.conf`
- **Purpose:** Headset mic capture profile on **IN3**.
- **Important symbols/config:** Enables `Headset Mic Switch`, BST3, ADC1 mix; conflicts with internal `Mic`; `CapturePriority 200`; jack control for headset mic.
- **Dependencies:** Requires IN3 wiring and matching mixer controls.
- **Integration role:** Alternate headset path for hardware using IN3.
- **Risks:** Same arbitration/jack-detect risk as IN2 headset profile; wrong profile selection gives no input.
- **Study notes:** Functionally parallel to `IN2-HeadsetMic.conf` with BST index mapped to 3.

## `MonoSpeaker.conf`
- **Purpose:** Speaker playback profile for **single/mono** speaker hardware.
- **Important symbols/config:** Re-maps DAC mix to fold stereo into left path and silence right (`MIXR DAC R1 off`, `MIXL DAC R1 on`), enables speaker/LOUT L, disables HP after speaker enable; playback priority 100.
- **Dependencies:** Depends on standard speaker/headphone controls and baseline stereo mapping to undo on disable.
- **Integration role:** Hardware-specific speaker profile for differential or single-channel amplifier designs.
- **Risks:** Incorrectly using mono mapping on true stereo speakers collapses image; comments note alternative register-level mono mode not used.
- **Study notes:** Disable sequence restores normal stereo DAC mapping, so transitions to other profiles remain sane.

## `Speaker.conf`
- **Purpose:** Standard stereo speaker playback profile.
- **Important symbols/config:** Enables `Speaker Switch` and both `LOUT` channels; disables headphone path after speaker enable; `PlaybackPriority 100`; conflicts with `Headphones`.
- **Dependencies:** Works with `HeadPhones.conf` transition strategy (no explicit disable here).
- **Integration role:** Default speaker endpoint for stereo-output boards.
- **Risks:** Transition correctness relies on complementary headphone sequence; missing/altered counterpart can cause bias/clock interruptions.
- **Study notes:** Symmetric design with `HeadPhones.conf` prioritizes uninterrupted active streams during endpoint switching.

## `init.conf`
- **Purpose:** Control-name remapping layer for compatibility across differing ALSA control names.
- **Important symbols/config:** `LibraryConfig.remap.Config` maps legacy names to `* Capture Volume` / `Headphone Playback Volume` style names for boost and HP controls.
- **Dependencies:** UCM remap support in ALSA config stack; both old/new control naming conventions in relevant platforms.
- **Integration role:** Normalizes mixer control references so common UCM sequences work across kernel/codec naming variants.
- **Risks:** Incomplete remap coverage can still break sequences on unusual control naming.
- **Study notes:** This is portability glue; if a cset fails on one kernel branch, check remap table first.

