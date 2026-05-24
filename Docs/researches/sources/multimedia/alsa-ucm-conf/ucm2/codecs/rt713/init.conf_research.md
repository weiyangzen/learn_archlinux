# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt713/init.conf

Source group: `group-023099-074455774ee0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt713/init.conf`

**Purpose**
- Defines RT713 codec initialization controls for ALSA UCM2 startup, focused on playback gain, capture routing, and mic-capture enablement.
- Adds a conditional path for an RT713 variant (`rt713` + `MultiMicShadow`) with integrated DMIC routing.
- Attaches a mic LED behavior to a capture switch control.

**Important symbols / configuration**
- `BootSequence` (always applied):
  - `rt713 FU05 Playback Volume` = `87`
  - `rt713 ADC 23 Mux` = `MIC2`
  - `rt713 FU0F Capture Volume` = `57`
  - `rt713 FU0F Capture Switch` = `1`
- `If.rt713vb_init`:
  - Condition: `String1 "rt713"` equals `${var:MultiMicShadow}`.
  - `True.BootSequence` (variant path):
    - `rt713 FU1E Capture Switch` = `1`
    - `rt713 FU1E Capture Volume` = `47`
    - `rt713 ADC 0A Mux` = `DMIC1`
    - `rt713 ADC 0B Mux` = `DMIC2`
- `Macro`:
  - `SetLED` for `LED="mic"`, `Action="attach"`, bound to `CtlId="rt713 FU1E Capture Switch"`.

**Dependencies**
- ALSA UCM2 interpreter and `cset` control application support.
- Kernel/codec driver must expose all named mixer controls exactly as referenced.
- `MultiMicShadow` variable must be provided by surrounding UCM topology/config context for conditional branch activation.
- LED macro support in the broader UCM environment.

**Integration role**
- Serves as codec-specific init fragment under `ucm2/codecs/rt713`, likely included during card/profile initialization.
- Establishes baseline analog mic path, and conditionally enables digital mic path for RT713-VB-like setups.
- Connects capture state to user-facing mic LED behavior.

**Risks**
- Hardcoded numeric gains (`87`, `57`, `47`) may be platform-sensitive (clipping/noise/low level if mismatched hardware tuning).
- String-based condition is brittle; wrong `MultiMicShadow` value prevents DMIC init path.
- Control-name drift across driver versions can break init silently or at boot-time apply.
- LED binding targets `FU1E` switch only; non-variant path using `FU0F` may not reflect mic activity via LED.

**Study notes**
- Verify where `${var:MultiMicShadow}` is set and which boards set it to `rt713`.
- Cross-check RT713 control map (`FU05`, `FU0F`, `FU1E`, `ADC 0A/0B/23`) against current driver exports.
- Compare with sibling codec `init.conf` files to confirm expected gain scale conventions and LED attachment patterns.

