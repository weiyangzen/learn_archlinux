# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/kaanapali/Kaanapali-MTP.conf

Source group: `group-023163-b29a928b82a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/kaanapali/Kaanapali-MTP.conf`

### Purpose
Top-level ALSA UCM2 card profile entry for the `kaanapali` MTP variant. It defines the available use case(s), applies basic boot-time mixer settings, and pulls in shared/init fragments for card/control remap and codec blocks.

### Important symbols and configuration
- `Syntax 4`
  - Declares UCM syntax version expected by parser.
- `SectionUseCase."HiFi"`
  - Exposes a `HiFi` use case.
  - Delegates actual route/device details to:
    - `File "/Qualcomm/kaanapali/MTP/HiFi.conf"`
  - User-facing description: `"HiFi quality Music."`
- `BootSequence [...]`
  - Runs two mixer control writes at init:
    - `SpkrLeft PA Volume = 12`
    - `SpkrRight PA Volume = 12`
  - Indicates explicit default speaker PA gain bootstrap for left/right channels.
- `Include.*.File ...`
  - Includes modular init/config layers:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/wcd939x/init.conf`
    - `/codecs/wsa883x/init.conf`
    - `/codecs/qcom-lpass/wsa-macro/init.conf`

### Dependencies
- UCM core parser supporting syntax v4.
- External include files must exist and be compatible.
- Mixer control names in `BootSequence` must match kernel/SoC control exposure.
- Use case file `/Qualcomm/kaanapali/MTP/HiFi.conf` is required for functional profile behavior.

### Integration role
Acts as the card entrypoint tying together:
1. User-visible use case selection (`HiFi`),
2. Early control initialization (speaker PA volume),
3. Codec/platform-specific initialization snippets.
It is effectively a composition layer rather than containing full routing policy itself.

### Risks / failure modes
- Missing or moved include paths break profile load.
- Control name mismatches (`SpkrLeft/Right PA Volume`) cause boot sequence failures or partial init.
- Hardcoded gain value `12` may be unsuitable across hardware revisions or calibration contexts.
- If `HiFi.conf` changes incompatibly, this wrapper still loads but functional routes/devices may fail downstream.

### Study notes
- Next file to inspect for real audio topology is `/Qualcomm/kaanapali/MTP/HiFi.conf`.
- Validate how include ordering affects control defaults/overrides (later includes may change prior init state).
- Confirm whether volume `12` is a safe default or board-specific tuning artifact.

