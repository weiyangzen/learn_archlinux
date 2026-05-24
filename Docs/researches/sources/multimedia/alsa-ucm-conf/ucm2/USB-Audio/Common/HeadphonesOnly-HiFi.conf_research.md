# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Common/HeadphonesOnly-HiFi.conf

Source group: `group-023032-1d5a3b6ccc9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Common/HeadphonesOnly-HiFi.conf`

**Purpose**
- Defines a single UCM2 device profile for a USB audio card that only exposes headphone playback in the `HiFi` use case.

**Important symbols / configuration**
- `SectionDevice."Headphones"`: Declares a logical output device named `Headphones`.
- `Comment "Headphones"`: Human-readable label.
- `PlaybackPCM "hw:${CardId},0"`: Routes playback to ALSA hardware PCM device `0` on the selected card.
- `PlaybackMixerElem "PCM"`: Uses mixer element `PCM` for playback volume/control in this device context.

**Dependencies**
- Relies on UCM variable expansion for `${CardId}`.
- Assumes ALSA device node `hw:<card>,0` exists and is valid for playback.
- Assumes mixer element named `PCM` exists on the target USB audio device.

**Integration role**
- Included by a higher-level use-case file (`HeadphonesOnly.conf`) as the concrete `HiFi` device definition.
- Serves as the device-level mapping layer between abstract UCM device name and real ALSA PCM/mixer controls.

**Risks / edge cases**
- If a device does not expose mixer element `PCM`, volume control may fail or be ineffective.
- Hardcoding subdevice `,0` may not match all USB audio interfaces.
- No capture/mic path defined; playback-only scenario.

**Study notes**
- This is a minimal, single-output template for USB headsets/DACs.
- Good reference for how UCM separates use-case declaration from device routing details.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Common/HeadphonesOnly.conf`

**Purpose**
- Declares the `HiFi` use case for a card and points it to the shared headphones-only device definition file.

**Important symbols / configuration**
- `Comment "${CardName}"`: Exposes card name as top-level comment/label.
- `SectionUseCase."HiFi"`: Defines one use case named `HiFi`.
- `File "/USB-Audio/Common/HeadphonesOnly-HiFi.conf"`: Imports the detailed device configuration from the companion file.
- `Comment "Default"` inside use case: Marks this as the default use-case description.

**Dependencies**
- Depends on `${CardName}` variable being provided by UCM context.
- Depends on path-resolvable include file `HeadphonesOnly-HiFi.conf`.

**Integration role**
- Acts as the entry/use-case layer for cards using the “headphones only” common profile.
- Delegates actual device/mixer routing to the included file, enabling reuse across multiple USB audio cards.

**Risks / edge cases**
- Missing or moved include file breaks use-case loading.
- Only one use case (`HiFi`) is defined; no alternate modes (e.g., voice, pro audio).

**Study notes**
- Illustrates UCM2 composition pattern: small top-level use-case file + shared common device file.
- Helpful baseline when creating other USB-Audio common profiles with additional devices/use-cases.

