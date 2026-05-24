# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-wm5102/bytcr-wm5102.conf

Source group: `group-022950-200ea4c74919`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-wm5102/HiFi.conf`

### Purpose
Defines the `HiFi` verb behavior for Intel Baytrail-CR + WM5102 in ALSA UCM2: base enable/disable sequencing plus conditional routing for speaker, headphones, internal mic, and headset mic variants.

### Important symbols / configuration
- `SectionVerb.Value.TQ "HiFi"`: declares this verb’s user-facing quality/name.
- `Include.e.File "/codecs/wm5102/EnableSeq.conf"`: always pulls codec enable sequence.
- `If.Controls` with `Type ControlExists` on `"media0_in Gain 0 Switch"`:
  - If present, injects platform enable/disable sequences:
    - `Include.pe.File "/platforms/bytcr/PlatformEnableSeq.conf"` with `Before.EnableSequence "0"` (ordering override).
    - `Include.pd.File "/platforms/bytcr/PlatformDisableSeq.conf"`.
- `If.spk` on `${CardComponents}` needle `cfg-spk:hpout2`:
  - true: `HPOut2-Speaker.conf`
  - false: `Speaker.conf`
- `Include.hp.File "/codecs/wm5102/HeadPhones.conf"`: headphones always included.
- `If.intmic` on `cfg-intmic:in1l`:
  - true: `IN1-InternalMic.conf`
  - false: `IN3-InternalMic.conf`
- `If.hsmic` on `cfg-hsmic:in2l`:
  - true: `IN2-HeadsetMic.conf`
  - false: `IN1-HeadsetMic.conf`

### Dependencies
Relies on multiple external UCM fragments under:
- `/codecs/wm5102/*`
- `/platforms/bytcr/*`
Also depends on runtime ALSA metadata:
- `${CardComponents}`
- mixer/control namespace for `ControlExists`.

### Integration role
Acts as the main composition point for this board profile’s HiFi path, selecting hardware-specific subpaths at runtime based on card component strings and control availability.

### Risks
- Fragile string matching in `${CardComponents}` (`cfg-*` needles) can misroute if component naming changes.
- `ControlExists` gate may skip platform sequencing on kernels/cards exposing different control names.
- Sequence ordering (`Before.EnableSequence "0"`) is sensitive; wrong order can break bring-up/pop suppression.

### Study notes
Trace included fragment files to understand actual mixer settings and DAPM path toggles. Validate against `amixer controls` and card component strings on target hardware.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-wm5102/bytcr-wm5102.conf`

### Purpose
Top-level UCM profile entry for this card; exposes one use case (`HiFi`) and maps it to the detailed verb file.

### Important symbols / configuration
- `Syntax 3`: uses UCM syntax version 3.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/bytcr-wm5102/HiFi.conf"`
  - `Comment "Play HiFi quality Music"`

### Dependencies
Depends directly on `HiFi.conf` and, transitively, all includes referenced there.

### Integration role
Registration/dispatch layer: this is the file UCM loader reads to discover available use cases for `bytcr-wm5102`.

### Risks
Minimal logic here; main failure mode is wrong path/syntax causing the HiFi use case to be undiscoverable.

### Study notes
Use this as the entrypoint when mapping UCM load flow: profile file → use case → verb file → included codec/platform fragments.

