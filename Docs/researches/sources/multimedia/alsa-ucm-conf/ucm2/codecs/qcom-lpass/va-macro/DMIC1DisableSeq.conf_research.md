# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/va-macro/DMIC1DisableSeq.conf

Source group: `group-023084-5592e3eaf888`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/va-macro/DMIC0DisableSeq.conf`

- **Purpose**: Tears down the DMIC0 voice-capture route in Qualcomm LPASS VA macro UCM.
- **Important symbols/config**:
  - `VA DMIC MUX0 = ZERO` disconnects DMIC input selection.
  - `VA_DEC0 Volume = 0` mutes decoder gain.
  - `VA_AIF1_CAP Mixer DEC0 = 0` removes DEC0 from capture mixer.
- **Dependencies**: ALSA UCM `cset` support and kernel-exposed mixer controls with these exact names.
- **Integration role**: Paired with `DMIC0EnableSeq.conf`; used in profile transitions to avoid stale capture routing.
- **Risks**: Control-name mismatch or missing kcontrols causes partial disable; abrupt volume/mixer changes may pop on some paths.
- **Study notes**: Ordering is defensive: disconnect/mute/mixer-off keeps capture path clean and minimizes unintended signal leakage.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/va-macro/DMIC0EnableSeq.conf`

- **Purpose**: Brings up DMIC0 capture path through DEC0 into `VA_AIF1_CAP`.
- **Important symbols/config**:
  - `VA DEC0 MUX = VA_DMIC` selects DMIC source class for DEC0.
  - `VA DMIC MUX0 = DMIC0` binds physical/logical DMIC0 line.
  - `VA_AIF1_CAP Mixer DEC0 = 1` enables DEC0 contribution to capture interface.
  - `VA_DEC0 Volume = 100` sets active capture gain.
- **Dependencies**: Same ALSA control namespace as disable sequence; valid `VA_DMIC`/`DMIC0` enumerations required.
- **Integration role**: Capture-start companion to DMIC0 disable sequence; typically invoked by UCM use-case activation.
- **Risks**: Fixed `Volume=100` may be too high for some boards, causing clipping/noise; wrong mux enum breaks capture silently.
- **Study notes**: Enable order sets route first, then mixer/gain, matching common ALSA path-activation practice.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/va-macro/DMIC1DisableSeq.conf`

- **Purpose**: Disables DMIC1 path (parallel lane to DMIC0) via DEC1.
- **Important symbols/config**:
  - `VA DMIC MUX1 = ZERO`
  - `VA_DEC1 Volume = 0`
  - `VA_AIF1_CAP Mixer DEC1 = 0`
- **Dependencies**: Presence of DEC1/DMIC1 control set in codec driver and matching UCM parser behavior.
- **Integration role**: Symmetric shutdown path for second mic channel/route.
- **Risks**: If dual-mic algorithms expect DEC1 active, disabling here can break beamforming/voice features.
- **Study notes**: This is structurally identical to DMIC0 disable, indicating standardized per-decimator route management.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/va-macro/DMIC1EnableSeq.conf`

- **Purpose**: Enables DMIC1 capture path through DEC1.
- **Important symbols/config**:
  - `VA DEC1 MUX = VA_DMIC`
  - `VA DMIC MUX1 = DMIC1`
  - `VA_AIF1_CAP Mixer DEC1 = 1`
  - `VA_DEC1 Volume = 100`
- **Dependencies**: Correct enum values and control exposure for DEC1/DMIC1; coordinated use with capture interface configuration elsewhere.
- **Integration role**: Second-channel activation sequence, likely used for stereo/dual-mic voice capture profiles.
- **Risks**: Same gain hardcoding concern as DEC0; enabling wrong DMIC index can swap channels or capture silence.
- **Study notes**: Mirrored design with DMIC0 enables predictable maintenance; useful to verify channel mapping in board-specific testing.

