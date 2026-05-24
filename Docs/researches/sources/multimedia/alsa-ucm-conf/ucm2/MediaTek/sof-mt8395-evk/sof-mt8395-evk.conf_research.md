# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/sof-mt8395-evk/sof-mt8395-evk.conf

Source group: `group-022979-216360abbc04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/sof-mt8395-evk/HiFi.conf`

### Purpose
Defines HiFi playback devices for the `sof-mt8395-evk` UCM profile, including conditional HDMI output and a headphone path.

### Important symbols / configuration
- `If.HDMI` + `Condition { Type ControlExists; Control "iface=CARD,name='HDMI Jack'" }`
  - Enables HDMI device config only when the kernel control exists.
- `SectionDevice."HDMI1"`
  - `EnableSequence`: `cset "name='HDMI_OUT_MUX' 1"`
  - `DisableSequence`: `cset "name='HDMI_OUT_MUX' 0"`
  - `Value`:
    - `PlaybackPriority 200`
    - `PlaybackPCM "hw:${CardId},5"`
    - `JackControl "HDMI Jack"`
- `SectionDevice."Headphones"`
  - `EnableSequence`: `cset "name='HP Mux' Audio Playback"`
  - `DisableSequence`: `cset "name='HP Mux' Open"`
  - `Value`:
    - `PlaybackPriority 400` (preferred over HDMI when both available)
    - `PlaybackChannels 2`
    - `PlaybackPCM "hw:${CardId},16"`
    - `JackControl "Headphone Jack"`

### Dependencies
- ALSA UCM2 parser (`Syntax 4` declared in top-level file).
- Availability of ALSA mixer controls: `HDMI Jack`, `HDMI_OUT_MUX`, `HP Mux`, `Headphone Jack`.
- Valid PCM device numbers (`5`, `16`) exposed by this card topology.

### Integration role
- Referenced by the use-case definition in `sof-mt8395-evk.conf` (`SectionUseCase."HiFi"`).
- Supplies runtime device selection/policy within the broader card boot defaults.

### Risks
- Numeric values for `HDMI_OUT_MUX` (`1`/`0`) assume stable control enum mapping.
- Hardcoded PCM indices may break if topology/driver enumerations change.
- Priority choice (`Headphones` > `HDMI`) may conflict with expected auto-routing behavior on some products.

### Study notes
- Compare with sibling MediaTek UCM profiles to verify whether mux values are numeric vs symbolic.
- Validate jack-control names against `amixer controls` on target hardware.
- Confirm whether `HP Mux Open` is intended “safe off” state or leaves route ambiguous.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/sof-mt8395-evk/sof-mt8395-evk.conf`

### Purpose
Top-level UCM card profile: declares syntax, binds the `HiFi` use case file, and applies boot-time mixer defaults for routing/gain/switch setup.

### Important symbols / configuration
- `Syntax 4`
- `SectionUseCase."HiFi"`:
  - `File "/MediaTek/sof-mt8395-evk/HiFi.conf"`
  - `Comment "Play high quality music"`
- `BootSequence [...]` sets initial state:
  - Output/input muxes: `HP Mux`, `LOL Mux`, `MISO0_MUX`, `MISO1_MUX`, `ADC_*_Mux`, `PGA_*_Mux`
  - Clocking/routing: `ETDM_OUT3_Clock_Source`
  - Display/DP path control: `HDMI_OUT_MUX`, `DPTX_OUT_MUX`
  - Gains: `Lineout Volume`, `Headset Volume`, `PGA1/2/3 Volume`
  - Multiple matrix switches: `Oxxx Iyyy Switch on`

### Dependencies
- Kernel SOF/ASoC controls matching all `cset` names.
- Stable control value enums (mix of symbolic values like `Connect` and numeric levels).
- Proper include path resolution for `/MediaTek/sof-mt8395-evk/HiFi.conf`.

### Integration role
- Entry point for this board/card’s UCM behavior.
- Establishes baseline hardware signal graph before a specific device in `HiFi.conf` is activated.
- Works with per-device `EnableSequence`/`DisableSequence` to finalize endpoint routing.

### Risks
- Large boot sequence is brittle: any renamed/removed control can fail profile initialization.
- Mixed semantic control values (`Connect` vs `1`) may reflect inconsistent driver expectations.
- Fixed volume defaults could be too loud/quiet across board revisions.
- Switch matrix assumptions (`Oxxx Iyyy`) are opaque and hard to audit without topology docs.

### Study notes
- Cross-check boot controls against the corresponding ASoC topology (`.tplg`) and codec datasheet.
- Verify whether `HDMI_OUT_MUX` is intentionally set to `Connect` at boot while runtime device uses `1/0`.
- Add a control-audit checklist (`amixer scontrols`/`ccontrols`) for bring-up validation.

