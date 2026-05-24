# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8390-evk/mt8390-evk.conf

Source group: `group-023171-04abae86ef1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8390-evk/mt8390-evk.conf`

### Purpose
Top-level UCM2 profile stub for the `mt8390-evk` board. It sets a few board-specific variables and delegates initialization logic to a shared include file.

### Important symbols / configuration
- `Syntax 4`
  - Declares UCM syntax version 4 for parser compatibility.
- `Define` block:
  - `PlayDevN "0"`: playback PCM/device index set to `0`.
  - `CapDevN "10"`: capture PCM/device index set to `10`.
  - `CapChanN "1"`: capture channel count/index variable set to `1` (exact semantic depends on included UCM logic usage).
- `Include.init.File "/MediaTek/mt8390-evk/init.conf"`
  - Pulls in initialization rules from a MediaTek path, likely consuming the `Define` variables.

### Dependencies
- Hard dependency on the included file:
  - `/MediaTek/mt8390-evk/init.conf`
- Runtime dependency on ALSA UCM2 parser supporting `Syntax 4`.

### Integration role
Acts as a thin configuration entrypoint: board-level device/channel identifiers are declared here, while operational mixer/device setup is centralized in `init.conf`. This keeps board selection and core init logic separated.

### Risks / gotchas
- Hardcoded device numbers (`0`, `10`) can break if kernel card/device enumeration differs across firmware/kernel variants.
- If `init.conf` is missing or path resolution differs, the profile becomes non-functional.
- `CapChanN` meaning is indirect here; misuse in included logic could cause incorrect capture routing.

### Study notes
- Next file to inspect for real behavior: `MediaTek/mt8390-evk/init.conf` (how `PlayDevN`, `CapDevN`, `CapChanN` are interpolated).
- Verify whether other MediaTek EVK profiles use the same variable names/semantics for consistency.


