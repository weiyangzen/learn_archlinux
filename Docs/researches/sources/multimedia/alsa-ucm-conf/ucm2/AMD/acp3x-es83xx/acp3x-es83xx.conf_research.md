# Research: sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-es83xx/acp3x-es83xx.conf

Source group: `group-022921-837d301bfd17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-es83xx/HiFi.conf`

### Purpose
Defines the `HiFi` UCM verb’s runtime device behavior for an AMD ACP3x + ES83xx codec setup: speaker/headphone playback routing and microphone capture paths (headset mic + optional digital mic).

### Important symbols / configuration
- `SectionVerb.EnableSequence`: runs `disdevall ""` to disable all devices before enabling selected ones.
- `If.dmic`:
  - Condition checks whether `${var:DeviceDmic}` is empty.
  - If **not** empty, creates `SectionDevice."Mic"` for digital mic capture.
  - `Mic` uses `CapturePCM "hw:${CardId},${var:DeviceDmic}"`, `CaptureChannels 2`, `CapturePriority 100`.
- `SectionDevice."Speaker"`:
  - Conflicts with `Headphones`.
  - Toggles `Speaker Switch` on enable/disable.
  - Playback via `hw:${CardId}`, mixer/master on `"Headphone Mixer"` and `"DAC"`.
- `SectionDevice."Headphones"`:
  - Conflicts with `Speaker`.
  - Higher `PlaybackPriority 300`.
  - Uses jack detection `JackControl "Headphone Jack"` and `JackHWMute "Speaker"`.
- `SectionDevice."Headset"` (mic):
  - Programs input mux/switches (`Differential Mux`, `Headset Mic Switch`, `Digital Mic Mux`, `Internal Mic Switch`).
  - `CapturePriority 300`, `CapturePCM "hw:${CardId}"`, jack control `Headset Mic Jack`.

### Dependencies
- ALSA UCM2 syntax/semantics (`SectionDevice`, `EnableSequence`, conditionals).
- Mixer controls exposed by kernel codec driver (all `cset "name='...'"` strings must exist).
- Variables from parent config: `${CardId}`, `${var:DeviceDmic}`.

### Integration role
Acts as the use-case device map loaded by `SectionUseCase."HiFi"` in the parent `acp3x-es83xx.conf`. It is the per-profile policy layer deciding which PCM/mixer/jack behaviors apply for each logical endpoint.

### Risks
- Control-name fragility: any mismatch in mixer control names breaks routing silently or partially.
- Potential oddity in `Headset.DisableSequence`: sets `'Headset Mic Switch' on` (not off), which may be intentional but is easy to misread/maintain incorrectly.
- Priority interactions (`Headphones`/`Headset` at 300 vs speaker/dmic at 100) can affect auto-selection behavior in higher layers.

### Study notes
- Key design point: ES8316 HP amp is shared/muxed between speaker and headphones, hence conflicting playback devices and shared mixer elements.
- Digital mic support is dynamically conditional, avoiding invalid devices on hardware lacking DMIC PCM.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-es83xx/acp3x-es83xx.conf`

### Purpose
Top-level UCM profile for this card: declares syntax version, discovers optional DMIC PCM, applies boot-time mixer initialization, and registers the `HiFi` use case file.

### Important symbols / configuration
- `Syntax 6`: selects UCM syntax level.
- `Define.DeviceDmic`:
  - `"$${find-device:type=pcm,stream=capture,field=id,regex='dmic'}"`
  - Captures DMIC PCM id for downstream conditional use.
- `BootSequence` initializes codec state:
  - Enables headphone mixer DAC paths (left/right switches).
  - Sets `Digital Mic Mux` to `0` (“dmic disable” comment indicates this value preserves headset mic behavior).
  - Sets playback volumes (`Headphone Playback`, `Headphone Mixer`, `DAC Playback`).
  - Sets DAC source mux (`DAC Source Mux` = 0).
  - Disables `ALC Capture Switch`.
  - Sets `ADC Capture Volume`.
- `SectionUseCase."HiFi"` includes `/AMD/acp3x-es83xx/HiFi.conf`.

### Dependencies
- ALSA UCM2 parser with `find-device` support.
- Kernel control interface exposing all named mixer controls.
- Relative UCM include path correctness for `HiFi.conf`.

### Integration role
Entry point for this machine profile under `ucm2/AMD/acp3x-es83xx`: prepares hardware defaults at boot and delegates endpoint-specific behavior to the `HiFi` use case file.

### Risks
- Boot defaults are opinionated (e.g., `DAC Playback Volume 70%`, `ADC 70%`); may not suit all devices/noise conditions.
- `Digital Mic Mux` numeric value relies on stable enum ordering in driver controls.
- `find-device` regex `'dmic'` depends on PCM id naming conventions.

### Study notes
- Clear split of concerns: this file handles discovery + baseline mixer state; `HiFi.conf` handles per-device activation logic.
- Comments document non-obvious codec behavior (DMIC mux side effects), useful for future maintenance.

