# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8196-sof/init.conf

Source group: `group-022969-d60744ce7fdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8196-sof/init.conf`

### Purpose
Defines the **mt8196-specific ALSA UCM boot-time mixer routing** (`BootSequence`) for a SOF-based MediaTek platform. It pre-wires playback/capture channel mappings so core audio endpoints (speaker, headphones, front mic, mic, rear mic) are connected at initialization.

### Important Symbols / Configuration
- `BootSequence [ ... ]`: Ordered list of `cset` mixer writes applied at init.
- Playback mappings:
  - Speaker:
    - `I2SOUT4_CH1 <- DL_24CH_CH1`
    - `I2SOUT4_CH2 <- DL_24CH_CH2`
  - Headphones:
    - `I2SOUT6_CH1 <- DL1_CH1`
    - `I2SOUT6_CH2 <- DL1_CH2`
- Capture source select + channel mappings:
  - Front mic path:
    - `ADDA_UL_Mux = AP_DMIC`
    - `UL0_CH1 <- ADDA_UL_CH1`
    - `UL0_CH2 <- ADDA_UL_CH2`
  - Mic path:
    - `UL1_CH1 <- I2SIN6_CH1`
    - `UL1_CH2 <- I2SIN6_CH2`
  - Rear mic path:
    - `ADDA_CH34_UL_Mux = AP_DMIC`
    - `UL2_CH1 <- ADDA_UL_CH3`
    - `UL2_CH2 <- ADDA_UL_CH4`

### Dependencies
- ALSA UCM2 runtime processing of `init.conf` and `cset`.
- Kernel/ASoC controls must expose the exact control names used in `name='...'`.
- MediaTek mt8196 + SOF topology/control graph consistent with these routes.

### Integration Role
This file is a low-level **bring-up baseline** in the UCM profile tree (`MediaTek/mt8196-sof`). It establishes default DAI/ADDA routing before higher-level UCM verbs/devices apply scenario-specific settings.

### Risks
- **Control name drift** across kernel/topology versions can break init silently or partially.
- Hard-coded channel routing assumptions may misroute audio if board wiring/topology differs.
- Mux choices (`AP_DMIC`) force digital-mic source for specified uplink paths; incorrect for analog variants.

### Study Notes
- Verify mapping intent against the corresponding SOF topology and machine driver controls.
- Trace which UCM verb/device files rely on these UL0/UL1/UL2 and I2SOUT4/6 defaults.
- For debugging, confirm each `cset` control exists (`amixer controls`) and inspect runtime values after UCM init.

