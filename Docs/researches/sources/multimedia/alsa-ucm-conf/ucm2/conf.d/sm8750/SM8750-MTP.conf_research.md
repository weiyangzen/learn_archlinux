# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sm8750/SM8750-MTP.conf

Source group: `group-023190-a7d8735120f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sm8750/SM8750-MTP.conf`

**Purpose**
- Top-level ALSA UCM2 card profile for the `sm8750` MTP target.
- Declares available use case(s), boot-time mixer setup, and shared include files for init/remap.

**Important symbols / configuration**
- `Syntax 4`: UCM syntax version requirement.
- `SectionUseCase."HiFi"`:
  - Exposes a `HiFi` use case.
  - Delegates actual route/control definition to `/Qualcomm/sm8750/MTP/HiFi.conf`.
  - User-facing comment: `"HiFi quality Music."`
- `BootSequence`:
  - Sets speaker PA volumes at boot:
    - `SpkrLeft PA Volume` = `12`
    - `SpkrRight PA Volume` = `12`
- Includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/wcd939x/init.conf`
  - `/codecs/wsa883x/init.conf`
  - `/codecs/qcom-lpass/wsa-macro/init.conf`

**Dependencies**
- Strong dependency on referenced include files and `HiFi.conf` path existing and matching expected control names.
- Depends on codec-specific init fragments (`wcd939x`, `wsa883x`, `wsa-macro`) being compatible with this board/card wiring.

**Integration role**
- Acts as the entry profile binding board (`SM8750-MTP`) to:
  - Use-case definition (`HiFi.conf`)
  - Generic card bootstrap/remap logic
  - Codec/macro initialization chain
- Likely loaded by ALSA UCM manager when this card is detected.

**Risks / fragility**
- Hardcoded PA volume (`12`) may be unsafe/suboptimal across hardware revisions or calibration states.
- Boot sequence control names are string-matched; any kernel/control rename breaks init silently at runtime.
- Include order may matter; changing it can alter initialization behavior or control mapping.

**Study notes**
- Next files to inspect for behavior details:
  - `/Qualcomm/sm8750/MTP/HiFi.conf` (actual routes/devices/modifiers)
  - `/lib/card-init.conf` and `/lib/ctl-remap.conf` (shared policy/remapping)
  - Codec init files for gain defaults, protection, and power-up sequencing.
- Validate whether `12` maps to dB-safe defaults for both speaker paths.

