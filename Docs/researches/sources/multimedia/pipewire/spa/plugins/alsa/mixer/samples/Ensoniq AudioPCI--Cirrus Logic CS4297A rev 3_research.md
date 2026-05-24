# Research: sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/Ensoniq AudioPCI--Cirrus Logic CS4297A rev 3

Source group: `group-025575-f1c707a2aafd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/ATI IXP--Realtek ALC655 rev 0`
- **Purpose:** Rich AC’97-era analog+SPDIF mixer snapshot used as a compatibility sample for ALSA mixer parsing/mapping.
- **Important controls/config:** `Master`/`PCM` active; `Capture` at 12/15 (+18 dB); `Channel Mode` (`2ch/4ch/6ch`), `Surround Jack Mode`, `Mic Select`, `IEC958 Playback Source`, `External Amplifier`.
- **Dependencies:** ALSA control API semantics (`pvolume/pswitch/cvolume/cswitch/enum`), AC’97 codec driver exposing exclusive capture groups.
- **Integration role:** Exercises many control classes in one file (playback, capture, enums, SPDIF, jack-routing-like toggles).
- **Risks:** Multiple muted/off paths by default; capture source arbitration via `cswitch-exclusive` can silently disable intended input.
- **Study notes:** Track how parser handles duplicated capability patterns and mixed mono/stereo controls with shared limits.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/Brooktree Bt878--Bt87x`
- **Purpose:** Minimal TV-capture-card mixer example focused on capture source selection.
- **Important controls/config:** `FM`, `Mic/Line`, `TV Tuner` as exclusive capture switches; `Capture` mono level 13/15; `Capture Boost` switch.
- **Dependencies:** Bt87x ALSA driver exposing mono capture matrix and exclusive source selection.
- **Integration role:** Validates sparse mixer topologies and mono-only capture handling.
- **Risks:** Source exclusivity means wrong default (`TV Tuner` on) can break mic/FM capture expectations.
- **Study notes:** Confirm client logic doesn’t assume playback controls exist.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/Ensoniq AudioPCI--Cirrus Logic CS4297A rev 3`
- **Purpose:** Full-featured legacy PCI codec snapshot with 3D effects and mixed I/O routes.
- **Important controls/config:** Active `Master`/`PCM`; `3D Control` triplet (`Center/Depth/Switch`); `Mono Output Select`; capture gain maxed (15/15, +22.5 dB); `External Amplifier` off.
- **Dependencies:** ALSA AC’97-style controls, enum handling, capture-exclusive groups.
- **Integration role:** Good stress sample for legacy controls that modern UIs may hide but parser must preserve.
- **Risks:** High capture gain may clip; hidden routing differences (`Mic Select`, mono output mode) affect behavior.
- **Study notes:** Compare with other AC’97 samples for normalization of similarly named controls.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/HDA ATI HDMI--ATI R6xx HDMI`
- **Purpose:** HDMI-only minimal mixer case.
- **Important controls/config:** Single `IEC958` playback switch, set `on`.
- **Dependencies:** HDA HDMI ALSA codec exposing digital-out switch only.
- **Integration role:** Validates degenerate mixers with only one digital control.
- **Risks:** Systems expecting analog controls may mis-handle this profile.
- **Study notes:** Ensure fallback policy for “digital-only card” is covered.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/HDA Intel--Analog Devices AD1981`
- **Purpose:** HDA analog codec sample with simple playback, mic/CD capture routing, and SPDIF source enum.
- **Important controls/config:** `Master` +3 dB maxed; `Mic` is active capture source; `Capture` gain at 0/15; `IEC958 Playback Source` (`PCM/ADC`).
- **Dependencies:** ALSA HDA control model with mixed mono capture switches and stereo gains.
- **Integration role:** Covers HDA naming patterns and split digital defaults (`IEC958` + `IEC958 Default PCM` both off).
- **Risks:** Capture switch on with zero capture gain can look “enabled but silent.”
- **Study notes:** Validate UI/logic distinguishes source selection from gain state.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/HDA Intel--Realtek ALC889A`
- **Purpose:** Modern multi-channel HDA sample with duplicate capture devices and broad output buses.
- **Important controls/config:** Mono `Master` joined; `PCM` range 0–255; per-bus outputs (`Front/Surround/Center/LFE/Side`); dual `Capture` and dual `Input Source` indices; SPDIF playback+capture on.
- **Dependencies:** Realtek HDA driver conventions (indexed controls, large raw ranges).
- **Integration role:** Strong coverage for indexed controls (`Capture,0/1`, `Input Source,0/1`) and multichannel routing.
- **Risks:** Wrong index selection can adjust inactive capture path; many channels default near mute despite switches on.
- **Study notes:** Confirm mapping strategy for duplicated control names with different indices.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/Intel 82801CA-ICH3--Analog Devices AD1881A`
- **Purpose:** ICH3 + AD1881A AC’97 snapshot showing asymmetric live levels and old 3D/path options.
- **Important controls/config:** `Master` L/R mismatch (44 vs 60); `PCM Out Path & Mute` enum (`pre 3D/post 3D`); `Mic` capture on; `External Amplifier` on.
- **Dependencies:** ALSA AC’97 stack with legacy enums and exclusive capture groups.
- **Integration role:** Useful for testing non-symmetric channel states and 3D path enums.
- **Risks:** Channel imbalance can be preserved unintentionally by auto-profile logic.
- **Study notes:** Verify whether normalization code should ever “fix” L/R mismatch (likely no).

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/Logitech USB Speaker--USB Mixer`
- **Purpose:** USB speaker mixer with tone controls and AGC toggle.
- **Important controls/config:** `Bass`, `Treble`, `Bass Boost`, `PCM` low level (-31 dB), `Auto Gain Control` off.
- **Dependencies:** USB Audio Class mixer descriptors mapped by ALSA to simple controls.
- **Integration role:** Covers consumer USB speaker tone-control path beyond plain volume.
- **Risks:** AGC/tone features may be ignored by generic policy layers.
- **Study notes:** Check whether nonstandard “effect” controls are surfaced or filtered.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/USB Audio--USB Mixer`
- **Purpose:** Generic USB mixer with both playback and capture controls plus multiple capture inputs.
- **Important controls/config:** `Master` mono 0–255; `Line` and `Mic` with both p/c volumes; `Mic` capture on at 0 gain; extra sources `Input 1/2`; `IEC958 In` capture switch.
- **Dependencies:** USB Audio mixer descriptor complexity, ALSA mixed-direction control exposure.
- **Integration role:** Exercises controls carrying both playback and capture capabilities in one element.
- **Risks:** High playback gain ranges (+34.38 dB shown on muted paths) can cause sudden loudness if unmuted.
- **Study notes:** Validate safety defaults when unmuting controls with high remembered gain.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/USB Device 0x46d_0x9a4--USB Mixer`
- **Purpose:** Minimal USB microphone capture-only sample.
- **Important controls/config:** Single `Mic` capture volume with large raw range `0–3072`, currently 1536 (50%, +23 dB), capture on.
- **Dependencies:** Device-specific UAC control range scaling; ALSA cvolume/cswitch.
- **Integration role:** Tests normalization from large raw steps to percent/dB.
- **Risks:** Incorrect scaling logic can misreport gain or clip at high dB.
- **Study notes:** Check percent-to-dB conversion assumptions for non-0..255 devices.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/VIA 8237--Analog Devices AD1888`
- **Purpose:** Very dense AC’97/VIA sample with multichannel, SPDIF, vendor DXS controls, and routing toggles.
- **Important controls/config:** `Channel Mode`, `Downmix`, `Exchange Front/Surround`, `Spread Front...`; four indexed `VIA DXS` controls; `IEC958` plus source enum; `External Amplifier` and `V_REFOUT Enable` on.
- **Dependencies:** VIA/AD1888 driver-specific ALSA controls, including vendor extensions and indexed duplicates.
- **Integration role:** High-value stress case for enum parsing, indexed naming, and legacy vendor knobs.
- **Risks:** Vendor-specific controls may be mishandled or hidden, changing real audio path/quality.
- **Study notes:** Ensure parser keeps index identity for `VIA DXS,0..3` and duplicate `Input Source Select`.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/samples/VIA 8237--C-Media Electronics CMI9761A+`
- **Purpose:** AC’97-like C-Media variant with SPDIF and clock-source controls.
- **Important controls/config:** `Master` muted at 0; `PCM` shown at 100% but muted/off; `DAC Clock Source` enum (`AC-Link/SPDIF-In/Both`); `IEC958 Playback Source` includes `SPDIF-In`; capture gain at 0 with switch on.
- **Dependencies:** ALSA mixer model plus C-Media-specific digital clock/source enums.
- **Integration role:** Demonstrates decoupled “volume value vs mute state” and digital clock routing controls.
- **Risks:** Misinterpreting 100% volume while muted can produce wrong UX/state restoration; clock-source changes can break playback if unsupported upstream.
- **Study notes:** Verify state model treats switch/mute as authoritative over percentage display.

