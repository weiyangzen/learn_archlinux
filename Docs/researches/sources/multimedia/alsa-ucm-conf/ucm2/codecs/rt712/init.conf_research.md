# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt712/init.conf

Source group: `group-023097-44438ae086db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt712/init.conf`

**Purpose**
- Defines RT712 codec initialization controls for ALSA UCM2 bring-up.
- Applies baseline playback/capture mixer state at boot, then conditionally applies extra mic-path setup for RT712-VB/SDCA variants with DMIC integration.

**Important symbols / configuration**
- `BootSequence [...]` (always run):
  - `rt712 FU05 Playback Volume` -> `87`
  - `rt712 ADC 23 Mux` -> `MIC2`
  - `rt712 FU0F Capture Volume` -> `57`
  - `rt712 FU0F Capture Switch` -> `1` (enable)
- `If.rt712vb_init` conditional block:
  - `Condition.Type RegexMatch`
  - `Condition.Regex "(rt712(-sdca)?)"`
  - `Condition.String "${var:MultiMicShadow}"`
- `True.BootSequence [...]` (only when condition matches):
  - Enables additional capture function unit `FU1E` (`Switch=1`, `Volume=47`)
  - Routes ADC muxes:
    - `rt712 ADC 0A Mux` -> `DMIC1`
    - `rt712 ADC 0B Mux` -> `DMIC2`

**Dependencies**
- ALSA UCM2 parser/executor (supports `BootSequence`, `If`, `RegexMatch`, variable interpolation).
- Kernel/driver-exposed mixer controls matching exact `cset` names.
- Runtime variable `${var:MultiMicShadow}` set by higher-level UCM/profile logic.

**Integration role**
- Acts as codec-local init layer under `ucm2/codecs/rt712/`.
- Provides deterministic default gain/routing before higher-level verb/device profiles refine policy.
- Conditional path bridges base RT712 config with integrated-DMIC hardware variants.

**Risks**
- Hardcoded gain values (`87/57/47`) may cause clipping, low SNR, or inconsistent user volume across boards.
- Strict control-name matching is brittle across driver/control renames.
- Regex gates on `MultiMicShadow`; if variable is unset/mis-set, DMIC init may be skipped unexpectedly.
- Mux defaults (`MIC2`, `DMIC1/2`) assume wiring consistency; wrong board mapping can break capture path.

**Study notes**
- FU/ADC numeric suffixes (`FU05`, `FU0F`, `ADC 23`, etc.) are vendor-topology specific; map them against RT712 topology docs when debugging.
- Confirm where `MultiMicShadow` is assigned to understand when conditional DMIC path activates.
- For board bring-up, validate with `amixer`/`alsactl` after UCM init to ensure all referenced controls exist and latch expected values.

