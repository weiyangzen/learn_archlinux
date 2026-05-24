# Research: sources/multimedia/alsa-ucm-conf/ucm2/Tegra/max98090/HiFi.conf

Source group: `group-023020-260557a745ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/max98090/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb behavior for a Tegra + MAX98090 card: default-safe mute state, playback/capture devices, and per-device enable/disable mixer actions.

**Important symbols / configuration**
- `SectionVerb.EnableSequence`: forces initial off state for `Speakers`, `Headphones`, `Mic Jack`, `Int Mic`.
- `SectionDevice."Speaker"`:
  - Conflicts with `Headphones`.
  - Toggles `Speakers Switch`.
  - `PlaybackPCM "hw:${CardId}"`, `PlaybackVolume "Speaker Volume"`, priority `100`.
- `SectionDevice."Headphones"`:
  - Conflicts with `Speaker`.
  - Toggles `Headphones Switch`.
  - `PlaybackVolume "Headphone Volume"`, `JackControl "Headphone Jack"`.
- `SectionDevice."Mic"` (internal mic):
  - Enables `Int Mic Switch` and sets `DMIC Mux` to `DMIC`.
  - Capture settings: PCM on card, `CaptureChannels 2`, `CaptureVolume "MIC2 Volume"`.
- `SectionDevice."Headset"` (external mic):
  - Conflicts with `Mic`.
  - Enables `Mic Jack Switch` and sets `DMIC Mux` to `ADC`.
  - `JackControl "Mic Jack"` and capture priority `100`.

**Dependencies**
- ALSA UCM2 parser and semantics (`SectionVerb`, `SectionDevice`, `Value`, sequences).
- Exact ALSA kcontrol names exposed by the MAX98090/Tegra machine driver (`cset "name='...'"`).
- Runtime jack detection controls (`Headphone Jack`, `Mic Jack`) from kernel/driver support.

**Integration role**
This file is the per-use-case routing policy consumed via top-level `max98090.conf` (`SectionUseCase."HiFi"`). It controls user-visible device selection and mutual exclusion between output/input paths.

**Risks**
- Control-name coupling is strict; any kernel control rename breaks routing.
- `DMIC Mux` transitions are split across `Mic`/`Headset`; bad sequencing could select wrong input source.
- `CaptureChannels 2` may mismatch real internal mic topology on some boards.
- Minor syntax-style inconsistency (`Comment "Internal Microphone"` vs `Comment = ...`) could be confusing for maintainers.

**Study notes**
- Good example of UCM conflict modeling (`ConflictingDevice`) and jack-aware endpoint declaration (`JackControl`).
- Demonstrates a clean separation between playback endpoint switching and capture source muxing.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/max98090/max98090.conf`

**Purpose**
Top-level UCM profile entry for the card (“Nyan internal card”): sets syntax version, registers the `HiFi` use case file, and applies a comprehensive boot-time mixer baseline.

**Important symbols / configuration**
- `Syntax 2`: UCM2 format.
- `SectionUseCase."HiFi"`:
  - `File "/Tegra/max98090/HiFi.conf"`.
  - Default comment label.
- `BootSequence` initializes codec path state:
  - Enables DAC-to-speaker/headphone mixer links.
  - Disables EQ/biquad processing blocks.
  - Sets `Filter Mode Music`.
  - Configures capture chain (`DMIC Mux`, `MIC2 Mux`, ADC mixer switches, mic/ADC gains).
  - Applies DC blocking for record/playback.
  - Leaves endpoint master switches (`Headphones Switch`, `Speakers Switch`) off at end.

**Dependencies**
- Loaded by ALSA UCM manager for this card profile.
- Relies on MAX98090 control map being present and matching names exactly.
- Depends on the referenced `HiFi.conf` path resolving correctly inside UCM directory layout.

**Integration role**
Acts as entrypoint profile and hardware baseline. `BootSequence` establishes stable codec defaults before per-device actions from `HiFi.conf` are invoked.

**Risks**
- Repeated controls in `BootSequence` (some speaker/headphone mixer enables appear twice) increase maintenance drift risk.
- Fixed gain values (`MIC2 Volume`, ADC boost/volume) may not be optimal across all board revisions/noise environments.
- If `BootSequence` and `HiFi.conf` assumptions diverge (e.g., default mux state), endpoint behavior can become non-intuitive.

**Study notes**
- Useful reference for how board profiles combine a static boot baseline with dynamic use-case device switching.
- The final “switch off” for speakers/headphones suggests intentional safe default despite upstream path enables.

