# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8650/QRD/SM8650-QRD.conf

Source group: `group-023009-513fef528c09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8650/QRD/HiFi.conf`

### Purpose
Defines the `HiFi` UCM verb and device profiles for SM8650 QRD audio routing: speaker/headphone playback and multiple microphone capture paths.

### Important symbols / configuration
- `SectionVerb`:
  - `EnableSequence` enables key mixer routes:
    - `RX_CODEC_DMA_RX_0 ... MultiMedia1`
    - `WSA_CODEC_DMA_RX_0 ... MultiMedia2`
    - `MultiMedia3 Mixer TX_CODEC_DMA_TX_3`
  - Includes default codec/speaker enable sequences:
    - `/codecs/wcd939x/DefaultEnableSeq.conf`
    - `/codecs/wsa884x/two-speakers/DefaultEnableSeq.conf`
  - `TQ "HiFi"` marks the verb quality/profile.
- `SectionDevice."Speaker"`:
  - 2-channel playback, priority `100`, PCM `hw:${CardId},1`.
  - Includes LPASS WSA macro speaker enable/disable + WSA884x speaker sequence.
- `SectionDevice."Headphones"`:
  - 2-channel playback, priority `200`, PCM `hw:${CardId},0`.
  - Mixer elem `HP Digital`, jack-aware controls (`Headphone Jack`) and `JackHWMute "Speaker"`.
- `SectionDevice."Mic1"` (Bottom mic):
  - Mono capture, priority `200`, PCM `hw:${CardId},2`, mixer elem `ADC1`.
- `SectionDevice."Headset"` (Headset mic):
  - Mono capture, priority `300`, PCM `hw:${CardId},2`, mixer elem `ADC2`.
  - `JackControl "Mic Jack"` and hardware mute rules for `Mic1`/`Mic2`.
- `SectionDevice."Mic2"` (Back mic):
  - Mono capture, priority `100`, PCM `hw:${CardId},2`, mixer elem `ADC1`.

### Dependencies
- External sequence fragments from:
  - `wcd939x` (headphone/mic analog paths)
  - `wsa884x/two-speakers`
  - `qcom-lpass` macros (`wsa-macro`, `rx-macro`, `tx-macro`)
- Relies on UCM variable substitution `${CardId}` and ALSA control names matching kernel/SoC driver exports.

### Integration role
Acts as the functional use-case body referenced by the card-level profile (`SM8650-QRD.conf`), providing concrete per-device routing and priorities used by ALSA UCM policy selection.

### Risks
- Hard-coded control strings are fragile to driver/control-name changes.
- Multiple capture devices share `hw:${CardId},2`; correctness depends on enable sequences and mixer element selection.
- Priority ordering influences auto-selection behavior; mis-priorities can pick unintended routes.
- Duplicate `JackHWMute` keys in `Headset` rely on parser semantics for repeated keys.

### Study notes
- Trace included sequence files to understand full power/routing side effects.
- Verify PCM index mapping (`0/1/2`) against runtime card topology (`aplay -l`, `arecord -l`).
- Confirm how UCM merges repeated `JackHWMute` entries in this syntax/parser version.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8650/QRD/SM8650-QRD.conf`

### Purpose
Top-level UCM card definition for SM8650 QRD: declares syntax version, registers `HiFi` use case, and pulls in initialization/remap fragments.

### Important symbols / configuration
- `Syntax 4` sets UCM syntax level.
- `SectionUseCase."HiFi"`:
  - References `/Qualcomm/sm8650/QRD/HiFi.conf`.
  - Comment describes music-quality profile.
- Global includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - Codec/macro init files:
    - `wsa884x/two-speakers/init.conf`
    - `wcd939x/init.conf`
    - `qcom-lpass/wsa-macro/init.conf`
    - `qcom-lpass/rx-macro/init.conf`

### Dependencies
Depends on ALSA UCM2 core libs (`card-init`, `ctl-remap`) and Qualcomm codec/macro init fragments being present at expected paths.

### Integration role
Entry point consumed by ALSA UCM for this card; wires generic init + Qualcomm-specific codec init and binds the `HiFi` use case file that contains operational device routes.

### Risks
- Missing/misplaced include files will break profile load.
- `Syntax 4` compatibility required in target UCM runtime.
- No explicit additional use cases; functionality scope is limited to `HiFi` unless extended elsewhere.

### Study notes
- Cross-check this file with card naming/ID mapping in deployment so UCM picks it.
- Review `ctl-remap` impact if mixer element names differ from expected controls.

