# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/tx-macro/SoundwireMicDisableSeq.conf

Source group: `group-023083-d2bd463a0498`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `DMIC0DisableSeq.conf`
**Purpose**
Disables the DMIC0 capture route on Qualcomm LPASS TX macro.

**Important symbols / configuration**
- `TX DMIC MUX0 = ZERO`: disconnects DMIC input path 0.
- `TX_AIF1_CAP Mixer DEC0 = 0`: removes DEC0 from AIF1 capture mixer.

**Dependencies**
- ALSA UCM `cset` support and matching mixer controls in the kernel codec driver.
- Assumes DEC0 was used by a DMIC path.

**Integration role**
- Teardown sequence paired with DMIC enable flow to avoid stale routing/power use.

**Risks**
- Only disables DEC0/AIF1 and DMIC MUX0; if DEC1 was enabled elsewhere, partial teardown may remain.
- Ordering is simple; no explicit mute/ramp before disconnect.

**Study notes**
- Compare with `DMIC0EnableSeq.conf`: enable touches DEC0+DEC1, disable only DEC0 and MUX0.

---

### `DMIC0EnableSeq.conf`
**Purpose**
Enables a dual-DMIC capture topology (DMIC0/DMIC1) via TX decimators and AIF1 capture mixer.

**Important symbols / configuration**
- `TX DEC0 MUX = MSM_DMIC`: DEC0 source set to digital mic block.
- `TX DMIC MUX0 = DMIC0`, `TX DMIC MUX1 = DMIC1`: maps two DMIC channels.
- `TX_AIF1_CAP Mixer DEC0 = 1`, `...DEC1 = 1`: both decimators routed to capture interface.
- `TX_DEC0 Volume = 100`, `TX_DEC1 Volume = 100`: nominal gain for both paths.

**Dependencies**
- Exposed controls for `TX DEC0 MUX`, DMIC MUXes, DEC mixer switches, volume controls.
- Driver support for `MSM_DMIC` source and DEC1 capture path.

**Integration role**
- Bring-up sequence for internal digital microphones, likely used by a “built-in mic” UCM verb/device.

**Risks**
- DEC1 is enabled but no explicit `TX DEC1 MUX` set here; relies on prior/default state.
- Gain fixed at 100 may not suit all boards/noise floors.

**Study notes**
- Validate whether a matching disable exists for DEC1 mixer switch in this codec profile.

---

### `HeadphoneMicDisableSeq.conf`
**Purpose**
Disables analog/single-mic (`SMIC`) headphone mic capture route.

**Important symbols / configuration**
- `TX SMIC MUX0 = ZERO`: disconnects SMIC source.
- `TX_AIF1_CAP Mixer DEC0 = 0`: removes DEC0 from capture mix.

**Dependencies**
- Presence of `TX SMIC MUX0` and `TX_AIF1_CAP Mixer DEC0` controls.

**Integration role**
- Teardown path for headset microphone use case.

**Risks**
- No explicit volume restore/reset; subsequent routes inherit previous gain unless set elsewhere.

**Study notes**
- Disable pattern matches `SoundwireMicDisableSeq.conf` exactly.

---

### `HeadphoneMicEnableSeq.conf`
**Purpose**
Enables headset mic capture through SoundWire mic frontend and ADC1 selection.

**Important symbols / configuration**
- `TX DEC0 MUX = SWR_MIC`: DEC0 fed from SoundWire mic domain.
- `TX SMIC MUX0 = ADC1`: selects ADC1 as SMIC source.
- `TX_AIF1_CAP Mixer DEC0 = 1`: routes DEC0 to capture interface.
- `TX_DEC0 Volume = 110`: relatively higher gain than some other paths.

**Dependencies**
- Driver must expose SWR mic source plus `ADC1` SMIC input option.
- AIF1 capture path must be active/consumed by upper layer PCM route.

**Integration role**
- Headset/3.5mm mic activation sequence in UCM device profile.

**Risks**
- Gain `110` can increase clipping/noise risk versus `100` profiles.
- Assumes ADC1 wiring corresponds to headphone mic on target board.

**Study notes**
- Contrast with SoundWireMic* enable files to map board-specific source naming (`ADC1` vs `SWR_MIC0/1`).

---

### `SoundwireMic0EnableSeq.conf`
**Purpose**
Enables SoundWire microphone channel 0 capture.

**Important symbols / configuration**
- `TX DEC0 MUX = SWR_MIC`
- `TX SMIC MUX0 = SWR_MIC0`
- `TX_AIF1_CAP Mixer DEC0 = 1`
- `TX_DEC0 Volume = 100`

**Dependencies**
- SoundWire mic endpoint/control `SWR_MIC0` present in codec control map.
- DEC0/AIF1 capture path availability.

**Integration role**
- Route setup for a specific external/remote SoundWire mic channel.

**Risks**
- No DEC mode setting; behavior depends on defaults.
- Single-decimator routing only; stereo/multi-mic capture needs extra setup elsewhere.

**Study notes**
- Baseline SoundWire route; useful reference against Mic1 variant that adds mode control.

---

### `SoundwireMic1EnableSeq.conf`
**Purpose**
Enables SoundWire microphone channel 1 capture with explicit DEC0 mode configuration.

**Important symbols / configuration**
- `TX DEC0 MUX = SWR_MIC`
- `TX SMIC MUX0 = SWR_MIC1`
- `TX_AIF1_CAP Mixer DEC0 = 1`
- `DEC0 MODE = ADC_DEFAULT`
- `TX_DEC0 Volume = 110`

**Dependencies**
- Support for `SWR_MIC1` source and writable `DEC0 MODE`.
- Valid `ADC_DEFAULT` enum in this codec/driver version.

**Integration role**
- Alternate SWR mic path, likely for a second physical microphone or different pin mapping.

**Risks**
- Higher gain (`110`) may need calibration per hardware.
- Mode forcing may conflict with assumptions made by other sequences sharing DEC0.

**Study notes**
- Only file here touching `DEC0 MODE`; indicates Mic1 path may require explicit mode stabilization.

---

### `SoundwireMicDisableSeq.conf`
**Purpose**
Disables SoundWire mic capture route using SMIC/DEC0 path.

**Important symbols / configuration**
- `TX SMIC MUX0 = ZERO`
- `TX_AIF1_CAP Mixer DEC0 = 0`

**Dependencies**
- Same control availability as corresponding enable sequences.

**Integration role**
- Common teardown for both `SoundwireMic0EnableSeq` and `SoundwireMic1EnableSeq`.

**Risks**
- Does not reset `DEC0 MODE` set by Mic1 enable; residual mode may persist for later routes.
- No gain normalization on disable.

**Study notes**
- Candidate area to verify whether global UCM or driver init re-applies DEC defaults between route switches.

