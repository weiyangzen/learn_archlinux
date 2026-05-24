# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/Wsa1SpeakerDisableSeq.conf

Source group: `group-023085-fff8793848a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/SpeakerDisableSeq.conf`
- **Purpose**: Defines generic speaker power-down/routing teardown for WSA macro playback paths.
- **Important symbols/config**: `DisableSequence` with ALSA `cset` writes:
  - `WSA_RX0 INP0` / `WSA_RX1 INP0` -> `ZERO`
  - `WSA RX0 MUX` / `WSA RX1 MUX` -> `ZERO`
- **Dependencies**: Requires matching ALSA mixer controls exposed by the Qualcomm LPASS WSA codec driver and naming alignment with card topology.
- **Integration role**: Used by UCM verb/device disable flows to disconnect RX inputs and mux routes, preventing residual playback path activity.
- **Risks**: If control names differ on a target board/kernel, sequence silently fails at runtime; incorrect disable ordering can leave pops/clicks or powered subpaths.
- **Study notes**: This file is a minimal route-nullification sequence; no explicit volume ramp-down is included.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/SpeakerEnableSeq.conf`
- **Purpose**: Defines generic speaker playback-route enable for WSA macro.
- **Important symbols/config**: `EnableSequence` sets:
  - `WSA RX0 MUX` / `WSA RX1 MUX` -> `AIF1_PB`
  - `WSA_RX0 INP0` -> `RX0`, `WSA_RX1 INP0` -> `RX1`
- **Dependencies**: Assumes `AIF1_PB` backend and RX path controls exist and are valid for the deployed audio graph.
- **Integration role**: Re-establishes digital playback routing from AIF playback to RX channels during speaker enable.
- **Risks**: Hardcoded source (`AIF1_PB`) may be wrong for alternate machine routes; missing gain staging here relies on other config to avoid low/high output.
- **Study notes**: Mirror image of disable sequence; route-first then input mapping pattern is consistent with deterministic bring-up.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/Wsa1SpeakerDisableSeq.conf`
- **Purpose**: WSA1-instance-specific speaker disable sequence.
- **Important symbols/config**:
  - Active: sets `WSA WSA_RX0 INP0`, `WSA WSA_RX1 INP0`, `WSA WSA RX0 MUX`, `WSA WSA RX1 MUX` to `ZERO`.
  - Commented-out digital volume mutes (`... Digital Volume` -> `0`).
- **Dependencies**: Board/driver must expose the `WSA ...` prefixed control namespace for codec instance 1.
- **Integration role**: Variant used where control names are instance-qualified (`WSA WSA...`) rather than generic.
- **Risks**: Disabled volume-mute lines mean teardown relies only on routing; may increase transient-noise risk on some hardware.
- **Study notes**: Shows naming divergence handled by file duplication rather than parameterization.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/Wsa1SpeakerEnableSeq.conf`
- **Purpose**: WSA1-instance-specific speaker enable routing.
- **Important symbols/config**:
  - MUXes to `AIF1_PB`, inputs to `RX0`/`RX1`.
  - Commented-out digital volume set to `68`.
- **Dependencies**: Requires exact `WSA WSA ...` and `WSA WSA_RX...` controls plus available `AIF1_PB`.
- **Integration role**: Enables playback path for first WSA macro instance in machine profiles needing this namespace.
- **Risks**: Commented gain writes indicate gain policy moved elsewhere; if not initialized by `init.conf`/other seq, output level may be inconsistent.
- **Study notes**: Functional parity with generic enable, adapted only by control names.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/Wsa2SpeakerDisableSeq.conf`
- **Purpose**: WSA2-instance-specific disable sequence.
- **Important symbols/config**:
  - Active route nulling for `WSA2 WSA_RX* INP0` and `WSA2 WSA RX* MUX`.
  - Commented-out `WSA2 ... Digital Volume` mute lines.
- **Dependencies**: Second codec instance controls (`WSA2 ...`) must exist in ALSA kcontrol space.
- **Integration role**: Symmetric disable path for dual-speaker or multi-instance Qualcomm designs.
- **Risks**: Same as WSA1 variant: no active pre-mute, dependence on route cut only.
- **Study notes**: Nearly identical template to WSA1 with only prefix substitution.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/Wsa2SpeakerEnableSeq.conf`
- **Purpose**: WSA2-instance-specific enable sequence.
- **Important symbols/config**:
  - Sets `WSA2 WSA RX0/1 MUX` -> `AIF1_PB`
  - Sets `WSA2 WSA_RX0/1 INP0` -> `RX0`/`RX1`
  - Commented-out volume set to `68`
- **Dependencies**: Requires valid WSA2 mixer control names and AIF1 playback path.
- **Integration role**: Bring-up sequence for second WSA path, likely for right/secondary speaker chain.
- **Risks**: Static source selection and absent inline gain set can break on topology variants or produce level mismatch.
- **Study notes**: Maintains left/right channel symmetry via paired RX0/RX1 operations.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/init.conf`
- **Purpose**: Boot-time default tuning for WSA codec controls.
- **Important symbols/config**: `BootSequence`:
  - `WSA_RX0 Digital Volume` / `WSA_RX1 Digital Volume` -> `84`
  - `WSA_COMP1 Switch` / `WSA_COMP2 Switch` -> `0` (compressors disabled)
- **Dependencies**: Executed by UCM init path; depends on these controls existing with compatible ranges/enums.
- **Integration role**: Establishes baseline gain and dynamics state before per-device enable/disable sequences run.
- **Risks**: Hardcoded gain (`84`) may not be universally safe across amps/speakers; disabling compressors can affect protection/loudness tradeoffs.
- **Study notes**: Explains why per-sequence volume lines may be commented out: gain policy appears centralized at boot.

