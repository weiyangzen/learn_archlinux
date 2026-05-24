# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/gx-sound-card/LIBRETECH-CC.conf

Source group: `group-023160-9e56a0c76d80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/gx-sound-card/GXL-P241.conf`

**Purpose**
- ALSA UCM2 card profile for an Amlogic S805X P241-class board.
- Defines the `HiFi` use case and initializes codec/routing mixer state at boot.

**Important symbols / configuration**
- `Syntax 3`: UCM grammar version requirement.
- `SectionUseCase."HiFi"` → includes `/Amlogic/p241/p241-HiFi.conf` with music playback intent.
- `FixedBootSequence`:
  - `AIU SPDIF SRC SEL = SPDIF` (locks SPDIF source selection early).
- `BootSequence`:
  - Sets ACODEC I2S lane (`AIU ACODEC I2S Lane Select = 0`), stereo mode, playback volume `80%`,
  - Enables fast ramping and mute/unmute ramp switches,
  - Maps DAC channels (`Right DAC Sel = Right`, `Left DAC Sel = Left`).
- `SectionDefaults` (safe idle):
  - Disables playback switch/output enable and disables AIU source routes (`AIU ACODEC SRC`, `AIU HDMI CTRL SRC`).

**Dependencies**
- External include file: `/Amlogic/p241/p241-HiFi.conf`.
- Kernel/ASoC controls must expose exact mixer control names used in `cset`.

**Integration role**
- Board-level entry in `gx-sound-card` UCM tree; selected by card/board naming and used by ALSA use-case manager to bring up playback paths predictably.

**Risks**
- Hard-coded control names are fragile across kernel driver/control renames.
- Fixed `80%` startup volume may be too loud for some outputs.
- Defaults explicitly disable routes; if higher-layer policy fails to activate use case, audio appears “broken.”

**Study notes**
- File is effectively a routing/policy shim; real path logic likely lives in included `p241-HiFi.conf`.
- Compare with sibling board profiles for control-name drift and volume/ramp policy differences.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/gx-sound-card/LIBRETECH-CC.conf`

**Purpose**
- UCM2 profile for Libretech-CC board variant, reusing the same Amlogic P241 HiFi configuration pattern.

**Important symbols / configuration**
- Same structure and values as `GXL-P241.conf`:
  - `Syntax 3`
  - `SectionUseCase."HiFi"` including `/Amlogic/p241/p241-HiFi.conf`
  - `FixedBootSequence`: `AIU SPDIF SRC SEL = SPDIF`
  - `BootSequence`: I2S lane 0, stereo, 80% volume, fast/ramped codec behavior, L/R DAC mapping
  - `SectionDefaults`: playback/output/source paths disabled by default

**Dependencies**
- Same include dependency (`/Amlogic/p241/p241-HiFi.conf`).
- Same dependency on matching ALSA mixer control names in the active ASoC driver stack.

**Integration role**
- Board alias/config specialization under `gx-sound-card`; likely mapped by machine/card name so Libretech-CC gets correct boot/default audio policy.

**Risks**
- Duplication with `GXL-P241.conf` increases maintenance burden and risk of divergence if one is patched later.
- Same startup-volume and control-name fragility concerns.

**Study notes**
- Since content is identical, candidate for deduplication via shared include/templating if UCM structure permits.
- Verify whether only filename/card matching differs; if so, synchronization checks are important in future updates.

