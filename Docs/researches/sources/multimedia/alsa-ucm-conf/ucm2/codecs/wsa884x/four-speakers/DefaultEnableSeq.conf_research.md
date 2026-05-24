# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/four-speakers/DefaultEnableSeq.conf

Source group: `group-023112-cce65b5de199`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/four-speakers/DefaultEnableSeq.conf`

- **Purpose**: Baseline power-up/control state for a 4-driver layout (woofer/tweeter × left/right) on WSA884x via UCM `EnableSequence`.
- **Important symbols/configuration**:
  - Per driver enables: `COMP`, `BOOST`, `DAC`, `PBR` all set to `1`.
  - `VISENSE` forced `0` on all four paths.
  - `WSA MODE` set to `0` on all four paths.
  - No PA volume writes here (pure switch/mode bring-up).
- **Dependencies**:
  - ALSA UCM parser and `cset` control syntax.
  - Kernel codec controls must expose exact control names (`WooferLeft ...`, etc.).
- **Integration role**:
  - Likely included as a common/default activation sequence before or alongside use-case-specific sequences.
  - Establishes symmetric channel behavior across all four speakers.
- **Risks**:
  - Hardcoded control names are brittle across kernel/board variants.
  - Forced `VISENSE=0` and fixed `WSA MODE=0` may conflict with platforms needing sensing/protection or alternate mode.
- **Study notes**:
  - Compare against machine-specific topology/control list (`amixer controls`) to confirm names and enum/value meanings.
  - Check where this file is included from higher-level UCM verb/device configs.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/four-speakers/SpeakerSeq.conf`

- **Purpose**: Main speaker path lifecycle sequence: explicit `EnableSequence` + `DisableSequence` for 4-speaker playback.
- **Important symbols/configuration**:
  - Enable path mirrors default switches (`COMP/BOOST/DAC/PBR=1`, `VISENSE=0`, `WSA MODE=0`) per speaker.
  - Adds gain staging: each `PA Volume` set to `12` (`WooferLeft/TweeterLeft/WooferRight/TweeterRight`).
  - Disable path turns off switch controls but does **not** reset `PA Volume` or `WSA MODE`.
- **Dependencies**:
  - Same ALSA control-name dependency as above.
  - Correct interpretation/range for `PA Volume` value `12` depends on codec driver TLV.
- **Integration role**:
  - Operational sequence for the “Speaker” use case; likely invoked when speaker playback device is enabled/disabled.
  - Provides deterministic startup loudness and full-channel symmetry.
- **Risks**:
  - Fixed volume `12` can be too loud/quiet depending on hardware tuning and speaker efficiency.
  - Disable sequence omits some state rollback (mode/volume), so later paths may inherit prior settings.
  - No timing/delay steps; some hardware may require settle delays around boost/PA operations.
- **Study notes**:
  - Validate `PA Volume` safe range and acoustic tuning guidance.
  - Inspect whether other UCM files apply complementary shutdown/reset logic.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wsa884x/four-speakers/init.conf`

- **Purpose**: User-facing control remap: aggregate four mono PA controls into a single logical `Speakers Volume`.
- **Important symbols/configuration**:
  - `LibraryConfig.remap.Config` / `ctl.default.map` defines control aliasing.
  - `"Speakers Volume"` maps vindexes:
    - `vindex.0 -> WooferLeft PA Volume`
    - `vindex.1 -> TweeterLeft PA Volume`
    - `vindex.2 -> WooferRight PA Volume`
    - `vindex.3 -> TweeterRight PA Volume`
- **Dependencies**:
  - UCM remap library support in user-space ALSA stack.
  - Presence of all four underlying `PA Volume` controls.
- **Integration role**:
  - Simplifies mixer UX by exposing one grouped speaker volume endpoint for a 4-amp setup.
  - Aligns with `SpeakerSeq.conf` which sets the same four PA controls directly.
- **Risks**:
  - If any mapped control is missing/renamed, merged control may partially fail or behave inconsistently.
  - Grouped volume may hide per-driver balancing needs during bring-up/debug.
- **Study notes**:
  - Confirm client behavior (PulseAudio/PipeWire/UCM consumer) with multi-vindex merged control.
  - Check whether per-driver trim controls are still accessible for factory/acoustic calibration.

