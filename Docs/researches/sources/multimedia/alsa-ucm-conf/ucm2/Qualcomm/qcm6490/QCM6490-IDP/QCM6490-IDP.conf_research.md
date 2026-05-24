# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcm6490/QCM6490-IDP/QCM6490-IDP.conf

Source group: `group-022994-4031a618075e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcm6490/QCM6490-IDP/HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM verb and device-level routing for playback/capture on QCM6490-IDP.
- Encodes board-specific audio paths for speaker, internal mic, headphones, and headset mic.

**Important symbols / configuration**
- `SectionVerb` with `TQ "HiFi"` and `EnableSequence` sets core DMA/MM mixer links:
  - `WSA_CODEC_DMA_RX_0 <- MultiMedia1`
  - `VA_CODEC_DMA_TX_0 <- MultiMedia2`
  - `RX_CODEC_DMA_RX_0 <- MultiMedia3`
  - `TX_CODEC_DMA_TX_3 <- MultiMedia4`
- `Include.wsae.File "/codecs/wsa883x/DefaultEnableSeq.conf"` adds codec default bring-up.
- `SectionDevice."Speaker"`:
  - Playback on `hw:${CardId},0`, mixer element `"Speakers"`, priority `100`.
  - Uses both LPASS `wsa-macro` and external `wsa883x` enable/disable sequences.
- `SectionDevice."Mic1"`:
  - Capture on `hw:${CardId},1`, priority `100`.
  - Enables/disables `DMIC0` and `DMIC1` via `va-macro`.
- `SectionDevice."Headphones"`:
  - Playback on `hw:${CardId},2`, mixer element `"HP"`, priority `200`.
  - Jack-aware: `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`.
  - Combines `wcd937x` + `rx-macro` sequences.
- `SectionDevice."Mic2"`:
  - Capture on `hw:${CardId},3`, mixer elem `"ADC2"`, priority `100`.
  - Jack-aware: `JackControl "Mic Jack"`, `JackHWMute "Mic1"`.
  - Combines `wcd937x` + `tx-macro` sequences.

**Dependencies**
- Relies on included sequence fragments under:
  - `/codecs/wsa883x/`
  - `/codecs/wcd937x/`
  - `/codecs/qcom-lpass/{wsa-macro,va-macro,rx-macro,tx-macro}/`
- Depends on ALSA control names matching kernel SoC audio topology exactly.

**Integration role**
- Acts as the per-usecase routing/policy layer consumed by the card-level `QCM6490-IDP.conf`.
- Bridges logical UCM devices (`Speaker`, `Mic1`, `Headphones`, `Mic2`) to concrete PCM endpoints and mixer/jack behavior.

**Risks**
- Any control-name mismatch in `cset` strings can break path activation silently.
- Include-file ordering/content may introduce hidden side effects on gain/path state.
- `JackHWMute` policies can cause unexpected auto-muting if jack reporting is noisy.
- Priority settings (`Headphones` 200 vs `Speaker` 100) may affect fallback/selection behavior.

**Study notes**
- Trace included `*EnableSeq.conf`/`*DisableSeq.conf` to understand exact path and gain programming.
- Validate PCM index mapping (`0..3`) against runtime card topology (`aplay -l`, `arecord -l`).
- Verify jack control names exist exactly as declared (`Headphone Jack`, `Mic Jack`).

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcm6490/QCM6490-IDP/QCM6490-IDP.conf`

**Purpose**
- Top-level UCM profile for QCM6490-IDP card.
- Declares available use case(s), boot-time mixer setup, and foundational init includes.

**Important symbols / configuration**
- `Syntax 4`: uses UCM syntax version 4.
- `SectionUseCase."HiFi"` points to `/Qualcomm/qcm6490/QCM6490-IDP/HiFi.conf`.
- `BootSequence` sets initial gains:
  - `HPHL Volume = 20`
  - `HPHR Volume = 20`
  - `ADC2 Volume = 10`
- Includes shared init/remap files:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - codec/macro init files for `wcd937x`, `wsa883x`, `wsa-macro`, `rx-macro`.

**Dependencies**
- Requires all referenced include files to exist and match this board’s codec stack.
- Assumes mixer controls (`HPHL/HPHR/ADC2 Volume`) are exported by the active kernel audio card.

**Integration role**
- Entry point loaded by ALSA UCM for this board; it wires generic card init and codec init to the `HiFi` usecase file.
- Provides baseline card state before per-device sequences are toggled.

**Risks**
- Fixed boot gain values may be suboptimal across hardware revisions or tuning updates.
- Single declared use case (`HiFi`) limits mode flexibility unless expanded elsewhere.
- Init include order can matter; changes may alter bring-up behavior unexpectedly.

**Study notes**
- Compare `BootSequence` controls with codec init files to detect overriding/redundant gain writes.
- Confirm whether other use cases are intentionally omitted for this target board.
- Review `ctl-remap.conf` impact on user-visible control naming and policy behavior.

