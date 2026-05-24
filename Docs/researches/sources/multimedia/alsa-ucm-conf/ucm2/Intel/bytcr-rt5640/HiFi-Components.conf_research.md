# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5640/HiFi-Components.conf

Source group: `group-022948-30189beee247`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5640/HiFi-Components.conf`
- **Purpose**: Derives board capabilities from `${CardComponents}` tokens and sets UCM variables used later by `HiFi.conf`.
- **Important symbols/config**:
  - `Define.HaveSpeaker`: set to `"2"` for `cfg-spk:2`, or `"1"` for `cfg-spk:1`.
  - `Define.HaveHeadPhones2`: enabled when `cfg-hp2:lineout` exists.
  - `Define.HaveInternalMic`: set to `dmic`, `in1`, or `in3` depending on `cfg-mic:*`.
  - `Define.StereoADC2Mux`: `DMIC1` or `DMIC2` when digital mics are selected.
  - `Define.HaveHeadsetMic2`: set for `cfg-hs2:in1`.
- **Dependencies**: Relies on kernel/card-exposed `${CardComponents}` naming conventions (`cfg-*` keys).
- **Integration role**: Acts as a capability detector include; populates variables consumed by conditional device sections in `HiFi.conf`.
- **Risks**:
  - Matching is string-substring based; malformed or unexpected component strings can silently mis-detect hardware.
  - Multiple matching mic tags could overwrite `HaveInternalMic`/`StereoADC2Mux` depending on evaluation order.
- **Study notes**: This is the preferred path when `CardComponents` contains `cfg-spk:` in `HiFi.conf` (component-driven probing).

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5640/HiFi-LongName.conf`
- **Purpose**: Fallback capability derivation using `${CardLongName}` suffix markers when component tags are unavailable.
- **Important symbols/config**:
  - Speaker mode via `-stereo-spk` / `-mono-spk`.
  - Internal mic via `-dmic1-mic`, `-in1-mic`, `-in3-mic`.
  - For `-dmic1-mic`, also sets `StereoADC2Mux="DMIC1"`.
- **Dependencies**: Depends on stable long-name encoding conventions in ALSA card naming.
- **Integration role**: Included by `HiFi.conf` only when `cfg-spk:` is absent from `${CardComponents}`.
- **Risks**:
  - Naming-scheme drift in long names breaks detection.
  - No `dmic2`/`hp2`/`hs2` handling here, so fallback path may expose fewer variants.
- **Study notes**: This file mirrors only a subset of `HiFi-Components.conf`; useful for legacy/older machine descriptions.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5640/HiFi.conf`
- **Purpose**: Main HiFi UCM verb for Intel BYTCR + RT5640, defining capability discovery, power/control sequencing, and per-device sections.
- **Important symbols/config**:
  - Defaults: `HaveAif`, `HaveSpeaker`, `HaveHeadPhones2`, `HaveInternalMic`, `HaveHeadsetMic2`; `HaveHeadsetMic` defaults to `"yes"`; `StereoADC2Mux` defaults `"DMIC1"`.
  - AIF detection: sets `HaveAif` to `"1"` or `"2"` using `aif:*` markers.
  - Capability source switch:
    - If `${CardComponents}` contains `cfg-spk:`, includes `HiFi-Components.conf`.
    - Else includes `HiFi-LongName.conf`.
  - `SectionVerb`:
    - Includes `/codecs/rt5640/EnableSeq.conf`.
    - Initializes all major switches to `off`.
    - Conditionally includes BYTCR platform enable/disable sequences if control `media0_in Gain 0 Switch` exists.
  - Conditional `SectionDevice`s: `Speaker`, `Headphones`, `Headphones2`, `Mic`, `Headset`, `Headset2`, each with explicit on/off mixer `cset`.
- **Dependencies**:
  - Codec snippets under `/codecs/rt5640/*.conf`.
  - Platform snippets `/platforms/bytcr/PlatformEnableSeq.conf` and `PlatformDisableSeq.conf`.
  - ALSA controls existence and exact control names (`Speaker Switch`, `Line Out Switch`, etc.).
- **Integration role**: Central orchestration layer mapping hardware capability variables to concrete device routes and mixer toggles.
- **Risks**:
  - Hardcoded control names are fragile across kernel/firmware variations.
  - Conditions like `If.hp` and `If.hsmic` use always-true empty-string checks, so those paths are always enabled unless upstream logic changes.
  - Include alias reuse (`Include.hs.File` used in both hp/hp2 blocks) could be confusing for maintenance.
- **Study notes**:
  - Read this with included codec/platform files to understand full signal path.
  - Variable flow is key: discovery (`CardComponents`/`CardLongName`) -> `Define.*` -> `If.*` device construction.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/bytcr-rt5640/bytcr-rt5640.conf`
- **Purpose**: Top-level card profile entrypoint for this machine family.
- **Important symbols/config**:
  - `Syntax 6`.
  - Declares use case `SectionUseCase."HiFi"` pointing to `HiFi.conf`.
  - Includes shared support files:
    - `/common/ctl/led.conf`
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/rt5640/init.conf`
  - LED macros attach `speaker` LED behavior to `Speaker Channel Switch` and `HP Channel Switch`.
- **Dependencies**: Global UCM library includes and RT5640 codec init file; expected LED/control framework support.
- **Integration role**: Registration/glue file that exposes HiFi verb and global initialization/remap/LED behavior for the card.
- **Risks**:
  - If control IDs differ, LED attachment macros may be ineffective.
  - Initialization ordering across included files can impact control availability.
- **Study notes**: Start here to trace profile loading order, then dive into `HiFi.conf` for runtime routing logic.

