# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-Radxa-Dragon-Q6A/QCS6490-Radxa-Dragon-Q6A.conf

Source group: `group-022997-105dff270bdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-Radxa-Dragon-Q6A/HiFi.conf`

**Purpose**
- Defines the `HiFi` verb and device-level routing/policy for this QCS6490 Radxa Dragon Q6A UCM profile.
- Maps playback/capture use to specific PCM endpoints and mixer paths for Headphones, HDMI/DP0, and Headset mic.

**Important symbols / configuration**
- `SectionVerb`:
  - `EnableSequence` preconfigures mixer routes across `MultiMedia1/2/3` and DMA/display paths.
  - `Value { TQ "HiFi" }` labels tone quality/use-case type.
- `SectionDevice."Headphones"`:
  - Uses include fragments for codec (`wcd938x`) and RX macro enable/disable behavior.
  - Local enable/disable toggles `RX_CODEC_DMA_RX_0 Audio Mixer MultiMedia1`.
  - Playback policy: priority `200`, `PlaybackPCM "hw:${CardId},0"`, mixer element `HP`, jack `Headphone Jack`.
- `SectionDevice."HDMI"`:
  - Explicitly switches `MultiMedia2` between codec RX path and display-port RX path.
  - Playback policy: priority `100`, `PlaybackPCM "hw:${CardId},1"`, jack `DP0 Jack`.
- `SectionDevice."Headset"`:
  - Includes mic enable/disable fragments for codec and TX macro.
  - Capture policy: priority `100`, `CapturePCM "hw:${CardId},2"`, mixer elem `ADC2`, jack `Mic Jack`.

**Dependencies**
- Include files under:
  - `/codecs/wcd938x/...`
  - `/codecs/qcom-lpass/rx-macro/...`
  - `/codecs/qcom-lpass/tx-macro/...`
- ALSA controls named in `cset` must exist on the target kernel/ASoC topology.

**Integration role**
- Works as the active use-case definition loaded by the card-level config (`...Q6A.conf`) for `HiFi`.
- Coordinates route ownership between analog codec playback and DP audio path, plus headset mic capture.

**Risks**
- Hardcoded mixer control strings are fragile to kernel/control-name changes.
- Route switching for HDMI disables one path and enables another; mis-ordering can cause no-audio or contention.
- Device priorities (`Headphones` 200 vs `HDMI` 100) influence auto-selection behavior and may not match user expectations.

**Study notes**
- Verify relation between `MultiMedia1/2/3` PCM streams and ALSA device indices `0/1/2`.
- Trace included sequence fragments to understand full power/clock/pop-suppression behavior.
- Confirm jack control names (`Headphone Jack`, `DP0 Jack`, `Mic Jack`) against runtime `amixer controls`.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-Radxa-Dragon-Q6A/QCS6490-Radxa-Dragon-Q6A.conf`

**Purpose**
- Top-level UCM profile entry for this board/card.
- Declares syntax version, binds the `HiFi` use-case file, and sets initial boot mixer state.

**Important symbols / configuration**
- `Syntax 4`: UCM syntax level requirement.
- `SectionUseCase."HiFi"`:
  - Points to `/Qualcomm/qcs6490/QCS6490-Radxa-Dragon-Q6A/HiFi.conf`.
  - Comment identifies intended quality/use.
- `BootSequence`:
  - Sets `HPHL Volume`, `HPHR Volume`, and `ADC2 Volume` defaults (`2`, `2`, `10`).
- Includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/wcd938x/init.conf`
  - `/codecs/qcom-lpass/rx-macro/init.conf`

**Dependencies**
- Relies on shared library-style UCM include files (`/lib/...`) and codec/platform init snippets.
- Requires target control names to exist at boot.

**Integration role**
- Entry point loaded for the sound card; initializes common controls and delegates detailed routing to `HiFi.conf`.
- Bridges generic card init/remap logic with board-specific Qualcomm codec/macro init and use-case mapping.

**Risks**
- Boot volume defaults may be too low/high depending on hardware gain staging and user-space expectations.
- Missing include files or mismatched control names can break profile load at startup.
- Only `rx-macro` init is included here; TX-side init dependence is implicit via device-level includes in `HiFi.conf`.

**Study notes**
- Compare boot gains with codec datasheet/recommended safe startup levels.
- Review `/lib/ctl-remap.conf` impact on exposed mixer names versus those used in `HiFi.conf`.
- Validate whether additional init (e.g., TX macro global init) is required on this platform revision.

