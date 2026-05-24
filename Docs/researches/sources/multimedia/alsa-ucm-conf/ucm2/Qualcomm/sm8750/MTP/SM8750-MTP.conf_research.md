# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8750/MTP/SM8750-MTP.conf

Source group: `group-023010-1c438e028c62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8750/MTP/HiFi.conf`

- **Purpose:** Defines the `HiFi` UCM verb for SM8750 MTP and maps user-facing devices (`Speaker`, `Headphones`, `Mic`, `Headset`) to enable/disable sequences and PCM endpoints.
- **Important symbols/config:**
  - `SectionVerb` `EnableSequence` routes core playback/capture paths via mixer `cset` entries:
    - RX/WSA codec DMA RX mixers enabled for multimedia streams.
    - TX/VA codec DMA TX paths connected for capture.
  - `Include.*.File` pulls codec/macro-specific control sequences from:
    - `wcd939x`, `wsa883x`, and QCOM LPASS macros (`rx-macro`, `tx-macro`, `va-macro`, `wsa-macro`).
  - Device priorities and endpoints:
    - `Speaker`: `PlaybackPCM hw:${CardId},1`, priority `100`.
    - `Headphones`: `PlaybackPCM hw:${CardId},0`, priority `200`, `PlaybackMixerElem "HP Digital"`, jack-aware with `JackControl "Headphone Jack"` and `JackHWMute "Speaker"`.
    - `Mic`: `CapturePCM hw:${CardId},3`, priority `100` (internal DMIC paths).
    - `Headset`: `CapturePCM hw:${CardId},2`, priority `200`, `CaptureMixerElem "ADC2"`, jack-aware via `Mic Jack`.
- **Dependencies:** Requires ALSA UCM include files under `/codecs/...` and valid control names on the target kernel/ASoC card. Relies on `${CardId}` substitution and correct PCM numbering.
- **Integration role:** This is the per-use-case routing layer consumed by ALSA UCM when `HiFi` is selected; it bridges abstract devices to concrete LPASS/codec control graphs.
- **Risks:**
  - Hardcoded control names (`cset` strings, mixer elems) are fragile across kernel/codec driver renames.
  - Fixed PCM indices can break if backend DAI ordering changes.
  - Priority/jack mute policy may cause unexpected active-device selection if multiple jacks/routes are present.
- **Study notes:** To validate behavior, inspect live controls with `amixer -c <card>` and UCM resolution with `alsaucm -c <card> dump`; verify each include file’s sequence order, especially for jack-mute interactions.

## `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sm8750/MTP/SM8750-MTP.conf`

- **Purpose:** Top-level UCM profile for SM8750 MTP card; declares syntax version, exposes `HiFi` use case, and applies card boot/init includes.
- **Important symbols/config:**
  - `Syntax 4`: uses UCM syntax v4 features/semantics.
  - `SectionUseCase."HiFi"` points to `/Qualcomm/sm8750/MTP/HiFi.conf`.
  - `BootSequence` sets default PA gain:
    - `SpkrLeft PA Volume = 12`
    - `SpkrRight PA Volume = 12`
  - Global includes:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - codec/macro init: `wcd939x`, `wsa883x`, `qcom-lpass/wsa-macro`.
- **Dependencies:** Depends on shared UCM library init fragments and codec-specific init scripts existing at those absolute include paths.
- **Integration role:** Entry-point card profile loaded by ALSA UCM; establishes baseline controls and binds the card to the `HiFi` verb definition.
- **Risks:**
  - Boot PA volume is static; may be too loud/quiet for some board revisions.
  - Missing or incompatible included init fragments can prevent card bring-up.
  - Tight coupling to specific codec stack (`wcd939x` + `wsa883x`) limits portability to variant BOMs.
- **Study notes:** Confirm load order interactions between `BootSequence` and included `init.conf` files (later init may override volume/control defaults).

