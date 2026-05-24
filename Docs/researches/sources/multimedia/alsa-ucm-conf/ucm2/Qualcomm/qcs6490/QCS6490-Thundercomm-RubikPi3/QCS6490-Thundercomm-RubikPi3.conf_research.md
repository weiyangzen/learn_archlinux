# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-Thundercomm-RubikPi3/QCS6490-Thundercomm-RubikPi3.conf

Source group: `group-022998-59e4eed6eb72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-Thundercomm-RubikPi3/HiFi.conf`

**Purpose**
- Defines the `HiFi` verb behavior and concrete audio devices (HDMI, Headphones, Mic) for the RubikPi3 UCM profile.
- Encodes mixer routing setup/teardown plus per-device PCM/mixer/jack settings.

**Important symbols / configuration**
- `SectionVerb`:
  - `Value.TQ "HiFi"`: labels this verb/profile.
  - `EnableSequence`/`DisableSequence` toggle MI2S ↔ MultiMedia paths via `cset`:
    - `PRIMARY_MI2S_RX Audio Mixer MultiMedia1`
    - `QUATERNARY_MI2S_RX Audio Mixer MultiMedia2`
    - `MultiMedia3 Mixer PRIMARY_MI2S_TX`
- `SectionDevice."HDMI"`:
  - Playback-only, priority `100`.
  - `PlaybackPCM "hw:${CardId},1"`, format forced to `S32_LE`.
- `SectionDevice."Headphones"`:
  - Playback priority `200` (higher than HDMI).
  - `PlaybackPCM "hw:${CardId},0"`, mixer elem `HP Digital`, jack control `Headset Jack`.
  - Enable volume init:
    - `Headphone Playback Volume` = `2`
    - `DAC Playback Volume` = `192`
- `SectionDevice."Mic"`:
  - Capture priority `100`.
  - `CapturePCM "hw:${CardId},2"`, jack control `Headset Jack`.

**Dependencies**
- ALSA UCM2 parser and control layer (`cset` names must match kernel/SoC control names exactly).
- `${CardId}` substitution from ALSA/UCM runtime card context.
- Underlying Qualcomm audio topology exposing MI2S/MultiMedia controls and device indices `0/1/2`.

**Integration role**
- Acts as the operative use-case file selected by the top-level board config.
- Connects user-visible endpoints (HDMI, headset out, headset mic) to board-specific DSP/DAI routes.

**Risks**
- Hardcoded control names are brittle across kernel/audio-topology changes.
- Fixed volume values may be suboptimal or unsafe across hardware revisions.
- Static `PlaybackFormat "S32_LE"` may fail if the HDMI path does not support that format in some stacks.
- Priority ordering may cause automatic route selection surprises (Headphones preferred over HDMI).

**Study notes**
- Verify control existence with `amixer controls` and names with `amixer cget/cset`.
- Validate PCM device indices with `aplay -l` / `arecord -l`.
- Confirm whether `Headset Jack` should gate both headphone and mic simultaneously for this board behavior.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/qcs6490/QCS6490-Thundercomm-RubikPi3/QCS6490-Thundercomm-RubikPi3.conf`

**Purpose**
- Top-level UCM card profile entry for the RubikPi3 board.
- Declares available use case(s) and pulls shared library includes.

**Important symbols / configuration**
- `Syntax 4`: requires UCM syntax v4 parsing.
- `SectionUseCase."HiFi"`:
  - Points to `/Qualcomm/qcs6490/QCS6490-Thundercomm-RubikPi3/HiFi.conf`.
  - Comment indicates music-oriented quality profile.
- Shared includes:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`

**Dependencies**
- Relies on UCM loader path resolution for absolute-style UCM paths.
- Depends on common lib snippets (`card-init.conf`, `ctl-remap.conf`) being present in installed `alsa-ucm-conf`.
- Depends on `HiFi.conf` existing at the specified relative UCM tree location.

**Integration role**
- Entry point that ALSA UCM resolves for this card; it binds board identity to verb definitions.
- Centralizes reuse of generic initialization and control-remap logic while delegating route/device details to `HiFi.conf`.

**Risks**
- Path mismatch or packaging layout differences will break use-case loading.
- If shared includes change semantics upstream, board behavior can shift without local file edits.
- Only one use case is declared; limited mode flexibility unless additional verbs are added later.

**Study notes**
- Check runtime selection via `alsaucm -c <card> list _verbs` and `set _verb HiFi`.
- Inspect included library files to understand implicit init/remap side effects not visible in this file.

