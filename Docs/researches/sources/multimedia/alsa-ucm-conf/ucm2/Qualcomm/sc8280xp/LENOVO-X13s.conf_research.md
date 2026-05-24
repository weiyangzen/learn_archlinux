# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc8280xp/LENOVO-X13s.conf

Source group: `group-023004-a8cea60fc3d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc8280xp/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb and per-device routes for Lenovo X13s on SC8280XP: speaker/headphone playback and headset/internal mic capture.

**Important symbols / configuration**
- `SectionVerb.EnableSequence`: enables key mixer links:
  - `RX_CODEC_DMA_RX_0 Audio Mixer MultiMedia1`
  - `WSA_CODEC_DMA_RX_0 Audio Mixer MultiMedia2`
  - `MultiMedia4 Mixer VA_CODEC_DMA_TX_0`
  - `MultiMedia3 Mixer TX_CODEC_DMA_TX_3`
- `Include.wsae.File "/codecs/wsa883x/DefaultEnableSeq.conf"`: codec-side default enable path.
- `Value.TQ "HiFi"`: labels verb quality/type.
- `SectionDevice."Speaker"`:
  - Playback on `hw:${CardId},1`
  - Mixer elem `Speakers`
  - Priority `100`
- `SectionDevice."Headphones"`:
  - Playback on `hw:${CardId},0`
  - Mixer elem `HP`
  - `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`
  - Priority `200` (preferred over speaker when available)
- `SectionDevice."Headset"`:
  - Capture on `hw:${CardId},2`
  - Mixer elem `ADC2`
  - `JackControl "Mic Jack"`, `JackHWMute "Mic"`
- `SectionDevice."Mic"`:
  - Internal DMIC capture on `hw:${CardId},3`
  - Uses VA macro DMIC0/1 enable/disable includes.

**Dependencies**
- Qualcomm LPASS macro include files (`wsa-macro`, `rx-macro`, `tx-macro`, `va-macro`)
- Codec include files (`wcd938x`, `wsa883x`)
- ALSA UCM variable expansion (`${CardId}`) and mixer control availability.

**Integration role**
This is the core per-usecase routing file referenced by board-specific config (`LENOVO-X13s.conf`), mapping logical devices to concrete PCM nodes and jack behavior.

**Risks**
- Tight coupling to exact mixer control names; kernel/firmware control renames will break routing.
- Hardcoded PCM device indices (`0/1/2/3`) may mismatch if card topology changes.
- Include-file path or sequence drift can cause partial audio bring-up failures.

**Study notes**
- Verify PCM index mapping against current `aplay -l` / `arecord -l`.
- Cross-check that jack controls (`Headphone Jack`, `Mic Jack`) exist in `amixer controls`.
- Compare included macro/codec sequences to isolate board-level vs shared bring-up logic.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc8280xp/LENOVO-X13s.conf`

**Purpose**
Board-specific UCM entry for Lenovo X13s: declares available use case(s), boot-time gain defaults, and initialization includes.

**Important symbols / configuration**
- `Syntax 4`: UCM2 syntax version.
- `SectionUseCase."HiFi"` -> `/Qualcomm/sc8280xp/HiFi.conf`.
- `BootSequence` default volumes:
  - Speaker PA L/R: `12`
  - Headphone L/R: `2`
  - `ADC2 Volume`: `10`
- Includes shared init layers:
  - `/lib/card-init.conf`, `/lib/ctl-remap.conf`
  - codec/macro init for `wcd938x`, `wsa883x`, `wsa-macro`, `rx-macro`.

**Dependencies**
- Depends on `HiFi.conf` for actual device graph.
- Depends on common library init files and codec/macro init snippets existing in UCM tree.
- Requires mixer controls named in `BootSequence`.

**Integration role**
Acts as the board profile loaded after model detection; composes generic init + board volume policy + usecase binding.

**Risks**
- Boot gain constants may be too high/low across hardware revisions.
- Missing includes or changed init file names will fail profile load.
- `BootSequence` control names are fragile against driver control renames.

**Study notes**
- Audit whether boot gain values are tuned for distortion vs loudness targets.
- Check if `tx-macro`/`va-macro` init are intentionally omitted here (they are used later via `HiFi.conf` device includes).

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc8280xp/sc8280xp.conf`

**Purpose**
Top-level hardware selector for SC8280XP UCM: gates support by DMI strings and dispatches to the Lenovo X13s profile.

**Important symbols / configuration**
- `If.LENOVOX13s.Condition`:
  - `Type RegexMatch`
  - Matches `${board_vendor}-${product_family}` against `LENOVO.*ThinkPad X13s.*`
- `True.Include.x13s.File "/Qualcomm/sc8280xp/LENOVO-X13s.conf"`
- `False.Error "... model not supported"`

**Dependencies**
- Runtime sysfs DMI fields:
  - `/sys/devices/virtual/dmi/id/board_vendor`
  - `/sys/devices/virtual/dmi/id/product_family`
- Correct regex behavior under UCM `Syntax 4`.

**Integration role**
Entry-point dispatcher for this SoC directory; prevents accidental loading on unsupported boards and provides explicit failure messaging.

**Risks**
- Regex may fail on OEM string variations (case, spacing, different family text), blocking otherwise compatible devices.
- Unsupported-model hard error gives no fallback profile path.

**Study notes**
- Capture actual DMI strings from target machines to validate regex coverage.
- If supporting more SC8280XP devices, extend with additional `If.*` branches rather than widening one regex too aggressively.

