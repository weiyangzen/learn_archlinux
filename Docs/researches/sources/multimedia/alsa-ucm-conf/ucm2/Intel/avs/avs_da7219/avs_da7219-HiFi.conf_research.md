# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_da7219/avs_da7219-HiFi.conf

Source group: `group-022933-1e0f1a4d0537`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_da7219/avs_da7219-HiFi.conf`

**Purpose**
- Defines the `HiFi` use-case device-level behavior for a DA7219-based Intel AVS card: one playback endpoint (`Headphones`) and one capture endpoint (`Mic`).

**Important symbols / configuration**
- `SectionDevice."Headphones"`:
  - `PlaybackPCM "hw:${CardId},1"` and `PlaybackChannels 2` bind stereo playback to PCM device `1`.
  - `PlaybackMixerElem "Headphone"` and `JackControl "Headphone Jack"` map policy/UI to mixer + jack state.
  - `EnableSequence`/`DisableSequence` toggle:
    - `Headphone Jack Switch`
    - `Headphone Switch`
- `SectionDevice."Mic"`:
  - `CapturePCM "hw:${CardId},1"` and `CaptureChannels 2` bind stereo capture to same PCM device `1`.
  - `CaptureMixerElem "Headset Mic"` and `JackControl "Headset Mic Jack"`.
  - `EnableSequence`/`DisableSequence` toggle:
    - `Headset Mic Switch`
    - `Mic Switch`

**Dependencies**
- Requires ALSA UCM2 parser support and expansion of `${CardId}`.
- Hard-depends on matching kernel/ASoC control names (`cset name='...'`) being present on the target card profile.

**Integration role**
- Acts as the per-use-case device map consumed when `HiFi` is selected from the parent UCM file.
- Provides the runtime on/off transitions for jack-related routes rather than global boot-time routing.

**Risks / fragility**
- Control-name mismatch will break enable/disable actions silently or partially.
- Playback and capture both pinned to `hw:${CardId},1`; if topology/PCM indices differ across firmware variants, routing fails.
- Stereo capture (`CaptureChannels 2`) may not match actual mic path expectations on some hardware.

**Study notes**
- Compare these control names against `amixer controls` on real hardware to validate topology alignment.
- Check whether `JackControl` events are used by session managers for auto-route behavior.


## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_da7219/avs_da7219.conf`

**Purpose**
- Top-level UCM profile for this card: declares syntax version, exposes `HiFi` use-case, and sets baseline codec/mixer state at boot.

**Important symbols / configuration**
- `Syntax 6`: UCM syntax level requirement.
- `SectionUseCase."HiFi"`:
  - Includes `/Intel/avs/avs_da7219/avs_da7219-HiFi.conf`.
  - Comment labels intended scenario (“Play HiFi quality Music”).
- `BootSequence` initializes key state:
  - Jack switches default off.
  - Playback/capture digital volumes and switches enabled (`... Volume 111`, `... Switch 1`).
  - Output/input mux and mixer graph setup (`Out DACL/DACR Mux`, `Mixer Out ...`, `Out DAIL/DAIR Mux ADC`).
  - Mic/mixin gain path setup (`Mic Volume 5`, `Mixin Volume 10`, related switches).
  - `Gain Ramp Rate 1` for gain transition behavior.

**Dependencies**
- Depends on included `avs_da7219-HiFi.conf` for device sections.
- Depends on exact DA7219/AVS mixer control namespace in the driver/topology.

**Integration role**
- Entry point UCM file loaded by userspace (ALSA use-case manager).
- Establishes deterministic startup signal routing before per-device enable/disable sequences run.

**Risks / fragility**
- Numeric gain defaults (`111`, `10`, `5`) are hardware-policy assumptions; wrong defaults can cause low level, clipping, or noise.
- Boot-time forced routing may conflict with alternative machine/topology variants sharing similar naming.
- If any `cset` fails, downstream routes may appear available but be nonfunctional.

**Study notes**
- Verify whether these defaults are mirrored in vendor topology/firmware guidance.
- For debugging, inspect boot-applied state with `amixer contents` before and after selecting `HiFi`.

