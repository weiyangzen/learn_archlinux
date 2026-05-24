# Research: sources/multimedia/alsa-ucm-conf/ucm2/Tegra/max98089/lge-x3-VoiceCall.conf

Source group: `group-023019-2a7202d5b153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/max98089/lge-x3-HiFi.conf`

**Purpose**
Defines HiFi playback/capture device behavior for LG X3-class Tegra + MAX98089, covering speaker/headphone output and internal/external mic input paths.

**Important symbols/configuration**
- `SectionDevice."Speaker"` / `"Headphones"`: mutually exclusive via `ConflictingDevice`.
- `EnableSequence`/`DisableSequence`: ALSA mixer toggles (`cset`) for endpoint and DAC->mixer routing.
- `PlaybackPCM "hw:${CardId}"`, `PlaybackChannels 2`.
- Playback priority: `Speaker=300`, `Headphones=100` (speaker preferred when resolving options).
- `JackControl "Headphone Jack"` for headphone path.
- `Mic1` (internal): enables both MIC1 and MIC2 ADC mixer paths plus `DAI1 ADC Filter fc=258/fs=16k`.
- `Mic2` (external jack): `Mic Jack Switch` + `INA1` ADC mixer path, with `JackControl "Mic Jack"`.

**Dependencies**
- UCM2/ALSA use-case engine and valid `${CardId}` expansion.
- Kernel codec controls must expose all referenced mixer names exactly.
- Jack detection controls for `"Headphone Jack"` and `"Mic Jack"`.

**Integration role**
Loaded by top-level `lge-x3.conf` as the `HiFi` use case; provides per-device routing blocks used by policy/session managers.

**Risks**
- Control-name mismatch breaks sequence application silently or partially.
- `Mic1` enabling both primary and secondary internal mics may increase noise/power use if not intended.
- Priority choices may select speaker over headphone unless jack policy overrides with `JackControl`.

**Study notes**
- Good example of UCM device conflict modeling and jack-aware endpoint declaration.
- Compare with Voice Call profile to see how endpoint set and priorities shift by scenario.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/max98089/lge-x3-VoiceCall.conf`

**Purpose**
Defines voice-call-specific routing: speaker vs earpiece playback plus internal mic capture path.

**Important symbols/configuration**
- `SectionDevice."Speaker"` conflicts with `"Earpiece"`.
- `Earpiece` uses `Receiver/Earpiece` switches and REC mixer DAC routes (`Left/Right REC Mixer ...`).
- Playback priorities inverted relative to HiFi intent: `Earpiece=200`, `Speaker=100` (earpiece preferred for calls).
- `Mic1` capture block mirrors internal dual-mic path and includes `DAI1 ADC Filter fc=258/fs=16k`.
- No external-mic (`Mic2`) section in this use case.

**Dependencies**
- Same ALSA/UCM infrastructure and control-name availability.
- Working receiver/earpiece mixer controls in codec driver.

**Integration role**
Loaded by `lge-x3.conf` as `SectionUseCase."Voice Call"`; supplies telephony-oriented endpoint defaults and capture chain.

**Risks**
- Missing `ConflictingDevice` on `Mic1` is fine here only because no `Mic2` exists in this file; adding one later requires explicit conflict handling.
- If REC mixer controls are absent or renamed, earpiece path will fail, degrading call audio routing.

**Study notes**
- Demonstrates use-case-specific priority tuning to influence automatic endpoint selection.
- Highlights that telephony profile can intentionally narrow available devices vs HiFi.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/max98089/lge-x3.conf`

**Purpose**
Top-level UCM profile for this hardware: sets baseline codec state and maps named use cases to sub-config files.

**Important symbols/configuration**
- `Syntax 4`: UCM syntax version requirement.
- `BootSequence`: initializes gains/boosts, filter mode, EQ off, disables major output/input switches, and pre-enables right speaker DAC mixer links.
- `SectionUseCase."HiFi"` -> `/Tegra/max98089/lge-x3-HiFi.conf`.
- `SectionUseCase."Voice Call"` -> `/Tegra/max98089/lge-x3-VoiceCall.conf`.

**Dependencies**
- Boot-time `cset` controls must exist and accept given values (`Volume`, `Filter Mode`, switches).
- Referenced use-case files must be present at declared paths.
- UCM loader must support syntax v4 semantics.

**Integration role**
Entry-point profile for the card; applies safe/default mixer baseline, then delegates runtime behavior to selected use-case file.

**Risks**
- Hardcoded gain defaults may not be optimal across hardware revisions (noise/clipping/low level).
- `DAI1 Filter Mode` forced to `Music` at boot may be suboptimal before a voice-call use case overrides behavior.
- Pre-enabling right speaker mixer DAC switches in boot state could be surprising if other controls assume fully off graph.

**Study notes**
- Read this file first when tracing behavior: it defines initial state and the use-case graph.
- Then inspect per-use-case files to understand dynamic routing and priority decisions.

