# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_da7219/Google-Coral-rev2.conf

Source group: `group-023136-cc3ce67bdb5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_da7219/Google-Atlas-1.0.conf`

**Purpose**
- UCM2 machine profile entry for a Google Atlas variant using Intel AVS + DA7219 codec path.
- Declares a single `HiFi` use case and applies a boot-time mixer/control initialization sequence.

**Important symbols / configuration**
- `Syntax 6`: Uses UCM syntax version 6.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/avs/avs_da7219/avs_da7219-HiFi.conf"` delegates detailed HiFi routing/device behavior to shared include.
  - User-facing comment: `"Play HiFi quality Music"`.
- `BootSequence [ ... ]` key controls:
  - Disables jack/mic switches initially (`Headphone Jack Switch`, `Headset Mic Switch`).
  - Sets playback/capture digital volumes and enables digital switches.
  - Output path mux/routing: `Out DACL/R Mux`, filter mixer switches, stereo mixer switches.
  - Input path setup: `Mic Volume`, `Mixin Volume/Switch`, `Mixer In Mic Switch`, routes `Out DAIL/DAIR Mux` to `ADC`.
  - `Gain Ramp Rate 1` for gain transition behavior.

**Dependencies**
- Hard dependency on shared UCM include: `/Intel/avs/avs_da7219/avs_da7219-HiFi.conf`.
- Depends on ALSA control names matching exactly what kernel/codec exposes for this board.

**Integration role**
- Board-specific top-level glue file: maps board ID to common AVS+DA7219 HiFi profile and baseline codec state.
- Likely selected by UCM device matching for this hardware SKU.

**Risks**
- Fragile against control-name drift in driver updates (string-matched `cset` names).
- Fixed volume values (`111`, `5`, `10`) may be safe defaults on this board but could cause level mismatch if reused elsewhere.
- Boot-time forced states can conflict with alternate policy expectations (jack detect, capture path defaults).

**Study notes**
- Compare with included `avs_da7219-HiFi.conf` to understand full device graph and PCM/device mappings.
- Verify whether `Out DAIL/DAIR Mux = ADC` is intentional loop/routing requirement for this platform.
- Useful reference for how Chromebook-style board overlays keep per-board files thin and rely on shared includes.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_da7219/Google-Coral-rev2.conf`

**Purpose**
- UCM2 board profile for Google Coral rev2 on the same Intel AVS + DA7219 audio stack.
- Provides HiFi use-case binding plus identical boot mixer initialization pattern.

**Important symbols / configuration**
- `Syntax 6`.
- `SectionUseCase."HiFi"` includes the same shared file:
  - `/Intel/avs/avs_da7219/avs_da7219-HiFi.conf`
- `BootSequence` contents are effectively the same as Atlas file:
  - Initial switch disables, playback/capture digital setup, output filter/stereo routing, mic/mixin input enablement, ADC muxing, gain ramp.

**Dependencies**
- Same shared include dependency and same reliance on exact ALSA control namespace.
- Implicit dependency on machine driver exposing DA7219 controls with these names.

**Integration role**
- Coral rev2 board selector file pointing into a common AVS DA7219 use-case implementation.
- Suggests multiple Google boards share one audio topology with only board-name-level UCM entries.

**Risks**
- Duplication risk: identical boot sequence across files can drift if one is edited later.
- Same control-name brittleness and fixed gain/value assumptions as Atlas config.

**Study notes**
- Candidate for deduplication if UCM framework/layout permits a shared board alias/template.
- Confirm whether any Coral-specific quirks exist elsewhere; this file itself does not express revision-specific differences.

