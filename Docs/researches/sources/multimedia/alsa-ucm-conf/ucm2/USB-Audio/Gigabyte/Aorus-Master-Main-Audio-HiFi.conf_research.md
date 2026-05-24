# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Gigabyte/Aorus-Master-Main-Audio-HiFi.conf

Source group: `group-023036-c17a0fffaa40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Gigabyte/Aorus-Master-Main-Audio-HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM device map for Gigabyte Aorus Master USB-audio-related endpoints: speaker, front headphones, SPDIF out, line-in, rear mic, front mic.

**Important symbols / configuration**
- `Define.SecondaryCardId "$${find-card:field=name,return=id,regex='Aorus Master Front Headphone'}"`
  - Dynamically resolves a second ALSA card id for front-headphone output.
- `SectionDevice."Speaker"`
  - `PlaybackChannels 8`, `PlaybackPriority 200`, `PlaybackPCM "hw:${CardId}"`, jack/mixer binding to line-out.
- `SectionDevice."Headphones"`
  - Higher priority (`300`) than speakers.
  - Routes playback and jack detection to `hw:${var:SecondaryCardId}`.
- `SectionDevice."SPDIF"`
  - Lower playback priority (`100`), PCM on subdevice `hw:${CardId},1`.
- Capture devices:
  - `Line` (`CapturePriority 100`, `hw:${CardId}`)
  - `Mic1` (`200`, `hw:${CardId},1`)
  - `Mic2` (`300`, `hw:${CardId},2`)
- Jack and mixer keys used throughout: `JackControl`, `JackCTL`, `PlaybackMixerElem`, `CaptureMixerElem`.

**Dependencies**
- ALSA UCM2 parser/features (`Define`, `find-card`, `SectionDevice`, variable expansion).
- Kernel/driver-exposed card naming must match regex target `Aorus Master Front Headphone`.
- Mixer and jack control names must exist exactly as referenced (e.g., `Line Out Jack`, `Front Mic Jack`).

**Integration role**
- This is the concrete per-device routing/policy file loaded by the parent use-case file.
- Priority values guide endpoint selection when multiple playback/capture routes are available.

**Risks**
- Card-name regex fragility: if device naming differs, `SecondaryCardId` may fail and front-headphone path breaks.
- Typo/variant mismatch risk between `JackControl` and `JackCTL` usage depending on parser expectations.
- Hardcoded subdevice indices (`,1`, `,2`) can break on firmware/driver topology changes.
- Commented-out `PlaybackMixerElem "IEC958"` implies potential incomplete SPDIF mixer handling.

**Study notes**
- Good example of split-output architecture where front headphones are modeled as a separate ALSA card.
- Priority layering suggests intended UX: front headphone preferred over speakers, SPDIF as fallback/special route.
- Validate against actual `amixer`/`aplay -l` control and device names when troubleshooting.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Gigabyte/Aorus-Master-Main-Audio.conf`

**Purpose**
- Top-level UCM profile entry for this Gigabyte audio target; declares a single `HiFi` use case.

**Important symbols / configuration**
- `Comment "Gigabyte Aorus Integrated Audio"`
- `SectionUseCase."HiFi"` with:
  - `File "/USB-Audio/Gigabyte/Aorus-Master-Main-Audio-HiFi.conf"`
  - `Comment "Default Alsa Profile"`

**Dependencies**
- Depends directly on the referenced `...-HiFi.conf` file path being present and loadable.
- Relies on ALSA UCM use-case loading conventions.

**Integration role**
- Acts as the entry point ALSA UCM uses to discover and load the detailed device-routing config.
- Keeps product identity/use-case declaration separate from low-level device sections.

**Risks**
- If the referenced file path changes or packaging omits it, the profile becomes unusable.
- Only one use case is declared; no alternative mode definitions in this file.

**Study notes**
- Minimal wrapper pattern: use-case index file plus dedicated detailed config file.
- Useful for understanding UCM layering: profile declaration here, endpoint policy in the HiFi file.

