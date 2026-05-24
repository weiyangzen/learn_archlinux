# Research: sources/multimedia/alsa-ucm-conf/ucm2/Tegra/alc5632/Record.conf

Source group: `group-023018-ffa3871aa283`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `HiFi.conf` (Tegra/alc5632)

**Purpose**
- Defines the `HiFi` UCM verb for playback-focused routing on ALC5632: default internal speaker path plus optional headset output path.

**Important symbols/configuration**
- `SectionVerb.EnableSequence` enables speaker playback chain:
  - `Speaker Playback Switch`
  - `Int Spk Switch`
  - `Speaker Mix DAC2SPK Playback Switch`
- `SectionVerb.DisableSequence` cleanly disables that same chain.
- `SectionDevice."Headset"` overrides routing when 3.5mm headset is selected:
  - Disables internal speaker (`Int Spk Switch off`)
  - Enables headphone path (`Headphone Playback Switch`, `HPL Mix DACL2HP...`, `HPR Mix DACR2HP...`)
- `Value` block:
  - `PlaybackPriority 100`
  - `PlaybackPCM "hw:${CardId}"`

**Dependencies**
- ALSA UCM2 parser (`Syntax 2` inherited from top-level file).
- Kernel mixer controls must expose these exact `cset` names.
- `${CardId}` substitution provided by UCM runtime.

**Integration role**
- Loaded by `SectionUseCase."HiFi"` in `alc5632.conf`; acts as the use-case-specific playback policy layered on top of boot defaults.

**Risks**
- Hardcoded mixer control names are fragile across codec driver/control-name changes.
- Headset behavior only controls output path here; no mic routing in this file.

**Study notes**
- Compare with `Record.conf` to understand how capture routing is intentionally separated from pure playback use case.


## `Record.conf` (Tegra/alc5632)

**Purpose**
- Defines `Record` use case for simultaneous playback/capture, with default internal speaker + DMIC capture and headset override behavior.

**Important symbols/configuration**
- `SectionVerb.EnableSequence` enables:
  - Same speaker playback chain as `HiFi`
  - DMIC capture chain: `DMICL Mix DMICL2ADC...`, `DMIC En...`, `DMIC PreFilter...`
- `SectionVerb.DisableSequence` disables the same controls.
- `SectionDevice."Headset"`:
  - Disables internal speaker and internal mic (`DMIC En ... off`)
  - Enables headphone playback path
  - Enables external mic path (`Left Capture Mix MIC12REC_L Capture Switch on`)
- `Value` block:
  - `CapturePriority 100`
  - `CapturePCM "hw:${CardId}"`

**Dependencies**
- Same ALSA UCM control-name dependency as above.
- Requires both playback and capture mixer paths to exist in codec driver.

**Integration role**
- Loaded by `SectionUseCase."Record"` in `alc5632.conf`; supplies capture-capable routing/policy.

**Risks**
- In `SectionDevice."Headset".DisableSequence`, external mic line is set to `on` (not `off`), which appears inconsistent with disable semantics and may leave headset-mic routing active.
- Comment typo `# External min` suggests possible maintenance quality issues.
- As with all `cset` scripts, silent breakage possible if controls are renamed upstream.

**Study notes**
- High-value validation target: verify headset disable transition state (especially MIC12REC_L switch) on real hardware or with `amixer contents` snapshots before/after.


## `alc5632.conf` (Tegra/alc5632)

**Purpose**
- Top-level UCM profile for PAZ00/ALC5632: sets syntax, boot-time mixer baseline, and maps use cases (`HiFi`, `Record`) to subordinate files.

**Important symbols/configuration**
- `Syntax 2` indicates UCM2 format.
- `BootSequence` initializes global defaults:
  - Master/headphone/speaker volumes and switches
  - Output mux settings (`SpeakerOut Mux`, `SpeakerOut N Mux`, `AB-D Amp Mux`, headphone muxes)
  - DMIC and record gain defaults
  - “Fix external mic record volumes” block zeroes multiple mic/rec gains (includes second `Rec Capture Volume` set to `0`, overriding earlier `24`)
  - Enables internal speaker and DMIC paths by default
- `SectionUseCase."HiFi"` -> `/Tegra/alc5632/HiFi.conf`
- `SectionUseCase."Record"` -> `/Tegra/alc5632/Record.conf`

**Dependencies**
- Depends on included use-case files and all referenced mixer controls existing on this codec/machine combo.
- Depends on UCM include path resolution for absolute-style UCM paths.

**Integration role**
- Entry-point machine profile binding platform (`PAZ00`) to verb-specific routing files; establishes baseline state on card boot/open.

**Risks**
- Conflicting/overridden `Rec Capture Volume` assignments in boot sequence may be intentional but are easy to misread and regress.
- Boot defaults force speaker+DMIC on, which may have power/privacy implications if not later overridden by policy.
- Tight coupling to exact control names/mux enumerations.

**Study notes**
- Treat `BootSequence` as hardware bring-up baseline; use-case files should be read as incremental policy overlays.
- Trace state transitions across Boot -> `HiFi`/`Record` -> `Headset` device enable/disable to confirm no lingering route bits.

